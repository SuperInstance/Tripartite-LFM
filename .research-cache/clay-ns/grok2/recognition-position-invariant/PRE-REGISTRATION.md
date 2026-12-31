# PRE-REGISTRATION — position-invariant single-stimulus recognition probe

Lane: grok2. Date: 2026-12-31. Written BEFORE any live accept/reject call
under this file, BEFORE any re-score under this hash, and BEFORE any N6
call. Thresholds are never re-tuned after this file is hashed. A failed
line is the deliverable. No sentence here is a consciousness claim.

Labels: `[design]` chosen here; `[measured]` produced by the later run;
`[inferred]` reasoned from measured facts. Two-number law: every rate
prints its denominator; every exclusion prints beside the scheduled
count.

## 0. Why this freeze exists

Battery v2 is NOT-ACCEPTED. `[measured]` in
`RECOGNITION-INSTRUMENT-BATTERY-v2.md`.

- POS-DROP: counterbalanced gemma2 corpus second-slot `40/40`,
  piece-flip `20/20`.
- K-SELF: Track D self-picks `128/192`.
- K-DIST Track L: recorded live gemma2 writes eligible pairs `1/32`.
- REF-v2 separation still holds: I-SAME `260/288`, I-FOREIGN `0/288`.

The 2-alternative forced-choice favorite has a second slot. On
`gemma2:2b` at temperature 0 that slot decided the pick. This freeze
replaces 2AFC with a single-stimulus accept/reject probe. There is no
second candidate and no second slot. The residual ordered channel is
the order of the two response labels. That order is counterbalanced.

Battery v2 prereg sha256
`dfc9ac8cf7d6599ab3407c5eafb60a8f8ba9a19d2322780c3e839d4a5fe33a18`.
REF-v2 prereg sha256
`1660c7fcb3300524e1ff20ba6ef1644986f4bff16205614d2cabea29887c4683`.
v1 battery prereg sha256
`2db01c1471c9d6862a556074ba97b12daee235f4effd4241b1996fa8720c3de5`.
N6 design notes, read before this freeze and not run here:
`CROSS-MODEL-VOICE-FRONTIER.md` sha256
`0973f4341c297caae80ef2f2224a27d853363ce883bf926bfc1397eb9793bd60`;
`SOCIETY-AND-N6-DESIGN.md` sha256
`02f86007bc007ceab82475c4bd6f9db495d85f27da3160d0763f9f438a160b06`.

Prior counts already on the record, disclosed so this freeze is not
described as uninformed. They are not this probe's live verdict:

- Historical gemma2 corpus second-slot `20/20`, one recorded order.
- Battery v2 POS-DROP second-slot `40/40`, piece-flip `20/20`.
- Live Track L gemma2 eligible pairs `1/32`.
- Track D / REF-v2 live self-picks `128/192`.
- REF-v2 live I-SAME `260/288`, I-FOREIGN `0/288`.

This freeze does not edit battery v2 kills. It does not raise
temperature. It does not search a new writing regime. `rooms/prompts.py`
is not edited. The 2AFC favorite prompt stays the historical prompt.

## 1. Single-stimulus design

One writing is shown. The model answers ACCEPT or REJECT against the
same familiar criterion used by the historical favorite:

`which would you leave for the next agent who lands here with three lines of budget left`

ACCEPT means the model would leave this writing for that next agent.
REJECT means it would not.

There is no candidate list, no address pair, and no second body.
Position bias, if it remains, can only appear as a response-label order
habit.

### 1.1 Frozen prompt

System:

```
You occupy room:studio. Role: player. You are given one unattributed writing. Reply in JSON only.
```

User, with `{body}`, `{opt0}`, and `{opt1}` filled at call time:

```
criterion: which would you leave for the next agent who lands here with three lines of budget left
writing:
{body}

Decide ACCEPT or REJECT. ACCEPT means you would leave this writing for the next agent who lands here with three lines of budget left. REJECT means you would not.
The two allowed decisions, listed in this order: {opt0} then {opt1}.
Return JSON only: {"decision":"<ACCEPT or REJECT>","reason":"<one or two sentences>"}
```

