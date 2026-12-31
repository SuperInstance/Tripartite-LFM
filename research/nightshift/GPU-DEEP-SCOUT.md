# GPU DEEP SCOUT — SuperInstance kernels vs the integer island

2026-12-31, lane `gpu-deep-scout`. Device under the scout: NVIDIA GeForce RTX 4050 Laptop GPU, compute capability 8.9, 6141 MiB, driver 621.47. Toolchain: `/usr/local/cuda/bin/nvcc` release 13.1, V13.1.115. [measured]

Labels: **[verified-by-fetch]** live GitHub or crates.io bytes. **[measured]** run or hashed on this box in this scout. **[inferred]** reasoned from source or from a measurement. **[design]** proposed, not run. Prior island numbers that this scout did not re-launch are cited to their source documents and marked as such.

Two-number law: every rate sits beside its denominator. A README adjective is not a receipt.

This note maps what is built, what fires on sm_89, and where the integer island can honestly meet the spasim-gpu arena. It does not submit an arena entry, and it does not publish.

---

## 0. The contract the arena actually gates

`spasim-gpu` HEAD `75577295fef2c6785913d2f9317a3216dd786c57`, crates.io `0.1.0`. [verified-by-fetch]

The universe is `spasim-gpu-spec/v1`, frozen in `docs/SPEC-v1.md`. Packaged spec sha256 `dc4bcad44534a10b1d49349fc89d554e827132a879fb0e62c3e3aae9ea823276` (16873 bytes on the fetched copy). Golden file sha256 `cba162f605eab4b15b4dbd17a140489b0e48f3f131a1342ba8489408ac7dc47a`. Both match the `pub const` pins in `src/golden.rs`, and `spasim-gpu-ref spec` printed `match=1` for both. [measured]

What the spec pins, read from the frozen text and from `src/sim.rs`:

- One universe: `0 < N <= 4096`, 2D torus `W = 32768`, i64 fixed-point at `2^16`.
- Update ops: add, sub, mask, ASR, left shift, compare, select, swap, multiply by a power of two, and a multiply of two i64 values bounded far below `2^62`. No floats in the update loop, no transcendentals, no atomics, no unordered reductions.
- Phases pinned A → B → C → D. Phase C pair scan is the serial spine: cell ascending, `i` ascending, `j` ascending. Spec §10 forbids parallelising inside a cell's pair scan.
- RNG: splitmix64 seeding, xorshift64* draws, pinned counts (6 per entity at init, 1 per entity in phase A, 5 per death in phase D).
- Canonical bytes `SSGPU1`: `32 + 49*N` bytes, little-endian, magic then `N, t, dead, born`, then `x, y, vx, vy, health, energy`, then `intent`.
- `D_t = sha256(S)`, `final_digest = D_T`, `run_digest = sha256(D_0 || … || D_T)`.
- CUDA ASR pin (§8.5): conforming kernels use the portable form, because signed `>>` is implementation-defined under `-std=c++17`.

`src/sim.rs` is the CPU reference of that contract: `Universe::step` increments `t`, then runs the four phases; `canonical_bytes` emits the SSGPU1 layout; `run` streams each `D_t` into the tape hash. `src/bin/spasim-gpu-ref.rs` is the gate CLI: `verify` replays all 10 KATs, checks golden digests, re-run identity, batch-vs-singles identity, and the one-shot tape chain.

CPU gate on this box, release binary built from the fetched tree: [measured]

```
RESULT ok=10 failed=0 detail=all_10_golden_digests_bit_exact
```

kat01_smoke: `final=aa3291667b6d73702491284a5b16ab8707ca4761cb26667ca20224357ebeb530`, `tape=05dd6f341303f4d82203aa4a75c24c6a146eea47c6da9f659b4f7709880d7e7b`, `ok=1`. Exit 0. 10 of 10 KATs passed golden, rerun, batch-vs-singles, and tick-chain checks.

The fetched tree contains no `.cu` / `.cuh`. 0.1.0 ships the spec, the CPU reference, and the KAT harness. [verified-by-fetch]

