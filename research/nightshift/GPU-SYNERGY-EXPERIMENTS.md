# GPU SYNERGY EXPERIMENTS — eisenstein-cuda / flux-gpu / spasim-gpu on RTX 4050 (sm_89)

*Nightshift GPU-synergy worker, 2026-12-31. Context: `GPU-ROOFLINE-DETERMINISM-VERDICT.md`
(E1–E4 fired) and `THE-EXACT-SUBSTRATE-THESIS.md`.*
*Companion ledger: `GPU-SYNERGY-RESULTS.md`. Working lane: `.research-cache/rnd/gpu-synergy/`.*

Labels: **[measured]** (observed on this machine, with protocol), **[verified-by-fetch]** (read
from a fetched source), **[inferred]** (reasoned, not tested), **[proved]** (exhaustive finite
check), **[design]** (proposed, untested). No number is invented. Every headline number carries
its denominator and its family.

---

## 0. Verdict summary — what fired

| # | Repo | What was fired | Result | Kill verdict |
|---|---|---|---|---|
| 1 | **eisenstein-cuda** | upstream CPU+GPU suite, sm_89 | 7/7 CPU asserts + 7/7 GPU values PASS **[measured]** | — |
| 2 | **eisenstein-cuda** | our high-denominator harness: GPU vs CPU over the integer lattice box | **311,841,150 integer comparisons, 0 mismatches**; 200 launches, receipts stable **[measured]** | **KILL NOT FIRED — PASS (divergence = 0)** |
| 3 | **flux-gpu** | 5 kernels rebuilt from source for sm_89; `exact_check` benchmark | clean card, n=10: median **22.69 B checks/sec** (min 22.38 B, max 22.81 B) **[measured]** | throughput claim: **NOT reproduced at its point value** (24.9 B claimed vs 22.69 B measured = 0.911x) |
| 4 | **flux-gpu** | `exact_check` correctness: GPU error-mask vs CPU mask | 800,000,000 constraint checks, **0 mask mismatches**, GPU violated count == CPU (7,803,392 @ N=1e7) **[measured]** | (float domain — classification exactness, *not* arithmetic exactness) |
| 5 | **spasim-gpu** | 10-KAT golden gate + spec-integrity tests on the CPU reference | **19/19 cargo tests pass**; `spasim-gpu-ref verify` → `RESULT ok=10 failed=0 detail=all_10_golden_digests_bit_exact` (exit 0); SPEC/GOLDENS content addresses match=1 **[measured]** | — |
| 6 | **spasim-gpu** | GPU KAT on sm_89 | **NOT RUNNABLE — the CUDA kernels are not in the repo** (0 `*.cu`/`*.cuh`/`*.ptx`/`*.cubin` in the tree **and** in `git log --all`) **[verified-by-fetch]** | **KILL NOT EVALUATED** (honest limit, not a pass) |

**Pre-registered kill (frozen before any run, verbatim from the brief):** *"a GPU result that
disagrees with the CPU reference (eisenstein exact integers, spasim KAT digests) FAILS bit-exact
— divergence is a different universe, not a rounding excuse. Record divergence=0 where it
holds, or the divergence digest where it fails."*

Outcome: **divergence = 0** for eisenstein (251,781,135 comparisons on the main domain +
60,060,015 on a second domain + 200 launches, all receipts byte-identical across independent
runs). For spasim the kill **was never evaluated on a GPU**, because there is no GPU kernel to
evaluate — recorded as a limit, not dressed as a pass. No divergence digest is recorded
anywhere in this note, because no divergence occurred; the only non-zero number in the kill
column is the flux throughput gap, which is not a bit-exactness kill.

---

## 1. Environment (all **[measured]**)

