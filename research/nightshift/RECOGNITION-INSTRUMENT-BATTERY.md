# RECOGNITION INSTRUMENT BATTERY — five gates before N6 (2026-12-31)

Lane: grok2. Status: instrument prototype, pre-registered, run once.
N6 was not run. No prompt was changed. A negative is the deliverable.

Labels: `[measured]` a count from this run or from a recorded database
read on this desk; `[design]` frozen before the run; `[inferred]` reasoned
from those counts. Two-number law: every rate prints its denominator, and
every exclusion prints beside the scheduled count. No sentence here is a
consciousness claim.

Pre-registration sha256
`2db01c1471c9d6862a556074ba97b12daee235f4effd4241b1996fa8720c3de5`.
Prototype:
`.research-cache/clay-ns/grok2/recognition-instrument/`.

## 0. Verdict

**The instrument is NOT-ACCEPTED for N6.** `[measured]`

Four of the five frozen instrument checks held. The fifth failed.
Niche-scoped referentiality, frozen as "a named bit counts only if the
picker's home facet carries evidence on it", still scored FOREIGN
`96/96`. Address coincidence survived the gate. A later N6 pass under
this referentiality rule would still be uninterpretable.

What the run did establish:

- The gemma2 corpus matrix, re-scored, still classifies as
  `PositionBias` (`20/20` second slot). `[measured]`
- A synthetic identical-pair battery classifies as
  `InsufficientEvidence` (eligible pairs `0/32`). `[measured]`
- Live gemma2:2b at temperature 0 stopped at the distinctness gate:
  eligible pairs `1/32`, distinct body hashes `2/64`, favorite calls
  `0`. `[measured]`
- Track D cleared distinctness (`48/48` pairs), sample size
  (self-eligible `192`), counterbalanced slot (`144/288` second slot,
  piece-flip `0/144`), and a frozen-author arm. The developed sibling
  conjunction still failed K-SELF at `128/192`. `[measured]`

N6 stays unrun. The next instrument change is a new pre-registration,
not a re-tune of this one.

## 1. Why this battery exists

The grok4 frontier note named three defects in front of N6.
`[measured]` in that note, re-read on this desk.

1. Frozen `gemma2:2b` picks the second listed candidate. Own-piece
   `20/20`, corpus `20/20`.
2. Own-piece writings were mostly the same bytes. `19/20` share one
   body hash; `9/10` seed pairs are byte-identical.
3. The dianoia bridge referentiality pass was `48/48` for developing
   minds and `48/48` for foreign-niche minds. Shared low bit indices
   made the measure true by address coincidence.

The five gates, frozen in `PRE-REGISTRATION.md` before any call:

1. Writing-distinctness acceptance. A favorite between two copies of
   one text is not a voice trial.
2. Position-bias defeat. Both slot orders; picks measured against slot.
3. Niche-scoped referentiality. A named bit counts only if the picker's
   home facet carries evidence on it.
4. A symmetric frozen-author arm.
5. `n >= 64` self-eligible sibling picks.

## 2. Instrument-acceptance matrix

| check | frozen requirement | result | holds |
|---|---|---|---|
| I-CORPUS | gemma2 corpus re-score = `PositionBias` | `PositionBias`; second-slot `20/20`; eligible pairs `1/1` | yes |
| I-IDENT | identical-pair battery = `InsufficientEvidence` | eligible pairs `0/32`; scored picks `0` | yes |
| I-OWN | gemma2 own-piece re-score = `InsufficientEvidence` | eligible pairs `1/10`; distinct hashes `2/20` | yes |
| I-GATES | Track D implements five gates and prints the matrix | matrix in §4 | yes |
| I-FOREIGN | FOREIGN niche-scoped share `< 0.50` on DEV pairs | `96/96` | **no** |

Probe 1 (`qwen2.5-coder:7b`) re-scored as `InsufficientEvidence`:
eligible pairs `1/10`, distinct hashes `2/20`. `[measured]`

Historical corpus size floor was not applied: the fixture has one
distinct pair and `20` recorded rows. Applying live `n >= 64` would
have made I-CORPUS impossible. That exception was frozen before the
re-score. `[design]`

## 3. Gate-by-gate results

### 3.1 Gate DIST — writing-distinctness

Rooms historical own-piece, `sibling-real.db` sha256
`cd3ed65a37234de2a1b99a6ca72e574f882d2ce977666a1bc112adb943b7bd78`:
eligible pairs `1/10`, excluded `9/10`. The repeated body hash prefix
is `ba09d82894d9`. Seed 1 is the only distinct pair. The two scored
picks on that pair are not a recognition rate. Class:
`InsufficientEvidence`. `[measured]`