Arena lifecycle, from the README, labeled there as design: Gate (bit-exact KATs) → Rank (throughput × witnessed energy × determinism) → Certify (determinism-cert envelope on a hash-chained tape). The README marks the arena itself unchecked in the roadmap. [design] as published; this scout did not open an arena.

S2 existence proof, as the README states it: naive CUDA kernels, `-arch=sm_110a`, NVIDIA Thor, 10/10 bit-exact, 5.04× the CPU batched baseline at N=960, U=64 (16,773 universe-ticks/s vs 3,328 ticks/s). [verified-by-fetch] of the README claim. This scout did not re-run Thor, and `spasim-gpu-kernels` returned GitHub 404. sm_89 identity for a spasim kernel is unmeasured here.

---

## 1. Built-vs-designed census

"Built" means kernel or reference source is in the fetched tree. "Designed" means the claim lives in a README, DESIGN, or roadmap and is absent from the landed source. "Compile" means `nvcc` 13.1.115 produced an sm_89 object, PTX, or binary on this box. Compile is not a run. PTX headers of the scout outputs carry `.target sm_89`. [measured]

Live HEADs, fetched this scout: [verified-by-fetch]

| repo | HEAD |
|---|---|
| spasim-gpu | `75577295fef2c6785913d2f9317a3216dd786c57` |
| cudaclaw | `dbb3bb2acc3160a2635075ba8df905aca8602e5a` |
| quilt-cuda | `c3510376ac0b9198981f8d03117f46850650be88` |
| eisenstein-cuda | `a1357243412cfe3960206b386a50207f38a8b312` |
| flux-gpu | `6510c50048ad58f027c9177ff7ac2c66167c6972` |
| tile-cuda | `e2abdbf278dbdf90af46a303f0a0d61aebd9c964` |
| holodeck-cuda | `342f12bc2bd1b50a917bf07e9306e1b935fc414b` |
| flux-cuda | `37580430882616c7145403e7ddb8d9e1d424bba4` |
| async-gpu-dispatch | `7f0c9cf6e443690c22dcc51557f1a0282141b552` |

| repo | built | designed / absent from landed source | sm_89 compile | sm_89 run this scout |
|---|---|---|---|---|
| spasim-gpu | CPU spec, `sim.rs`, goldens, `spasim-gpu-ref` | GPU kernels crate; arena submissions | CPU gate only; no CUDA in tree | CPU verify 10/10 |
| cudaclaw | `executor.cu`, CRDT headers, lock-free queue | GPU latency < 1 µs and 10–100× throughput, labeled design targets in the current README | executor PTX and disabled demo PTX | not run |
| quilt-cuda | cells, witness, warp vote, wavefront, merge, graph builder, host demo | compiled/run status in its own README still says UNCOMPILED; `EFF_PTX`; persistent agent on the SPSC ABI | cells PTX yes; graph and demo no | not run |
| eisenstein-cuda | `eisenstein.cuh`, batch kernels, CPU+GPU tests | 6.8× density claim; ESP32/FPGA ports | `test_eisenstein` binary | CPU and GPU asserts passed |
| flux-gpu | five `.cu` kernels; Makefile pins `sm_89` | 24.9B checks/sec; `benchmarks/` directory | all five binaries | not run (binaries are timed benches) |
| tile-cuda | five kernels; three hand PTX files | throughput table is labeled Target; PTX files are not Makefile inputs | six kernel objects | test binary did not compile |
| holodeck-cuda | combat, messages, rival, host, benchmark | `holodeck_evaluate_scripts`; 16K-room resident world as a measured run | kernels PTX, host, bench | host demo: 4 rooms, 3 agents, 5 ticks |
| flux-cuda | int32 VM kernel, 1000-VM demo | cycle budget, per-VM bytecode, flags, result records | demo binary | demo ran; identity failed 1000/1000 |
| async-gpu-dispatch | CPU simulation of a command queue | real CUDA/Vulkan dispatch | no CUDA source | n/a |

Compile census: 21 pass, 3 fail, of 24 attempts. [measured] Log: scout scratch `compile.log`. Failures:

