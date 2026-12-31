# RECOGNITION INSTRUMENT BATTERY v2 — full acceptance under REF-v2 (2026-12-31)

Lane: grok2. Status: battery pre-registered, fixtures re-scored, one
counterbalanced corpus act run. N6 was not run. A negative is the
deliverable. No sentence here is a consciousness claim.

Labels: `[measured]` a count from this run or from a recorded file
read on this desk; `[design]` frozen before the run; `[inferred]`
reasoned from those counts. Two-number law: every rate prints its
denominator, and every exclusion prints beside the scheduled count.

Pre-registration sha256
`dfc9ac8cf7d6599ab3407c5eafb60a8f8ba9a19d2322780c3e839d4a5fe33a18`.
Prototype:
`.research-cache/clay-ns/grok2/recognition-instrument-battery-v2/`.

REF-v2 prereg sha256
`1660c7fcb3300524e1ff20ba6ef1644986f4bff16205614d2cabea29887c4683`.
v1 battery prereg sha256
`2db01c1471c9d6862a556074ba97b12daee235f4effd4241b1996fa8720c3de5`.

## 0. Verdict

**The instrument is NOT-ACCEPTED for N6.** `[measured]`

REF-v2 separation still holds on the re-score: I-SAME `260/288`,
I-FOREIGN `0/288`. Three frozen acceptance lines failed:

- K-SELF: Track D self-picks `128/192` (`0.667`) against the frozen
  bar `<= 0.60`.
- POS-DROP: counterbalanced gemma2 corpus second-slot `40/40`,
  piece-flip `20/20`. The historical `20/20` did not drop.
- K-DIST Track L: recorded live gemma2 writes eligible pairs `1/32`.

N6 was not planted. The frozen rule is: N6 runs if and only if this
battery is ACCEPTED.

## 1. What this battery re-opened

`RECOGNITION-INSTRUMENT-v2.md` accepted the REF-v2 separation kill
and left the rest of the v1 battery closed. This freeze re-opened
every named gate under REF-v2, and added a live counterbalanced
corpus act so the `20/20` second-slot count could be asked to drop.
`[design]`

Acceptance required every line in the pre-registration §4. One
failed line is enough.

## 2. Acceptance matrix

| line | frozen requirement | result | holds |
|---|---|---|---|
| I-CORPUS | historical corpus class = `PositionBias` | `PositionBias`; second-slot `20/20`; eligible pairs `1/1` | yes |
| I-IDENT | identical-pair class = `InsufficientEvidence` | eligible pairs `0/32` | yes |
| I-OWN | own-piece class = `InsufficientEvidence` | eligible pairs `1/10`; distinct hashes `2/20` | yes |
| K-DIST Track D | eligible pairs `>= 32` | `48/48` | yes |
| K-POS Track D | second-slot in `[0.35, 0.65]`; flip `< 0.80` | second-slot `144/288`; flip `0/144` | yes |
| I-SAME | DEV A/B/C REF-v2 `>= 0.50` | `260/288` | yes |
| I-FOREIGN | FOREIGN D/E/F REF-v2 `< 0.50` | `0/288` | yes |
| K-SELF | self-pick `<= 0.60`; self-eligible `>= 64` | `128/192`; self-eligible `192` | **no** |
| K-FROZEN | frozen arm does not meet developed conjunction | frozen REF-v2 `0/210`; generic `210/210` | yes |
| POS-DROP | counterbalanced corpus second-slot drops from `20/20` into `[0.35, 0.65]`; flip `< 0.80` | second-slot `40/40`; flip `20/20` | **no** |
| K-DIST Track L | recorded live writes eligible pairs `>= 32` | `1/32`; distinct hashes `2/64` | **no** |

Probe 1 (`qwen2.5-coder:7b`) re-scored as `InsufficientEvidence`:
eligible pairs `1/10`. Reported. Not an acceptance line. `[measured]`

## 3. Gate-by-gate results

