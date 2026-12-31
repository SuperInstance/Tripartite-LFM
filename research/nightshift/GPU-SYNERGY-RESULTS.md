# GPU SYNERGY — RESULTS LEDGER (2026-12-31)

*Machine-readable companion to `GPU-SYNERGY-EXPERIMENTS.md`. Lane:
`.research-cache/rnd/gpu-synergy/`. Every row carries its claim, its measurement, its
denominator, its label and its verdict.*

---

## 1. Run metadata

| Field | Value |
|---|---|
| host GPU | NVIDIA GeForce RTX 4050 Laptop GPU, 6141 MiB, compute_cap 8.9, 20 SMs **[measured]** |
| driver / toolchain | 621.47 / nvcc 13.1 (V13.1.115, cuda_13.1.r13.1/compiler.37061995_0) **[measured]** |
| build flags | `-O3 -arch=sm_89` (+ `--expt-relaxed-constexpr -lineinfo` for flux) **[measured]** |
| lock | `flock .research-cache/z3-sm89/.gpu.lock` on every GPU run **[measured]** |
| clean window | SM 2055 MHz, 59–60 °C, 11–15 W, co-tenant `ollama` idle (0–15 %) **[measured]** |
| contended window | SM 2580–2700 MHz, 82–84 °C, 59–64 W / 65 W cap, co-tenant `ollama` at 47–73 % **[measured]** |
| fetched | `SuperInstance/eisenstein-cuda@a135724`, `SuperInstance/flux-gpu@6510c50`, `SuperInstance/spasim-gpu@7557729` **[verified-by-fetch]** |
| git state | branch `main`, **not committed**, not pushed, not published |

---

## 2. Kill register (frozen before any run)

| Kill | Frozen criterion | Outcome | Divergence recorded |
|---|---|---|---|
| **K-EIS** | a GPU result disagreeing with the CPU reference (eisenstein exact integers) FAILS bit-exact | **NOT FIRED — PASS** | **0** |
| **K-SPASIM** | a GPU result disagreeing with the CPU reference (spasim KAT digests) FAILS bit-exact | **NOT EVALUATED** (no kernels in repo) | n/a — no GPU run exists |
| **K-FLUX-THRPT** | *(not a bit-exact kill)* throughput claim vs measurement | **NOT REPRODUCED at point value** | 22.69 B measured vs 24.9 B claimed = 0.911x |

Pre-registered text: *"a GPU result that disagrees with the CPU reference (eisenstein exact
integers, spasim KAT digests) FAILS bit-exact — divergence is a different universe, not a
rounding excuse. Record divergence=0 where it holds, or the divergence digest where it fails."*

---

## 3. Results