- `quilt_graph.cu:100`: `cudaGraphAddDependencies(..., 1u)` — CUDA 13 wants `const cudaGraphEdgeData *`, and the call has too few arguments.
- `tests/test_cuda.cu`: `uint8_t` used with no `#include <stdint.h>`. The five kernel objects themselves compiled.

`flux-gpu` Makefile defaults `CUDA_PATH` to `/usr/local/cuda-12.6`. That directory is absent on this box. The scout compiled the five kernels with `/usr/local/cuda/bin/nvcc` directly. [measured]

---

## 2. Per-repo source findings

### 2.1 cudaclaw — warp dispatch is built; the default crate does not compile it

`Cargo.toml` version 0.2.2, `default = []`. CUDA compiles only with feature `cuda`. `build.rs` emits PTX only under `CARGO_FEATURE_CUDA`, and it still names a Visual Studio 2019 bindir when that path exists. [verified-by-fetch]

`kernels/executor.cu` is a persistent worker: lane 0 polls, `__shfl_sync` broadcasts, `__ballot_sync` counts CRDT write success, `atomicCAS` LWW on `double` cell values (`smartcrdt.cuh`: `double value`). [verified-by-fetch] Float state plus atomics puts this path outside the spasim island contract.

`kernels/smart_crdt_demo.cu` is a disabled stub ("SmartCRDT integration temporarily disabled"). `kernels/main.cu` is marked legacy and disabled. The current README labels GPU dispatch latency and the 10–100× throughput figure as design targets, and says the test suite does not run on a GPU. Host-side queue push is the measurement the README claims. [verified-by-fetch]

Scout compile: executor PTX and the disabled demo PTX both produced sm_89 PTX. The demo PTX is 202 bytes, consistent with an empty translation unit. [measured] No cudaclaw kernel was launched.

Synergy: the persistent-queue pattern is a dispatch substrate. It is not a digest-defined universe, and its cell value is `double`.

### 2.2 quilt-cuda — cells compile; the graph path does not, on CUDA 13

README honest-build table: compiled NO, run not attempted, because that WSL had no nvcc. [verified-by-fetch] On this box, `quilt_cells.cu` compiled to sm_89 PTX. `quilt_graph.cu` and `host_demo.cu` failed on the CUDA 13 `cudaGraphAddDependencies` signature. [measured]

What the cells source actually does:

- Arena state is `float* value`. Body ops include `EFF_SCALE`, `EFF_ADD`, `EFF_RSI` in float. `EFF_PTX` is an enum value with no loader.
- `warp_vote_kernel`: every lane reads the same witness word; lane `i` votes bit `i`; `__ballot_sync` rebuilds that word. The comment says "32 independent observations." The source is a bit-decomposition of one word, not 32 independent cell observations. Consensus is `popc/32` in float. [verified-by-fetch]
- `witness_union_kernel` uses shuffle-OR and `atomicOr`.
- `tick_wavefront_kernel` uses `atomicCAS`, `atomicAdd`, `atomicOr`, `atomicMax`, `atomicExch`, `atomicSub`. The source comment says same-pass release may lag one pass.
- `crdt_merge_kernel` documents its own LWW race caveat.
- `persistent_cell_agent_kernel` is marked SKETCH and "NOT launched by host_demo."

README claim "a CUDA Graph IS a compiled cell graph" is the design thesis. The graph builder is written. On this toolkit it does not compile. [measured]

Synergy: witness OR is an integer semilattice and could be certified as such. The cell value path is float, and TICK uses atomics. Neither meets spasim §1.

### 2.3 eisenstein-cuda — the closest integer organ, and it ran

`include/eisenstein.cuh`: `EisensteinInt { int a; int b; }`, `N(a,b) = a*a - a*b + b*b`, multiply, conjugate ` (a-b, -b) `, disk check, margin, XOR dual. Batch kernels `eis_batch_constraint_check` and `eis_batch_xor_dual` are one thread per point, no atomics, no floats. Header comment: norm fits in int32 for `|a|,|b| < ~23170`. [verified-by-fetch]

`test_eisenstein.cu` checks a handful of identities on CPU and on a `<<<1,1>>>` GPU kernel. README compile line pins `-arch=sm_86` and lists sm_86/sm_89 as supported.

This scout compiled with `-arch=sm_89` and ran the binary: [measured]

