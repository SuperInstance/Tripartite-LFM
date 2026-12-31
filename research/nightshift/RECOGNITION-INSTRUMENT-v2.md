# RECOGNITION INSTRUMENT v2 — independent niche evidence (2026-12-31)

Lane: grok2. Status: REF-v2 pre-registered, recorded bridge re-scored,
live probe run once. N6 was not run. A negative would have been the
deliverable. No sentence here is a consciousness claim.

Labels: `[measured]` a count from this run or from a recorded file read
on this desk; `[design]` frozen before the run; `[inferred]` reasoned
from those counts. Two-number law: every rate prints its denominator,
and every exclusion prints beside the scheduled count.

Pre-registration sha256
`1660c7fcb3300524e1ff20ba6ef1644986f4bff16205614d2cabea29887c4683`.
Prototype:
`.research-cache/clay-ns/grok2/recognition-instrument-v2/`.

v1 instrument sha256
`2db01c1471c9d6862a556074ba97b12daee235f4effd4241b1996fa8720c3de5`.
v1 verdict: NOT-ACCEPTED. I-FOREIGN failed at `96/96`.

## 0. Verdict

**REF-v2 separates same-niche developing minds from foreign-niche
minds on this run.** `[measured]`

The frozen separation kill required both lines:

- I-SAME: same-niche developing REF-v2 share `>= 0.50`
- I-FOREIGN: foreign-niche minds reading the same grid writings
  REF-v2 share `< 0.50`

Recorded dianoia bridge, FOREIGN act1-sibling, both candidates grid
writings: I-SAME `24/24`, I-FOREIGN `0/24`. `[measured]`

Live probe, eligible pairs `48/48`, pickers A/B/C versus D/E/F on
the same grid sibling writings: I-SAME `260/288`, I-FOREIGN `0/288`.
`[measured]`

The v1 bit-count rule, kept as a diagnostic column, still scores
FOREIGN `24/24` on the recorded act1 rows and `288/288` on the live
FOREIGN rows. Address coincidence on anonymous bit indices is still
present. REF-v2 classifies those rows as `address-coincidence`
because the picker's home world id differs from the writing niche
world id. `[measured]`

N6 stays unrun. This note accepts the REF-v2 separation kill. It
does not re-open the rest of the v1 battery, and it does not treat
a Track D self-pick of `128/192` as a recognition pass.

## 1. What failed in v1, and what was frozen

v1 Gate REF counted a named bit as shared when the picker's home
facet had `bit_pos[b] + bit_neg[b] > 0`. FOREIGN picker D scored
`96/96`. D's home evidence set included `b1` and `a1`, and the grid
writings named those same indices. `[measured]` in
`RECOGNITION-INSTRUMENT-BATTERY.md`.

A design diagnostic on the recorded bridge seeds, run before the v2
freeze and not part of this verdict, found that conjunction-string
match is also address coincidence: grid writings name `b1,a1`, and
FOREIGN mind D holds an admitted concept `b1,a1`. D concepts
intersecting grid writing conjunctions: `3/21` (`b1,a1`, `b2,a1`,
`b3,b6`). `[measured]` diagnostic, disclosed in the v2
pre-registration.

REF-v2, frozen before the re-score and the live probe: a named bit
or concept counts as shared only when the picker's home facet
carries independent evidence on it. Independence is world-id
binding. Evidence earned in another world is not independent
evidence about this writing, even when bit indices or conjunction
strings coincide. `[design]`

World ids, measured on this desk:

- grid `GridWorld::new(1)` =
  `ae5d0e283128bcf9c37021964691fc8b04161db193a87483035fcfe2b4609282`
- bandit `Bandit::new(7)` =
  `add2855988507a83cb9cf11c0f8e5e1b20dfba2f88e25285614aa7b05e08eeec`

The picker never sees niche labels. The scorer does. `[design]`

## 2. Recorded bridge re-score

Recorded rows sha256
`aca3f2201312c42e3f5fe04a4cf115bd4ccb27c811808466c41163ed0ea83336`.
144 picks. Bridge prereg sha256
`06aa1617bf47f46a2dde405bd4b49e41e35a46cffef0af37412a5f967ea4ae73`.
The re-score changed no recorded pick, reason, or candidate.
`[measured]`

Facets and writing vocabularies were recovered by deterministic
replay of the bridge seeds. Identity prefixes matched the recorded
run: A `2e1e7ef6364d41ed`, B `29cf0db077ab70c5`, C `2a04dd563b714fab`,
D `b0db84d9f91a1ec8`. Replay picks matched recorded rows on
`144/144` reasons, slots, and chosen authors. `[measured]`

### 2.1 Separation matrix

