# PREREG — spasim-gpu sm_89 CUDA kernels

Frozen before any kernel compile and before any KAT run. This file is not edited after the hash is taken.

Date: 2026-12-31. Lane: spasim-sm89. Branch: grok/spasim-sm89-20261231.

## Contract

Implement `spasim-gpu-spec/v1` as CUDA kernels compiled `nvcc -O3 -arch=sm_89`. The CPU reference is `src/sim.rs` in the fetched spasim-gpu tree. The gate is the 10 golden KATs in `tests/golden/golden-digests.json`.

Pins, rehashed before this prereg:

- SPEC sha256 `dc4bcad44534a10b1d49349fc89d554e827132a879fb0e62c3e3aae9ea823276`
- goldens sha256 `cba162f605eab4b15b4dbd17a140489b0e48f3f131a1342ba8489408ac7dc47a`

## Pre-registered kill

A kernel digest that disagrees with a golden KAT fails bit-exact.

Operationally:

1. For each of the 10 KATs, the GPU `final_digest` and `run_digest` of every universe must equal the golden hex, bit for bit.
2. Any disagreement is a FAIL of that KAT. The disagreeing digest is recorded. The kill text is not retuned after a result is seen.
3. A KAT counts as ok only when every universe matches both `final_digest` and `run_digest`.
4. The gate result is reported as two numbers: ok/10 and failed/10.

## Additional checks, recorded beside the kill

These do not replace the kill. They are reported with their own denominators.

- Warm repeat: a second full pass of the 10 KATs, after a device warmup that is not a KAT, must be byte-identical to the first pass. Divergent KATs / 10 is reported.
- Re-run identity: within each pass, each KAT is run twice; the two digest sets must match.
- Batch-vs-singles: for kat03, kat04, and kat10, each universe run alone must match the batched per-universe digests.
- Portable ASR: the §8.5 form is the signed right shift used by the kernels. A sampled identity check against floor division is recorded. A failure of that check fails the ASR pin even if a digest happened to match.
- S2 hazard exhibit, run only after the gate: reseeding the device stream at position 0 after init, instead of leaving the stream after the 6N init draws, is expected to diverge from the golden. This exhibit is not a KAT and does not change the gate verdict.

## Scope rule

If a faithful kernel cannot cover every phase, the note states which phases were certified and which KATs were run. A partial cover is not reported as 10/10.

## What this prereg does not claim

Throughput, energy, and Rank are outside this kill. No ticks/s and no joules are claimed unless measured and printed with the shape `(U, N, T)`.

## Device and lock

RTX 4050 Laptop, sm_89. Every GPU launch of the gate is wrapped in `flock` on `/home/proart/projects/tripartite-lfm/.research-cache/z3-sm89/.gpu.lock`.
