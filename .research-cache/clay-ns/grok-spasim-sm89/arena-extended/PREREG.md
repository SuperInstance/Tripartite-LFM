# PREREG — spasim sm_89 arena extension

Frozen before any run of this extension. This file is not edited after the hash is taken.

Date: 2026-12-31. Lane: spasim-sm89. Branch: grok/spasim-sm89-20261231.

Prior entry, already landed: `research/nightshift/SPASIM-SM89-ARENA-SUBMISSION.md`. Tape head `ddfc33a6f6120d52d8d677337d0c757f282b8f5a5e33d36bbe07cd77527f5286`, three records. This preregistration covers a fresh golden re-gate, extra vectors beyond the golden file, the S2 RNG-order hazard as a negative control on the tape, and the extended hash-chained tape.

A CPU instrument probe ran before this hash: `spasim-gpu-ref run --kat 1`, and `run --params 1/4096/8 --seed 3237998105 --mode 0`. Those outputs are archived and are not submission evidence. Seed `3237998105` and shape `1/4096/8` are excluded from the extra-vector set below.

## Contract

- Spec `spasim-gpu-spec/v1`, sha256 `dc4bcad44534a10b1d49349fc89d554e827132a879fb0e62c3e3aae9ea823276`.
- Goldens sha256 `cba162f605eab4b15b4dbd17a140489b0e48f3f131a1342ba8489408ac7dc47a`.
- Landed kernel source sha256 `995f529ff9073b4181b9df1a39bfbae519a9cb0c9d0e2cc5a05a140c6fbdf5cd`.
- Device: RTX 4050 Laptop, sm_89. Compile remains `nvcc -O3 -arch=sm_89`.
- One card. No ticks/s. No joules. Rank is not claimed.
- GPU runs hold `flock` on `.research-cache/z3-sm89/.gpu.lock`.

## Host CLI addition

The device update kernels are not edited. After this hash, the host CLI may gain:

```text
spasim_sm89 run SEED MODE N U TICKS [hazard]
```

`hazard` omitted or `0` is the pinned order. `hazard` `1` rewinds the stream to the post-seed state after init. The command prints one line per universe: `final=` and `tape=`.

The rebuilt binary is re-gated on all 10 golden KATs. A source edit that changes a golden digest fails the gate.

## Pinned iteration order

The island licenses the integer arithmetic of the pinned order. It does not license a different order.

- Init: entity index ascending, exactly 6 draws per entity. Phase A starts only after those `6N` draws.
- Phase A: entity index ascending, exactly 1 draw per entity.
- Phase B: per entity, own state only.
- Phase C: cell ascending, then i ascending, then j ascending.
- Phase D: entity index ascending, exactly 5 draws per death.
- Batch: universe index ascending.

## Fresh golden gate

Two warm passes of all 10 KATs. Pass: ok 10/10 and failed 0/10 on both passes, the two pass logs byte-identical, and every universe `final_digest` and `run_digest` equal to the golden file. Universe denominator: 87/87.

Each KAT is scored with its own denominator: universes matched / universes in that KAT.

| KAT | universes |
|---|---|
| kat01_smoke | 1 |
| kat02_long | 1 |
| kat03_batch8 | 8 |
| kat04_batch64 | 64 |
| kat05_dense | 1 |
| kat06_sparse | 1 |
| kat07_cluster | 1 |
| kat08_fast | 1 |
| kat09_min | 1 |
| kat10_batch_cluster | 8 |

## Extra vectors

These shapes are outside the golden file. Each is run on the GPU twice and on the CPU reference once. Pass: both GPU passes and the CPU digests are identical for every universe of that vector. Denominator: universes matched / universes in that vector.

| name | seed | mode | N | ticks | U |
|---|---|---|---|---|---|
| ext01_n1 | 3237998111 | 0 | 1 | 32 | 1 |
| ext02_batch4 | 3237998112 | 0 | 256 | 32 | 4 |
| ext03_cluster4 | 3237998113 | 1 | 128 | 32 | 4 |
| ext04_fast4 | 3237998114 | 2 | 96 | 32 | 4 |
| ext05_nmax | 3237998115 | 0 | 4096 | 4 | 1 |

Extra-universe denominator: 14/14.

## Negative control: S2 RNG order

