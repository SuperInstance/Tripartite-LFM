# residual-contested-regime — RESULTS

Lane: residual-balance. Status: frozen battery, scored once. A negative
is a deliverable. The kill text was not edited after the first life run.

## Pre-registration

- Freeze sha256
  `773ba429a3e8c963a6f9cd85cb2562e07c1d43809abe964ac77624520a7ab2f8`,
  hashed at 2026-12-31T12:33:33Z.
- First life process started at 2026-12-31T12:35:13Z.
- Battery finished at 2026-12-31T12:35:14Z.
- The bar stayed **1/20**. It was not retuned.

## Verdict

K-C2 fires. Every contested life has load-bearing fraction strictly
below 1/20. The best contested fraction is flat seed 4, **7/1280**.
**7/1280 < 1/20**. Equal and near-tied reward rates did not keep the
decision inside the shared grid cell on 1/20 of scored steps.
`[measured]`

## Fractions

| life | role | change / scored | split | Abstain | Attract | Ground | margin 0 | margin 1–15 | margin 16+ | chain sha256 |
|---|---|---|---|---|---|---|---|---|---|---|
| flat 1 | contested | 0/1280 | 0/1280 | 7/1280 | 1273/1280 | 0/1280 | 7/1280 | 0/1280 | 1273/1280 | `c5c73e77de7ccdfcd845661545a1feaaaef6c27b69e444f562ab5396f742325f` |
| flat 2 | contested | 0/1280 | 0/1280 | 13/1280 | 1267/1280 | 0/1280 | 13/1280 | 1/1280 | 1266/1280 | `3a478a315c89dc9e8473b7a30bc31cbc6ecc7f019e30fada4a11f0327014d6b7` |
| flat 3 | contested | 0/1280 | 0/1280 | 11/1280 | 1269/1280 | 0/1280 | 11/1280 | 1/1280 | 1268/1280 | `ac1539ffef19d7cdb588531601393141177062e931d52c4d727e36de12d1e36e` |
| flat 4 | contested | 7/1280 | 7/1280 | 30/1280 | 1250/1280 | 0/1280 | 23/1280 | 20/1280 | 1237/1280 | `46f8d4425c2424ec5b10be47b072b240915c2ccef2501f53d67a4addd970c768` |
| near 1 | contested | 0/1280 | 0/1280 | 8/1280 | 1272/1280 | 0/1280 | 8/1280 | 1/1280 | 1271/1280 | `3356c60c0321d12f4de5487ca6ac9d8226bbcd8a5b0af555371c0fa5e9fe8793` |
| near 2 | contested | 3/1280 | 3/1280 | 12/1280 | 1268/1280 | 0/1280 | 9/1280 | 4/1280 | 1267/1280 | `d593529524778d4c4d8f41d1d290482a803293dc9a03d42428edc05e46a39922` |
| near 3 | contested | 0/1280 | 0/1280 | 2/1280 | 1278/1280 | 0/1280 | 2/1280 | 0/1280 | 1278/1280 | `c377ef97b23439ba4e375dc48cb36d04fa1c83d61f491f3ef9111c6a5f8103c5` |
| near 4 | contested | 0/1280 | 0/1280 | 1/1280 | 1279/1280 | 0/1280 | 1/1280 | 0/1280 | 1279/1280 | `d1363cdcc6c6cb4048bfd85321ae68e471fef5e33f8aed729737437558781f7f` |
| bandit 1 | control | 0/1280 | 0/1280 | 2/1280 | 1278/1280 | 0/1280 | 2/1280 | 0/1280 | 1278/1280 | `20efc3c05dabacce5017c38dac67899a4226bd443695e6bc8d6a2ca33e39d7a8` |

Each chain is 61440 bytes. Replay mismatches: **0/9**. Battery digest
of `evidence/chains.sha256`:
`6e835f7c099fbad67ceac4994763a14408e2ba033ebad4aca3374f24d558babb`.

On every life, outcome-change steps equal split steps. `[measured]`

Control bandit seed 1 identity after
`41a07f868a12a227b3fe406c14b794a51c6c0bebdf20e559593e1f097cc64431`,
matching the recorded first-life identity. The control is excluded
from the bar.

## Kill score

- K-C1 does not fire. Mismatches 0/9.
- K-C2 fires. Best contested fraction 7/1280 < 1/20. Every contested
  life is strictly below the bar: 0/1280 on 6/8, 3/1280 on near 2,
  7/1280 on flat 4.
- K-C3 does not fire. On flat seed 4, Abstain is 30/1280, neither all
  nor none. Attract 1250/1280. Ground 0/1280.

## Boundary

Near-tie steps with raw margin 1–15 are not themselves splits.
Flat seed 4: near-tie split **7/1280**, near-tie unsplit **13/1280**.
Near seed 2: near-tie split **3/1280**, near-tie unsplit **1/1280**.
Session 0 split is **0/64** on every life in the battery of 9.

## Checks

- Unit tests 8/8 on rustc 1.99.1.
- Clippy `-D warnings` clean.
- GPU unused.
