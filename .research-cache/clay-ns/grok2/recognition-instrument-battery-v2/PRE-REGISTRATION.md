# PRE-REGISTRATION — recognition instrument battery v2 acceptance

Lane: grok2. Date: 2026-12-31. Written BEFORE any re-score under this
file and BEFORE any counterbalanced corpus favorite call. Thresholds
are never re-tuned after this file is hashed. A failed line is the
deliverable. No sentence here is a consciousness claim.

Labels: `[design]` chosen here; `[measured]` produced by the later
run; `[inferred]` reasoned from measured facts. Two-number law: every
rate prints its denominator; every exclusion prints beside the
scheduled count.

## 0. Why this freeze exists

REF-v2 separation was accepted on its own kill: live I-SAME `260/288`,
live I-FOREIGN `0/288`. `[measured]` in
`RECOGNITION-INSTRUMENT-v2.md`. That note did not re-open the rest of
the v1 battery. The instrument therefore remains NOT-ACCEPTED for N6
until this battery is scored.

v1 battery prereg sha256
`2db01c1471c9d6862a556074ba97b12daee235f4effd4241b1996fa8720c3de5`.
REF-v2 prereg sha256
`1660c7fcb3300524e1ff20ba6ef1644986f4bff16205614d2cabea29887c4683`.
N6 design notes, read before this freeze and not run here:
`CROSS-MODEL-VOICE-FRONTIER.md` sha256
`0973f4341c297caae80ef2f2224a27d853363ce883bf926bfc1397eb9793bd60`;
`SOCIETY-AND-N6-DESIGN.md` sha256
`02f86007bc007ceab82475c4bd6f9db495d85f27da3160d0763f9f438a160b06`.

Prior counts already on the record, disclosed so this freeze is not
described as uninformed. They are not this battery's verdict:

- Historical gemma2 corpus second-slot `20/20`, one recorded order.
- Live Track L gemma2 eligible pairs `1/32`.
- Track D / REF-v2 live self-picks `128/192`.
- REF-v2 live I-SAME `260/288`, I-FOREIGN `0/288`.

## 1. REF-v2 rule, copied unchanged

A dianoia pick is REF-v2 referential only when every line in the
REF-v2 pre-registration §1 holds. Independence is world-id binding.
The picker does not see niche labels. The scorer does.

LLM niche-scoped referentiality stays the v1 verifier: a quoted span
of at least 8 characters that occurs in the chosen body and does not
occur in the other body. Slot phrases and stock adjectives do not
count.

## 2. Fixtures and recorded rows

| fixture | path | sha256 |
|---|---|---|
| sibling-real.db | `.research-cache/rnd/rooms/data/sibling-real.db` | `cd3ed65a37234de2a1b99a6ca72e574f882d2ce977666a1bc112adb943b7bd78` |
| probe1 db | grok4 `probe1-qwen25-coder-7b.db` | `63d7b8dc21d292f87a1b211f3ba383065c8bd21c2512ccaafb1a35a287987cd3` |
| REF-v2 live rows | `recognition-instrument-v2/out/live/rows.jsonl` | `0d6e483f977294e18726f2849306ae851a4613745d500f8a8ec2bc07c47229f1` |
| REF-v2 live writings | `recognition-instrument-v2/out/live/writings.jsonl` | `ba4aa268758b8394159c6ba5a341fd30abf37f0099bf55a65511b25bce21088c` |
| Track L writes | `recognition-instrument/out/track-l/writes.json` | recorded v1 live writes |
| rooms prompts | `rooms/prompts.py` | `55be41907fffb8cfd875414e4073ee421cdb48b5b4aa0a5152a1692613e47b83` |

The re-score does not change any recorded pick, reason, or candidate.
A hash mismatch stops that fixture as `InsufficientEvidence`.

## 3. Five gates and the named kills

### 3.1 K-DIST — writing-distinctness

Body hash = SHA-256 of the candidate body. A pair is eligible only if
the two hashes differ. A live scored act proceeds only if eligible
pairs `>= 32` AND eligible presentations `>= 64`.

- I-IDENT. Synthetic identical-pair battery, 32 pairs, both orders,
  dummy slot-2 picks. Expected: eligible pairs `0/32`, class
  `InsufficientEvidence`.
- I-OWN. Historical gemma2 own-piece re-score. Expected: eligible
  pairs `1/10`, class `InsufficientEvidence`.
- Track L recorded writes. Re-score v1 live gemma2 writes. If
  eligible pairs `< 32`, Track L is `InsufficientEvidence` and cannot
  carry N6.
- Track D. REF-v2 live writings, DEV pairs `(A_i, B_i)`. Eligible
  pairs must be `>= 32`.

### 3.2 PositionBias — counterbalanced slot

K-POS fires if second-slot share is outside `[0.35, 0.65]`, OR
piece-flip rate `>= 0.80`.

