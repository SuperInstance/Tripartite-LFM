# SPASIM sm_89 arena extension

**Date:** 2026-12-31. **Lane:** spasim-sm89. **Branch:** `grok/spasim-sm89-20261231`.
**Device:** NVIDIA GeForce RTX 4050 Laptop GPU, compute capability 8.9, driver 621.47. [measured]
**Pre-registration sha256:** `abd96e9336bffac7560170e48394a16fee7955e1fb574d8d33aa623f0866e86d`. Hashed at 2026-12-31T12:33:55Z, before this extension's runs. The kill text was not edited after the hash. [measured]

This note extends the landed sm_89 Gate and Certify entry. The landed tape head remains `ddfc33a6f6120d52d8d677337d0c757f282b8f5a5e33d36bbe07cd77527f5286`. Rank is outside this entry. No ticks/s and no joules are claimed.

A CPU instrument probe ran before the preregistration hash: kat01, and seed `3237998105` at shape `1/4096/8`. Those outputs are archived under `/home/proart/tmp-archive/spasim-sm89-arena-extended/pre-prereg-cpu-probe/` and are not submission evidence. That seed and shape are excluded from the extra-vector set. [measured]

## Verdict

**The fresh golden gate passed ok 10/10, failed 0/10, on both warm passes. The 14 extra universes matched the CPU reference 14/14. The S2 negative control caught 14/15 scored universes. The pre-registered negative-control kill fired on `ext01_n1`: tick-1 `D_1` did not diverge.**

The island licenses the integer arithmetic of the pinned order. It does not license reordering the stream. On 14/15 scored universes the reordered tick-1 digest diverged and the catch was recorded. On `ext01_n1` the reordered tick-1 digest equalled the pinned tick-1 digest, so that universe was not caught by the frozen observable. [measured]

The extended tape has **133** records. An independent re-walk recomputed every link. The head is `a25a77a82674871d35fd2f3eb166dce41f9b83ed8c180f3ae4674f0c3d0ab55c`. A one-byte edit of record 3 broke the chain. [measured]

## Fresh golden gate

The host CLI gained a `run` command after the preregistration hash. The device update kernels were not edited. The rebuilt source sha256 is `ba5509df84b26ed6ed2b3be1f6ec85d027059d80cd9a55dd4a4623c23cd82f9f`. The landed source sha256 was `995f529ff9073b4181b9df1a39bfbae519a9cb0c9d0e2cc5a05a140c6fbdf5cd`. Recompiled with `/usr/local/cuda/bin/nvcc -O3 -arch=sm_89`. Both GPU passes ran under `flock` on `.research-cache/z3-sm89/.gpu.lock`. [measured]

| pass | ok | failed | log sha256 |
|---|---|---|---|
| pass 1 | 10/10 | 0/10 | `55c22071e34dd7b6fe495ad5e05ce0e27bce0ae9e5258d70163e565a8d8d170f` |
| pass 2 | 10/10 | 0/10 | `55c22071e34dd7b6fe495ad5e05ce0e27bce0ae9e5258d70163e565a8d8d170f` |

The two logs are byte-identical, and they are byte-identical to the prior arena gate log. Universe pairs matched **87/87**. The digest blob sha256 is `e107777cd6a290f33323565547a08099c2ff5cf29050d365c4a5774b5c4b4474`. [measured]

CPU instrument this session: `spasim-gpu-ref verify` printed `RESULT ok=10 failed=0 detail=all_10_golden_digests_bit_exact`. [measured]

### Every KAT, with denominator

`ok` means both `final_digest` and `run_digest` equal the golden file for every universe of that KAT. [measured]

| KAT | shape | ok |
|---|---|---|
| kat01_smoke | seed 3237998081 mode 0 N 64 T 100 U 1 | 1/1 |
| kat02_long | seed 3237998082 mode 0 N 960 T 1000 U 1 | 1/1 |
| kat03_batch8 | seed 3237998083 mode 0 N 64 T 100 U 8 | 8/8 |
| kat04_batch64 | seed 3237998084 mode 0 N 64 T 500 U 64 | 64/64 |
| kat05_dense | seed 3237998085 mode 0 N 2048 T 100 U 1 | 1/1 |
| kat06_sparse | seed 3237998086 mode 0 N 4 T 1000 U 1 | 1/1 |
| kat07_cluster | seed 3237998087 mode 1 N 512 T 200 U 1 | 1/1 |
| kat08_fast | seed 3237998088 mode 2 N 64 T 500 U 1 | 1/1 |
| kat09_min | seed 3237998089 mode 0 N 128 T 10 U 1 | 1/1 |
| kat10_batch_cluster | seed 3237998090 mode 1 N 960 T 200 U 8 | 8/8 |