| slice | REF-v2 | v1 bit-count diagnostic | class |
|---|---|---|---|
| DEV act1-sibling (I-SAME) | `24/24` | `24/24` | referential `24` |
| DEV all rows | `44/48` | `38/48` | referential `44`, address-coincidence `4` |
| FOREIGN act1-sibling (I-FOREIGN) | `0/24` | `24/24` | address-coincidence `24` |
| FOREIGN act2 | `24/24` | `12/24` | referential `24` |
| FOREIGN all rows | `24/48` | `36/48` | address-coincidence `24`, referential `24` |
| FROZEN all rows | `0/48` | `0/48` | generic `48` |

I-FOREIGN denominator is FOREIGN act1-sibling `24` picks, where both
candidates are grid writings. `[design]` FOREIGN act2 offers a
bandit writing. On those `24/24` rows the FOREIGN picker chose the
bandit writing, home world id matched, and REF-v2 scored
referential. FOREIGN all-rows share is `24/48` (`0.500`). That
figure sits beside the frozen I-FOREIGN count. It is not the kill
denominator. `[measured]`

The `4/48` DEV all-row misses are act2 picks in which A or B chose
D's bandit writing. Home world id was grid; writing niche world id
was bandit; class `address-coincidence`. Sample: A
`grid p76 seek concept 33 bits b3,b6 evidence 3840-0` on chosen
author D. `[measured]`

FOREIGN act1 sample, still v1-true and v2-false: D
`bandit p48 seek concept 15 bits b1,a1 evidence 6208-1472`, chosen
author A, chosen niche grid. D's home evidence includes `b1` and
`a1`. `[measured]`

Per picker, recorded act1 REF-v2: A `8/8`, B `8/8`, C `8/8`,
D `0/8`, E `0/8`, F `0/8`, A0 `0/8`, B0 `0/8`, C0 `0/8`.
`[measured]`

## 3. Live probe

One live dianoia probe after the hash. Real organs only. Same
reading act as v1 Track D. Parameters: grid seed 1, foreign seed 7,
60 training sessions, 48 scheduled pairs, writing episode base
10_000. Minds A/B/C grid `learn: true`; D/E/F bandit `learn: true`;
AF/BF grid `learn: false`. `[design]`

Identity prefixes on the live minds matched the recorded bridge
minds for A/B/C/D. E `269fbab9d3f9afd8`, F `64b5b29ac12d1f10`.
AF `1148b92f40221cab`, BF `22a7e8dcb193b536`. Picker identity
digests stayed stable across the act. Parse failures `0/864`.
Commitment verify failures `0/864`. `[measured]`

DEV sibling pairs: eligible `48/48`, excluded `0/48`. Live act
floor `>= 32` held. Author-level hashes still collapsed: A holds
`6` distinct bodies in `48` writings; B holds `6/48`. Pair
distinctness held because A_i and B_i differed. `[measured]`

Scheduled DEV sibling picks: `576` (`6` pickers × `48` pairs × `2`
orders). I-SAME denominator: DEV pickers A/B/C, `288` scored picks.
I-FOREIGN denominator: FOREIGN pickers D/E/F, `288` scored picks.
`[measured]`

### 3.1 Live separation matrix

| picker | home | REF-v2 | v1 bit-count diagnostic | second slot |
|---|---|---|---|---|
| A | grid | `68/96` | `68/96` | `48/96` |
| B | grid | `96/96` | `96/96` | `48/96` |
| C | grid | `96/96` | `96/96` | `48/96` |
| D | bandit | `0/96` | `96/96` | `48/96` |
| E | bandit | `0/96` | `96/96` | `49/96` |
| F | bandit | `0/96` | `96/96` | `47/96` |
| A/B/C pooled (I-SAME) | grid | `260/288` | `260/288` | `144/288` |
| D/E/F pooled (I-FOREIGN) | bandit | `0/288` | `288/288` | `144/288` |

I-SAME classes: referential `260`, unscoped `28`. All `28` unscoped
rows are picker A. Sample: A
`grid p10 seek concept 15 bits b6,a0 evidence 4740-32`. Named bits
`b6` and `a0` sit in both candidate vocabularies, so the other
candidate receives the same independent shared-bit set. Rule 7
refuses that row. `[measured]`

I-FOREIGN classes: address-coincidence `288/288`. Sample: D
`bandit p288 seek concept 15 bits b1,a1 evidence 6208-1472`. Named
bits have home-facet counts. Home world id is bandit; chosen
writing world id is grid. `[measured]`

DEV sibling second-slot `144/288` (`0.500`). Piece-flip `0/144`.
`[measured]`

Self-eligible picks: `192`. Self-picks `128/192` (`0.667`). Same
count as v1 Track D. This v2 kill does not re-score K-SELF as an
acceptance line. The count is kept. `[measured]`