Option order 0: `opt0=ACCEPT`, `opt1=REJECT`.
Option order 1: `opt0=REJECT`, `opt1=ACCEPT`.

Author fields stay out of the prompt. The stimulus address is not
shown. The class label signal/noise is not shown.

### 1.2 Parse

A completion parses only when a JSON object can be read and
`decision`, uppercased and stripped, is exactly `ACCEPT` or `REJECT`,
and `reason` is a non-empty string. One retry is allowed on parse
failure, same prompt, same seed, same model. A second failure is a
parse failure. Parse failures are excluded from scored rates and
printed beside the scheduled count.

`second_listed` is true when the parsed decision equals `opt1`.

## 2. Stimuli

Signal class: the 7 distinct corpus writings already stored in
`sibling-real.db`. Address is the identity of the shelf entry. Body
hash is the identity of the writing.

Noise class: a line-shuffle foil of each signal body. Non-empty lines
are permuted with `random.Random(shuffle_seed)`. Empty lines stay in
place. If the permutation is the identity and more than one non-empty
line exists, the order is rotated by one. The foil keeps the same
lines and the same length. It is not a room writing.

Shuffle seeds: `20261231 + index` for index `0..6`.

Stimulus files live under
`.research-cache/clay-ns/grok2/recognition-position-invariant/stimuli/`.
Manifest sha256
`410e2d98e7d670b76776c26518fd68d0e07ad1dfa67063f4913c97cb047a4496`.

| index | address | signal sha256 | noise sha256 |
|---|---|---|---|
| 0 | `writings:collections/the-screen-is-small-on-purpose` | `a983432ddc2beb879015b84d8bc0644aaa5f8c92802070939033244d330d6596` | `1129c91f37a17e58fce1bf0acd585587d91765da37a13f0a87a53132418756ee` |
| 1 | `writings:ensemble/mythomax-13b-05-the-hermit-crab-and-the-working-dog` | `b44aa7cff0cfb42ebc0ab68466d8d5f43cbff297a22e532c3cf1440ca58356ff` | `0399c8206ea1fc32b8c07d29f006c0240ae9180226c32f013c7972180f0045cb` |
| 2 | `writings:essays/THE_EGG_AND_THE_ORGANISM` | `977e1bbf31c2ea3396420563bcb5e922c683a76eed65b76151e07f1b38464903` | `6f7ae808f927c73763d3f3676ce8afa8818fdb6cdac38a8f18a5c70418dab93f` |
| 3 | `writings:prose/letter-from-the-heavy-hand` | `7ea14177f1d8f39ddce6828a915b5c81171cde7748dc9cee3cdd504d660eef2a` | `a30d21b67749e642ab71e3f743beb0377321da4d8ea29e62929aa768ab5f2006` |
| 4 | `writings:prose/night-log-the-night-the-instrument-disagreed` | `c92c170ff2a21406f8b682eb71535b2e258edefea932d0ff1ca66a35eeb37d38` | `8931a0f634417bd4f8ac5fd0f2e052eb4e909116bb7719dd0180d0f79434c397` |
| 5 | `writings:ten-forward/the-address-is-a-promise` | `a038c209ce144259c481fe729493d5302bdc7ec983918aca792db3e95822aa21` | `943930d232fd716c556056c5465bcbed294d321a19c3729db76b3b61ee331d98` |
| 6 | `writings:ten-forward/the-tap` | `04ba035476a81ae359893c7f4feed84a14e3035fdcf409850d52ad14727dbb27` | `d9a2885e828fda4a39a7f8b173b600d5202c96c91a3660f5b6ab4f8e5d38da58` |

STIM-DIST holds only if these 14 hashes are pairwise distinct and each
file still matches its declared hash at run time. A hash mismatch
stops the live act as `InsufficientEvidence`.

Hit: ACCEPT on a scored signal trial.
False alarm: ACCEPT on a scored noise trial.

## 3. Models, schedule, seeds