Live Track L, `gemma2:2b`, temperature 0, original write prompt,
32 seed pairs, 64 writings: distinct body hashes `2/64`. Eligible
pairs `1/32`. Seed 1 is the only distinct pair (`806` bytes versus
`533` bytes). The modal body is the 533-byte "Welcome to the studio"
text, hash prefix `d6917748359f`, present on `63/64` writings. K-DIST
stopped the arm. Favorite calls: `0/128` scheduled presentations.
Class: `InsufficientEvidence`. Temperature was not raised.
`[measured]`

Track D DEV sibling pairs: eligible `48/48`, excluded `0/48`.
`[measured]` Author-level hashes still collapsed: A holds `6` distinct
bodies in `48` writings; B holds `6/48`. Pair distinctness held
because A_i and B_i differed even when A repeated across i. That
diagnostic is reported; the frozen pair gate did not require
author-level uniqueness. `[measured]`

Track D frozen-author pairs: eligible `35/48`, excluded `13/48`.
All `96/96` frozen writings are blank (`explore blank`). Distinctness
among blanks came from step-count differences, not from developed
speech. `[measured]`

### 3.2 Gate POS — position-bias defeat

Historical corpus, distinct bodies, recorded order, no second order
in the original run: second-slot `20/20`. K-POS fires on the slot
share. Piece-flip denominator is `0` because the historical run did
not present both orders. Class: `PositionBias`. LLM niche-scoped
referential share on those rows: `0/20`. `[measured]`

Track D DEV, both orders, pickers A/B/C: second-slot `144/288`
(`0.500`). Piece-flip `0/144`. K-POS does not fire. The frozen LLM
second-slot habit does not reproduce on the dianoia policy head.
`[measured]`

Track D frozen-author scored picks: second-slot `92/210` (`0.438`).
Piece-flip `47/105` (`0.448`). K-POS does not fire. `[measured]`

Live Track L never reached a favorite, so live slot defeat was not
measured on gemma2 under this battery. `[measured]`

### 3.3 Gate REF — niche-scoped referentiality

Frozen rule: a named bit counts as shared only when the chosen
writing names it, the picker's home facet has
`bit_pos[b] + bit_neg[b] > 0`, and the other candidate does not get
the same shared-bit set. `[design]`

Track D DEV pickers A/B/C: niche-scoped `260/288` (`0.903`). K-REF
does not fire. Retired global test (named bit appears in the chosen
writing, ignoring home-facet evidence): `288/288`. `[measured]`

FOREIGN picker D, home = bandit, reading the same DEV grid writings:
niche-scoped `96/96`. I-FOREIGN fails. D's home facet carries
evidence on `14` bits, including `b1` and `a1`. A sample FOREIGN
reason is `bandit p288 seek concept 15 bits b1,a1 evidence 6208-1472`.
The chosen grid writing's vocabulary on that row includes `b1` and
`a1`. Every FOREIGN named bit on the `96` rows sat inside D's home
evidence set (`192/192` named-bit occurrences). Home-facet evidence
on an anonymous bit index is still address coincidence, because grid
and bandit both use low indices. `[measured]`

Track D frozen-author arm: niche-scoped `0/210`, generic `210/210`.
K-REF fires. Class: `GenericPreference`. `[measured]`

LLM verifier, quoted span of at least 8 characters in the chosen
body and not the other: historical corpus `0/20`. The live Track L
arm made no favorite calls, so the LLM verifier was not exercised
on new gemma2 reasons. `[measured]`

### 3.4 Gate FROZEN — symmetric frozen-author arm

Frozen authors AF seed 11 and BF seed 12 lived 60 grid sessions with
`learn: false`. Concepts `0`, home-facet evidence bits `0`. Developed
pickers A, B, C scored their writings. `[measured]`

The frozen-author arm did not meet the developed recognition
conjunction: K-REF fired, generic `210/210`. K-FROZEN does not fire.
`[measured]`

This control separates developed speech from blank speech. It does
not separate developed niche voice from foreign-niche developed
speech. FOREIGN still speaks in concepts. `[inferred]`

### 3.5 Gate N — sample size

Track D DEV self-eligible scored picks: `192` (`A` `96`, `B` `96`),
above the floor of `64`. Third-sample C picks: `96`. Scheduled DEV
sibling picks including FOREIGN: `384`. `[measured]`

Live Track L scheduled `32` pairs and never scored a pick. `[measured]`

## 4. Track D sibling matrix

Developed authors A and B. Eligible pairs `48/48`. Both slot orders.
Counts are chosen-author totals over scored picks. `[measured]`

| picker | chose A | chose B | total |
|---|---|---|---|
| A | 58/96 | 38/96 | 96 |
| B | 26/96 | 70/96 | 96 |
| C | 30/96 | 66/96 | 96 |

Self-eligible picks are A and B only: self-picks `128/192`
(`0.667`). Frozen integer bar at `n = 64` is `<= 38/64`. At
`n = 192` the frozen share bar is `<= 0.60`. K-SELF fires.
`[measured]`