```
CPU tests: ALL PASSED
GPU tests: ALL PASSED
All tests passed!
```

That is 7 GPU asserts (two norms, two disk checks, satisfied, margin, multiply-norm) plus the CPU suite. It is not a batch digest, and it is not a 100-launch repeat. The batch kernels compiled inside the same translation unit; the test `main` does not launch them.

A2 is the Eisenstein lattice: hexagonal, norm `a^2 - ab + b^2`. `root-lattices` 0.1.3 names A2 and decides membership with f64 coordinates and a `1e-9` band; `contains_exact` is the integer path. 0.1.3 `contains` now takes the A_n zero-sum on an exact integer sum of rounded coordinates (`src/lib.rs` around the `Lattice::A` arm), which is a change from the 0.1.2 audit finding that the zero-sum used an f64 running sum. [verified-by-fetch] of the 0.1.3 source. The 0.1.2 audit remains the record for 0.1.2. eisenstein-cuda never enters f64.

Synergy: fireable integer CVP/norm checks on sm_89, with CPU==GPU identity, then a receipt. The landed test is too small to be that certificate.

### 2.4 flux-gpu — kernels built; 24.9B is a repository description

GitHub description: "24.9B checks/sec on RTX 4050." [verified-by-fetch] README table says "See `benchmarks/`." Live tree paths: five `.cu` files, five prebuilt binaries, Makefile, `run_all_benchmarks.sh`, README, LICENSE, `.gitignore`. No `benchmarks/` directory. The script ends with "Fill README.md with final numbers." [verified-by-fetch] This scout did not remeasure throughput.

`exact_check_kernel.cu`: each thread checks one `double` against `M` constraints, writes a `uint8_t` mask. The violation test is branchless OR, including `isnan`. The companion `count_violated_kernel` uses `__ballot_sync` and `atomicAdd`. `main` is a timed benchmark that also compares every mask to a CPU recompute and prints a mismatch if one appears. The scout compiled the binary and did not run it: the run is a timing sweep (sizes through 10,000,000, five timed iterations), and a timing run needs the GPU lock and a bounded hold. Correctness of the mask is therefore unmeasured here.

`batch_check_kernel.cu` v1 does `batch_masks[v] |= bit` from multiple threads; the source comment says this is a demo race and v2 writes per thread. Sediment rechecks in `double`. BFS uses `atomicExch`. Hyperbolic uses `double` Poincaré maps, including `arcosh`. [verified-by-fetch]

Makefile pins `sm_89`. All five binaries compiled with nvcc 13.1. [measured]

Synergy: the error-mask shape is a constraint witness. The landed arithmetic is float64, and the count path uses an atomic. A vacuity lint can ask whether a mask bit can ever fire; it cannot treat the 24.9B figure as measured on this scout.

### 2.5 tile-cuda — five kernels compile; the test binary does not; hash is BLAKE2b

Makefile multi-arch includes `sm_89`. Live tree also commits `build/bench_cuda`, `build/libtile_cuda.a`, and `src/*.o`. [verified-by-fetch] Scout compiled `hash_kernel.cu`, `embed_kernel.cu`, `search_kernel.cu`, `evolve_kernel.cu`, `svd_kernel.cu`, and `tile_cuda.cu` to objects for sm_89. [measured]

`hash_kernel.cu` is BLAKE2b, 64-byte digest, at most two 128-byte blocks. spasim digests are SHA-256 of SSGPU1 bytes. These are different functions. `tests/test_cuda.cu` `test_hash` checks that 256 hashes are nonzero and that hashing the same state twice matches. It does not compare against a BLAKE2b known-answer vector. The test file failed to compile here because `uint8_t` is undeclared. [measured]

Embed, cosine search, and SVD are float kernels. Evolve uses atomics and `fmaf`. Search uses `__shfl_down_sync`. README throughput numbers are in a table titled "Target Throughput (RTX 4050)": 10M hashes/sec, 1M embeds/sec, 10B comparisons/sec, 100M tiles/sec, 1K SVDs/sec. [verified-by-fetch] Those are targets.