| Item | Value |
|---|---|
| GPU | NVIDIA GeForce RTX 4050 Laptop GPU, 6141 MiB, compute_cap **8.9**, 20 SMs |
| Driver | 621.47 (KMD 621.47; nvidia-smi reports CUDA UMD 13.5) |
| Toolchain | `/usr/local/cuda/bin/nvcc` — release **13.1**, V13.1.115, cuda_13.1.r13.1/compiler.37061995_0 (nvcc is **not** on PATH) |
| Build flags | `-O3 -arch=sm_89` (+ `--expt-relaxed-constexpr -lineinfo` for flux) |
| Lock | every GPU run wrapped in `flock .research-cache/z3-sm89/.gpu.lock` |
| TMPDIR | `/home/proart/tmp` exported for all builds (host `/tmp` full) |
| Clock state, clean window | SM **2055 MHz**, 59–60 °C, 11–15 W |
| Clock state, contended window | SM 2580–2700 MHz, 82–84 °C, 59–64 W of a 65 W cap |
| Clock read | `nvidia-smi` **works** on this box (unlike the older WSL2 sessions where NVML segfaulted) |

**The card is shared and that is the single biggest measurement confound.** During the first
measurement window an `ollama` `llama-server` (PID 37730, 2151 MiB resident) was running at
**47–73 % GPU utilisation**, holding the card at 59–64 W against a 65 W cap and 82–84 °C. Every
throughput number cited as headline in this note comes from the **clean** window (0–15 % util,
11–15 W, 59–60 °C); the contended window is reported separately in §3 and is deliberately *not*
the number quoted. Correctness results (eisenstein, flux masks) are contention-independent.

---

## 2. eisenstein-cuda — FIRED, GPU == CPU bit-exact

**[verified-by-fetch]** Repo `SuperInstance/eisenstein-cuda`, HEAD `a135724` ("Add MIT
license"), tree = `README.md`, `LICENSE`, `.gitignore`, `include/eisenstein.cuh` (`200
lines), `test_eisenstein.cu`. The header defines Eisenstein integers `z = a + b*omega`,
`N(a,b) = a*a - a*b + b*b`, multiply, conjugate, disk check, constraint check with a signed
`margin`, an XOR dual-path anomaly signal, and two batch kernels
(`eis_batch_constraint_check`, `eis_batch_xor_dual`). README claims exact integer arithmetic,
6-fold hexagonal symmetry, and "works on bare-metal ESP32 / any C99 compiler".

### 2.1 Upstream suite, unmodified, sm_89 — **[measured]**

```
nvcc -O3 -arch=sm_89 -I include test_eisenstein.cu -o test_eisenstein_sm89
$ ./test_eisenstein_sm89
CPU tests: ALL PASSED
GPU tests: ALL PASSED
All tests passed!          (exit 0)
```

Denominator, stated honestly: the upstream suite is **small** — 7 CPU `assert`s and 7 GPU
result values (norm x2, disk check x2, constraint satisfied/margin x2, multiply-norm x1).
It is a smoke test, not an exactness measurement. So the denominator had to be built.

### 2.2 The harness (ours, not upstream) — **[measured]**

Upstream code was **not modified**. A separate harness was written at
`.research-cache/rnd/gpu-synergy/harness/eis_verify.cu` that includes the upstream header
unmodified (`-I ../eisenstein-cuda/include`) and sweeps a full lattice box `a,b in [-A, A]`,
comparing the GPU kernel output against a CPU oracle field by field:

* **ops**: `eis_norm`, `eis_multiply(z,z)`.a/.b, `eis_conjugate`(z).a/.b — 5 fields per point;
* **constraint_check**: `satisfied` + signed `margin` over 5 radii `r^2 in {1,7,49,2401,100000}`;
* **xor_dual**: `eis_xor_dual(z, z')` over the same 5 radii, where `z' = (a-b, a)` is the
  60° Eisenstein rotation — i.e. the dual path sees a genuinely different lattice point;
* **launch determinism**: 100 launches of the constraint kernel, FNV-1a-64 receipt over the
  whole result buffer, compared across launches.

| Domain | Points N | ops checks | cc checks | xor checks | **Total** | Mismatches | Divergence |
|---|---|---|---|---|---|---|---|
| A = 2048 | 16,785,409 | 83,927,045 | 83,927,045 | 83,927,045 | **251,781,135** | **0** | **0** |
| A = 1000 | 4,004,001 | 20,020,005 | 20,020,005 | 20,020,005 | **60,060,015** | **0** | **0** |
| | | | | | **311,841,150** | **0** | **0** |

* **Launch determinism**: 100 launches per domain, **receipt stable, divergence = 0** (200
  launches total). **[measured]**