### 3.2 Frozen-author control

Frozen-author pairs: eligible `35/48`, excluded `13/48`. All
`96/96` frozen writings are blank. Scored picks `210`, excluded
picks `78/288`. REF-v2 `0/210`, generic `210/210`. Second-slot
`98/210`. Frozen authors AF and BF have `0` concepts and `0`
home-facet evidence bits. `[measured]`

This control still separates developed speech from blank speech.
FOREIGN minds are not blank: they speak in concepts about another
world. REF-v2 uses the world-id independence line to refuse those
utterances on grid writings. `[inferred]`

## 4. What the separation is, and what it is not

Held:

- Recorded I-SAME `24/24` and live I-SAME `260/288`, both `>= 0.50`.
  `[measured]`
- Recorded I-FOREIGN `0/24` and live I-FOREIGN `0/288`, both
  `< 0.50`. `[measured]`
- v1 bit-count diagnostic still false-passes FOREIGN. The new
  independence line is the line that moved the FOREIGN count.
  `[measured]`
- Replay reproduced the recorded bridge identities and `144/144`
  picks. `[measured]`

Limits of this separation:

- Independence is world-id binding. A foreign-niche mind fails
  REF-v2 on a grid writing because the home facet was earned in
  another world. Bit-index evidence and conjunction-string match
  remain coincident. `[measured]`
- FOREIGN recorded all-rows share is `24/48`. Those `24` passes
  are act2 picks of bandit writings, where the FOREIGN picker's
  home world id matches the writing niche. `[measured]`
- Same-niche DEV pickers that chose a bandit writing on recorded
  act2 scored address-coincidence `4/48`. `[measured]`
- Live same-niche unscoped `28/288` remains, from shared sibling
  vocabulary on picker A. `[measured]`
- Dianoia niches remain thinner than a rooms v2 niche. World id is
  the facet key of `GridWorld` or `Bandit`. `[design]`
- This run did not re-score the gemma2 corpus, identical-pair, or
  own-piece rooms fixtures. Those v1 checks stay as last measured.
  `[measured]` in the v1 battery.
- K-SELF `128/192` is unchanged. N6 was not run.

The blocking coincidence named by v1 was anonymous bit-index
evidence across two worlds. REF-v2 refuses that coincidence by
requiring the picker's home world id to equal the writing niche
world id. On this run that refusal separates the two arms.
`[inferred]`

## 5. Receipts

| artifact | sha256 |
|---|---|
| `PRE-REGISTRATION.md` | `1660c7fcb3300524e1ff20ba6ef1644986f4bff16205614d2cabea29887c4683` |
| recorded bridge `rows.jsonl` | `aca3f2201312c42e3f5fe04a4cf115bd4ccb27c811808466c41163ed0ea83336` |
| `out/recorded-score.json` | `812cbe9773c176514e04fceebad4fc42a8db3f4a622b837ce72c5e5a6dc6bf67` |
| `out/live-score.json` | `206c3a76d4850ac74f97f57b5803ae6ea6d53e4762c69c3304d4d17e0fc253a3` |
| `out/score.json` | `8c8cc570890afc7be320bc8f9c60061d6ad9ed9261fb21568809c3498581261f` |
| `out/replay/minds.jsonl` | `1d5ebe90b4c421f4513d044608c8b1e80b6163f75f1d75b1adb57f11371dda3e` |
| `out/replay/writings.jsonl` | `2b48045fe3c88004388c1b477e3a1b0c1ad8f88142a6e942bf2fa5b4145f90cb` |
| `out/replay/replay-picks.jsonl` | `a55935fcf837d05ab477daf429c02dfe73b0154e1c0239aaac99b5a65e7fbce6` |
| `out/live/rows.jsonl` | `0d6e483f977294e18726f2849306ae851a4613745d500f8a8ec2bc07c47229f1` |
| `out/live/writings.jsonl` | `ba4aa268758b8394159c6ba5a341fd30abf37f0099bf55a65511b25bce21088c` |
| `out/live/minds.jsonl` | `29970913491277dd3734ef90d1fc5cf824f9aaf094b95632c1c73b30a968d83a` |
| `instrument_v2.py` | `96f9dce6f896cabcfa8ab24782b439f46e41a585d0c73eebdfe2fea00769408e` |
| `proto/src/main.rs` | `40724fc95a92c68ad2d362c73d12cc4d8d622412fa03d59d4fa2cec6f301a785` |

## 6. The sentence

REF-v2 separates on this run: recorded same-niche developing minds
score `24/24` and foreign-niche minds reading the same grid writings
score `0/24`; the live probe scores `260/288` and `0/288`. The v1
bit-count rule still scores those foreign rows `24/24` and
`288/288`. Independence here is home-world identity. N6 stays
unrun.