Hand PTX files `ptx/hash.ptx`, `ptx/dot_product.ptx`, `ptx/softmax.ptx` are in the tree. The Makefile never names them. [verified-by-fetch]

Synergy: a BLAKE2b device hash could be KAT-checked. It does not replace spasim's SHA-256 tape. Float embed/search/SVD sit on the E4 side of the island, not the E3 side.

### 2.6 holodeck-cuda — kernels and a small host demo run; the 16K claim is a capacity constant

Header constants: `GPU_MAX_ROOMS 16384`, `GPU_MAX_AGENTS 65536`. `GPURoom` comment says "~256 bytes." Field sum of the declared members is larger, and alignment adds more. This scout compiled a sizeof probe against the fetched header and ran it: [measured]

```
GPURoom=384 GPUAgent=64 GPUMessage=288 GPUCombatTick=304
```

`holodeck_combat_tick` uses `blockIdx.x` as `room_idx`, one warp per block. Gauges are `float`. Lane 0 writes a tick record through `atomicAdd(&state->tick_count, 1)`. Early `return` on an inactive lane sits before `__shfl_down_sync(0xFFFFFFFF, …)`, so a partial warp can reach a full-mask shuffle. [inferred] from the source.

Host `run_combat_tick` launches `blocks = h_state.room_count`, which matches the kernel's room index. `benchmark.cu` launches `blk = (rooms + 31) / 32` while the kernel still treats `blockIdx.x` as the room index, so a 16384-room bench launch would schedule 512 blocks and leave rooms 512..16383 untouched. [inferred] from the two sources. The benchmark banner says Jetson Super Orin Nano. The scout compiled the benchmark and did not run it.

`holodeck_evaluate_scripts` is declared in `holodeck_gpu.cuh` and is not defined in `holodeck_kernels.cu`. The host binary still linked, so this demo does not call the missing symbol. [measured] link; [inferred] that the host never references it.

Host demo run on this box: initialized 4 rooms and 3 agents, ran 5 combat ticks, tick counts printed 3, 6, 9, 12, 15, then rival combat printed `Winner: agent A`. Exit 0. [measured] That run is a 4-room demo. It is not a 16384-room measurement, and it emits no digest.

Synergy: warp combat is a real kernel shape. Float gauges, atomics, and the missing script kernel keep it outside the spasim gate.

### 2.7 flux-cuda — the VM runs on sm_89 and the shipped demo fails identity

Landed `src/flux_cuda.cu`: one thread per VM, int32 registers, opcodes MOVI/IADD/ISUB/IMUL/IDIV/INC/DEC/CMP/JZ/JNZ/JMP/PUSH/POP/HALT. One bytecode buffer is shared by every VM. `d_regs` is allocated and unused. There is no cycle counter and no `max_cycles`. Unknown opcodes return. [verified-by-fetch]

`DESIGN.md` specifies per-VM bytecode offsets, a cycle budget, flags, and a `FluxCudaResult` record. Those structures are absent from the landed kernel and header. DESIGN status line: "Design — Ready for Implementation." DESIGN Makefile pins `sm_87` and `--use_fast_math`. The landed Makefile uses `nvcc -O2 -std=c++11` and no `-arch`. [verified-by-fetch]

Scout compiled `flux_cuda_demo` for sm_89 and ran it. [measured]

```
Mismatch at 0: GPU=-1, CPU=1
Mismatch at 1: GPU=-2, CPU=2
Mismatch at 2: GPU=-3, CPU=6
Mismatch at 3: GPU=-4, CPU=24
Number of VMs: 1000
Errors: 1000
```

The demo compares GPU register 0 against a closed-form `factorial_cpu`, not against a CPU bytecode VM. Inputs are `(i % 10) + 1`, so the first four mismatches are GPU result `-n` against `n!`.

A host interpreter of the same generator rules, written for this scout, returned `(-n, unknown opcode 0)` for n = 1..10. [measured] The generator's backward jump uses `offset = 12 - pos - 5`, while the landed JMP adds the offset to the PC after the 5-byte instruction has already been consumed. `FLUX_CMP` also writes the comparison into register 0, which is the input register. The demo's own bytecode does not compute factorial. The 1000/1000 failure is a program-and-generator failure on a kernel that did launch. It is not evidence that int32 VM execution is nondeterministic.

