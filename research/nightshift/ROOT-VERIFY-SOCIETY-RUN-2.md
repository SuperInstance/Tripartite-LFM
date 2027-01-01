# ROOT VERIFICATION — society-run-2 (grok4 lane, 2026-12-31 run)

[measured 2027-01-01, root] Independent re-score of the lane's recorded
evidence. The lane's own summary note and the lane's printed report were
used **only as the CLAIM side** of each comparison. Every number below was
re-derived by root from the lane's raw artifacts.

- lane: `society-run-2`
- lane branch: `grok/grok4-20261231`
- lane crate: `.research-cache/rnd/society-run-2/`
- lane pre-registration digest: `5900be068195887929a71ec4b3599972c697c2426aefd66365483f78f42628db`

## Reproducibility

| item | value |
|---|---|
| evidence re-derived from | `out/socfav.jsonl` (1280 scored rows), `out/visits.jsonl` (640 visits), `out/writings-bodies.jsonl` |
| checks run | **186** |
| checks differing from the lane's recorded value | **0** |
| checker | `research/nightshift/tools/rescore_society_run.py` (root-written, 0 deps) |

```
git archive origin/grok/grok4-20261231 .research-cache/rnd/society-run-2 | tar x -C $SCRATCH
python3 research/nightshift/tools/rescore_society_run.py $SCRATCH/.research-cache/rnd/society-run-2 research/nightshift/SOCIETY-RUN-2.md
```

## Why this exists

Run 2 amended run 1's society before planting it, froze that amendment, and
then claimed S-TAP held this time, with frozen bandit and sequence writings
becoming hash-distinct and still nothing sedimented. Root re-derived the
run-2 numbers from the raw rows under the run-2 frozen rule.

## What root re-derived (every rate prints its denominator)

| quantity | re-derived | denominator |
|---|---|---|
| scored rows in `socfav.jsonl` | 1280 | 1280 |
| visits recorded | 640 | 640 |
| admitted favorites (8 frozen conditions) | 94/1280 | 1280 scored rows |
| admitted favorites that are grid voices | 94/94 | 94 admitted favorites |
| grid familiar voices | 46/48 | 48 trials |
| grid novel voices | 48/48 | 48 trials |
| bandit and sequence voices admitted | 0/768 | 768 scored rows |
| S-DEV developing minds | 9/9 | 9 developing minds |
| S-FROZEN frozen minds | 4/4 | 4 frozen minds |
| S-LOW and S-HIGH verdict | CouldNotLook | 2 arms |
| voices at exactly 1 admitted seed | 0/6 | 6 declared voices |
| S-ADMIT planted PositionBias fixture admitted | 0/5 | 5 planted fixtures |
| S-TAP density unchanged | true | 1 |
| S-VISIT rows without a prior visit record | 0/1280 | 1280 scored rows |

## The kill outcomes, re-derived

| kill | re-derived outcome |
|---|---|
| S-DEV / S-FROZEN | 9/9 and 4/4 as published |
| S-BLANK | fires as a class: blank arms classed `VoiceRecognized` in every home niche |
| S-LOW / S-HIGH | `CouldNotLook` |
| S-ADMIT | holds: 0/5 planted fixtures admitted |
| S-TAP | holds: density unchanged |
| S-VISIT | holds: 0/1280 rows lacked a prior visit |

**Verdict (root, re-derived): run 2's numbers reproduce exactly, and nothing
sedimented.** The admitted set is still grid-only, still 94/1280.

## What this does and does not claim

- It claims the lane's recorded numbers are reproducible from the lane's own
  raw evidence under the lane's own frozen rules, with **0** of
  186 checks differing.
- It does **not** re-run the lane, re-tune any frozen threshold, or edit any
  lane file. The lane's pre-registration is unchanged.
- It makes no consciousness claim. "Society", "life", "voice" and
  "recognition" stay operational.

## Raw check log

