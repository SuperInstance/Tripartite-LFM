# residual-balance-doubt — RESULTS

Lane: residual-balance. Status: bounded probe, scored against the frozen
kill. A negative is a deliverable. The kill text was not edited after the
life run.

Labels: `[measured]` a count or hash from this run; `[design]` frozen
before the run; `[inferred]` reasoned from those counts. Two-number law:
every rate prints its denominator.

## Pre-registration

- First freeze sha256 `3058d66f2e1dc630ea1a569d4198a4b06e1b551777db5a69823eb20ddf3e3729`,
  recorded in `PREREG.first.sha256` at 2026-12-31T12:09:08Z. The first
  body was overwritten by the amendment. The hash file is the retained
  receipt of that freeze.
- Amended freeze sha256 `5690e5c1803275bebea2bbf2bb7a61e15a93444192df0183b623361c8a9571bf`.
  `PREREG.md` mtime 2026-12-31T12:10:22Z. The amendment replaced a K-R5
  arm that was the raw-tie label. It landed before the life run.
- Life run summaries written 2026-12-31T12:10:34Z.

## Life

Sidecar replay of first-life bandit, seed 1, 20 sessions. Chain root
`a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e`.
`life_root_match true`. Identity after
`41a07f868a12a227b3fe406c14b794a51c6c0bebdf20e559593e1f097cc64431`.
Concepts 19. Steps 1280. `[measured]`

The sidecar observed the life. The life root matched the recorded
first-life root, so the actions stayed the recorded actions.

## Residual chain

Two processes. Chains identical. 56320 bytes. 1280 rows of 44 bytes.
SHA-256 `bc9dea201bb9ace99bf3bf95b46748320bf86c5ac8acb58c17a66da9475bd8b1`.
`[measured]`

| count | value |
|---|---|
| scored steps | 1280/1280 |
| Attract | 1278/1280 |
| Abstain | 2/1280 |
| Ground | 0/1280 |
| settled | 1278/1280 |
| unknown | 1/1280 |
| contested | 1/1280 |
| grid-tie disagreements | 0/1280 |
| Attract checked | 1278/1278 |
| within-cell overturns | 0/1278 |
| raw ties | 2/1280 |
| residual agreement with raw-tie label | 1280/1280 |
| laundered never-abstain noul agreement with raw-tie label | 1278/1280 |
| diagnostic noul==500 agreement with raw-tie label | 1280/1280 |
| raw-margin diagnostic hits | 2/1280 |
| explore | 1/1280 |
| Abstain and explore | 1/1280 |
| verdict re-derived from balance and doubt | 1280/1280 |

Abstain rows, decoded from the chain:

- session 0 step 0, action 4, balance 0, doubt 7, unknown, evidence mass 0
- session 0 step 1, action 0, balance 0, doubt 6, contested, evidence mass 128

Attract balance on this life: min 60, max 409, 205 distinct values.
`[measured]`

The probe summary field `noul_raw_tie_hits` is the diagnostic
`noul==500` agreement, 1280/1280. The K-R5 kill arm is the laundered
noul that never abstains. That agreement, scored from the chain, is
1278/1280.

## Kill score

- K-R1 does not fire. Two processes, identical residual chains.
- K-R2 does not fire. Abstain 2/1280, Attract 1278/1280.
- K-R3 does not fire. Overturns 0/1278. The frozen arm raises each rival
  by the slack that keeps that rival on its grid point. `quantize` is
  unchanged by that slack, so a unique grid leader stays unique. The arm
  cannot fire. `[inferred]` from the frozen text and `SCORE_QUANTUM`.
- K-R4 does not fire. settled 1278/1280, unknown 1/1280, contested
  1/1280, grid-tie disagreements 0/1280. The open split is thin.
- K-R5 does not fire. Laundered never-abstain agreement 1278/1280 is
  below residual Abstain agreement 1280/1280. The diagnostic noul==500
  agrees 1280/1280. On this life the grid-tie bit equals the raw-tie
  label. The quilt-jepa latent arm is excluded: this life has no latent.
  Excluded 1/1 scheduled latent arm.

## Checks

- `cargo test --offline --locked` on rustc 1.99.1: 4/4 unit tests.
- `cargo clippy --offline --locked --all-targets -- -D warnings`: clean.
- House MSRV 1.70 cannot build this crate. `dianoia` 0.2.0 and
  `dianoia-core` 0.2.0 declare rust-version 1.77.
- GPU unused. The GPU lock was not taken.

## Not claimed

N6. A society. A changed policy. That the mind withheld an action on
Abstain. That qthe 2.0.0 is linked. That certain means right. That the
network learned the residual.
