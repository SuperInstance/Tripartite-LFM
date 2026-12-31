# residual-load-bearing — RESULTS

Lane: residual-balance. Status: frozen battery, scored once. A negative
is a deliverable. The kill text was not edited after the first life run.

## Pre-registration

- First freeze sha256
  `5bd760ccdcc41d1cf97c90ec55d7ea2b2b4675a958919a943437935a0d8fe21f`,
  hashed at 2026-12-31T12:20:14Z.
- Amended freeze sha256
  `c2ef0460bc56f658348f3367c32f0d121b6e177f3127abcd1fccbf9afc1eba3f`,
  hashed at 2026-12-31T12:21:03Z. The amendment replaced a vacuous
  K-L5 arm before any life run.
- First life process started at 2026-12-31T12:21:18Z.

## Verdict

K-L3 fires. The best load-bearing fraction is sequence seed 3,
**25/2560**, below the frozen bar **1/20**. The residual changes the
raw decision on some steps. It does not do so on a non-trivial
fraction of any life in this battery. `[measured]`

## Fractions

| life | change / scored | split | Abstain | Attract | Ground |
|---|---|---|---|---|---|
| bandit 1 | 0/1280 | 0/1280 | 2/1280 | 1278/1280 | 0/1280 |
| bandit 2 | 0/1280 | 0/1280 | 4/1280 | 1276/1280 | 0/1280 |
| bandit 3 | 0/1280 | 0/1280 | 2/1280 | 1278/1280 | 0/1280 |
| bandit 4 | 0/1280 | 0/1280 | 9/1280 | 1271/1280 | 0/1280 |
| bandit 5 | 0/1280 | 0/1280 | 6/1280 | 1274/1280 | 0/1280 |
| bandit 6 | 0/1280 | 0/1280 | 5/1280 | 1275/1280 | 0/1280 |
| bandit 7 | 0/1280 | 0/1280 | 6/1280 | 1274/1280 | 0/1280 |
| bandit 8 | 0/1280 | 0/1280 | 1/1280 | 1279/1280 | 0/1280 |
| sequence 1 | 20/2560 | 20/2560 | 64/2560 | 2496/2560 | 0/2560 |
| sequence 2 | 21/2560 | 21/2560 | 75/2560 | 2485/2560 | 0/2560 |
| sequence 3 | 25/2560 | 25/2560 | 87/2560 | 2473/2560 | 0/2560 |
| sequence 4 | 10/2560 | 10/2560 | 50/2560 | 2510/2560 | 0/2560 |
| grid 1 | 1/153 | 1/153 | 7/153 | 146/153 | 0/153 |
| grid 2 | 1/122 | 1/122 | 4/122 | 118/122 | 0/122 |
| grid 3 | 0/121 | 0/121 | 5/121 | 116/121 | 0/121 |
| grid 4 | 0/119 | 0/119 | 3/119 | 116/119 | 0/119 |

Replay mismatches: 0/16. Sequence seed 3 chain: 122880 bytes, sha256
`306eb9ceecb394c6257b9152f0a4c7554d1edbc3b3c7b0bcd28fa1630b83a4d9`.

## Kill score

- K-L1 does not fire. 0/16 mismatches.
- K-L2 does not fire. Fraction 0 on 10/16 lives. Fraction above 0 on 6/16.
- K-L3 fires. Best 25/2560 < 1/20.
- K-L4 does not fire. Split above 0 on 6/16 lives.
- K-L5 does not fire. On sequence seed 3, grid-tie agreement 2498/2560
  is below residual agreement 2560/2560.

## Checks

- Unit tests 4/4 on rustc 1.99.1.
- Clippy `-D warnings` clean.
- Bandit seed 1 identity after
  `41a07f868a12a227b3fe406c14b794a51c6c0bebdf20e559593e1f097cc64431`,
  matching the recorded first-life identity.
- GPU unused.