* **Receipt reproducibility**: the entire receipt set was reproduced **byte-identical** across
  two independent process invocations on the A=2048 domain. **[measured]**
* **Overflow discipline**: the header documents "no overflow for |a|,|b| < `23170 (fits in
  int32)". Our domains (±2048, ±1000) are well inside that bound, so every value compared is
  a true integer and not a two's-complement wrap. Stated because a wrap would be *identical* on
  CPU and GPU and would therefore have been invisible to this test. **[inferred]**
* **Known limitation of the harness**: the CPU oracle is *the header's own definition* — this
  proves GPU == CPU for this header, not that the header's math is the correct A₂ math. See §6.

**Receipts (FNV-1a-64 over the full result buffers; the sha-family receipt an integer-island
certificate quotes):**

| Receipt | A = 2048 | A = 1000 |
|---|---|---|
| ops_norm | `1fd5f12035a5d217` | `e7ccc03be4c39257` |
| ops_mul | `66e190c193a73187` | `c91dbb733defd8ff` |
| ops_conj | `eac9913472404283` | `798e305d3a859d2a` |
| constraint_check | `892952142e9b0431` | `3b4a9ad6a1afa9c1` |
| xor_dual | `a4f8eed1ba883133` | `0fc9f54e4c082f33` |
| launch (100x) | `15f61509b16f7a07` | `809c55b1ac2ad68f` |

### 2.3 Verdict

**KILL NOT FIRED. PASS — GPU == CPU, bit-exact, divergence = 0.**
311,841,150 integer comparisons, 0 mismatches; 200 launches, receipts stable and reproducible
across independent runs. **[measured]**

---

## 3. flux-gpu — FIRED, throughput measured, claim not reproduced at its point value

**[verified-by-fetch]** Repo `SuperInstance/flux-gpu`, HEAD `6510c50`. Tree: 5 kernels
(`exact_check_kernel.cu`, `batch_check_kernel.cu`, `sediment_kernel.cu`, `bfs_kernel.cu`,
`hyperbolic_kernel.cu`), `Makefile`, `run_all_benchmarks.sh`, README, LICENSE — and 5
**committed binaries**.

### 3.1 Build notes (two honest limits)

1. The `Makefile` hardcodes `CUDA_PATH ?= /usr/local/cuda-12.6`; that path does not exist
   here. All five kernels were **rebuilt from source** with
   `/usr/local/cuda/bin/nvcc -O3 -arch=sm_89 --expt-relaxed-constexpr -lineinfo`.
2. The **shipped binaries do not run on this box**: they link `libcudart.so.12` (CUDA 12
   runtime), which is absent — `error while loading shared libraries: libcudart.so.12`,
   exit 127. We therefore measured *our* build, not the shipped artifact. **[measured]**
3. For the record, the shipped binary's embedded arch strings are `sm_89` and `sm_30` (PTX
   fallback) — consistent with the claim being taken on an RTX 4050. **[verified-by-fetch]**

### 3.2 The two-number law for `exact_check` (N = 1e7, M = 8)

| | Value | Label |
|---|---|---|
| **Claimed** | **24.9 B checks/sec** | **[verified-by-fetch]** — survives *only* as the git commit subject of `b3f90e1` ("feat: GPU micro-experiments — 24.9B checks/sec on RTX 4050"). The README table says "See `benchmarks/`" and **there is no `benchmarks/` directory in the repo** — the claim ships with no data artifact to audit. |
| **Measured (clean card)** | **22.69 B checks/sec** (median of n=10) | **[measured]** |
| Ratio | **0.911x** (claim is 9.9 % above our median) | — |

Clean-window distribution (n = 10 independent runs, N = 1e7, M = 8, 2055 MHz, 59–60 °C):

* min **22.38 B**, median **22.69 B**, max **22.81 B**, mean **22.66 B** checks/sec.
* Best single run **22.806 B** (ms = 3.515 at the tail of the 3-run clean suite).

Contended window (same kernel, same N/M, card shared with `ollama` at 47–73 % util): n = 9,
**range 18.11 B – 27.81 B**, median 22.74 B. This window is reported for honesty about the
shared card, and it is the reason the headline is the clean-window median: **±21 % swing**
around the median from a co-tenant inference server. **[measured]**

