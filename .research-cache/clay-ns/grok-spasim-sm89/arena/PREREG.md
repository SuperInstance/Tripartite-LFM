# PREREG — spasim sm_89 arena submission

Frozen before any run of this submission. This file is not edited after the hash is taken.

Date: 2026-12-31. Lane: spasim-sm89. Branch: grok/spasim-sm89-20261231.

Prior kernel gate, already landed: `research/nightshift/SPASIM-SM89-KERNELS.md`. That gate envelope verified `decision=PASS strength=uncontrolled`. This preregistration covers the controlled certificate, the arena tape entry, a fresh KAT re-run, and the S2 negative control.

## Contract

- Spec `spasim-gpu-spec/v1`, sha256 `dc4bcad44534a10b1d49349fc89d554e827132a879fb0e62c3e3aae9ea823276`.
- Goldens sha256 `cba162f605eab4b15b4dbd17a140489b0e48f3f131a1342ba8489408ac7dc47a`.
- Kernel source `research/nightshift/spasim-sm89/spasim_sm89.cu`, sha256 `995f529ff9073b4181b9df1a39bfbae519a9cb0c9d0e2cc5a05a140c6fbdf5cd`.
- Device: RTX 4050 Laptop, sm_89. Compile remains `nvcc -O3 -arch=sm_89`.
- One card. No ticks/s. No joules. Rank is not claimed.

## Pinned iteration order

The island licenses the integer arithmetic of the pinned order. It does not license a different order.

- Init: entity index ascending, exactly 6 draws per entity, `r5` discarded. Phase A starts only after those `6N` draws.
- Phase A: entity index ascending, exactly 1 draw per entity.
- Phase B: per entity, own state only.
- Phase C: cell ascending, then i ascending, then j ascending. Health is read live. Targets are recorded before collision swap and damage. Steering runs once per entity, entity ascending, after every cell.
- Phase D: entity index ascending, exactly 5 draws per death.
- Batch: universe index ascending. Universe `u` reads no state of universe `u'`.

## Bitwise conditions pinned for the gate envelope

The gate certificate claim is `bitwise` with `bound` null.

Devices, and no others:

- `rtx4050-sm89-pass1`
- `rtx4050-sm89-pass2`
- `cpu-spasim-ref`

Artefact: the 5568-byte concatenation of the 87 universe `final_digest || run_digest` pairs, KAT order, universe order, raw 32-byte digests.

The gate passes bit-exact only when all three device blobs are identical, and when the fresh GPU run reports ok 10/10 and failed 0/10 on both passes, with the two pass logs byte-identical.

`dcert verify` of the issued gate envelope must re-derive `decision=PASS` and `strength=controlled`. Any other decision or any other strength fails this submission's certificate kill. The prior `strength=uncontrolled` envelope does not satisfy this kill.

## Negative control: S2 RNG position

The control is the known order hazard. After init, the stream is rewound to the post-seed state, so phase A starts at draw position 0 instead of after the `6N` init draws. The recorded control value is the kat01 tick-1 `final_digest` (`D_1`).

Control records on the same three device ids:

- `rtx4050-sm89-pass1`: GPU rewind `D_1`, first hazard run.
- `rtx4050-sm89-pass2`: GPU rewind `D_1`, second hazard run.
- `cpu-spasim-ref`: CPU pinned-order tick-1 `D_1`, with the stream left after the `6N` init draws.

The control claim is bitwise agreement of those three records. Discrimination requires the control claim to fail: the GPU rewind digest must differ from the CPU pinned digest. `dcert` sets `strength=controlled` only when that control claim fails.

A second check, outside the control claim, requires the CPU rewind `D_1` to equal the GPU rewind `D_1`. If the two substrates disagree on the rewind digest, the divergence is not the shared order hazard, and the control interpretation fails.

Also required: GPU pinned tick-1 `D_1` equals CPU pinned tick-1 `D_1`. The honest kat01 full run still matches the golden.

The S2 rewind is disclosed as a negative control. It is not a KAT and it is not a conforming arena order.

## Arena tape

The arena entry is appended to a hash-chained tape in the fleet format: each record carries `seq`, `ts`, `measurement`, `prev_hash`, `sha256`; genesis `prev_hash` is 64 zeros; `sha256` is SHA-256 of the canonical JSON of `{seq, ts, measurement, prev_hash}`.

The tape carries the controlled gate certificate and the S2 disclosure. The chain is re-walked. A one-byte edit of a past record must change the recomputed head.

This entry is a Gate and Certify record. It is not a Rank record. It is not published.

## Kills

1. Any fresh GPU KAT digest that disagrees with a golden KAT fails bit-exact.
2. Gate envelope `decision` other than `PASS`, or `strength` other than `controlled`, fails the certificate kill.
3. S2 GPU rewind `D_1` equal to pinned tick-1 `D_1` fails the negative-control kill: the control did not discriminate.
4. CPU rewind `D_1` unequal to GPU rewind `D_1` fails the shared-hazard check.
5. Tape re-walk failure, or a one-byte edit that leaves the head unchanged, fails the tape kill.

## What this preregistration does not claim

Throughput, energy, a second card, the Thor sm_110a re-run, and publication.