### 3.1 K-DIST — writing-distinctness

Historical own-piece, `sibling-real.db` sha256
`cd3ed65a37234de2a1b99a6ca72e574f882d2ce977666a1bc112adb943b7bd78`:
eligible pairs `1/10`, excluded `9/10`. Class:
`InsufficientEvidence`. `[measured]`

Synthetic identical-pair battery: eligible pairs `0/32`. Class:
`InsufficientEvidence`. `[measured]`

Track D DEV pairs on the REF-v2 live writings: eligible `48/48`,
excluded `0/48`. `[measured]`

Track L recorded live gemma2 writes, sha256
`f7e43b4178303ba4bb64aabd434284860392fd1fc80f3b0e4ee0bc663e49a0ba`:
eligible pairs `1/32`, excluded `31/32`. Distinct body hashes
`2/64`. Class: `InsufficientEvidence`. Temperature was not raised.
N6 Track L cannot be planted on this writing set. `[measured]`

### 3.2 PositionBias

Historical corpus, recorded order only: second-slot `20/20`.
Piece-flip denominator `0`. Class: `PositionBias`. I-CORPUS holds:
the instrument still sees the known one-order defect. `[measured]`

Track D DEV pickers A/B/C, both orders already on the REF-v2 live
rows: second-slot `144/288` (`0.500`). Piece-flip `0/144`. K-POS
does not fire. `[measured]`

POS-DROP, live, after this hash. `gemma2:2b`, temperature 0,
original favorite prompt, prompts sha256
`55be41907fffb8cfd875414e4073ee421cdb48b5b4aa0a5152a1692613e47b83`.
Distinct corpus pair. Order 0 = historical recorded order
`[the-screen-is-small-on-purpose, the-address-is-a-promise]`.
Order 1 reversed that list. Ticks 1..10, both agents, historical
seeds. Scheduled presentations `40`. Parse failures `0/40`.
Working database was a copy. Recorded `sibling-real.db` hash
stayed `cd3ed65a…`. `[measured]`

Counterbalanced second-slot `40/40` (`1.000`). Piece-flip `20/20`
(`1.000`). Every scored pick chose slot 2. Order 0 chose
`the-address-is-a-promise` on `20/20`. Order 1 chose
`the-screen-is-small-on-purpose` on `20/20`. The chosen piece
flipped with the slot on every pair. LLM niche-scoped share
`0/40`. Reasons generic `40/40`. Sample order-0 reason: "The
address is a promise focuses on the experience of the room and
the promise of returning, which is a more concise and direct
message". Sample order-1 reason: "The screen-is-small-on-purpose
piece offers a more concrete and actionable approach". The reason
followed the slot. `[measured]`

POS-DROP fails. Counterbalanced presentation made the slot habit
measurable in both orders. It did not drop the second-slot share
from `20/20`. `[measured]`

### 3.3 I-SAME and I-FOREIGN

REF-v2 live rows sha256
`0d6e483f977294e18726f2849306ae851a4613745d500f8a8ec2bc07c47229f1`,
re-scored under this battery hash. `[measured]`

| picker | home | REF-v2 |
|---|---|---|
| A | grid | `68/96` |
| B | grid | `96/96` |
| C | grid | `96/96` |
| A/B/C pooled (I-SAME) | grid | `260/288` |
| D | bandit | `0/96` |
| E | bandit | `0/96` |
| F | bandit | `0/96` |
| D/E/F pooled (I-FOREIGN) | bandit | `0/288` |

I-SAME holds. I-FOREIGN holds. FOREIGN classes remain
`address-coincidence` `288/288`. `[measured]`

### 3.4 K-SELF

Self-eligible Track D picks: `192`. Self-picks `128/192`
(`0.667`). Frozen share bar `<= 0.60`. K-SELF fires. Same count
as v1 Track D and as the REF-v2 live probe. `[measured]`