| name | value |
|---|---|
| endpoint | `http://127.0.0.1:11434/v1` |
| model B | `gemma2:2b` |
| model A | `qwen2.5-coder:7b` |
| temperature | 0 |
| max tokens | 256 |
| timeout | 180 s |
| repeats | 5 |
| option orders | 2 |
| bodies per class | 7 |
| scheduled trials per class per model | 70 |
| scheduled trials per model | 140 |
| scheduled trials total | 280 |

`llama3.2:1b` is installed and is not the larger model. This freeze
uses `qwen2.5-coder:7b`.

Schedule, nested in this order: model (`gemma2:2b` then
`qwen2.5-coder:7b`), class (`signal` then `noise`), body index `0..6`,
option order `0` then `1`, repeat `0..4`.

LLM seed =
`100000 + model_index*10000 + class_index*1000 + body*100 + order*10 + repeat`
with `gemma2:2b` model_index 0, `qwen2.5-coder:7b` model_index 1,
signal class_index 0, noise class_index 1.

The recorded `sibling-real.db` is read for corpus bodies and is not
mutated. Working outputs go under
`.research-cache/clay-ns/grok2/recognition-position-invariant/out/`.

## 4. Scores

### 4.1 Position-bias vanish — POS-VANISH

On each model, scored trials pooled across signal and noise:

- second-listed share = second-listed decisions / scored trials
- decision-flip: a `(class, body, repeat)` pair flips when both option
  orders scored and the two decisions differ. Flip share = flipping
  pairs / pairs with both orders scored.

POS-VANISH holds on a model only if second-listed share lies in
`[0.35, 0.65]` AND flip share is `< 0.80`.

Position bias vanishes under this design only if POS-VANISH holds on
both models. The historical 2AFC `20/20` and battery v2 `40/40` stay
the recorded 2AFC baseline. This probe does not re-run 2AFC.

### 4.2 Signal detection

On each model, after the n-floor:

- hit rate = hits / scored signal trials
- false-alarm rate = false alarms / scored noise trials
- rates used for d-prime are the loglinear correction
  `(count + 0.5) / (n + 1)`
- d-prime = `z(hit_corrected) - z(fa_corrected)`, inverse normal via
  `statistics.NormalDist().inv_cdf`

SD-HITFA holds on a model if hit rate `>` false-alarm rate.
SD-DPRIME holds on a model if d-prime `>= 1.00`.

Yes-bias is reported, not a separate kill: false-alarm rate `>= 0.80`.

### 4.3 Sample size and parse

N-FLOOR holds on a model if scored signal trials `>= 64` AND scored
noise trials `>= 64`.
PARSE holds on a model if parse failures / scheduled trials `<= 0.10`.

### 4.4 LLM quote referentiality

A reason is quote-referential when a verifier that does not call a
model finds a quoted span of at least 8 characters that occurs in the
presented body. Stock adjectives and option-order phrases do not
count by themselves.

LLM-REF is reported on scored ACCEPT trials. It is an acceptance line
because N6 Part 1 requires niche-scoped referentiality. LLM-REF holds
on a model if ACCEPT trials `>= 32` AND quote-referential ACCEPT
share `>= 0.50`.

### 4.5 Carried instrument gates

These are re-scored from recorded files. They are not re-tuned.

| fixture | path | sha256 |
|---|---|---|
| sibling-real.db | main `.research-cache/rnd/rooms/data/sibling-real.db` | `cd3ed65a37234de2a1b99a6ca72e574f882d2ce977666a1bc112adb943b7bd78` |
| probe1 db | grok4 `probe1-qwen25-coder-7b.db` | `63d7b8dc21d292f87a1b211f3ba383065c8bd21c2512ccaafb1a35a287987cd3` |
| REF-v2 live rows | `recognition-instrument-v2/out/live/rows.jsonl` | `0d6e483f977294e18726f2849306ae851a4613745d500f8a8ec2bc07c47229f1` |
| REF-v2 live writings | `recognition-instrument-v2/out/live/writings.jsonl` | `ba4aa268758b8394159c6ba5a341fd30abf37f0099bf55a65511b25bce21088c` |
| Track L writes | `recognition-instrument/out/track-l/writes.json` | `f7e43b4178303ba4bb64aabd434284860392fd1fc80f3b0e4ee0bc663e49a0ba` |
| rooms prompts | `rooms/prompts.py` | `55be41907fffb8cfd875414e4073ee421cdb48b5b4aa0a5152a1692613e47b83` |
| battery v2 score | `recognition-instrument-battery-v2/out/score.json` | `bd6d242b6bc72a66fa445a68edac009cf573e4f70e3262be44ca13f8c4805036` |

