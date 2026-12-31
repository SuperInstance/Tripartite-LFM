# PREREG — residual contested regime (2026-12-31)

Lane: residual-balance. Status: frozen before any life in this battery
is run. The kill text is not to be edited after the first life run. A
negative is a deliverable.

RESIDUAL-LOAD-BEARING measured the published worlds. The best
outcome-change fraction was sequence seed 3, 25/2560, below 1/20. Those
lives commit. This battery constructs contested bandits on which the
reward rates do not separate the arms, and asks whether the same
residual reaches the same bar.

## Object, unchanged

- `balance`: grid margin of the unique leader, in units of
  `SCORE_QUANTUM` 16. Zero when the grid leader is not unique.
- `doubt`: other legal actions sharing the best grid score. Zero when
  the grid leader is unique.
- `Attract` when `balance > doubt` and the grid leader is unique.
- `Abstain` when `doubt >= balance` and at least two legal actions
  exist.
- `Ground` when fewer than two legal actions exist.

The mind chooses by grid argmax and SplitMix64. The sidecar does not
change the action. The outcome changes when the residual decision is
not the raw decision.

Raw decision: the unique maximum raw score, else raw-open.
Residual decision: the unique grid leader on Attract, open on Abstain.

A raw tie implies a grid tie. The outcome changes when the raw winner
is unique and at least one other legal action shares that winner's
grid cell.

## Contested worlds, constructed

Both worlds copy the published bandit observation and action tags:
8 arms, 64 pulls, dense ±1, observation bits for pull bucket, last
win, and last arm. The world name differs, so the facet id differs
from the published bandit.

- **flat.** Every arm wins with probability 1/2. The seed changes the
  coin stream. No arm is favoured.
- **near.** Two arms, chosen from the seed by the same draw the
  published bandit uses for its lucky arms, win with probability 5/8.
  The other six win with probability 4/8. The edge is 1/8.

These worlds are constructed for this probe. They are not published
dianoia worlds.

## Battery, frozen

Mind seed equals world seed. 20 training sessions. Step cap 64.
Exact feature mode. Blank mind at the start of each life. Each life
runs in two independent processes.

| life | world | seeds | role |
|---|---|---|---|
| F | flat | 1, 2, 3, 4 | contested |
| N | near | 1, 2, 3, 4 | contested |
| C | published bandit | 1 | control |

Scheduled lives: 9. Contested lives: 8. Control lives: 1, printed
beside the contested count and excluded from the bar.

## Bar, frozen

The bar stays **1/20** of scored steps. Justification: it is the bar
frozen in RESIDUAL-LOAD-BEARING. Keeping it makes a pass comparable
to that negative. The bar is not lowered because the published lives
missed it.

Load-bearing fraction = outcome-change steps / scored steps.

## Kill, frozen

- **K-C1.** Any life's residual chain fails to replay byte-exactly
  across two processes. Print both SHA-256 digests and both byte
  lengths. Scheduled replays: 9.
- **K-C2.** The contested regime does not make the residual
  load-bearing. K-C2 fires if every contested life has load-bearing
  fraction strictly below 1/20. Print each fraction with its
  scored-step denominator. Print the best contested fraction beside
  1/20. Print the control fraction beside the contested count.
- **K-C3.** On the contested life with the highest fraction, Abstain
  is all or none of the scored steps. Print Abstain, Attract, and
  Ground with the scored-step denominator.

If K-C2 fires, the negative is fundamental for this residual on these
constructed lives: equal and near-tied reward rates did not keep the
decision inside the shared grid cell on 1/20 of scored steps.

## Boundary, printed, not a second bar

The residual changes the outcome exactly when the unique raw winner
shares its quantum-16 cell with another legal action. Print, for
every life:

- raw-tie steps, raw margin 0;
- near-tie steps, raw margin from 1 to 15;
- separated steps, raw margin 16 or more;
- split steps, grid tie and not raw tie.

A raw margin from 1 to 15 is not itself a split. Scores 16 and 15
differ by 1 and sit in different cells. The residual Attracts there.
That print characterizes the boundary. It does not move the bar.

## Not claimed

N6. A society. A changed training trajectory. That the mind withheld
an action. That these constructed worlds are published dianoia
worlds. That qthe 2.0.0 is linked. GPU replay. A life outside this
battery.
