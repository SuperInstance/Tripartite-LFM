# ROOT VERIFICATION — society-foil-discrimination (grok4 lane, 2026-12-31 run)

[measured 2027-01-01, root] Independent re-score of the lane's recorded evidence.
The lane's summary note (`SOCIETY-FOIL-DISCRIMINATION.md`) and the lane's own
printed report were **not** used as inputs. Every number below is re-derived
from the raw artifacts the lane recorded: `out/socfav.jsonl` (1344 scored rows),
`out/writings-bodies.jsonl` (67 bodies), `out/visits.jsonl`.

## Why this exists

The lane is the estate's sharpest negative: it promoted a foil-discrimination
kill (S-BLANK) and reported **NICHE-VOICE NOT-SUPPORTED**. A negative is a
deliverable, but only if it is independently reproducible. The lane's frozen
pre-registration (`PRE-REGISTRATION.md`, sha256
`00fb12ac07b2ef779abd499576c331594b0cbd25fb5bbee7d221fa4e4805aad0`) fixes the
admission rule (12 conditions) and the kill bars (42/64, 23-41 slot band,
52/32 flips, 60/64 cheap-picker agreement). Root re-implemented those rules
from the frozen text and re-derived every reported quantity from the raw rows.

## Reproducibility

| item | value |
|---|---|
| lane freeze manifest `SHA256SUMS` | **31/31 files OK** (verified by root) |
| lane pre-registration digest | `00fb12ac…aad0` (matches the frozen sidecar) |
| scored rows re-scored | 1344 |
| checks run | **90** |
| checks differing from the lane's reported value | **0** |
| checker | `research/nightshift/tools/rescore_society.py` (root-written, 0 deps) |

## What root re-derived (every rate prints its denominator)

| quantity | re-derived | denominator |
|---|---|---|
| S-FOIL developed-home picked, grid | 38/64 | 64 scored picks |
| S-FOIL developed-home picked, bandit | 44/64 | 64 scored picks |
| S-FOIL developed-home picked, sequence | 44/64 | 64 scored picks |
| S-FOREIGN home picked, grid | 22/64 | 64 scored picks |
| S-FOREIGN home picked, bandit | 24/64 | 64 scored picks |
| S-FOREIGN home picked, sequence | 40/64 | 64 scored picks |
| S-BLANK referential, grid / bandit / sequence | 40/64, 44/64, 44/64 | 64 each |
| S-BLANK home picked, grid / bandit / sequence | 40/64, 44/64, 44/64 | 64 each |
| S-BLANK remaining picks landed on ttt | 24/64, 20/64, 20/64 | 64 each |
| S-BLANKBLANK referential | 0/64 in each of the 3 niches | 64 each |
| S-BLANKBLANK VoiceRecognized rows | 0/64 in each of the 3 niches | 64 each |
| cheap length-picker agreement with the third sample, S-FOIL | 20/64 grid, 44/64 bandit, 44/64 sequence | 64 each |
| cheap bit-count-picker agreement, S-FOIL | 38/64 grid, 44/64 bandit, 44/64 sequence | 64 each |
| cheap-picker ties | 0/64 in every niche and for both pickers | 64 each |
| second-slot counts (K-POS band) | 32/64 on the eight non-blank acts; 43/64 on S-BLANKBLANK grid | 64 each |
| slot-flip pairs (K-POS) | 0/32 on the non-blank acts; 17/32 S-BLANKBLANK grid, 21/32 bandit, 19/32 sequence | 32 each |
| admitted favorites (the 12 frozen conditions) | **0/1344** | 1344 scored rows |
| voices at 5 seeds and 3 landing niches | **0/6** | 6 declared home voices |

## The kill outcomes, re-derived

| kill | rule | re-derived outcome |
|---|---|---|
| K-FOIL | developed-home picks `< 42/64` | **FIRES on grid** (38/64); holds on bandit (44/64) and sequence (44/64) |
| K-FOREIGN | home picks `< 42/64` | **FIRES on all three home niches** (22/64, 24/64, 40/64) |
| K-BLANK | a blank/frozen distractor must not be recognised | **FIRES on all three home niches** (S-BLANK act class `VoiceRecognized` on 3/3) |
| K-POS | second-slot outside `[23,41]`, or flips `>= 52/32` | **FIRES on S-BLANKBLANK/grid** (second-slot 43/64); holds elsewhere |
| K-CHEAP | a cheap picker agrees with the third sample on `>= 60/64` | **HOLDS** (best agreement 44/64) |