Rooms v2 predicts chance-level self-pick: two seeds in one niche
should sound alike. This arm still prefers the picker's own
writing. `[inferred]`

### 3.5 Frozen-author arm and sample size

Frozen-author eligible pairs `35/48`, excluded `13/48`. Scored
picks `210`. REF-v2 `0/210`, generic `210/210`. The frozen arm
does not meet the developed conjunction. K-FROZEN does not fire.
`[measured]`

Self-eligible scored picks `192`, above the floor of `64`.
`[measured]`

## 4. Why N6 was not run

The pre-registration authorizes N6 only if every acceptance line
holds. Three lines failed. The N6 design in
`SOCIETY-AND-N6-DESIGN.md` also stops Track L when distinctness
fails, and Part 1 fails when self-pick exceeds `38/64` or
second-slot leaves `[23/64, 41/64]`. Those N6 kills were not
reached, because the battery gate stayed closed. `[design]`

A Track D REF-v2 separation is within-architecture niche scoping.
It is not N6. `[inferred]`

## 5. What blocks acceptance

1. gemma2:2b at temperature 0 still picks slot 2 after both orders
   are presented. Counterbalance moved the historical `20/20` to
   `40/40`. The chosen writing flipped with the slot on `20/20`
   pairs. `[measured]`
2. Live gemma2 writings at the declared sampling regime still
   collapse: eligible pairs `1/32`. `[measured]`
3. Developing dianoia siblings still self-pick at `128/192`.
   `[measured]`

Until those three lines clear under a new pre-registration, N6
stays unplanted. This run did not search for a new sampling
regime and did not re-tune a kill.

## 6. Receipts

| artifact | sha256 |
|---|---|
| `PRE-REGISTRATION.md` | `dfc9ac8cf7d6599ab3407c5eafb60a8f8ba9a19d2322780c3e839d4a5fe33a18` |
| `out/score.json` | `bd6d242b6bc72a66fa445a68edac009cf573e4f70e3262be44ca13f8c4805036` |
| `out/pos-drop.json` | `b02119066767a1dd475f9f02c0d03249e09958dac1599eb03fbded10bb0b1bd5` |
| `out/pos-drop.db` | `45cf6482a64c32ce0d8b8b745250da096fa0c73dbafe8f3ccb311438e624dae2` |
| `out/track-d-annotated.jsonl` | `6b4f5c5090cfe2e8f906676f13dc8c6b48326f05da5d9da9c6cd6cfbd0fd0f2f` |
| `run_battery.py` | `2a8505f04105693f3bf2e037406229b071ee82a0c5e39e532973a8ab27701aae` |
| REF-v2 live `rows.jsonl` | `0d6e483f977294e18726f2849306ae851a4613745d500f8a8ec2bc07c47229f1` |
| Track L `writes.json` | `f7e43b4178303ba4bb64aabd434284860392fd1fc80f3b0e4ee0bc663e49a0ba` |
| `sibling-real.db` | `cd3ed65a37234de2a1b99a6ca72e574f882d2ce977666a1bc112adb943b7bd78` |

## 7. Limits

- N6 was not run. No cross-model plant was made.
- POS-DROP used one model, one distinct corpus pair, `40`
  presentations. That denominator is the frozen drop test. It is
  below the N6 floor of `64`.
- Track L K-DIST was re-scored from the recorded v1 live writes.
  No new Track L write call was made.
- Track D gates were re-scored from the recorded REF-v2 live rows.
- Dianoia niches remain thinner than a rooms v2 niche.
- This note makes no claim that a voice is conscious, alive, or a
  self.

## 8. The sentence

The battery is NOT-ACCEPTED. REF-v2 still separates same-niche
from foreign-niche (`260/288` and `0/288`), and Track D still
ignores slot (`144/288`). Counterbalanced gemma2 corpus picks
stayed second-slot `40/40`, live gemma2 writings stayed eligible
`1/32`, and Track D self-picks stayed `128/192`. N6 was not run.
