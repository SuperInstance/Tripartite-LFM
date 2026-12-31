# SPASIM sm_89 CUDA kernels

**Date:** 2026-12-31. **Lane:** spasim-sm89. **Branch:** `grok/spasim-sm89-20261231`.
**Device:** NVIDIA GeForce RTX 4050 Laptop GPU, compute capability 8.9, driver 621.47, 6141 MiB. [measured]
**Toolchain:** nvcc 13.1.115, compile line `/usr/local/cuda/bin/nvcc -O3 -arch=sm_89`. The binary records `-arch sm_89`. [measured]
**Pre-registration sha256:** `7fd56d368a77697f25de28e676ca35d51428b9d27808884fb8b487e3b80f3c21`. Hashed at 2026-12-31T12:09:49Z, before the kernel was compiled and before any KAT run. The kill text was not edited after the hash. [measured]

## Verdict

**The sm_89 kernels reproduced all 10 golden KATs bit-exact.**

Pass 1: ok **10/10**, failed **0/10**. Pass 2, warm repeat: ok **10/10**, failed **0/10**. The two gate logs are byte-identical, sha256 `55c22071e34dd7b6fe495ad5e05ce0e27bce0ae9e5258d70163e565a8d8d170f`. [measured]

Universe digest pairs (final and tape) matched the golden file on **87/87** pairs in pass 1 and **87/87** in pass 2. The concatenated digest bytes of pass 1, pass 2, and the golden file share sha256 `e107777cd6a290f33323565547a08099c2ff5cf29050d365c4a5774b5c4b4474` (5568 bytes). [measured]

The pre-registered kill did not fire. A kernel digest disagreeing with a golden KAT would have failed bit-exact. None disagreed.

`determinism-cert` 0.1.3 `dcert verify` re-derived the gate envelope as **PASS**, claim class bitwise, strength uncontrolled, authenticity unsigned. [measured]

This is the arena sm_89 Gate measurement for `spasim-gpu-spec/v1` on this card. It is not a published arena submission. Rank, ticks/s, and joules were not measured.

## Kill, as frozen

From `research/nightshift/spasim-sm89/PREREG.md`:

> A kernel digest that disagrees with a golden KAT fails bit-exact.

Pins rehashed before the prereg, and matching the packaged crate constants: SPEC `dc4bcad44534a10b1d49349fc89d554e827132a879fb0e62c3e3aae9ea823276`, goldens `cba162f605eab4b15b4dbd17a140489b0e48f3f131a1342ba8489408ac7dc47a`. [measured]

CPU instrument, re-run this session: `spasim-gpu-ref verify` printed `RESULT ok=10 failed=0 detail=all_10_golden_digests_bit_exact`. [measured]

## What the kernels cover

Source: `research/nightshift/spasim-sm89/spasim_sm89.cu`, sha256 `995f529ff9073b4181b9df1a39bfbae519a9cb0c9d0e2cc5a05a140c6fbdf5cd`. [measured]

The port follows `src/sim.rs` and SPEC-v1:

- Init consumes exactly 6 draws per entity, entity ascending, and discards `r5`. Mode 0, 1, and 2 are implemented. Mode 2 applies the portable `ASR(v*3, 1)` then the velocity clamp.
- Each tick increments `t`, then runs phase A, B, C, D.
- Phase A: one thread per universe, 1 draw per entity, index ascending.
- Phase B: one thread per entity. Intents 1–4 and 9–15, clamp, torus move, cell publish. Signed BRAKE uses the §8.5 ASR form. BOOST left-shifts through unsigned bits.
- Phase C: one thread per universe. Counts, exclusive prefix, scatter with entity ascending, then the serial pair spine: cell ascending, i ascending, j ascending. Health is read live. Targets are recorded before the collision swap and damage. Steering runs once per entity after every cell.
- Phase D: one thread per universe, energy fix, then death and 5 respawn draws, entity ascending.
- Canonical `SSGPU1` bytes, `32 + 49*N`, are written on the device. SHA-256 of those bytes, and the tape hash `sha256(D_0 || … || D_T)`, run on the host after the bytes are copied back. The host SHA-256 passed the FIPS `abc` vector before the gate. [measured]
- Portable ASR self-test: 102/102 sampled `(v, k)` pairs matched floor division, including negatives. [measured]