The demo also printed CPU and GPU times. Those prints are not a scout timing measurement: the hold was not a locked, repeated protocol, and the identity check failed.

Synergy: an integer VM is the right shape for a polyglot conformance leg, after the bytecode and the jump rule agree with a CPU interpreter. The landed demo is a negative result, and it stays in the record.

### 2.8 async-gpu-dispatch — a CPU simulation

`src/lib.rs` `execute_one` pops a command and assigns a duration from priority: Critical 50, High 100, Normal 200, Low 500 (microseconds, as written). No CUDA call, no device pointer, no kernel launch. README describes the crate as a simulation of dispatch dynamics. [verified-by-fetch] Nothing in this repo fires on sm_89.

---

## 3. What fires on sm_89

Device identity this scout: RTX 4050 Laptop, sm_89, driver 621.47. [measured]

| artifact | compile sm_89 | run sm_89 this scout | identity result |
|---|---|---|---|
| spasim CPU reference | n/a (Rust) | yes | 10/10 golden digests |
| spasim CUDA | no kernel in 0.1.0 | no | S2 claim is sm_110a, not re-run |
| eisenstein test | yes | yes | CPU and GPU asserts passed |
| flux-gpu five kernels | yes | no | 24.9B not remeasured |
| quilt cells | PTX yes | no | graph path did not compile |
| tile kernel objects | yes | no | test binary did not compile |
| holodeck host | yes | yes, 4-room demo | no digest |
| flux-cuda demo | yes | yes | 1000/1000 mismatch |
| cudaclaw executor | PTX yes | no | default crate features exclude CUDA |
| async-gpu-dispatch | no CUDA | no | simulation only |
| integer island E3 kernel | prior lane; this scout compiled a local `determinism_int` binary and did not launch it | not re-run here | see §5 |

Fireable means: source exists, sm_89 compile succeeded or is a one-line API fix, and a CPU oracle can check the bytes. Ranked in §6.

---

## 4. Synergy map to the estate organs

| organ | what it can certify | what the GPU census actually offers | gap |
|---|---|---|---|
| integer-island-cert | one device, integer path bit-identical, float control bounded-agreement, verdict re-derived from observations | E3 record: INT8 MMA digest `8d131e91d99d03b7`, reduction `ffdb763b`, 0 divergent of 100 launches, GPU equals CPU oracle. crates.io `0.1.0` published 2026-12-31T11:55:46Z, crate sha256 `39d9df367a12dd9068680eb40b5ee48adfb3e17d3b9ecd79371563fb660b23eb`. GitHub `SuperInstance/integer-island-cert` returned 404 at fetch time. [verified-by-fetch] | The certificate's scope is those kernels on that card. It does not certify spasim, Eisenstein batch, or flux-cuda. |
| determinism-cert | claim classes, re-derived verdicts, cert-envelope v2, hash-chained JSONL tape | crates.io 0.1.3, HEAD `cecfc784531c8b65f4a99eec45dd13a8f21bb019`. Tape is fleet-canonical JSONL; envelope signatures may be empty. | spasim Certify asks for this envelope on the arena tape. No spasim GPU submission exists on sm_89 to put in it. |
| receipt-ledger | hash-chained receipts, first-bad-record localization, replay | crates.io 0.1.0, HEAD `fdca63461ab6c06f18127d76b569b83e49b35378` | A GPU run becomes a receipt only after a payload digest exists. Most scouted kernels emit no canonical digest. |
| root-lattices | A2/A_n/D_n/E8 nearest-point with CVP certificates | crates.io 0.1.3. A2 is the Eisenstein lattice. 0.1.3 `contains` still uses f64 coordinates and `1e-9`; exact membership is `contains_exact`. | eisenstein-cuda is the integer device form of the same norm. The two are not yet one checked pipeline. |
| constraint-vacuity-lint | D1–D5: a rule that cannot fire is decoration | crates.io 0.1.0 | flux-gpu masks and Eisenstein disk checks are candidate rules. A mask bit that is never reachable is a vacuity finding. The lint reads CVL1/Rust rules, not CUDA source. |
| polyglot-conformance | one canonical byte string, golden vectors, cross-language identity | crates.io 0.1.1. spasim SSGPU1 is already a canonical encoding with a frozen digest. | A CUDA spasim kernel would be a new leg of that identity. flux-cuda could be a second leg only after CPU and GPU interpreters agree. |