| id | repo | what | claimed | measured | denominator | label | verdict |
|---|---|---|---|---|---|---|---|
| E1 | eisenstein-cuda | upstream CPU suite (unmodified) | — | 7/7 asserts pass | 7 asserts | [measured] | PASS |
| E2 | eisenstein-cuda | upstream GPU suite (unmodified) | — | 7/7 values pass | 7 GPU values | [measured] | PASS |
| E3 | eisenstein-cuda | harness ops (norm, mul, conj) vs CPU | — | **0 mismatches** | 83,927,045 + 20,020,005 = 103,947,050 comparisons | [measured] | PASS, divergence 0 |
| E4 | eisenstein-cuda | harness constraint_check (satisfied, margin), 5 radii | — | **0 mismatches** | 83,927,045 + 20,020,005 = 103,947,045 comparisons | [measured] | PASS, divergence 0 |
| E5 | eisenstein-cuda | harness xor_dual, 5 radii | — | **0 mismatches** | 83,927,045 + 20,020,005 = 103,947,045 comparisons | [measured] | PASS, divergence 0 |
| E6 | eisenstein-cuda | launch determinism (100 launches x 2 domains) | — | receipt **stable**, divergence 0 | 200 launches | [measured] | PASS, divergence 0 |
| E7 | eisenstein-cuda | **total GPU==CPU** | — | **311,841,150 comparisons, 0 mismatches** | 311,841,150 | [measured] | **PASS, divergence 0** |
| E8 | eisenstein-cuda | receipt reproducibility (independent rerun) | — | byte-identical receipts | 5 receipts x 2 domains | [measured] | PASS |
| E9 | flux-gpu | `exact_check` throughput, N=1e7, M=8, clean card | **24.9 B checks/sec** | **22.69 B checks/sec** (median, n=10; min 22.38 B, max 22.81 B, mean 22.66 B) | 10 runs x 8e7 checks | [measured] vs [verified-by-fetch] | claim **not reproduced** at point value; ratio 0.911x |
| E10 | flux-gpu | `exact_check` throughput, contended window | 24.9 B checks/sec | 18.11 B – 27.81 B (median 22.74 B), n=9 | 9 runs x 8e7 checks | [measured] | ±21 % swing from a co-tenant |
| E11 | flux-gpu | error-mask GPU vs CPU agreement | — | **0 mask mismatches**; GPU violated == CPU violated (7,803,392) | 10 runs x 1e7 values x 8 constraints = 800,000,000 checks | [measured] | PASS (float-domain classification) |
| E12 | flux-gpu | `batch_check` throughput | — | 17.03 B checks/sec (16.54/17.03/17.21) | 3 runs | [measured] | — |
| E13 | flux-gpu | `sediment` throughput | — | 2.70 G values/sec (2.709/2.700/2.692); absorbed 0 violations | 3 runs | [measured] | — |
| E14 | flux-gpu | `hyperbolic` throughput | — | 0.673 G dist/sec (0.673/0.678/0.664); 10 sampled pairs match CPU | 3 runs | [measured] | — |
| E15 | flux-gpu | `bfs` crossover | CPU wins ≤256 | CPU wins at 8/64/256; GPU wins at 1024 | n = 8..1024 | [measured] | matches upstream claim |
| E16 | flux-gpu | claim provenance audit | — | 24.9 B exists **only** as commit subject `b3f90e1`; no `benchmarks/` dir in repo | 1 README table, 0 dirs | [verified-by-fetch] | claim ships no data artifact |
| E17 | flux-gpu | shipped binaries runnable here | — | **NO** — link `libcudart.so.12`, exit 127; arch strings sm_89 + sm_30 | 5 binaries | [measured]/[verified-by-fetch] | rebuilt from source instead |
| E18 | spasim-gpu | CUDA artifacts in working tree | kernels expected | **0** files (`*.cu` `*.cuh` `*.ptx` `*.cubin`) | whole tree | [verified-by-fetch] | kernels not landed |
| E19 | spasim-gpu | CUDA artifacts in full git history | kernels expected | **0** files across `git log --all` | all branches, all commits | [verified-by-fetch] | kernels never landed |
| E20 | spasim-gpu | Cargo dependencies | — | **zero** (std-only Rust) | 1 manifest | [verified-by-fetch] | — |
| E21 | spasim-gpu | cargo test suite | — | **19 passed / 0 failed** (7 unit + 4 golden + 2 independent + 4 spec_integrity + 2 doc) | 19 tests | [measured] | PASS (CPU half) |
| E22 | spasim-gpu | 10-KAT golden gate (`spasim-gpu-ref verify`) | — | **RESULT ok=10 failed=0**, all_10_golden_digests_bit_exact, exit 0; each KAT also rerun=1, batch_vs_singles=1, tick_chain=1 | 10 KATs x 4 properties = 40 checks; 86 universe runs | [measured] | PASS (CPU half) |
| E23 | spasim-gpu | content addresses (`spasim-gpu-ref spec`) | — | SPEC_SHA256 match=1, GOLDENS_SHA256 match=1 | 2 addresses | [measured] | PASS |
| E24 | spasim-gpu | **GPU KAT on sm_89** | bit-exact vs goldens | **NOT RUNNABLE — no kernels** | 0 | [verified-by-fetch] | **KILL NOT EVALUATED** |

---

## 4. Receipts

**eisenstein-cuda (FNV-1a-64 over full result buffers)**

| receipt | A = 2048 | A = 1000 |
|---|---|---|
| ops_norm | `1fd5f12035a5d217` | `e7ccc03be4c39257` |
| ops_mul | `66e190c193a73187` | `c91dbb733defd8ff` |
| ops_conj | `eac9913472404283` | `798e305d3a859d2a` |
| constraint_check | `892952142e9b0431` | `3b4a9ad6a1afa9c1` |
| xor_dual | `a4f8eed1ba883133` | `0fc9f54e4c082f33` |
| launch (100x) | `15f61509b16f7a07` | `809c55b1ac2ad68f` |