**Verdict: the claim does not reproduce as a point number on our card** (0.911x), **but the
order of magnitude does** (22.7 B vs 24.9 B, same regime, same kernel, same N/M shape). The
honest statement is "same magnitude, 9 % below the claimed value, and the claimed value has no
shipped measurement behind it" — not "the claim is wrong", and not "the claim is confirmed".

### 3.3 Correctness (a second, independent result) — **[measured]**

`exact_check_kernel` writes a 1-byte error mask per value and the benchmark compares every
mask and the total violation count against a CPU recomputation. Across all 10 clean runs:

* **0 MISMATCH lines** (every one of the 10,000,000 values in every run);
* GPU violated count == CPU violated count: **7,803,392** at N = 1e7, every run;
* denominator: 10 runs x 10,000,000 values x 8 constraints = **800,000,000 constraint checks,
  0 mask mismatches**.

**Honest classification:** this is a *double* workload. The **classification** is exact (the
same bits in, the same comparison, the same verdict bit out — no reduction, no reordering, no
float arithmetic beyond the comparison itself), but the **value being classified is a float**.
So flux-gpu is **not** inside our integer island; it is inside the "comparisons are exact"
island. Do not read this as "float is deterministic" — our E4 control says otherwise, and this
kernel only compares, never accumulates. **[inferred from the kernel source + measured]**

### 3.4 The other four kernels (clean card, median of 3) — **[measured]**

| Kernel | Throughput | Note |
|---|---|---|
| `batch_check` | **17.03 B checks/sec** (16.54 / 17.03 / 17.21) | 1000 batches x 8 constraints x 1e6 values; 7.45 GB scanned; 8.7 GB/s effective |
| `sediment` | **2.70 G values/sec** (2.709 / 2.700 / 2.692) | 5e6 values, 8 constraints, 5 sediment layers |
| `hyperbolic` | **0.673 G dist/sec** (0.673 / 0.678 / 0.664) | 1024x1024 Poincare ball, 523,776 pairs; 10 sampled pairs match CPU |
| `bfs` | CPU wins at n = 8 / 64 / 256; GPU wins only at n = 1024 | matches the upstream README's own crossover claim |

Note `sediment`: "Absorbed by sediment: 0 (0.0 % of violations)" in every run — the sediment
layer changed no verdict on this data. Reported as measured, not interpreted. **[measured]**

---

## 4. spasim-gpu — the kernels are NOT landed (honest limit)