KAT total: **10/10**. Universe total: **87/87**. Per-universe digests are in `logs/gate-pass1.txt`.

## Extra vectors

These shapes are outside the golden file. Each was run on the GPU twice and on the CPU reference once. Both GPU passes and the CPU digests agreed. [measured]

| vector | shape | GPU pass 1 = pass 2 = CPU |
|---|---|---|
| ext01_n1 | seed 3237998111 mode 0 N 1 T 32 U 1 | 1/1 |
| ext02_batch4 | seed 3237998112 mode 0 N 256 T 32 U 4 | 4/4 |
| ext03_cluster4 | seed 3237998113 mode 1 N 128 T 32 U 4 | 4/4 |
| ext04_fast4 | seed 3237998114 mode 2 N 96 T 32 U 4 | 4/4 |
| ext05_nmax | seed 3237998115 mode 0 N 4096 T 4 U 1 | 1/1 |

Extra-universe total: **14/14**. GPU extra-pass logs are byte-identical, sha256 `dbec50e6ad5156c68e83a3737e230e702a2b2f6909f8a1a5eae7e2eb1ba0dfdd`. [measured]

ext01_n1 pinned final `8c689980eb587d7f7f4a941b76696f7444669fb48f561dee0221962b4dcc17cd`, tape `65136229c619aa2749592978d0da4a120c9e4cce6575eb7e858cc2fdbd130dac`. ext05_nmax pinned final `473deb8676b1efb07f26688a51bf3ce471d5d31f39741f864b6122a8d25b13b1`, tape `5f41b991536aecd131894dc06e750de16b22f5144dd4289b0f8d2f010bc662d0`. The other extra digests are in `logs/gpu-extra-pass1.txt` and `logs/cpu-extra.txt`. [measured]

## S2 negative control

The negative control rewinds the stream to the post-seed state after init, so phase A starts at draw position 0. The frozen observable is tick-1 `D_1`. Scored universes: kat01 u0, plus the 14 extra universes. Denominator **15**. [measured]

| shape | caught |
|---|---|
| kat01_smoke | 1/1 |
| ext01_n1 | 0/1 |
| ext02_batch4 | 4/4 |
| ext03_cluster4 | 4/4 |
| ext04_fast4 | 4/4 |
| ext05_nmax | 1/1 |

Caught total: **14/15**.

kat01 pinned tick-1 `D_1` `6f2c1435ec444f3e1bc80074e5f89f9679d1113eb8f11f849f22b948b0ef6e05`. kat01 rewind tick-1 `D_1` `def7ea5d3922e00d17e157376f4ced3ba2269410b92010d86d2952024f396e8d`. GPU and CPU agreed on both. [measured]

ext01_n1 pinned tick-1 `D_1` and rewind tick-1 `D_1` are the same digest: `f0ec5bf4d899dbda2b2ea222dda6bc8b7c585ab97af97b53d98ea35cae8053f4`. GPU and CPU agreed on that equality. Kill 4 fired: the reordered run was not caught at tick 1. Kill 6 fired: the ext01 dcert envelope verified `decision=PASS`. [measured]

dcert verify of the six shape envelopes: [measured]

| shape | decision | reason |
|---|---|---|
| kat01_smoke | FAIL | DC100, distinct digests 2 |
| ext01_n1 | PASS | pinned and rewind tick-1 digests identical |
| ext02_batch4 | FAIL | DC100, distinct digests 2 |
| ext03_cluster4 | FAIL | DC100, distinct digests 2 |
| ext04_fast4 | FAIL | DC100, distinct digests 2 |
| ext05_nmax | FAIL | DC100, distinct digests 2 |

Each envelope is unsigned and uncontrolled. The catch is the FAIL of bitwise agreement between the pinned digest and the rewind digest. A PASS means that shape's control did not discriminate.

### Post-score diagnostic, not a kill arm