**spasim-gpu (content addresses, sha256)**

| artifact | sha256 | match |
|---|---|---|
| `docs/SPEC-v1.md` | `dc4bcad44534a10b1d49349fc89d554e827132a879fb0e62c3e3aae9ea823276` | 1 |
| `tests/golden/golden-digests.json` | `cba162f605eab4b15b4dbd17a140489b0e48f3f131a1342ba8489408ac7dc47a` | 1 |
| kat01 final / tape | `aa3291667b6d73702491284a5b16ab8707ca4761cb26667ca20224357ebeb530` / `05dd6f341303f4d82203aa4a75c24c6a146eea47c6da9f659b4f7709880d7e7b` | 1/1 |

---

## 5. Synergy map (one line each)

| repo | our organ | the one-line mapping |
|---|---|---|
| eisenstein-cuda | `root-lattices` (A₂) + integer island | the A₂ quadratic form IS `N(a,b)=a²−ab+b²` — a drop-in device kernel for the same lattice, now with a device-anchored exactness certificate (311,841,150 comparisons, divergence 0, 200 stable launches) |
| eisenstein-cuda | `honest-core` + `constraint-vacuity-lint` | `satisfied`+signed integer `margin` is the honest split; the XOR dual path is a device-side vacuity probe (two checks, one disagreement bit) |
| flux-gpu | `constraint-vacuity-lint` + `honest-core` | the 1-byte error mask is a verdict, one bit per constraint — and at 22.69 B checks/sec the *verdict write*, not the arithmetic, sets the ledger's bandwidth budget (1 byte/value) |
| flux-gpu | (limit) | it is a float substrate: comparisons are exact, but a double boundary is not an exact boundary — the exact-substrate version puts bounds and values on the integer island |
| spasim-gpu | `determinism-cert` + `receipt-ledger` | `SPEC_SHA256` / `GOLDENS_SHA256` content addresses and the `run_digest` hash chain over every per-tick witness are our ledger's chain, imported verbatim |
| spasim-gpu | `polyglot-conformance` | "any implementation that reproduces the digests IS the universe" — cross-substrate identity as an *entry criterion*, not a score |
| spasim-gpu | our integer-island-cert | the arena's GPU evidence is sm_110a (Thor, nvcc 13.5); we supply the first sm_89 anchor: the spec's op subset is all-integer, and on sm_89 those ops are bit-exact vs a CPU oracle |
| spasim-gpu | (limit) | identity is the *order*: phase C pins cell/i/j ascending order and the S2 RNG-position hazard diverged at tick 1 from entity 8 with a byte-identical raw stream — our island licenses the arithmetic, **not** the re-ordering |

---

## 6. Artifacts

| path | what |
|---|---|
| `.research-cache/rnd/gpu-synergy/eisenstein-cuda/` | clone @ `a135724` (unmodified) |
| `.research-cache/rnd/gpu-synergy/flux-gpu/` | clone @ `6510c50` (unmodified) |
| `.research-cache/rnd/gpu-synergy/spasim-gpu/` | clone @ `7557729` (unmodified) |
| `.research-cache/rnd/gpu-synergy/harness/eis_verify.cu` | our exactness harness (includes the upstream header unmodified) |
| `.research-cache/rnd/gpu-synergy/harness/run_eis_*.txt` | run logs (A=2048 x2, A=1000) |
| `.research-cache/rnd/gpu-synergy/build/flux/{`clean_*,ec_*,exact_check_run1.txt,benchmark_results/}` | flux run logs, clean + contended |
| `.research-cache/rnd/gpu-synergy/build/spasim-target/` | cargo target for the spasim CPU half |

---

## 7. Standing limits (one paragraph)

One card (RTX 4050, sm_89, driver 621.47, nvcc 13.1), shared with a co-tenant `ollama` server
that swung the same flux benchmark between 18.11 B and 27.81 B checks/sec; the headline
throughput is the clean-window median (22.69 B, n=10). spa's GPU kill was never evaluated —
there is no kernel to evaluate — so "no divergence" is reported as "not evaluated", never as a
pass. sm_89 is not sm_110a and no cross-architecture transfer is claimed in either direction.
The eisenstein harness proves GPU == CPU *for the upstream header's own definitions*, not that
those definitions are the correct A₂ normalization. Nothing was published; `main` was not
committed.