**[verified-by-fetch]** Repo `SuperInstance/spasim-gpu`, HEAD `7557729` ("spasim-gpu 0.1.0:
frozen spec + CPU reference + golden-KAT harness"). Tree: `src/{spec,golden,lib,observe,sha,sim,rng}.rs`,
`src/bin/spasim-gpu-ref.rs`, `tests/{golden,independent,spec_integrity}.rs`,
`tests/golden/golden-digests.json`, `docs/SPEC-v1.md`, Cargo.toml/lock, LICENSE-MIT,
LICENSE-APACHE.

### 4.1 CUDA audit — the answer is unambiguous — **[verified-by-fetch]**

* Working tree: **0** files matching `*.cu`, `*.cuh`, `*.ptx`, `*.cubin`.
* Full git history across **all** branches (`git log --all --name-only`): **0** such files, ever.
* `Cargo.toml`: **zero dependencies** — std-only Rust, no `cuda`/`cudarc`/`rust-cuda`.
* `CHANGELOG.md`: "GPU kernels are **NOT** in this release (see README roadmap)".
* Upstream README roadmap: "[ ] GPU kernels as a crate (`spasim-gpu-kernels`) conforming to
  this spec" — **unchecked**.
* The only CUDA references in the source are *prose*: `src/lib.rs` lines 25–27 describe the
  spike-lane S2 existence proof (naive CUDA kernels, `-O3 -arch=sm_110a -std=c++17`, NVIDIA
  Thor) and `Cargo.toml`'s description repeats "10/10 bit-exact, CUDA sm_110a existence proof".

**So: the brief's fallback branch applies. There is no kernel to compile for sm_89, and no GPU
KAT to run.** The KAT harness and CPU reference *are* present and do run (§4.2), and the
honest limit is that **the GPU half of the arena has no code in this repository**.

### 4.2 What DID run — the CPU half, in full — **[measured]**

```
cargo test --release   (CARGO_TARGET_DIR=.research-cache/rnd/gpu-synergy/build/spasim-target)
```

| Suite | Tests | Result |
|---|---|---|
| `src/lib.rs` unit | 7 | ok (rng determinism, sha256 KAT vectors, golden parse, observation form) |
| `tests/golden.rs` | 4 | ok (golden digests reproduce, per-tick digest chain matches tape, double-run determinism, genesis stability) |
| `tests/independent.rs` | 2 | ok (ASR floor identity, independent-phase partial digests identical) |
| `tests/spec_integrity.rs` | 4 | ok (packaged spec hash == const, packaged goldens hash == const, frozen KAT shapes, pinned version) |
| doc-tests | 2 | ok |
| **TOTAL** | **19** | **19 passed, 0 failed** |

The 10-KAT gate itself, via the shipped CLI:

```
$ spasim-gpu-ref verify
kat01_smoke PASS golden=1 rerun=1 batch_vs_singles=1 tick_chain=1
... (10 KATs) ...
RESULT ok=10 failed=0 detail=all_10_golden_digests_bit_exact      (exit 0)

$ spasim-gpu-ref spec
spec_version=spasim-gpu-spec/v1
SPEC_SHA256   const=dc4bcad4...a823276 runtime=dc4bcad4...a823276 match=1
GOLDENS_SHA256 const=cba162f6...8dc47a  runtime=cba162f6...8dc47a  match=1
RESULT ok=1 detail=spec_content_addressed goldens_content_addressed   (exit 0)
```

**Denominator:** 10 KATs, each additionally checked for `rerun=1` (double run identical),
`batch_vs_singles=1` (batched == per-universe) and `tick_chain=1` (per-tick digest chain ==
tape digest) — i.e. **4 independent properties x 10 KATs = 40 checks, 0 failures**. The KATs
span **86 universe runs** (kat01: 1, kat02: 1, kat03: 8, kat04: 64, kat05–kat09: 1 each,
kat10: 8), each with a per-universe final digest **and** a run/tape digest verified against the
frozen goldens. **[measured]**

**Verdict: the CPU half of the arena is green; the GPU half is unbuilt.** The pre-registered
bit-exact kill is **NOT EVALUATED** on this card — stated plainly, because "no kernels" is not
"no divergence".

---

## 5. THE SYNERGY MAP — what each repo is to our organs

This section is the deliverable's core: three foreign repos, read as instances of organs we
already own, plus the one thing our GPU measurement adds that they do not have.

### 5.1 eisenstein-cuda ↔ `root-lattices` (A₂) + our integer island

* **The identification is exact, not thematic.** The A₂ root lattice *is* the Eisenstein
  lattice: in the (a,b) basis the A₂ roots are `±(1,0), ±(0,1), ±(1,-1)`, and the A₂
  quadratic form is precisely the header's `eis_norm(z) = a² − ab + b²`. Six-fold hexagonal
  symmetry is a property of that form. So `eisenstein-cuda` is not "a CUDA repo that smells
  like lattices" — it is **a drop-in device kernel for our `root-lattices` organ**, written
  against the same quadratic form and the same six-fold symmetry. **[verified-by-fetch]** for
  the form; the A₂ identification is **[proved]** (the two forms are literally the same
  polynomial on the same basis) and is standard algebra.
* **What our GPU measurement adds:** the root-lattices organ can now ship a **device-anchored
  exactness certificate**, not only a CPU oracle. Our E3 integer island + this run certify
  that on sm_89 the A₂ norm, product, conjugate, disk test and XOR dual-path agree with the
  CPU **byte-for-byte over 311,841,150 comparisons** and are **launch-reproducible over 200
  launches** with stable receipts. That converts "our lattice quantization is exact" from a
  CPU-side claim into a claim a stranger can replay on the same hardware. **[measured]**
* **`eis_constraint_check` returns `satisfied` + a signed integer `margin`** — the exact
  shape of our `honest-core` split: a boolean verdict *plus* the signed distance to the
  boundary, in integer units. No rounding, no tolerance band, no float epsilon. The margin is
  the quantity a CVP certificate wants. **[inferred]**
* **The XOR dual-path kernel is a device-side vacuity probe.** `eis_xor_dual` returns 1 when
  exactly one of two independent checks satisfies — a two-implementation disagreement signal.
  That is `constraint-vacuity-lint`'s D1/D5 question ("does this constraint actually forbid
  something?") *run on the device* rather than in the linter: if a GPU path and a second GPU
  path disagree about the same lattice point, you get a bit, not a log line. **[inferred]**
* **Limit:** the harness proves GPU == CPU *for this header*, on this card, for these integer
  ops. It does not prove the header's math is the correct A₂ normalization, and it does not
  test the 6-fold group action as a property. **[inferred]**

### 5.2 flux-gpu ↔ `constraint-vacuity-lint` + `honest-core`

* **The error mask IS a verdict.** One byte per value, one bit per constraint: "this value
  violates constraint c" is a single decidable bit, and 8 constraints pack into 8 bits. That is
  `honest-core`'s receipt granularity — a claim reduced to something a machine can check —
  rendered at the size a GPU can write. The README's own phrase ("the error mask is the ideal
  GPU workload") is the right observation for the wrong reason: the mask is ideal **because it
  is a verdict, not because it is small**.
* **The honest-core consequence is arithmetic, not rhetoric.** At 22.69 B checks/sec with 1
  byte of receipt per value, the **verdict write**, not the constraint arithmetic, sets the
  engine's ceiling: the check itself is `10 FLOPs per 8 bytes read. A receipt-ledger that
  must carry one verdict bit per value is therefore **bandwidth-budgeted**, and the number to
  quote to the ledger is 1 byte/value, not "8 constraint evaluations". **[measured]** for the
  ratio; **[inferred]** for the ledger consequence.
* **Where it does NOT fit, stated plainly:** flux-gpu's arithmetic is **double**. The
  constraint bounds `lo`/`hi` are doubles and the values are doubles. Our E4 control says
  float is order-sensitive and lossy on this card. flux-gpu does not *accumulate* floats — it
  compares — so the mask verdict is stable for a given set of bits (§3.3: 800,000,000 checks,
  0 mismatches). But a float constraint *boundary* is not an exact substrate: `v == hi` on a
  double is not a mathematical equality claim, and a value that lands a ULP away is a different
  verdict for no physical reason. **flux-gpu is a verdict layer over a float substrate; the
  exact-substrate version of it would put the bounds and the values on the integer island
  (fixed-point), where the margin is an integer.** That upgrade is our move, not theirs.
  **[inferred]**
* **Vacuity fit:** the kernel reports *which* constraint fired (bit c), not merely *that*
  something fired. That is the difference between a constraint and a violated constraint: the
  per-constraint bit is what lets a lint answer "which constraint is vacuous" (a constraint
  whose bit is never set across the corpus is vacuous — the D1/D5 shape). **[inferred]**

### 5.3 spasim-gpu ↔ `determinism-cert` + `receipt-ledger` + `polyglot-conformance` + our integer-island-cert

* **"The spec, not any implementation, is the universe"** is our exact-substrate thesis
  wearing a different hat. The thesis says: the *determined* part is exact-by-construction and
  certified; the implementation is a **receipt** a stranger can replay. spasim says: two
  independent implementations that follow every rule produce identical digests, so the digests
  *are* the identity. Same move. **[inferred]**
* **The content addresses are our receipt-ledger's chain.** `SPEC_SHA256` and
  `GOLDENS_SHA256` are `pub const`, re-hashed at runtime by `tests/spec_integrity.rs` and
  by the CLI (`match=1` both, measured above). "Same spec?" and "same gate?" collapse to one
  hash compare. That is the ledger's property, imported verbatim.
* **The tape is the ledger.** `run_digest = sha256(D_0 || D_1 || ... || D_T)` — a hash chain
  over *every* per-tick witness, so two runs match on `run_digest` **iff** every intermediate
  state matched. A ticket is not a summary of a run; it is the run, witnessed at every tick.
  **[verified-by-fetch]** (spec §2); **[measured]** that the chain check passes (`tick_chain=1`
  on all 10 KATs).
* **The gate is polyglot-conformance.** "Any implementation that reproduces the digests IS the
  universe" makes cross-substrate identity an **entry criterion**, not a score to optimise.
  Our polyglot-conformance organ is the same contract with more organs attached.
* **The arena's cert envelope is our device certificate.** "Every ranked submission leaves with
  a determinism-cert envelope (artifact digest, KAT results, bench, energy, device facts)
  appended to a hash-chained tape. The tape *is* the leaderboard." — the same fields our
  integer-island certificate carries.

### 5.4 What our GPU E3 island measurement adds to spasim's arena — precisely

1. **A device-anchored, sm_89-specific bit-exact certificate.** Upstream's own GPU evidence is
   **sm_110a (NVIDIA Thor)**, built with `nvcc 13.5 / cuda_13.5.r13.5 / driver 595.113`
   (upstream README). The arena ranks submissions on a card class it has never certified. Our
   run is the first **sm_89 (RTX 4050, Ada, driver 621.47, CUDA 13.1)** bit-exact anchor for
   the op subset the spec actually mandates: spec §1 fixes the universe to i64 dyadic
   arithmetic — add, sub, two's-complement mask, signed ASR, left shift, comparison, select,
   swap, multiply by powers of two — and forbids floats in the update loop, atomics, and
   unordered reductions. **Every one of those is an integer op.** Our island says that on
   sm_89, integer ops of exactly this class agree with a CPU oracle bit-for-bit
   (311,841,150 comparisons, 0 divergence) and are launch-reproducible (200 launches, stable
   receipts). A sm_89 submission to the arena inherits that instead of re-deriving it.
   **[measured]** for the island; **[inferred]** for the inheritance.
2. **Receipts the cert envelope can quote as device facts.** The arena wants device facts in
   every envelope; we now have sm_89 receipts with a stated toolchain, a stated domain, a
   stated denominator, and a stated divergence count.
3. **A negative that keeps the arena honest.** The integer island covers **integer ops only**.
   The arena's "any implementation" wording would happily accept a float kernel — and the
   `hyperbolic` kernel sitting in flux-gpu is exactly such a path (Poincare ball distances,
   doubles). Under our own rules that path is **uncertifiable**, so it must be *reported as
   uncertified* rather than ranked. The arena needs that distinction, and it does not currently
   have one.
4. **A measured argument for the arena's own "witnessed energy + device facts" requirement.**
   On a shared, power-capped card, the *same* kernel and the *same* N/M measured **18.11 B –
   27.81 B checks/sec** depending on what else was running — a **±21 % swing from a co-tenant
   inference server**. Any arena that ranks by throughput without witnessing the device
   conditions is ranking noise. We measured that; the arena's design already guessed it.
   **[measured]**
5. **The order constraint that a sm_89 kernel must respect — and the limit of our island.**
   spasim's phase C is a **pinned serial order** (cell ascending, i ascending, j ascending,
   ties broken by *smaller entity index*), with "FIRST record both entities' targets, THEN
   apply the collision swap + damage (using CURRENT health)". **Identity is the order, not
   the algorithm** — upstream's own S2 finding was a GPU build that diverged at tick 1,
   phase A, from entity 8, with a byte-identical raw RNG stream, because the device stream
   was seeded at position 0 while the reference's phase-A stream resumes after init's 6
   draws/entity. **Our island says integer arithmetic is order-insensitive; it does NOT
   license re-ordering phase C.** A sm_89 kernel must reproduce the pinned order to be
   identity-conforming, and our certificate says only that the *arithmetic* inside that order
   is exact. Those are two different claims and only the first is ours. **[inferred]**