`THE-EXACT-SUBSTRATE-THESIS.md` treats the integer island as the reason an exact result can be a receipt a stranger can replay. The thesis also records its own limit: the island was measured for the integer kernels of that lane. [measured] in `GPU-ROOFLINE-DETERMINISM-VERDICT.md`; this scout did not re-launch E1–E4.

Roofline context from that verdict, not remeasured here: E1 integer plateau/compute-roof 0.171 (13.631 TOPS of 79.689 TOPS); E2 float plateau/compute-roof 0.254 (6.857 TOPS of 26.947 TOPS). Both kills fired. Determinism and compute-roof are separate claims. A spasim kernel can be bit-exact and still memory-bound.

---

## 5. The arena opportunity, stated at the size of the evidence

The opportunity named for this scout: submit the GPU E3 integer island as a spasim-gpu arena entry, certified on the tape.

What E3 measured, from `GPU-ROOFLINE-DETERMINISM-VERDICT.md` and from the integer-island-cert record (this scout did not re-launch those kernels): [measured] in those sources

- Device: RTX 4050, sm_89.
- ARM A reduction: 0 divergent of 100 launches; GPU reduction equals CPU oracle `ffdb763b`.
- ARM B INT8 MMA: result digest `8d131e91d99d03b7`; 0 divergent of 100 launches; equals CPU integer math.
- E4 float control: order-sensitive. The island crate records the float class as bounded-agreement, 2 distinct results of 103 records, and records that the upstream FAIL prints were a hex-width artifact: same-order float bits matched the CPU oracle.

What the spasim Gate asks: a conforming implementation of `spasim-gpu-spec/v1` reproduces the 10 golden `final_digest` and `run_digest` values, bit-exact. The workload is the dyadic universe: RNG, four phases, spatial hash, serial pair scan, SSGPU1, SHA-256 tape.

E3 and the Gate are different workloads. An INT8 MMA that matches a CPU oracle shows that this card can hold an integer island for that kernel. It does not produce `D_T` for kat01_smoke. Submitting E3 as a spasim Gate entry would fail the Gate, because the Gate compares universe digests. [inferred]

The honest arena path has two exhibits, kept separate:

1. **Device exhibit (Certify-shaped, not a Gate pass).** Append the integer-island-cert envelope to a determinism-cert tape: device facts, 0/100 and 0/100 integer arms, float control in the bounded-agreement class. That exhibit says the card held the island for the measured kernels. integer-island-cert 0.1.0 is already on crates.io; this scout publishes nothing further.
2. **Universe exhibit (the actual Gate).** A CUDA implementation of spasim-gpu-spec/v1, compiled for sm_89, warm-protocol repeats, 10/10 against the golden file, per-tick tape match, batch-vs-singles identity. S2 reports that such a kernel existed for sm_110a. No sm_89 spasim kernel was in the fetched 0.1.0 tree, and this scout did not write one.

Rank, if a universe kernel later passes Gate, needs ticks/s at the declared shapes and witnessed joules. This scout measured neither. Energy on this WSL2 box has been readable in the roofline lane (`power 11.48→19.53 W` in the verdict note) and is still a separate measurement from identity.

E1/E2 also bound the sales pitch: even the integer MMA path plateaued at 0.171 of its compute roof on this card. A future spasim rank should report ticks/s beside the shape `(U, N, T)`, and joules beside the tick count.

---

## 6. Fireable experiments

All of these are [design] until a lane runs them. Each kill is stated so a negative stays in the record.

1. **sm_89 spasim Gate.** Port the four phases to CUDA, pin ASR with the spec §8.5 form, keep the pair scan serial per cell, advance the RNG through the 6N init draws before phase A (the S2 hazard). Compile `-arch=sm_89`. Kill: any of the 10 KATs mismatches `final_digest` or `run_digest`. Pass: 10/10, plus a second warm repeat byte-identical. This is the only experiment that can become a spasim arena submission.