No atomics. No floats in the update. Spec §10 forbids parallelising inside a cell pair scan; this kernel keeps that scan serial.

## KAT results, pass 1

Each line is the GPU digest. `ok=1` means both `final_digest` and `run_digest` equal the golden hex. Batched KATs also required every universe, re-run identity, and batch-vs-singles identity.

| KAT | shape | final | tape | result |
|---|---|---|---|---|
| kat01_smoke | seed 3237998081 mode 0 N 64 T 100 U 1 | `aa3291667b6d73702491284a5b16ab8707ca4761cb26667ca20224357ebeb530` | `05dd6f341303f4d82203aa4a75c24c6a146eea47c6da9f659b4f7709880d7e7b` | ok |
| kat02_long | seed 3237998082 mode 0 N 960 T 1000 U 1 | `50e676ebc86db48ebc06ce60a9b8a72a74fecd1cbbe4226e6584310e4612a052` | `d5b978c6a143da01d3d58071d7a333b0aa30ca09e6691e9af8a8c08fdd45f31a` | ok |
| kat03_batch8 | seed 3237998083 mode 0 N 64 T 100 U 8 | u0 `2b33f7e05a6c0f7f24e2153d0029373005bb17165836f839fcb51c16ef4ba2ac` | u0 `4a3cdd328e81ef3350f981c270c4d592a1b825a58a59b0e9bdad296aff0c04b9` | ok 8/8 universes |
| kat04_batch64 | seed 3237998084 mode 0 N 64 T 500 U 64 | u0 `f0d8e609d2244a9ad8bb9e031fcd950f1e8f01d81de61784607598be97784fbb` | u0 `a8a357a3d10e625e3e8fec91e22c2b1451a84550dd6996cb7d2bab453e7577d8` | ok 64/64 universes |
| kat05_dense | seed 3237998085 mode 0 N 2048 T 100 U 1 | `c972aac9de9a8d17e5bea029e3d1ac65fdfbd4ca55e90d7d0c3bcefeb9bad0ed` | `0f656e0162074e357cba01a6e9ea9d70f7e44cba0a01040b203e4da14886f900` | ok |
| kat06_sparse | seed 3237998086 mode 0 N 4 T 1000 U 1 | `260bac31e401351010b22fcb21da7f4e3cabd879904d18360a27ef413dfe42e9` | `0b9aed63641fb5ae027028175f0ccb2cf74d9db75ee5a47ff4cb6570486217ca` | ok |
| kat07_cluster | seed 3237998087 mode 1 N 512 T 200 U 1 | `38ad415fa56aac35522f9feb75792cd80981a8d561e34c5e1e2000152a025219` | `42a46d94a06a01f35f7e47cc3137bf2dbdd92e2f0b01b7e5ec8b55fe1055649b` | ok |
| kat08_fast | seed 3237998088 mode 2 N 64 T 500 U 1 | `a9895db2756e12c4481836aa915a7ed97b8bda7c69da39b0a5c91e0a485f8b49` | `31bd710a59e26e4811267f6902fd0d7c9501685ee6fa1f4f9aa548f78ef51552` | ok |
| kat09_min | seed 3237998089 mode 0 N 128 T 10 U 1 | `3dec7c064ee0c6fda767ac3c70ebb4d2e07ed1e4c445b5a2fac1ee41d045aa5e` | `9dcaff00f38ac220b82eece1b6d9c05448c87363aec87666e471b2235368bf50` | ok |
| kat10_batch_cluster | seed 3237998090 mode 1 N 960 T 200 U 8 | u0 `a845ab388567909e4c88750a29994dc48e45c6edee67e4b5cef50336ffd9dab9` | u0 `125ee518aa4982a0d6769554c75f596c91f44eadaf8c767e624ebfb536d8d3b2` | ok 8/8 universes |