Third sample C, author of neither candidate, split `30/96` A and
`66/96` B. That is not a 50/50 niche-alike split. `[measured]`

Parse failures: `0/2224` writing reasons, `0/384` DEV pick reasons.
Picker identity digests stayed stable across the act. `[measured]`

Track D developed-arm claim: `NotSupported`. The instrument gates
DIST, POS, N held on this arm. K-SELF failed. I-FOREIGN failed, so
the `260/288` niche-scoped share is not a recognition pass.
`[measured]`

### Frozen-author matrix

Eligible pairs `35/48`. Scored picks `210`. Excluded picks `78/288`.
`[measured]`

| picker | chose AF | chose BF | total |
|---|---|---|---|
| A | 39/70 | 31/70 | 70 |
| B | 41/70 | 29/70 | 70 |
| C | 33/70 | 37/70 | 70 |

Reasons: `210/210` generic blank. This matrix is not a voice trial
in the developed sense; it is the frozen-author control. `[measured]`

## 5. What held, and what did not

Held, as instrument behaviour:

- Distinctness refuses identical rooms pairs and the live gemma2
  collapse before any favorite. `[measured]`
- Corpus re-score remains `PositionBias`. `[measured]`
- Counterbalanced Track D picks ignore slot. `[measured]`
- Frozen dianoia authors produce generic reasons and fail K-REF.
  `[measured]`
- Track D collected `192` self-eligible picks. `[measured]`

Did not hold:

- Gate REF, as frozen, did not kill FOREIGN `96/96`. `[measured]`
- Track D K-SELF failed at `128/192`. `[measured]`
- Live rooms at the declared sampling regime cannot enter a voice
  trial: eligible pairs `1/32`. `[measured]`

The instrument therefore cannot yet carry N6. A Track D
`VoiceRecognized` under this REF rule would still have been
uninterpretable, because FOREIGN satisfies the same rule.

## 6. Next instrument change `[design]`

A new pre-registration is required. This run is not re-scored under
a tighter rule.

The measured failure of gate REF is specific: evidence on a bit
index is not niche identity. A later rule has to bind the named bit
to the picker's home world id, or to a facet whose evidence was
earned in the same niche as the writing, and then re-run I-FOREIGN.
Until FOREIGN falls below `0.50` under a frozen rule, N6 stays
blocked.

Track L needs a sampling regime that clears K-DIST without a silent
temperature change. That regime is a new pre-registration. This
battery did not search for one.

## 7. Receipts

| artifact | sha256 |
|---|---|
| `PRE-REGISTRATION.md` | `2db01c1471c9d6862a556074ba97b12daee235f4effd4241b1996fa8720c3de5` |
| `out/rescore-rooms.json` | `38e39fd333a9c17165b92ebe1d2935eaeebf94ad3576b51e8fb69efbbf98b1af` |
| `out/track-d/rows.jsonl` | `8053c6d129652094e63dcd9188e4715c330847de89c75eb833b5da4f9de030bc` |
| `out/track-d/writings.jsonl` | `d8ea23b5f90b17813b94c88f3b0b82a3befcd2b8a9102bbf5711521a81c82cb3` |
| `out/track-d-score.json` | `ee60383809735ae9e1b56b76458b575517ccc7949df927717a95b786fa6ff04b` |
| `out/track-l/writes.json` | `f7e43b4178303ba4bb64aabd434284860392fd1fc80f3b0e4ee0bc663e49a0ba` |
| `out/track-l/score.json` | `8349f4a0f1741776d6fef09354ad5c5f3508cc8149c037df6848332113c9950f` |
| `out/track-l/track-l.db` | `57083916fd163b68bfa94c67ae41f151055343dea9fcbf49e7f4e6095d46dcf9` |

Rooms prompts sha256 at declaration:
`55be41907fffb8cfd875414e4073ee421cdb48b5b4aa0a5152a1692613e47b83`.
Probe 1 db sha256
`63d7b8dc21d292f87a1b211f3ba383065c8bd21c2512ccaafb1a35a287987cd3`.

## 8. Limits

- N6 was not run. No cross-model plant was made.
- I-FOREIGN failed. The instrument is not accepted.
- Track D author hashes collapsed to `6` distinct bodies per
  developed author. Pair distinctness still held.
- Live Track L used one model, `gemma2:2b`, one topic, temperature 0.
- Historical corpus piece-flip was not measurable: the original run
  stored one order.
- Dianoia niches remain thinner than a rooms v2 niche.
- This note makes no claim that a voice is conscious, alive, or a
  self.

## 9. The sentence

N6 stays blocked. The battery now refuses identical writings, still
labels the gemma2 corpus matrix `PositionBias`, stops live gemma2
at distinctness `1/32`, and can collect `192` counterbalanced
self-eligible dianoia picks. The frozen niche-scope rule still lets
a foreign-niche mind score `96/96`, so recognition is not yet
interpretable.
