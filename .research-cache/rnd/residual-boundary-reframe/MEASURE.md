# MEASURE — residual boundary properties (2026-12-31)

Lane: residual-balance. Status: frozen before any score dump of this
diagnostic. This is not a new battery and not a new kill. The frozen
kills K-R1..K-R5, K-L1..K-L5, and K-C1..K-C3 stay as scored. The bar
1/20 is not retuned.

Do not run another battery of the same construction. Replay only the
lives already scored:

- published bandit seeds 1–8, sequence seeds 1–4, grid seeds 1–4
  (RESIDUAL-LOAD-BEARING)
- constructed flat seeds 1–4 and near seeds 1–4
  (RESIDUAL-CONTESTED-REGIME)
- published bandit seed 1 is the same life as the prototype and the
  contested control; measure it once

Scheduled unique lives: 24. Prototype bandit seed 1 is excluded as a
duplicate beside that count of 24.

A dump is valid only when identity_after and outcome-change counts
match the previously scored summaries. A mismatch invalidates that
life's score dump.

## Properties, frozen

On each scored step, at least two legal actions:

- raw margin: unique best raw score minus the next raw score; 0 on a
  raw tie
- remainder: `score - score.div_euclid(16) * 16`, in 0..15
- within-cell slack: `15 - remainder`
- split: unique raw winner, and at least one other legal action shares
  that winner's quantum-16 cell
- near-tie: unique raw winner and raw margin from 1 to 15
- Attract balance: grid margin of the unique leader, in units of 16,
  already receipted on the existing chains

Print, for every life, with the scored-step denominator:

- raw margin 0, 1–15, 16–31, 32–63, 64+
- near-tie density
- split density
- near-tie split and near-tie unsplit
- median raw margin on unique-raw-winner steps
- median Attract balance
- Attract steps with balance 1
- median runner-up slack, and runner-up slack 0 and 15
- split density at diagnostic quanta 4, 8, and 32, already printed on
  the published battery and to be printed on the contested lives

The residual-as-quantum-16-cell object is load-bearing on a life when
split density is at least 1/20. That is the frozen bar, restated, not
a new kill.

## What this measurement can decide

- If near-tie density stays below 1/20, a continuous raw-margin doubt
  that Abstains on every margin from 1 to 15 also stays below 1/20.
- If near-tie density reaches 1/20 and split density does not, the
  quantum-16 cell is the bottleneck: near ties exist and sit across a
  cell edge.
- If split density at quantum 32 stays below 1/20, a coarser published
  cell does not by itself make the residual load-bearing on these
  lives.

These prints characterize the boundary. They do not rescore a frozen
kill.