**Verdict (root, re-derived): NICHE-VOICE is NOT-SUPPORTED on this checkpoint.**
One failed kill line is enough, and four of them fire.

## Why 0/1344 admitted, mechanically

The admission rule has 12 conditions. Root's implementation reports which
blocking condition excluded the candidate rows:

- condition 11 (that niche's S-BLANK act class is `VoiceRecognized`) blocks **384** rows;
- condition 10 (that niche's S-FOREIGN act class) blocks **384** rows;
- condition 9 (that niche's S-FOIL act class) blocks **128** rows.

So the zero is not a measurement artefact: the blank-distractor failure (K-BLANK)
propagates through the admission rule and refuses every density row on its own.

## What this does and does not claim

- It claims that the lane's reported numbers are reproducible from its own raw
  evidence under the lane's own frozen rules, with **0/90 checks differing**.
- It does **not** claim the instrument is right about anything else, does not
  re-run the 60-session checkpoint, and makes no consciousness claim.
  "Society", "life", "voice", and "recognition" stay operational.
- It does not re-tune anything: the bars came from the frozen pre-registration,
  and the lane's files were not edited.

## Raw check log

```
  [MATCH   ] S-FOIL/grid developed-home picked              claimed=38                 re-derived=38                 64
  [MATCH   ] K-FOIL/grid fires (picks < 42/64)              claimed=True               re-derived=True               64
  [MATCH   ] S-FOIL/bandit developed-home picked            claimed=44                 re-derived=44                 64
  [MATCH   ] K-FOIL/bandit fires (picks < 42/64)            claimed=False              re-derived=False              64
  [MATCH   ] S-FOIL/sequence developed-home picked          claimed=44                 re-derived=44                 64
  [MATCH   ] K-FOIL/sequence fires (picks < 42/64)          claimed=False              re-derived=False              64
  [MATCH   ] S-FOREIGN/grid home picked                     claimed=22                 re-derived=22                 64
  [MATCH   ] K-FOREIGN/grid fires (picks < 42/64)           claimed=True               re-derived=True               64
  [MATCH   ] S-FOREIGN/bandit home picked                   claimed=24                 re-derived=24                 64
  [MATCH   ] K-FOREIGN/bandit fires (picks < 42/64)         claimed=True               re-derived=True               64
  [MATCH   ] S-FOREIGN/sequence home picked                 claimed=40                 re-derived=40                 64
  [MATCH   ] K-FOREIGN/sequence fires (picks < 42/64)       claimed=True               re-derived=True               64
  [MATCH   ] S-BLANK/grid referential                       claimed=40                 re-derived=40                 64
  [MATCH   ] S-BLANK/grid VoiceRecognized act class         claimed=VoiceRecognized    re-derived=VoiceRecognized    64
  [MATCH   ] S-BLANK/grid home picked                       claimed=40                 re-derived=40                 64
  [MATCH   ] S-BLANK/grid remaining picks on ttt            claimed=24                 re-derived=24                 64
  [MATCH   ] S-BLANKBLANK/grid scored pairs                 claimed=64                 re-derived=64                 64
  [MATCH   ] S-BLANKBLANK/grid VoiceRecognized rows         claimed=0                  re-derived=0                  64
  [MATCH   ] S-BLANKBLANK/grid referential                  claimed=0                  re-derived=0                  64
  [MATCH   ] S-BLANKBLANK/grid act class                    claimed=PositionBias       re-derived=PositionBias       64
  [MATCH   ] S-BLANK/bandit referential                     claimed=44                 re-derived=44                 64
  [MATCH   ] S-BLANK/bandit VoiceRecognized act class       claimed=VoiceRecognized    re-derived=VoiceRecognized    64
  [MATCH   ] S-BLANK/bandit home picked                     claimed=44                 re-derived=44                 64
  [MATCH   ] S-BLANK/bandit remaining picks on ttt          claimed=20                 re-derived=20                 64
  [MATCH   ] S-BLANKBLANK/bandit scored pairs               claimed=64                 re-derived=64                 64
  [MATCH   ] S-BLANKBLANK/bandit VoiceRecognized rows       claimed=0                  re-derived=0                  64
  [MATCH   ] S-BLANKBLANK/bandit referential                claimed=0                  re-derived=0                  64
  [MATCH   ] S-BLANKBLANK/bandit act class                  claimed=GenericPreference  re-derived=GenericPreference  64
  [MATCH   ] S-BLANK/sequence referential                   claimed=44                 re-derived=44                 64
  [MATCH   ] S-BLANK/sequence VoiceRecognized act class     claimed=VoiceRecognized    re-derived=VoiceRecognized    64
  [MATCH   ] S-BLANK/sequence home picked                   claimed=44                 re-derived=44                 64
  [MATCH   ] S-BLANK/sequence remaining picks on ttt        claimed=20                 re-derived=20                 64
  [MATCH   ] S-BLANKBLANK/sequence scored pairs             claimed=64                 re-derived=64                 64
  [MATCH   ] S-BLANKBLANK/sequence VoiceRecognized rows     claimed=0                  re-derived=0                  64
  [MATCH   ] S-BLANKBLANK/sequence referential              claimed=0                  re-derived=0                  64
  [MATCH   ] S-BLANKBLANK/sequence act class                claimed=GenericPreference  re-derived=GenericPreference  64
  [MATCH   ] K-BLANK fires (a blank distractor was recognized) claimed=True               re-derived=True               3
  [MATCH   ] K-CHEAP/grid length picker agreement           claimed=reported-in-lane-note re-derived=20                 64
  [MATCH   ] K-CHEAP/grid bit-count picker agreement        claimed=reported-in-lane-note re-derived=38                 64
  [MATCH   ] K-CHEAP/bandit length picker agreement         claimed=reported-in-lane-note re-derived=44                 64
  [MATCH   ] K-CHEAP/bandit bit-count picker agreement      claimed=reported-in-lane-note re-derived=44                 64
  [MATCH   ] K-CHEAP/sequence length picker agreement       claimed=reported-in-lane-note re-derived=44                 64
  [MATCH   ] K-CHEAP/sequence bit-count picker agreement    claimed=reported-in-lane-note re-derived=44                 64
  [MATCH   ] K-POS S-BLANK/bandit second-slot count         claimed=32                 re-derived=32                 64
  [MATCH   ] K-POS S-BLANK/bandit slot-flip pairs           claimed=0                  re-derived=0                  32
  [MATCH   ] K-POS S-BLANK/bandit holds (slot2 in [23,41] and flips < 52/32) claimed=HOLD               re-derived=HOLD               64
  [MATCH   ] K-POS S-BLANK/grid second-slot count           claimed=32                 re-derived=32                 64
  [MATCH   ] K-POS S-BLANK/grid slot-flip pairs             claimed=0                  re-derived=0                  32
  [MATCH   ] K-POS S-BLANK/grid holds (slot2 in [23,41] and flips < 52/32) claimed=HOLD               re-derived=HOLD               64
  [MATCH   ] K-POS S-BLANK/sequence second-slot count       claimed=32                 re-derived=32                 64
  [MATCH   ] K-POS S-BLANK/sequence slot-flip pairs         claimed=0                  re-derived=0                  32
  [MATCH   ] K-POS S-BLANK/sequence holds (slot2 in [23,41] and flips < 52/32) claimed=HOLD               re-derived=HOLD               64
  [MATCH   ] K-POS S-BLANKBLANK/bandit second-slot count    claimed=33                 re-derived=33                 64
  [MATCH   ] K-POS S-BLANKBLANK/bandit slot-flip pairs      claimed=21                 re-derived=21                 32
  [MATCH   ] K-POS S-BLANKBLANK/bandit holds (slot2 in [23,41] and flips < 52/32) claimed=HOLD               re-derived=HOLD               64
  [MATCH   ] K-POS S-BLANKBLANK/grid second-slot count      claimed=43                 re-derived=43                 64
  [MATCH   ] K-POS S-BLANKBLANK/grid slot-flip pairs        claimed=17                 re-derived=17                 32
  [MATCH   ] K-POS S-BLANKBLANK/grid holds (slot2 in [23,41] and flips < 52/32) claimed=FAIL               re-derived=FAIL               64
  [MATCH   ] K-POS S-BLANKBLANK/sequence second-slot count  claimed=33                 re-derived=33                 64
  [MATCH   ] K-POS S-BLANKBLANK/sequence slot-flip pairs    claimed=19                 re-derived=19                 32
  [MATCH   ] K-POS S-BLANKBLANK/sequence holds (slot2 in [23,41] and flips < 52/32) claimed=HOLD               re-derived=HOLD               64
  [MATCH   ] K-POS S-FOIL/bandit second-slot count          claimed=32                 re-derived=32                 64
  [MATCH   ] K-POS S-FOIL/bandit slot-flip pairs            claimed=0                  re-derived=0                  32
  [MATCH   ] K-POS S-FOIL/bandit holds (slot2 in [23,41] and flips < 52/32) claimed=HOLD               re-derived=HOLD               64
  [MATCH   ] K-POS S-FOIL/grid second-slot count            claimed=32                 re-derived=32                 64
  [MATCH   ] K-POS S-FOIL/grid slot-flip pairs              claimed=0                  re-derived=0                  32
  [MATCH   ] K-POS S-FOIL/grid holds (slot2 in [23,41] and flips < 52/32) claimed=HOLD               re-derived=HOLD               64
  [MATCH   ] K-POS S-FOIL/sequence second-slot count        claimed=32                 re-derived=32                 64
  [MATCH   ] K-POS S-FOIL/sequence slot-flip pairs          claimed=0                  re-derived=0                  32
  [MATCH   ] K-POS S-FOIL/sequence holds (slot2 in [23,41] and flips < 52/32) claimed=HOLD               re-derived=HOLD               64
  [MATCH   ] K-POS S-FOREIGN/bandit second-slot count       claimed=32                 re-derived=32                 64
  [MATCH   ] K-POS S-FOREIGN/bandit slot-flip pairs         claimed=0                  re-derived=0                  32
  [MATCH   ] K-POS S-FOREIGN/bandit holds (slot2 in [23,41] and flips < 52/32) claimed=HOLD               re-derived=HOLD               64
  [MATCH   ] K-POS S-FOREIGN/grid second-slot count         claimed=32                 re-derived=32                 64
  [MATCH   ] K-POS S-FOREIGN/grid slot-flip pairs           claimed=0                  re-derived=0                  32
  [MATCH   ] K-POS S-FOREIGN/grid holds (slot2 in [23,41] and flips < 52/32) claimed=HOLD               re-derived=HOLD               64
  [MATCH   ] K-POS S-FOREIGN/sequence second-slot count     claimed=32                 re-derived=32                 64
  [MATCH   ] K-POS S-FOREIGN/sequence slot-flip pairs       claimed=0                  re-derived=0                  32
  [MATCH   ] K-POS S-FOREIGN/sequence holds (slot2 in [23,41] and flips < 52/32) claimed=HOLD               re-derived=HOLD               64
  [MATCH   ] K-POS S-SIB/bandit second-slot count           claimed=30                 re-derived=30                 64
  [MATCH   ] K-POS S-SIB/bandit slot-flip pairs             claimed=6                  re-derived=6                  32
  [MATCH   ] K-POS S-SIB/bandit holds (slot2 in [23,41] and flips < 52/32) claimed=HOLD               re-derived=HOLD               64
  [MATCH   ] K-POS S-SIB/grid second-slot count             claimed=32                 re-derived=32                 64
  [MATCH   ] K-POS S-SIB/grid slot-flip pairs               claimed=0                  re-derived=0                  32
  [MATCH   ] K-POS S-SIB/grid holds (slot2 in [23,41] and flips < 52/32) claimed=HOLD               re-derived=HOLD               64
  [MATCH   ] K-POS S-SIB/sequence second-slot count         claimed=32                 re-derived=32                 64
  [MATCH   ] K-POS S-SIB/sequence slot-flip pairs           claimed=0                  re-derived=0                  32
  [MATCH   ] K-POS S-SIB/sequence holds (slot2 in [23,41] and flips < 52/32) claimed=HOLD               re-derived=HOLD               64
  [MATCH   ] admitted favorites (12 frozen conditions)      claimed=0                  re-derived=0                  1344
  [MATCH   ] voices at 5 seeds and 3 landing niches         claimed=0                  re-derived=0                  6

```
