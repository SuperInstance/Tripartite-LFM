# residual-changed-life — RESULTS

Lane: residual-balance. Status: frozen battery, scored once. A negative
is a deliverable. The kill text was not edited after the first life run.

## Pre-registration

- Freeze sha256
  `0c67c342ca37f14e38ff50abbc2d93dfd43c08a0c37cc2f0e932e2d6e40ac298`,
  hashed at 2026-12-31T18:38:17Z.
- First life process started at 2026-12-31T18:39:31Z.
- Battery finished at 2026-12-31T18:39:34Z.
- Scheduled lives: 16. Kill lives: 8. Control lives: 8, excluded from
  the existential. Policy-lives: 48. Two-process replay.

## Verdict

The residual policy changes the life on 16/16 scheduled seeds and on
8/8 kill seeds. The residual-policy claim is NOT-SUPPORTED.
`[measured]`

R Abstain is all of the scored steps on every life. Concepts stay 0.
Trained eval equals the blank baseline on 16/16. T matches R on chain
root, identity, concepts, eval, and action trace on 16/16.

## Replay

Residual-chain mismatches: 0/48. Life-root mismatches: 0/48.
`evidence/chains.sha256` sha256
`6a79e12fdd9affd6811d26853b309e4afcc7a81466cb9e6bf49e7493c31afcd5`.
Battery digest of the 48 run-a chain hashes:
`582d8a73450684fa601c933bbbea2ea3009e11b1e47d387267f52b1e5312f090`.

## Kill score

- K-REPLAY does not fire. Mismatches 0/48.
- K-ABSTAIN fires. Abstain all on 8/8 kill lives.
- K-THIN does not fire. Abstain 1280/1280 or 2560/2560.
- K-REWARD fires. R eval strictly greater than P eval on 0/8 kill lives.
- K-CHEAP fires. T matches R eval and withhold agreement 1.0 on 8/8.
- K-TRAJ does not fire. Action traces differ on 8/8 kill lives.
- K-LIFE does not fire. Seed-change fraction 8/8.

Kill lives that clear every line: 0/8.

## Instrument

P bandit seed 1 matched recorded first-life root
`a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e`,
identity
`41a07f868a12a227b3fe406c14b794a51c6c0bebdf20e559593e1f097cc64431`,
19 concepts, 1280 steps. Unit tests 10/10.