6. **What we cannot claim.** sm_89 is not sm_110a: our certificate does not transfer to Thor
   and Thor's 10/10 does not transfer to sm_89. Two zero-divergence results on two
   architectures, one each. Neither is cross-arch evidence for the other.

---

## 6. Honest limits

1. **One card, one driver state.** RTX 4050 Laptop (6141 MiB, sm_89, 20 SMs), driver 621.47,
   nvcc 13.1. The island is measured for **these kernels on this card**, not for CUDA integer
   arithmetic in general.
2. **The card is shared.** A co-tenant `ollama` server occupied 47–73 % of the GPU in the
   first window. Headline throughput numbers are clean-window only; the contended window is
   reported separately and not quoted as the result. Correctness results are
   contention-independent.
3. **sm_89 vs sm_110a.** No cross-architecture transfer is asserted in either direction.
4. **spasim's GPU kill was never evaluated.** No kernels exist in the repo (tree *and* full
   git history). "Not evaluated" is reported as such. The 10/10 CPU KAT is a green CPU half,
   not a GPU pass.
5. **flux-gpu's 24.9 B claim has no shipped artifact.** The README's benchmark table is
   "See `benchmarks/`" and no such directory exists; the number survives only in a commit
   subject. We re-measured; we did not re-audit their run.