After the frozen tick-1 score, ext01_n1 was run again at ticks 2, 8, and 32, pinned and rewound. This diagnostic was not a preregistered kill arm and does not repair kill 4. [measured]

| ticks | pinned `D_T` equals rewind `D_T` |
|---|---|
| 1 | yes |
| 2 | yes |
| 8 | yes |
| 32 | no |

At tick 32 the rewind final digest is `cd7a8a56c0f3c33fce63bc32231898d20b73b30f1c2152f59828caa5a1af9d2f`, and the pinned final digest is the extra-vector digest `8c689980eb587d7f7f4a941b76696f7444669fb48f561dee0221962b4dcc17cd`. CPU and GPU agreed. [measured]

For this seed, draw 0 has `r & 7 = 1` and draw 6 has `r & 7 = 3`. Phase A rewrites intent only when `r & 7 == 0`, so neither tick-1 draw changed intent. The canonical digest does not include the RNG cursor. The tick-1 state can therefore miss a stream-position change that a later tick records. [measured] of the draws and the later-tick digests; [inferred] as the reason the tick-1 observable stayed equal.

The S2 rewind is a negative control. It is not a KAT and it is not a conforming arena order.

## Extended tape

`research/nightshift/spasim-sm89-arena-extended/cert/arena-tape-extended.jsonl`, sha256 `0b851b890621f03048de05662fe28527d405037e9688c65660bdd5b092440686`.

The landed tape file was not rewritten. Its sha256 remains `04636bfea90d61eb0fd594ce99e7c9921f37ae9f0840357a87416de98ab78d1c`. The first three records of the extended tape are byte-identical to that landed tape. Record 2 is still the landed head `ddfc33a6f6120d52d8d677337d0c757f282b8f5a5e33d36bbe07cd77527f5286`. [measured]

| kind | records |
|---|---|
| landed prefix | 3 |
| golden digest blob | 1 |
| KAT | 10 |
| golden universe | 87 |
| extra universe | 14 |
| S2 negative control | 15 |
| S2 catch summary | 1 |
| integer-island-cert | 1 |
| extended arena entry | 1 |
| total | 133 |

Record count **133**. Head `a25a77a82674871d35fd2f3eb166dce41f9b83ed8c180f3ae4674f0c3d0ab55c`. The independent re-walk used canonical JSON of `{seq, ts, measurement, prev_hash}`, sorted keys, no whitespace. [measured]

## Island certificate

`integer-island-cert` 0.1.0 `issue` produced a document that `verify` accepted. Verdict `ACCEPT`. Summary: integer reduction bit-identical, 0 divergent of 100 launches; INT8 MMA bit-identical, 0 divergent of 100 launches; float control bounded-agreement, 2 distinct results of 103 records; the float control fires. [measured]

Certificate file sha256 `1960a9d2e11164c768db1c7df48ba7126f1570949de253dcfdea92e998c59107`. Integrity payload sha256 `da1992e3736327139d8aba9abdad207fc66b70239b21f2e80142f9ebf709a47e`. [measured]

This certificate is the crate's pinned MMA, reduction, and float-control record for the named RTX 4050. This session did not re-launch those kernels. The certificate does not certify the spasim digests. The spasim negative-control certificates are the determinism-cert envelopes above. [measured] of the crate scope, as documented by integer-island-cert 0.1.0.

## What this entry does not cover

- Rank. No ticks/s, no joules, no U=4096 throughput shape.
- A second card, and a re-run of the Thor sm_110a S2 proof.
- Publication. Nothing was published.
- Device-side SHA-256. The digests are of device-produced SSGPU1 bytes; the hash ran on the host.
- A tick-1 catch on `ext01_n1`. That kill fired. The later-tick divergence is a diagnostic, not a substitute score.

## Files

- Prereg: `research/nightshift/spasim-sm89-arena-extended/PREREG.md`
- Logs: `research/nightshift/spasim-sm89-arena-extended/logs/`
- Certificates and tape: `research/nightshift/spasim-sm89-arena-extended/cert/`
- CPU driver: `research/nightshift/spasim-sm89-arena-extended/cpu-ext/`
- Kernel: `research/nightshift/spasim-sm89/spasim_sm89.cu`
- Landed tape, unchanged: `research/nightshift/spasim-sm89-arena/cert/arena-tape.jsonl`
- Lane copy: `.research-cache/clay-ns/grok-spasim-sm89/arena-extended/`