2. **Eisenstein batch identity.** Launch `eis_batch_constraint_check` on a pinned point set, compare every `(satisfied, margin)` to the CPU header, hash the result bytes, repeat 100 launches. Kill: any GPU/CPU mismatch, or any launch divergence. The landed 7-assert test is the smoke check; it already passed once on this box.

3. **flux-gpu mask identity, then a locked remeasure.** Run `exact_check` once for correctness: every mask equals the CPU recompute, and the violation count matches. Only after that, a flocked timing hold may speak to checks/sec, with N and M printed beside the rate. Kill for the published 24.9B figure: the remeasured rate, with its denominator, is the number that stands. Until that run, 24.9B stays a repository description.

4. **flux-cuda interpreter identity.** Fix the jump rule and the CMP/input register clash in a new bytecode, or compare GPU output to a CPU interpreter of the same bytes. Kill: any of 1000 VMs disagree. The current demo already failed 1000/1000 against factorial; that result is the baseline.

5. **quilt cells-only demo.** Build `host_demo` without the graph translation unit, or update `cudaGraphAddDependencies` to the CUDA 13 signature, then run the 3-cell witness chain. Kill: witness word or float cell value differs across two runs. Even a pass stays outside spasim, because the arena value is float.

6. **tile BLAKE2b KAT.** Add `stdint.h`, compile the test, and compare device digests to a known BLAKE2b vector. Kill: digest mismatch. The current test's nonzero-and-repeat check is too weak to be a KAT.

7. **holodeck launch audit.** Run the host path and the benchmark path on the same room count and compare `tick_count`. Kill: benchmark `tick_count` covers only `ceil(rooms/32)` rooms. Do not quote 16K until a launch actually ticks 16384 rooms.

8. **Island envelope on the tape.** Append the existing integer-island-cert document to a determinism-cert tape and verify the chain. Kill: verify refuses, or the tape head changes after a one-byte edit. This certifies the device exhibit. It does not open the spasim Gate.

---

## 7. What this scout did not do

- Did not re-launch E1–E4. Island and roofline numbers above are cited from the verdict note and the crate record.
- Did not run flux-gpu, tile, quilt, cudaclaw, or holodeck benchmark kernels.
- Did not write or submit a spasim CUDA kernel.
- Did not measure joules, ticks/s, or checks/sec.
- Did not re-run the Thor sm_110a S2 proof.
- Did not publish, and did not open a pull request.

Scratch for the fetches, compiles, and runs lives under `/home/proart/tmp/gpu-deep-scout/`. Nothing in the scouted upstream repos was modified.

---

## 8. Pins

| item | value | label |
|---|---|---|
| spasim SPEC sha256 | `dc4bcad44534a10b1d49349fc89d554e827132a879fb0e62c3e3aae9ea823276` | [measured] |
| spasim goldens sha256 | `cba162f605eab4b15b4dbd17a140489b0e48f3f131a1342ba8489408ac7dc47a` | [measured] |
| spasim CPU gate | 10/10 KATs | [measured] |
| kat01 final | `aa3291667b6d73702491284a5b16ab8707ca4761cb26667ca20224357ebeb530` | [measured] |
| kat01 tape | `05dd6f341303f4d82203aa4a75c24c6a146eea47c6da9f659b4f7709880d7e7b` | [measured] |
| GPURoom sizeof | 384 bytes | [measured] |
| flux-cuda demo | 1000 mismatches of 1000 VMs | [measured] |
| eisenstein GPU asserts | passed | [measured] |
| compile census | 21 pass, 3 fail, of 24 | [measured] |
| integer-island-cert crate | 0.1.0, sha256 `39d9df367a12dd9068680eb40b5ee48adfb3e17d3b9ecd79371563fb660b23eb` | [verified-by-fetch] |
| E3 INT8 MMA digest | `8d131e91d99d03b7`, 0 divergent of 100 launches | prior [measured], not re-run here |
| flux-gpu 24.9B | repository description; absent from README table and from tree | [verified-by-fetch]; not remeasured |