6. **The shipped flux binaries do not run here** (link `libcudart.so.12`). All flux numbers
   are from our own sm_89 build of the upstream source.
7. **The eisenstein harness is ours.** Upstream code was not modified; the denominator comes
   from `harness/eis_verify.cu`. It proves GPU == CPU *for the upstream header's own
   definitions*; it does not prove the header implements the correct A₂ normalization, and it
   does not test the 6-fold symmetry as a group action.
8. **The flux correctness result is a float-domain result.** Comparisons are exact; the values
   compared are doubles. It is not evidence that float accumulation is reproducible (our E4
   says the opposite).
9. **eisenstein overflow**: domains were kept inside the header's documented safe range
   (`|a|,|b| < `23170`). A wrap would have been identical on both sides and invisible to this
   test; we avoided the region rather than relying on the test to find it.
10. **Nothing was published and git `main` was not committed.** Both note files are staged
    (tracked), not committed; no push, no branch, no history rewrite.

---

## 7. Reproduction (exact commands, all **[measured]** as run)

```bash
export TMPDIR=/home/proart/tmp
LANE=/home/proart/projects/tripartite-lfm/.research-cache/rnd/gpu-synergy
LOCK=/home/proart/projects/tripartite-lfm/.research-cache/z3-sm89/.gpu.lock
NVCC=/usr/local/cuda/bin/nvcc

# fetch
mkdir -p $LANE && cd $LANE
for n in eisenstein-cuda flux-gpu spasim-gpu; do git clone --depth 50 https://github.com/SuperInstance/$n.git $n; done

# 1) eisenstein upstream suite
cd $LANE/eisenstein-cuda
$NVCC -O3 -arch=sm_89 -I include test_eisenstein.cu -o test_eisenstein_sm89
flock $LOCK ./test_eisenstein_sm89            # CPU+GPU ALL PASSED

# 2) eisenstein high-denominator harness (ours)
cd $LANE/harness
$NVCC -O3 -arch=sm_89 -I ../eisenstein-cuda/include eis_verify.cu -o eis_verify
flock $LOCK ./eis_verify 2048 100            # divergence=0
flock $LOCK ./eis_verify 1000 100            # divergence=0

# 3) flux, rebuilt from source for sm_89
mkdir -p $LANE/build/flux && cd $LANE/build/flux
for f in exact_check batch_check sediment bfs hyperbolic; do
  $NVCC -O3 -arch=sm_89 --expt-relaxed-constexpr -lineinfo ../../flux-gpu/"$f"_kernel.cu -o $f
done
flock $LOCK ./exact_check                     # clean: median 22.69 B checks/sec @ N=1e7
flock $LOCK bash ../../flux-gpu/run_all_benchmarks.sh

# 4) spasim CPU half (no kernels exist to compile)
cd $LANE/spasim-gpu
CARGO_TARGET_DIR=$LANE/build/spasim-target cargo test --release
$LANE/build/spasim-target/release/spasim-gpu-ref verify   # ok=10 failed=0
$LANE/build/spasim-target/release/spasim-gpu-ref spec     # match=1
```

**Artifacts:** `.research-cache/rnd/gpu-synergy/` — `harness/eis_verify.cu`,
`harness/run_eis_*.txt`, `build/flux/{clean_*,ec_*,exact_check_run1.txt,benchmark_results/}`,
`build/spasim-target/`, plus the three clones.