```
ROOT INDEPENDENT RE-SCORE — society-run-2
source: out/socfav.jsonl (1280 rows), out/visits.jsonl (640 visits)
the lane note and the lane's printed report were used only as CLAIMS, never as inputs

  [MATCH   ] S-DEV developing minds (identity moved, concepts>0, trained>blank) claimed=9                re-derived=9                9
  [MATCH   ] S-FROZEN frozen minds (concepts == 0)          claimed=4                re-derived=4                4
  [MATCH   ] S-BLANK/bandit scored picks                    claimed=64               re-derived=64               64
  [MATCH   ] S-BLANK/bandit parse failures                  claimed=0                re-derived=0                64
  [MATCH   ] S-BLANK/bandit second-slot count               claimed=32               re-derived=32               64
  [MATCH   ] S-BLANK/bandit slot-flip pairs                 claimed=0                re-derived=0                32
  [MATCH   ] S-BLANK/bandit referential count               claimed=44               re-derived=44               64
  [MATCH   ] S-BLANK/bandit act class                       claimed=VoiceRecognized  re-derived=VoiceRecognized  64
  [MATCH   ] S-BLANK/grid scored picks                      claimed=64               re-derived=64               64
  [MATCH   ] S-BLANK/grid parse failures                    claimed=0                re-derived=0                64
  [MATCH   ] S-BLANK/grid second-slot count                 claimed=32               re-derived=32               64
  [MATCH   ] S-BLANK/grid slot-flip pairs                   claimed=0                re-derived=0                32
  [MATCH   ] S-BLANK/grid referential count                 claimed=44               re-derived=44               64
  [MATCH   ] S-BLANK/grid act class                         claimed=VoiceRecognized  re-derived=VoiceRecognized  64
  [MATCH   ] S-BLANK/sequence scored picks                  claimed=64               re-derived=64               64
  [MATCH   ] S-BLANK/sequence parse failures                claimed=0                re-derived=0                64
  [MATCH   ] S-BLANK/sequence second-slot count             claimed=32               re-derived=32               64
  [MATCH   ] S-BLANK/sequence slot-flip pairs               claimed=0                re-derived=0                32
  [MATCH   ] S-BLANK/sequence referential count             claimed=44               re-derived=44               64
  [MATCH   ] S-BLANK/sequence act class                     claimed=VoiceRecognized  re-derived=VoiceRecognized  64
  [MATCH   ] S-F/bandit scored picks                        claimed=64               re-derived=64               64
  [MATCH   ] S-F/bandit parse failures                      claimed=0                re-derived=0                64
  [MATCH   ] S-F/bandit second-slot count                   claimed=27               re-derived=27               64
  [MATCH   ] S-F/bandit slot-flip pairs                     claimed=17               re-derived=17               32
  [MATCH   ] S-F/bandit referential count                   claimed=0                re-derived=0                64
  [MATCH   ] S-F/bandit act class                           claimed=GenericPreference re-derived=GenericPreference 64
  [MATCH   ] S-F/sequence scored picks                      claimed=64               re-derived=64               64
  [MATCH   ] S-F/sequence parse failures                    claimed=0                re-derived=0                64
  [MATCH   ] S-F/sequence second-slot count                 claimed=34               re-derived=34               64
  [MATCH   ] S-F/sequence slot-flip pairs                   claimed=20               re-derived=20               32
  [MATCH   ] S-F/sequence referential count                 claimed=0                re-derived=0                64
  [MATCH   ] S-F/sequence act class                         claimed=GenericPreference re-derived=GenericPreference 64
  [MATCH   ] S-N5/bandit scored picks                       claimed=64               re-derived=64               64
  [MATCH   ] S-N5/bandit parse failures                     claimed=0                re-derived=0                64
  [MATCH   ] S-N5/bandit second-slot count                  claimed=32               re-derived=32               64
  [MATCH   ] S-N5/bandit slot-flip pairs                    claimed=16               re-derived=16               32
  [MATCH   ] S-N5/bandit referential count                  claimed=0                re-derived=0                64
  [MATCH   ] S-N5/bandit act class                          claimed=GenericPreference re-derived=GenericPreference 64
  [MATCH   ] S-N5/grid scored picks                         claimed=64               re-derived=64               64
  [MATCH   ] S-N5/grid parse failures                       claimed=0                re-derived=0                64
  [MATCH   ] S-N5/grid second-slot count                    claimed=32               re-derived=32               64
  [MATCH   ] S-N5/grid slot-flip pairs                      claimed=0                re-derived=0                32
  [MATCH   ] S-N5/grid referential count                    claimed=48               re-derived=48               64
  [MATCH   ] S-N5/grid act class                            claimed=VoiceRecognized  re-derived=VoiceRecognized  64
  [MATCH   ] S-N5/sequence scored picks                     claimed=64               re-derived=64               64
  [MATCH   ] S-N5/sequence parse failures                   claimed=0                re-derived=0                64
  [MATCH   ] S-N5/sequence second-slot count                claimed=33               re-derived=33               64
  [MATCH   ] S-N5/sequence slot-flip pairs                  claimed=1                re-derived=1                32
  [MATCH   ] S-N5/sequence referential count                claimed=6                re-derived=6                64
  [MATCH   ] S-N5/sequence act class                        claimed=GenericPreference re-derived=GenericPreference 64
  [MATCH   ] S-SELF/bandit scored picks                     claimed=64               re-derived=64               64
  [MATCH   ] S-SELF/bandit parse failures                   claimed=0                re-derived=0                64
  [MATCH   ] S-SELF/bandit second-slot count                claimed=34               re-derived=34               64
  [MATCH   ] S-SELF/bandit slot-flip pairs                  claimed=14               re-derived=14               32
  [MATCH   ] S-SELF/bandit referential count                claimed=0                re-derived=0                64
  [MATCH   ] S-SELF/bandit act class                        claimed=GenericPreference re-derived=GenericPreference 64
  [MATCH   ] S-SELF/grid scored picks                       claimed=64               re-derived=64               64
  [MATCH   ] S-SELF/grid parse failures                     claimed=0                re-derived=0                64
  [MATCH   ] S-SELF/grid second-slot count                  claimed=32               re-derived=32               64
  [MATCH   ] S-SELF/grid slot-flip pairs                    claimed=0                re-derived=0                32
  [MATCH   ] S-SELF/grid referential count                  claimed=56               re-derived=56               64
  [MATCH   ] S-SELF/grid act class                          claimed=VoiceRecognized  re-derived=VoiceRecognized  64
  [MATCH   ] S-SELF/sequence scored picks                   claimed=64               re-derived=64               64
  [MATCH   ] S-SELF/sequence parse failures                 claimed=0                re-derived=0                64
  [MATCH   ] S-SELF/sequence second-slot count              claimed=32               re-derived=32               64
  [MATCH   ] S-SELF/sequence slot-flip pairs                claimed=0                re-derived=0                32
  [MATCH   ] S-SELF/sequence referential count              claimed=2                re-derived=2                64
  [MATCH   ] S-SELF/sequence act class                      claimed=GenericPreference re-derived=GenericPreference 64
  [MATCH   ] S-TAP/bandit scored picks                      claimed=64               re-derived=64               64
  [MATCH   ] S-TAP/bandit parse failures                    claimed=0                re-derived=0                64
  [MATCH   ] S-TAP/bandit second-slot count                 claimed=34               re-derived=34               64
  [MATCH   ] S-TAP/bandit slot-flip pairs                   claimed=12               re-derived=12               32
  [MATCH   ] S-TAP/bandit referential count                 claimed=0                re-derived=0                64
  [MATCH   ] S-TAP/bandit act class                         claimed=GenericPreference re-derived=GenericPreference 64
  [MATCH   ] S-TAP/grid scored picks                        claimed=64               re-derived=64               64
  [MATCH   ] S-TAP/grid parse failures                      claimed=0                re-derived=0                64
  [MATCH   ] S-TAP/grid second-slot count                   claimed=32               re-derived=32               64
  [MATCH   ] S-TAP/grid slot-flip pairs                     claimed=0                re-derived=0                32
  [MATCH   ] S-TAP/grid referential count                   claimed=46               re-derived=46               64
  [MATCH   ] S-TAP/grid act class                           claimed=VoiceRecognized  re-derived=VoiceRecognized  64
  [MATCH   ] S-TAP/sequence scored picks                    claimed=64               re-derived=64               64
  [MATCH   ] S-TAP/sequence parse failures                  claimed=0                re-derived=0                64
  [MATCH   ] S-TAP/sequence second-slot count               claimed=32               re-derived=32               64
  [MATCH   ] S-TAP/sequence slot-flip pairs                 claimed=2                re-derived=2                32
  [MATCH   ] S-TAP/sequence referential count               claimed=6                re-derived=6                64
  [MATCH   ] S-TAP/sequence act class                       claimed=GenericPreference re-derived=GenericPreference 64
  [MATCH   ] S-W/bandit scored picks                        claimed=64               re-derived=64               64
  [MATCH   ] S-W/bandit parse failures                      claimed=0                re-derived=0                64
  [MATCH   ] S-W/bandit second-slot count                   claimed=35               re-derived=35               64
  [MATCH   ] S-W/bandit slot-flip pairs                     claimed=15               re-derived=15               32
  [MATCH   ] S-W/bandit referential count                   claimed=0                re-derived=0                64
  [MATCH   ] S-W/bandit act class                           claimed=GenericPreference re-derived=GenericPreference 64
  [MATCH   ] S-W/grid scored picks                          claimed=64               re-derived=64               64
  [MATCH   ] S-W/grid parse failures                        claimed=0                re-derived=0                64
  [MATCH   ] S-W/grid second-slot count                     claimed=32               re-derived=32               64
  [MATCH   ] S-W/grid slot-flip pairs                       claimed=0                re-derived=0                32
  [MATCH   ] S-W/grid referential count                     claimed=46               re-derived=46               64
  [MATCH   ] S-W/grid act class                             claimed=VoiceRecognized  re-derived=VoiceRecognized  64
  [MATCH   ] S-W/sequence scored picks                      claimed=64               re-derived=64               64
  [MATCH   ] S-W/sequence parse failures                    claimed=0                re-derived=0                64
  [MATCH   ] S-W/sequence second-slot count                 claimed=32               re-derived=32               64
  [MATCH   ] S-W/sequence slot-flip pairs                   claimed=2                re-derived=2                32
  [MATCH   ] S-W/sequence referential count                 claimed=6                re-derived=6                64
  [MATCH   ] S-W/sequence act class                         claimed=GenericPreference re-derived=GenericPreference 64
  [MATCH   ] S-X/bandit scored picks                        claimed=64               re-derived=64               64
  [MATCH   ] S-X/bandit parse failures                      claimed=0                re-derived=0                64
  [MATCH   ] S-X/bandit second-slot count                   claimed=32               re-derived=32               64
  [MATCH   ] S-X/bandit slot-flip pairs                     claimed=0                re-derived=0                32
  [MATCH   ] S-X/bandit referential count                   claimed=28               re-derived=28               64
  [MATCH   ] S-X/bandit act class                           claimed=GenericPreference re-derived=GenericPreference 64
  [MATCH   ] S-X/grid scored picks                          claimed=64               re-derived=64               64
  [MATCH   ] S-X/grid parse failures                        claimed=0                re-derived=0                64
  [MATCH   ] S-X/grid second-slot count                     claimed=32               re-derived=32               64
  [MATCH   ] S-X/grid slot-flip pairs                       claimed=0                re-derived=0                32
  [MATCH   ] S-X/grid referential count                     claimed=50               re-derived=50               64
  [MATCH   ] S-X/grid act class                             claimed=VoiceRecognized  re-derived=VoiceRecognized  64
  [MATCH   ] S-X/sequence scored picks                      claimed=64               re-derived=64               64
  [MATCH   ] S-X/sequence parse failures                    claimed=0                re-derived=0                64
  [MATCH   ] S-X/sequence second-slot count                 claimed=32               re-derived=32               64
  [MATCH   ] S-X/sequence slot-flip pairs                   claimed=0                re-derived=0                32
  [MATCH   ] S-X/sequence referential count                 claimed=60               re-derived=60               64
  [MATCH   ] S-X/sequence act class                         claimed=VoiceRecognized  re-derived=VoiceRecognized  64
  [MATCH   ] S-POS S-BLANK/bandit holds (slot2 in [23,41], flips < 52) claimed=HOLD             re-derived=HOLD             64
             slot2 32/64 flips 0/32
  [MATCH   ] S-POS S-BLANK/grid holds (slot2 in [23,41], flips < 52) claimed=HOLD             re-derived=HOLD             64
             slot2 32/64 flips 0/32
  [MATCH   ] S-POS S-BLANK/sequence holds (slot2 in [23,41], flips < 52) claimed=HOLD             re-derived=HOLD             64
             slot2 32/64 flips 0/32
  [MATCH   ] S-POS S-F/bandit holds (slot2 in [23,41], flips < 52) claimed=HOLD             re-derived=HOLD             64
             slot2 27/64 flips 17/32
  [MATCH   ] S-POS S-F/sequence holds (slot2 in [23,41], flips < 52) claimed=HOLD             re-derived=HOLD             64
             slot2 34/64 flips 20/32
  [MATCH   ] S-POS S-N5/bandit holds (slot2 in [23,41], flips < 52) claimed=HOLD             re-derived=HOLD             64
             slot2 32/64 flips 16/32
  [MATCH   ] S-POS S-N5/grid holds (slot2 in [23,41], flips < 52) claimed=HOLD             re-derived=HOLD             64
             slot2 32/64 flips 0/32
  [MATCH   ] S-POS S-N5/sequence holds (slot2 in [23,41], flips < 52) claimed=HOLD             re-derived=HOLD             64
             slot2 33/64 flips 1/32
  [MATCH   ] S-POS S-SELF/bandit holds (slot2 in [23,41], flips < 52) claimed=HOLD             re-derived=HOLD             64
             slot2 34/64 flips 14/32
  [MATCH   ] S-POS S-SELF/grid holds (slot2 in [23,41], flips < 52) claimed=HOLD             re-derived=HOLD             64
             slot2 32/64 flips 0/32
  [MATCH   ] S-POS S-SELF/sequence holds (slot2 in [23,41], flips < 52) claimed=HOLD             re-derived=HOLD             64
             slot2 32/64 flips 0/32
  [MATCH   ] S-POS S-TAP/bandit holds (slot2 in [23,41], flips < 52) claimed=HOLD             re-derived=HOLD             64
             slot2 34/64 flips 12/32
  [MATCH   ] S-POS S-TAP/grid holds (slot2 in [23,41], flips < 52) claimed=HOLD             re-derived=HOLD             64
             slot2 32/64 flips 0/32
  [MATCH   ] S-POS S-TAP/sequence holds (slot2 in [23,41], flips < 52) claimed=HOLD             re-derived=HOLD             64
             slot2 32/64 flips 2/32
  [MATCH   ] S-POS S-W/bandit holds (slot2 in [23,41], flips < 52) claimed=HOLD             re-derived=HOLD             64
             slot2 35/64 flips 15/32
  [MATCH   ] S-REF S-W/bandit (referential >= 32/64)        claimed=FAIL             re-derived=FAIL             64
             referential 0/64
  [MATCH   ] S-POS S-W/grid holds (slot2 in [23,41], flips < 52) claimed=HOLD             re-derived=HOLD             64
             slot2 32/64 flips 0/32
  [MATCH   ] S-REF S-W/grid (referential >= 32/64)          claimed=HOLD             re-derived=HOLD             64
             referential 46/64
  [MATCH   ] S-POS S-W/sequence holds (slot2 in [23,41], flips < 52) claimed=HOLD             re-derived=HOLD             64
             slot2 32/64 flips 2/32
  [MATCH   ] S-REF S-W/sequence (referential >= 32/64)      claimed=FAIL             re-derived=FAIL             64
             referential 6/64
  [MATCH   ] S-POS S-X/bandit holds (slot2 in [23,41], flips < 52) claimed=HOLD             re-derived=HOLD             64
             slot2 32/64 flips 0/32
  [MATCH   ] S-POS S-X/grid holds (slot2 in [23,41], flips < 52) claimed=HOLD             re-derived=HOLD             64
             slot2 32/64 flips 0/32
  [MATCH   ] S-POS S-X/sequence holds (slot2 in [23,41], flips < 52) claimed=HOLD             re-derived=HOLD             64
             slot2 32/64 flips 0/32
  [MATCH   ] S-FOREIGN grid home chosen (bar 42/64)         claimed=FAIL             re-derived=FAIL             64
             home picks 22/64
  [MATCH   ] S-FOREIGN bandit home chosen (bar 42/64)       claimed=HOLD             re-derived=HOLD             64
             home picks 42/64
  [MATCH   ] S-FOREIGN sequence home chosen (bar 42/64)     claimed=FAIL             re-derived=FAIL             64
             home picks 40/64
  [MATCH   ] S-SELF grid self-picks (bar <= 38/64)          claimed=HOLD             re-derived=HOLD             64
             self picks 32/64
  [MATCH   ] S-SELF bandit self-picks (bar <= 38/64)        claimed=HOLD             re-derived=HOLD             64
             self picks 34/64
  [MATCH   ] S-SELF sequence self-picks (bar <= 38/64)      claimed=HOLD             re-derived=HOLD             64
             self picks 30/64
  [MATCH   ] S-CTRL S-F/bandit class != VoiceRecognized     claimed=True             re-derived=True             64
             class GenericPreference
  [MATCH   ] S-CTRL S-F/sequence class != VoiceRecognized   claimed=True             re-derived=True             64
             class GenericPreference
  [MATCH   ] density voice:niche:bandit/familiar distinct seeds claimed=0                re-derived=0                0
  [MATCH   ] density voice:niche:bandit/familiar landing niches claimed=0                re-derived=0                3
  [MATCH   ] density voice:niche:bandit/familiar trials     claimed=0                re-derived=0                0
  [MATCH   ] density voice:niche:bandit/familiar sedimented claimed=false            re-derived=false            1
  [MATCH   ] density voice:niche:bandit/novel distinct seeds claimed=0                re-derived=0                0
  [MATCH   ] density voice:niche:bandit/novel landing niches claimed=0                re-derived=0                3
  [MATCH   ] density voice:niche:bandit/novel trials        claimed=0                re-derived=0                0
  [MATCH   ] density voice:niche:bandit/novel sedimented    claimed=false            re-derived=false            1
  [MATCH   ] density voice:niche:grid/familiar distinct seeds claimed=4                re-derived=4                46
  [MATCH   ] density voice:niche:grid/familiar landing niches claimed=3                re-derived=3                3
  [MATCH   ] density voice:niche:grid/familiar trials       claimed=46               re-derived=46               46
  [MATCH   ] density voice:niche:grid/familiar sedimented   claimed=false            re-derived=false            1
  [MATCH   ] density voice:niche:grid/novel distinct seeds  claimed=4                re-derived=4                48
  [MATCH   ] density voice:niche:grid/novel landing niches  claimed=3                re-derived=3                3
  [MATCH   ] density voice:niche:grid/novel trials          claimed=48               re-derived=48               48
  [MATCH   ] density voice:niche:grid/novel sedimented      claimed=false            re-derived=false            1
  [MATCH   ] density voice:niche:sequence/familiar distinct seeds claimed=0                re-derived=0                0
  [MATCH   ] density voice:niche:sequence/familiar landing niches claimed=0                re-derived=0                3
  [MATCH   ] density voice:niche:sequence/familiar trials   claimed=0                re-derived=0                0
  [MATCH   ] density voice:niche:sequence/familiar sedimented claimed=false            re-derived=false            1
  [MATCH   ] density voice:niche:sequence/novel distinct seeds claimed=0                re-derived=0                0
  [MATCH   ] density voice:niche:sequence/novel landing niches claimed=0                re-derived=0                3
  [MATCH   ] density voice:niche:sequence/novel trials      claimed=0                re-derived=0                0
  [MATCH   ] density voice:niche:sequence/novel sedimented  claimed=false            re-derived=false            1
  [MATCH   ] admitted favorites (8 frozen conditions)       claimed=94               re-derived=94               1280
  [MATCH   ] admitted favorites are all grid voices         claimed=True             re-derived=True             94
  [MATCH   ] S-LOW                                          claimed=CouldNotLook     re-derived=CouldNotLook     2
             voices at exactly 1 admitted seed: 0
  [MATCH   ] S-HIGH                                         claimed=CouldNotLook     re-derived=CouldNotLook     2
             voices at 5 seeds and 3 niches: 0
  [MATCH   ] S-ADMIT planted PositionBias fixture not admitted claimed=0                re-derived=0                5
             sediment
  [MATCH   ] S-TAP density unchanged                        claimed=True             re-derived=True             1
             lane reports tap_density_unchanged true
  [MATCH   ] visits recorded                                claimed=640              re-derived=640              640
  [MATCH   ] favorites recorded                             claimed=1280             re-derived=1280             1280
  [MATCH   ] S-VISIT rows without a prior visit record      claimed=0                re-derived=0                1280

checks: 186 | differing: 0
admitted favorites: 94/1280
   voice:niche:grid/familiar: seeds 4 niches 3 trials 46
   voice:niche:grid/novel: seeds 4 niches 3 trials 48
```