The negative control rewinds the stream to the post-seed state after init, so phase A starts at draw position 0. The recorded value is the tick-1 `final_digest` (`D_1`).

Scored shapes: kat01_smoke, and each extra vector. For a batched shape, every universe index is scored. Denominator: 15 universe checks (kat01 u0, plus the 14 extra universes).

For each scored universe:

- GPU pinned tick-1 `D_1` equals CPU pinned tick-1 `D_1`.
- GPU rewind tick-1 `D_1` differs from GPU pinned tick-1 `D_1`. The reordered run must diverge, and the divergence is the catch.
- CPU rewind tick-1 `D_1` equals GPU rewind tick-1 `D_1`.

A dcert envelope per scored shape compares pinned `D_1` with rewind `D_1` under a bitwise claim. The catch requires `decision=FAIL`. A PASS on that envelope means the control did not discriminate.

The S2 rewind is a negative control. It is not a KAT and it is not a conforming arena order.

## Tape

The landed tape `research/nightshift/spasim-sm89-arena/cert/arena-tape.jsonl` is the prefix. Its three records are copied byte-identical. The landed head stays `ddfc33a6f6120d52d8d677337d0c757f282b8f5a5e33d36bbe07cd77527f5286`. The extended tape is a new file. The landed tape file is not rewritten.

Fleet format: `seq`, `ts`, `measurement`, `prev_hash`, `sha256`; genesis `prev_hash` is 64 zeros; `sha256` is SHA-256 of the canonical JSON of `{seq, ts, measurement, prev_hash}`, sorted keys, no whitespace.

Append order, after the prefix:

1. Fresh golden digest-blob record. Value: sha256 of the 5568-byte concatenation of the 87 `final_digest || run_digest` pairs.
2. Ten KAT records, kat01 through kat10. Value: sha256 of that KAT's concatenated universe pairs. Note carries `ok U/U`.
3. Eighty-seven golden universe records, KAT order, universe index ascending. Value: that universe's `final_digest`. Note carries the KAT name, universe index, `run_digest`, and `ok 1/1`.
4. Extra-vector records, ext01 through ext05, universe index ascending. Value: GPU `final_digest`. Note carries shape, `run_digest`, and match against the CPU reference.
5. S2 negative-control records, one per scored universe, same shape order. Value: rewind tick-1 `D_1`. Note carries pinned tick-1 `D_1` and `diverged 1/1`.
6. S2 catch summary. Value: caught count over scored count.
7. Optional integer-island-cert record, only if `issue` and `verify` accept. Value: the certificate integrity digest. The note states that this certificate is the crate's pinned MMA, reduction, and float-control record, and that this session does not re-launch those kernels.
8. Extended arena entry. Gate and Certify. Rank not measured.

The chain is re-walked. A one-byte edit of a past record must change the recomputed head.

## Optional island certificate

`integer-island-cert` 0.1.0 `issue` and `verify` may be composed. Acceptance requires the verifier to accept the issued document. The certificate's scope is the crate's pinned integer arms and float control on the named device. It is not a spasim Gate certificate. The spasim device certificate remains the determinism-cert envelope.

## Kills

1. Any fresh GPU golden digest that disagrees with a golden KAT fails bit-exact.
2. Fresh gate ok other than 10/10, or pass logs that are not byte-identical, fails the gate.
3. Any extra-vector GPU digest that disagrees with the CPU reference, or GPU pass 1 that disagrees with GPU pass 2, fails the extra-vector kill.
4. Any scored S2 universe whose rewind tick-1 `D_1` equals its pinned tick-1 `D_1` fails the negative-control kill: the reordered run was not caught.
5. CPU rewind `D_1` unequal to GPU rewind `D_1`, or CPU pinned `D_1` unequal to GPU pinned `D_1`, fails the shared-hazard check.
6. An S2 dcert envelope whose decision is other than `FAIL` fails the catch.
7. Extended tape prefix other than the three landed records, tape re-walk failure, or a one-byte edit that leaves the head unchanged, fails the tape kill.
8. If an island certificate is issued, verifier refusal fails that optional arm. Refusal of the optional arm does not by itself fail the spasim gate.

## What this preregistration does not claim

Throughput, energy, a second card, the Thor sm_110a re-run, and publication.
