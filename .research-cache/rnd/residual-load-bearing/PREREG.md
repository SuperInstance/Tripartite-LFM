# PREREG — residual load-bearing (2026-12-31)

Lane: residual-balance. Status: frozen before any life in this battery
is run. The kill text is not to be edited after the first life run. A
negative is a deliverable.

The previous probe, RESIDUAL-BALANCE-DOUBT, replayed. On that bandit
life, grid-tie equalled raw-tie on 1280/1280 steps, Abstain was 2/1280,
and K-R3 as frozen could not fire. This battery asks whether the
two-number residual changes the outcome versus the raw decision.

## Object, unchanged

The residual is the object frozen in residual-balance-doubt:

- `balance`: grid margin of the unique leader, in units of
  `SCORE_QUANTUM` 16. Zero when the grid leader is not unique.
- `doubt`: number of other legal actions that share the best grid
  score. Zero when the grid leader is unique.
- `Attract` when `balance > doubt` and the grid leader is unique.
- `Abstain` when `doubt >= balance` and at least two legal actions
  exist.
- `Ground` when fewer than two legal actions exist.

The published policy still chooses by grid argmax and SplitMix64. This
probe does not change the mind's action. The outcome that can change is
the decision: which action the residual names, versus which action the
raw scores name.

`quantize` is `div_euclid` by 16. A raw tie implies a grid tie. The
split `grid-tie and not raw-tie` is the case where raw scores have a
unique winner and the grid does not.

## Decisions

On a scored step, at least two legal actions:

- Raw decision: the unique maximum raw score, if exactly one action
  holds it. Otherwise raw-open.
- Residual decision: the unique grid leader on `Attract`. Open on
  `Abstain`. The only legal action on `Ground`.

The outcome changes when the residual decision is not the raw decision.
Abstain against a unique raw winner is a change. Attract on the same
action the raw scores already chose is not a change.

Load-bearing fraction = outcome-change steps / scored steps.

Within-cell completion raises every rival by the largest amount that
leaves that rival on its own grid point. That completion cannot change
a grid point. It can raise a lower rival inside the leader's cell up to
the top of that cell, and thereby tie or pass a unique raw winner.
That raw overturn is printed beside the outcome-change count. It is
the mechanism that can make Abstain load-bearing. It is not a retune
of the old K-R3 arm.

## Battery, frozen

Mind seed equals world seed. 20 training sessions. Step cap
`min(200, max_steps)`. Exact feature mode. Blank mind at the start of
each life. Each life is run in two independent processes.

| life | world | seeds |
|---|---|---|
| B | bandit | 1, 2, 3, 4, 5, 6, 7, 8 |
| S | sequence | 1, 2, 3, 4 |
| G | grid | 1, 2, 3, 4 |

Scheduled lives: 16. Bandit seed 1 is the thin baseline from the
previous probe. Chess is excluded: this crate build does not enable
the chess feature. Excluded 1 world beside the scheduled worlds.

Diagnostic grids, printed and not kill arms: the same scored actions,
re-quantized at 4, 8, and 32. The kill uses the published quantum 16.

## Kill, frozen

The load-bearing hypothesis fails if any of these hold.

- **K-L1.** Any life's residual chain fails to replay byte-exactly
  across two processes. Print both SHA-256 digests and both byte
  lengths, for every life. Scheduled replays: 16.
- **K-L2.** The residual changes no outcome on any life. K-L2 fires if
  every life has load-bearing fraction 0. Print each fraction with its
  scored-step denominator. Print the count of lives with fraction 0
  beside 16.
- **K-L3.** No life reaches a non-trivial fraction. The frozen bar is
  1/20 of scored steps. K-L3 fires if every life has load-bearing
  fraction strictly below 1/20. Print the best fraction beside 1/20.
  A life above 0 and below 1/20 is thin. Thin is not load-bearing.
- **K-L4.** On every life, grid-tie equals raw-tie on every scored
  step. K-L4 fires if the split count is 0 on all 16 lives. Print
  split steps beside scored steps, for every life.
- **K-L5.** A cheaper object matches or beats the residual on the
  outcome-change label. The label is 1 when the outcome changes. The
  residual predicts change when its decision differs from the raw
  decision. Under that definition the residual agreement equals the
  scored-step count. The cheaper object is the grid-tie bit: it
  predicts change on every grid tie, including raw ties, where both
  decisions are already open. Print both agreements with the
  outcome-change label, with the scored-step denominator, on the life
  with the highest load-bearing fraction. If every fraction is 0,
  print the agreements on bandit seed 1. K-L5 fires if the grid-tie
  agreement is greater than or equal to the residual agreement. The
  raw-tie bit is printed as a diagnostic and is not a kill arm.

Old kills, rescored and not retuned:

- **K-R1.** Residual chain replay, same as K-L1.
- **K-R2.** Abstain is all or none of the scored steps.
- **K-R3.** Within-cell completion overturns a unique grid leader.
  This arm still cannot fire: the completion leaves every grid point
  unchanged. Print overturns beside Attract steps. A zero here is not
  evidence that Attract is safe against a raw overturn.
- **K-R4.** Abstain disagrees with the grid-tie predicate, or any of
  settled, unknown, contested is zero.
- **K-R5.** The laundered noul that never abstains matches or beats
  residual Abstain on the raw-tie label.

A pass on K-L1 with a fail on K-L2 or K-L3 is the negative
deliverable: the residual can be receipted, and it does not change the
raw decision on a non-trivial fraction of any life in this battery.

## Amendment before the run

The first K-L5 text made the raw-tie bit the cheaper object. A raw tie
leaves both decisions open, so that bit does not predict the
outcome-change label. This amendment replaces that arm before any life
run. The kill arm is the grid-tie bit.

## Not claimed

N6. A society. A changed training trajectory. That the mind withheld
an action. That qthe 2.0.0 is linked. That certain means right. GPU
replay. A life outside this battery.
