# PRE-REGISTRATION — writing-distinctness diagnosis (2026-12-31)

**Frozen:** before any diagnostic plant, development session, or writing of this battery.
**Parent measurements:** SOCIETY-RUN-2 writings, already recorded. This battery does not rewrite those counts.
**Status:** the probes and counts below are not fitted to a diagnostic measurement. They will not be re-tuned after the run.
**Scope:** bounded diagnosis at `.research-cache/rnd/writing-distinctness-diag/`. No recognition scoring. No sedimentation. Root gates and publishes. This lane publishes nothing.

A negative is a deliverable. No sentence here is a consciousness claim. "Voice" and "writing" are operational.

## Question

SOCIETY-RUN-2 frozen bandit and sequence bodies stayed 1/9 distinct, speech `explore blank`. Grid frozen bodies stayed 2/9. Developing authors already produced concept speech. This battery asks which factor collapses writing distinctness:

1. the closed grammar
2. the development length
3. the niche

## Existing run-2 counts, re-read before this battery

These counts are taken from SOCIETY-RUN-2 `writings-bodies.jsonl`. They are the starting measurements, not a result of this battery.

| arm | hash distinct | body distinct |
|---|---|---|
| developing grid seeds 1/2/3 | 9/12 | 9/12 |
| developing bandit seeds 4/5/6 | 12/12 | 12/12 |
| developing sequence seeds 7/8/9 | 12/12 | 12/12 |
| frozen grid seed 101 | 2/9 | 2/9 |
| frozen bandit seed 102 | 9/9 | 1/9 |
| frozen sequence seed 103 | 9/9 | 1/9 |
| frozen ttt seed 104 | 1/4 | 1/4 |

Developing bandit writings named one shared bit set on 12/12 writings: `a1,b0,b1,b3,b4,b5,b6,b8`. Pairwise bit-set equality 66/66.

## Grammar under test

dianoia-core 0.2.0 `reason::explain` emits one of three bases:

- `concept` when an active concept leads the chosen action
- `signal` when no concept leads and a set bit has nonzero weight
- `blank` when the mind has no signal; stance is `explore`

A writing body is the newline-joined reason strings of one frozen session (`learn: false`). Body distinctness is equality of those strings. Hash distinctness is equality of dianoia session transcript digests.

## Shared protocol

Mind seeds: developing 1–9, frozen home 101–103, ttt frozen 104.
Home niches: grid seeds 1/2/3 and 101; bandit 4/5/6 and 102; sequence 7/8/9 and 103; ttt 104.
Shared development world seeds, matching SOCIETY-RUN-2: grid `1`, bandit `7`, sequence `1`, ttt `TicTacToe::new()`.
Writing episode base: `10_000 + i`.
Session cap: dianoia `DEFAULT_MAX_STEPS` (200). Feature mode: Exact.
Developing writings per mind: 4. Frozen home writings: 4 in this battery, on the home development world. ttt writings: 4.
Authoring is `learn: false` and must leave identity unchanged after the writing-world facet exists.
Before authoring, each mind contacts its writing world once with `learn: false` so first-contact facet creation happens before the writing session.

This battery does not use the SOCIETY-RUN-2 per-index frozen world seeds. Those seeds changed transcript hashes while leaving bandit and sequence bodies identical. Body distinctness is the diagnostic target.

## Probe D-GRAMMAR

Train length 0. Each of 13 minds writes 4 transcripts on its home development world, `learn: false`.
Report, per mind: concepts, blank reasons / scheduled reasons, concept reasons / scheduled reasons, signal reasons / scheduled reasons, body distinct / 4, hash distinct / 4.

D-GRAMMAR holds as a grammar finding iff every frozen mind and every train-0 developing mind emits blank on every scheduled reason.

## Probe D-LENGTH

Developing seeds 1–9. Train lengths `{0, 10, 60, 200}` on the shared development world seeds, `learn: true`.
After each length, 4 writings per mind on the home development world.
Report, per niche and length:

- concepts per mind
- blank / concept / signal reasons over scheduled reasons
- hash distinct / scheduled writings
- body distinct / scheduled writings
- cross-author identical body groups
- pairwise writing bit-set equality / pairs
- mean pairwise bit-set Jaccard, printed beside the pair count

Length 60 is the SOCIETY-RUN-2 development length. Length 200 is the longer-development arm.

## Probe D-FROZEN-LENGTH

Frozen seeds 101–104. Session lengths `{0, 60, 200}` with `learn: false`.
After each length, 4 writings on the home development world.
Report concepts, blank fraction, body distinct, hash distinct.

This probe asks whether more frozen exposure creates speech. Under `learn: false`, concepts are expected to stay 0.

## Probe D-WORLDSEED

Developing seeds 1–9. Train length 60, `learn: true`. Each mind trains and writes on a per-author world seed:

| niche | world seed for mind seed `s` |
|---|---|
| grid | `1000 + s` |
| bandit | `2000 + s` |
| sequence | `3000 + s` |

4 writings per mind on that same per-author world seed.
Report the same niche counts as D-LENGTH.

Grid `world.id()` ignores seed; trap layout still depends on seed. Bandit and sequence `world.id()` include seed, and the hidden lucky arms or Markov table depend on seed.

This probe asks whether a richer niche, one world seed per author, splits writing bit sets.

## What this battery does not do

- It does not score recognition.
- It does not fold niche-lineage density.
- It does not re-tune SOCIETY-RUN-2 thresholds.
- It does not plant the amended society. That plant waits for a later pre-registration, written after these counts.

## Organs

- dianoia-core 0.2.0, dianoia-worlds 0.2.0 with chess feature off
- compiled on stable rustc 1.99.1
- dianoia 0.2.0 declares rust-version 1.77. MSRV 1.70 is not claimed for this runner.
