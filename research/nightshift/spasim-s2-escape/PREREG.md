# PREREG — spasim S2 escape diagnosis and strengthened negative control

Frozen before any scored run of the strengthened observable. This file is not edited after the hash is taken.

Date: 2026-12-31. Lane: spasim-sm89. Branch: grok/spasim-sm89-20261231.

Prior extension, already landed: `research/nightshift/SPASIM-SM89-ARENA-EXTENDED.md`. That entry's S2 negative control caught 14/15 scored universes. The pre-registered tick-1 `D_1` kill fired on `ext01_n1`. This preregistration covers the diagnosis of that escape and a new scored re-run of a strengthened observable. The prior kill is not rewritten.

A CPU and GPU diagnostic ran before this hash. Those outputs are archived under `/home/proart/tmp-archive/spasim-s2-escape/pre-prereg-diag/` and copied as `logs/pre-prereg-*.txt`. They locate the cause. They are not the scored catch of the strengthened observable.

## Contract

- Spec `spasim-gpu-spec/v1`, sha256 `dc4bcad44534a10b1d49349fc89d554e827132a879fb0e62c3e3aae9ea823276`.
- Goldens sha256 `cba162f605eab4b15b4dbd17a140489b0e48f3f131a1342ba8489408ac7dc47a`.
- Landed kernel source sha256 at this hash: `ba5509df84b26ed6ed2b3be1f6ec85d027059d80cd9a55dd4a4623c23cd82f9f`.
- Device: RTX 4050 Laptop, sm_89. Compile remains `nvcc -O3 -arch=sm_89`.
- One card. No ticks/s. No joules. Rank is not claimed.
- GPU runs hold `flock` on `.research-cache/z3-sm89/.gpu.lock`.
- The island licenses the integer arithmetic of the pinned order. It does not license reordering the stream. A reordered run must be caught.

## Diagnosis questions, already measured before this hash

The diagnostic asked three questions about `ext01_n1` seed 3237998111, mode 0, N 1, U 1:

1. Is the frozen observable too coarse because it scores only tick-1 `D_1`?
2. Does `ext01_n1` have a structure that makes the S2 rewind invisible in tick-1 `SSGPU1` state?
3. Is the spec digest insensitive to the stream-position change?

The scored re-run below does not re-open those diagnostic measurements. It scores the strengthened observable.

## Host CLI addition

The device update kernels are not edited. After this hash, the host CLI may gain:

```text
spasim_sm89 s2fine SEED MODE N U TICKS
```

For each universe the command runs tick 1 under the pinned order and under the S2 rewind, prints `D_1`, the post-tick-1 RNG state, and the finer digest `F_1`, then runs `TICKS` ticks under both orders and prints the spec tape digest.

`F_1 = sha256( S(state_after_tick_1) || rng_state_u64_le )`.

`S` is the spec §2 canonical `SSGPU1` byte string. `rng_state` is the xorshift64* internal state after the tick, encoded as 8 little-endian bytes. The spec digest `D_1` remains `sha256(S)` and does not include the RNG state.

The rebuilt binary is re-gated on all 10 golden KATs. A source edit that changes a golden digest fails the gate.

## Pinned iteration order

Unchanged from the landed entry:

- Init: entity index ascending, exactly 6 draws per entity. Phase A starts only after those `6N` draws.
- Phase A: entity index ascending, exactly 1 draw per entity.
- Phase B: per entity, own state only.
- Phase C: cell ascending, then i ascending, then j ascending.
- Phase D: entity index ascending, exactly 5 draws per death.
- Batch: universe index ascending.

The S2 rewind resets the stream to the post-seed state after init, so phase A starts at draw position 0. The rewind is a negative control. It is not a KAT and it is not a conforming arena order.

## Fresh golden gate

Two warm passes of all 10 KATs after the rebuild. Pass: ok 10/10 and failed 0/10 on both passes, the two pass logs byte-identical, and every universe `final_digest` and `run_digest` equal to the golden file. Universe denominator: 87/87.

## Strengthened negative control

Scored shapes and universes, same denominator as the landed extension: kat01_smoke u0, plus the 14 extra universes. Denominator **15**.

| name | seed | mode | N | U | tape ticks T |
|---|---|---|---|---|---|
| kat01_smoke | 3237998081 | 0 | 64 | 1 | 32 |
| ext01_n1 | 3237998111 | 0 | 1 | 1 | 32 |
| ext02_batch4 | 3237998112 | 0 | 256 | 4 | 32 |
| ext03_cluster4 | 3237998113 | 1 | 128 | 4 | 32 |
| ext04_fast4 | 3237998114 | 2 | 96 | 4 | 32 |
| ext05_nmax | 3237998115 | 0 | 4096 | 1 | 4 |

Primary scored observable: tick-1 finer digest `F_1`.

A scored universe is caught when GPU rewind `F_1` differs from GPU pinned `F_1`.

Secondary scored observable: spec tape digest over the frozen `T` of that shape.

A scored universe is tape-caught when GPU rewind tape differs from GPU pinned tape.

For each scored universe:

- GPU pinned `F_1` equals CPU pinned `F_1`.
- GPU rewind `F_1` equals CPU rewind `F_1`.
- GPU pinned tape equals CPU pinned tape.
- GPU rewind tape equals CPU rewind tape.
- GPU rewind `F_1` differs from GPU pinned `F_1`.
- GPU rewind tape differs from GPU pinned tape.

The old tick-1 `D_1` is recorded beside `F_1`. It is not the scored catch of this preregistration. The landed 14/15 tick-1 result stands.

A dcert envelope per scored shape compares pinned `F_1` with rewind `F_1` under a bitwise claim. The catch requires `decision=FAIL`. A PASS on that envelope means the strengthened control did not discriminate.

Catch fraction is reported as caught/15 for `F_1` and as tape-caught/15 for the tape arm.

## Kills

1. Any fresh GPU golden digest that disagrees with a golden KAT fails bit-exact.
2. Fresh gate ok other than 10/10, or pass logs that are not byte-identical, fails the gate.
3. Any scored universe whose rewind `F_1` equals its pinned `F_1` fails the strengthened negative-control kill: the reordered run was not caught.
4. CPU `F_1` unequal to GPU `F_1` on the pinned order or on the rewind fails the shared-hazard check.
5. An `F_1` dcert envelope whose decision is other than `FAIL` fails the catch.
6. Any scored universe whose rewind tape over the frozen `T` equals its pinned tape fails the multi-tick spec-digest arm.
7. CPU tape unequal to GPU tape on the pinned order or on the rewind fails the shared tape check.

## What this preregistration does not claim

Throughput, energy, a second card, the Thor sm_110a re-run, publication, and a rewrite of the landed tick-1 kill.