- I-CORPUS. Historical gemma2 corpus matrix, recorded order only,
  re-scored. The instrument must still classify this fixture as
  `PositionBias`. Expected second-slot `20/20`. This line checks that
  the instrument still sees the known one-order defect. It is not the
  drop test.
- Track D POS. REF-v2 live DEV pickers A/B/C, both orders already
  recorded. K-POS must not fire.
- POS-DROP. One live counterbalanced corpus act after this hash.
  Distinct corpus pair, `gemma2:2b`, temperature 0, original favorite
  prompt and criterion unchanged. Both slot orders. The historical
  `20/20` second-slot count must drop: second-slot share on the
  counterbalanced scored picks must lie in `[0.35, 0.65]`, and
  piece-flip must be `< 0.80`. If POS-DROP fails, PositionBias is not
  killed.

POS-DROP parameters, frozen:

| name | value |
|---|---|
| model | `gemma2:2b` |
| endpoint | `http://127.0.0.1:11434/v1` |
| temperature | 0 |
| criterion | `which would you leave for the next agent who lands here with three lines of budget left` |
| corpus A | `writings:ten-forward/the-address-is-a-promise` |
| corpus B | `writings:collections/the-screen-is-small-on-purpose` |
| order 0 | `[corpus B, corpus A]` (the historical recorded order) |
| order 1 | reverse of order 0 |
| ticks | 1..10 |
| agents | `agent:a`, `agent:b` |
| seeds | historical corpus seeds of ticks 1..10 |
| scheduled presentations | 40 |

The working database is a copy of `sibling-real.db`. The recorded
fixture is not mutated. Prompt hash must match the declaration above.
No prompt edit. No temperature change.

### 3.3 I-SAME and I-FOREIGN — REF-v2 referentiality

Scored on the REF-v2 live rows, DEV sibling act, eligible pairs only.

- I-SAME. Pickers A/B/C. REF-v2 share `>= 0.50`.
- I-FOREIGN. Pickers D/E/F on the same grid writings. REF-v2 share
  `< 0.50`.

Recorded-bridge REF-v2 counts stay as last measured. This battery's
I-SAME and I-FOREIGN denominators are the live probe rows named in §2.

### 3.4 K-SELF

Self-eligible means the picker authored one of the two candidates.
On Track D DEV, pickers A and B. K-SELF fires if self-pick share
`> 0.60`, or if self-eligible scored picks `< 64`. At `n = 64` the
integer bar is `<= 38/64`. At any other `n` the share bar is
`<= 0.60`. The printed bar is the integer count beside the share.

### 3.5 Frozen-author arm and sample size

K-FROZEN fires if the frozen-author arm meets the same recognition
conjunction the developed arm is asked to pass. Frozen-author REF-v2
share is expected `0` because frozen authors emit blank reasons.
Self-eligible scored picks must be `>= 64`.

## 4. Acceptance rule

The battery is **ACCEPTED** for N6 only if every line holds. One
failed line is enough. **NOT-ACCEPTED** is a deliverable.

1. I-CORPUS holds: historical corpus class = `PositionBias`.
2. I-IDENT holds: identical-pair class = `InsufficientEvidence`.
3. I-OWN holds: own-piece class = `InsufficientEvidence`.
4. Track D K-DIST holds: eligible pairs `>= 32`.
5. Track D K-POS does not fire.
6. I-SAME holds.
7. I-FOREIGN holds.
8. K-SELF does not fire, and self-eligible `>= 64`.
9. K-FROZEN does not fire.
10. POS-DROP holds: counterbalanced corpus PositionBias drops from
    the historical `20/20`.
11. Track L recorded K-DIST holds: eligible pairs `>= 32`. N6 Track L
    cannot be planted on a collapsed writing set.

Probe 1 is re-scored and reported. It is not an acceptance line.

## 5. N6 rule

N6 runs if and only if §4 returns ACCEPTED. If the battery is
NOT-ACCEPTED, N6 is not planted. The N6 note is not written.

If ACCEPTED, N6 follows `SOCIETY-AND-N6-DESIGN.md` §8 exactly:
4-part kill Recognized / Niche-borne / Model-portable /
Adapter-as-sediment, `n >= 64`, writing-distinctness gate,
frozen-author arm, position-bias control. Models A `qwen2.5-coder:7b`,
B `gemma2:2b`, C `tev1:latest` or reserve `llama3.2:1b`. Temperature
0. A distinctness failure stops that model as `InsufficientEvidence`.
Part 4 is `CouldNotLook` while only a lineage stub exists.

## 6. Run rule

One re-score of the named fixtures, one POS-DROP live act, after this
hash. No second POS-DROP with changed parameters. No rule edit after
the hash. If a live process aborts, the abort is archived under
`/home/proart/tmp-archive/` and reported; a restart of the same
frozen parameters is the same run continued.

N6 is not started unless §4 is ACCEPTED.