Every KAT line in the log also printed `PASS golden=1 rerun=1 batch_vs_singles=1`. Per-universe digests for the batched KATs are in `logs/gate-pass1.txt`. [measured]

Pass 1 wall time under one `flock` hold: 66.74 s. Pass 2: 69.97 s. Those times include warmup, the re-run, and batch-vs-singles. They are not a throughput measurement. [measured]

## S2 hazard exhibit

Run after the gate. Not a KAT. The honest kat01 stream matched the golden. Rewinding the device RNG to the post-seed state after init, so phase A starts at draw position 0 instead of after the 6N init draws, changed the tick-1 digest:

- honest tick-1 final: `6f2c1435ec444f3e1bc80074e5f89f9679d1113eb8f11f849f22b948b0ef6e05`
- rewind tick-1 final: `def7ea5d3922e00d17e157376f4ced3ba2269410b92010d86d2952024f396e8d`
- diverged: 1/1

[measured] The raw generator is the same xorshift64*. The stream position is what changed. This exhibit is why init must consume the 6N draws before phase A.

`dcert verify` of the hazard envelope re-derived **FAIL**, reason `DC100` distinct digests 2. A certificate of that divergence verified as a valid FAIL. [measured]

## Certificate

Pattern: determinism-cert envelope, verdict re-derived from the recorded digest bytes, hash-chained tape. integer-island-cert 0.1.0 certifies a different workload (INT8 MMA and an integer reduction). This note does not place the spasim digests inside that crate's arms.

Gate body devices: `gpu-sm89-pass1`, `gpu-sm89-pass2`, `cpu-golden`. Each device's `values_file` is the 5568-byte concatenation of the 87 final||tape pairs. The three sha256 values are equal. [measured]

- `cert/cert-gate.json` sha256 `da6fe82e228538f233bc742dfbb2b7c1a6d07f84c6307d6f5688192e27146318`
- `dcert verify`: `OK authenticity=unsigned decision=PASS strength=uncontrolled`
- `dcert explain`: bit-identical PASS [measured]; "No control: agreement may reflect a homogeneous environment."

The gate certificate is uncontrolled. The hazard certificate is a separate FAIL envelope, not a control field on the gate certificate, because the control schema requires the control to run on exactly the certificate's devices, and the CPU golden was not re-run under the rewind.

Tape `cert/tape.jsonl`, sha256 `11983581d2c01cae066ec381b17e113174164f1b2630e7674680a191cf4000bf`, head `3ef123af53df597c2a27fe9bcf25bf943d6524ba6ae218beaf0887e1a3db1053`. Two records, genesis prev_hash 64 zeros. An independent re-walk recomputed both record hashes. [measured]

Envelope signatures are empty. `dcert` does not authenticate signatures. Device identity in the certificate is the issuer's platform string.

## What this does not cover

- Rank. No ticks/s and no joules.
- A second physical GPU, and the Thor sm_110a S2 run. That S2 claim was not re-executed here.
- Device-side SHA-256. The digest is of device-produced SSGPU1 bytes; the hash itself ran on the host.
- Parallel phase C. The pair scan is serial by spec.
- An arena submission or a publication. Nothing was published.

## Files

- Prereg: `research/nightshift/spasim-sm89/PREREG.md`
- Kernel: `research/nightshift/spasim-sm89/spasim_sm89.cu`
- Logs: `research/nightshift/spasim-sm89/logs/gate-pass1.txt`, `gate-pass2.txt`, `hazard-s2.txt`, `cpu-verify.txt`
- Certificate: `research/nightshift/spasim-sm89/cert/`
- Lane copy: `.research-cache/clay-ns/grok-spasim-sm89/`

GPU launches of the gate and the hazard exhibit were wrapped in `flock` on `.research-cache/z3-sm89/.gpu.lock`.