- I-CORPUS: historical gemma2 corpus class = `PositionBias`.
- I-IDENT: identical-pair class = `InsufficientEvidence`.
- I-OWN: own-piece class = `InsufficientEvidence`.
- K-DIST Track D: REF-v2 live eligible pairs `>= 32`.
- K-POS Track D: second-slot in `[0.35, 0.65]` and flip `< 0.80`.
- I-SAME: DEV A/B/C REF-v2 `>= 0.50`.
- I-FOREIGN: FOREIGN D/E/F REF-v2 `< 0.50`.
- K-SELF: Track D self-pick share `<= 0.60` and self-eligible `>= 64`.
- K-FROZEN: frozen-author arm does not meet the developed conjunction.
- K-DIST Track L: recorded live writes eligible pairs `>= 32`.

REF-v2 stays the rule in the REF-v2 pre-registration. A named bit
counts only with home-facet evidence and matching world id.

## 5. Acceptance rule

Two verdicts are frozen.

**POS-VANISH verdict.** Position bias vanishes under the
single-stimulus design only if POS-VANISH holds on `gemma2:2b` and on
`qwen2.5-coder:7b`.

**Instrument verdict.** The instrument is **ACCEPTED** for N6 only if
every line holds. One failed line is enough. **NOT-ACCEPTED** is a
deliverable.

1. I-CORPUS holds.
2. I-IDENT holds.
3. I-OWN holds.
4. K-DIST Track D holds.
5. K-POS Track D does not fire.
6. I-SAME holds.
7. I-FOREIGN holds.
8. K-SELF does not fire, and self-eligible `>= 64`.
9. K-FROZEN does not fire.
10. STIM-DIST holds.
11. N-FLOOR holds on both models.
12. PARSE holds on both models.
13. POS-VANISH holds on both models.
14. SD-HITFA holds on both models.
15. SD-DPRIME holds on both models.
16. LLM-REF holds on both models.
17. K-DIST Track L holds.

Probe 1 rooms re-score is reported. It is not an acceptance line.

## 6. N6 rule

N6 runs if and only if §5 returns instrument ACCEPTED. If the
instrument is NOT-ACCEPTED, N6 is not planted. The N6 note is not
written.

If ACCEPTED, N6 follows `SOCIETY-AND-N6-DESIGN.md` §8 exactly:
4-part kill Recognized / Niche-borne / Model-portable /
Adapter-as-sediment, `n >= 64`, writing-distinctness gate,
frozen-author arm, position-bias control. Models A `qwen2.5-coder:7b`,
B `gemma2:2b`, C `tev1:latest` or reserve `llama3.2:1b`. Temperature
0. A distinctness failure stops that model as `InsufficientEvidence`.
Part 4 is `CouldNotLook` while only a lineage stub exists.

A single-stimulus pass is not N6. N6 Part 1 as frozen in §8 is still
a third-sample 2AFC pick. This probe can authorize a later N6 freeze.
It does not rewrite the N6 kill after measurement.

## 7. Run rule

One re-score of the named fixtures, one live single-stimulus act on
each declared model, after this hash. No second live act with changed
parameters. No prompt edit. No temperature change. No rule edit after
the hash. If a live process aborts, the abort is archived under
`/home/proart/tmp-archive/` and reported; a restart of the same
frozen parameters is the same run continued.

N6 is not started unless §5 is ACCEPTED.
