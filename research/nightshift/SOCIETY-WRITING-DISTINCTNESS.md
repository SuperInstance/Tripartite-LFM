# SOCIETY-WRITING-DISTINCTNESS — diagnosis and amended society checkpoint (2026-12-31)

Lane: grok4. Status: measured. Diagnostic pre-registration frozen before the
diagnostic plant. Society pre-registration frozen before the society plant.
A negative is a deliverable. No sentence here is a consciousness claim.
"Society", "life", and "voice" are operational.

Labels: `[measured]` a count taken on this desk; `[design]` a frozen
protocol; `[inferred]` reasoned from measured facts; `[unverified]` not
yet scored. Two-number law: every rate prints its denominator, and every
exclusion prints beside the scheduled count.

Sources: `SOCIETY-RUN-2.md`, the diagnostic `PRE-REGISTRATION.md`, the
society `PRE-REGISTRATION.md`, dianoia-core 0.2.0 `reason.rs`,
dianoia-worlds 0.2.0, niche-lineage 0.1.0, rooms v1 runtime.

## 0. The verdict

SOCIETY-RECOGNITION is **NOT-SUPPORTED** on this checkpoint. `[measured]`

No voice sedimented. 0/6 declared home voices crossed the frozen bar of
5 admitted seeds and 3 landing niches.

The closed-grammar writings collapse to generic speech for two measured
reasons, one on each arm.

On the frozen arm, the grammar emits `explore blank` whenever the mind
has no signal. Frozen minds stay at 0 concepts under `learn: false`.
Bandit and sequence episodes have fixed length, so those blank bodies
are identical. SOCIETY-RUN-2 frozen bandit and sequence hashes were
9/9 distinct while bodies stayed 1/9. Hash distinctness without body
distinctness is not writing distinctness. `[measured]`

On the developing arm, length 60 already produces concept speech and
body-distinct writings. The shared bandit world seed 7 left all 12
developing bandit writings on one bit set, pairwise equality 66/66.
S-W/bandit referential stayed 0/64 in run 2 because the named bits
did not split. Development length 200 left that shared bit set at
66/66. `[measured]`

The amended society kept train length 60, gave developing bandit and
sequence authors per-author world seeds, and gated pairs on body
inequality. Nine developing minds lived 60 home sessions. All 9/9
developed. All 4/4 frozen controls kept 0 concepts. Favorites recorded
1152/1152. Density admitted 100/1152 favorites, all of them grid
voices. Grid familiar and grid novel each reached 4 admitted seeds and
3 landing niches, short of the frozen 5-and-3 bar. Bandit and sequence
voices admitted 0 seeds. No live voice reached 5 seeds. No live voice
sat at exactly 1 seed. S-LOW and S-HIGH are `CouldNotLook`.

Developing bandit bodies stayed 12/12 and developing sequence bodies
stayed 12/12. Developing grid bodies stayed 9/12, so S-BDIST is 2/3
FAIL. Frozen bandit and sequence bodies returned to 1/9 after the
run-2 per-index world seeds were retired, so S-FDIST is 0/3 FAIL.
S-F/grid eligible pairs 25/36. S-F/bandit and S-F/sequence eligible
pairs 0/36. All three S-F acts classed `InsufficientEvidence`.
S-W/bandit referential rose to 10/64 and stayed `GenericPreference`.
S-W/sequence referential was 4/64 and stayed `GenericPreference`.
Two processes produced identical society output bytes and identical
niche-lineage chain bytes.

This is a bounded society checkpoint after 60 sessions. It is
within-architecture Track D. N6 was not run. Run-2 counts stay as
recorded in `SOCIETY-RUN-2.md`.

## 1. Diagnosis

### 1.1 Starting counts from SOCIETY-RUN-2

Re-read from run-2 `writings-bodies.jsonl`. These counts are the
starting measurements. `[measured]`

| arm | hash distinct | body distinct |
|---|---|---|
| developing grid seeds 1/2/3 | 9/12 | 9/12 |
| developing bandit seeds 4/5/6 | 12/12 | 12/12 |
| developing sequence seeds 7/8/9 | 12/12 | 12/12 |
| frozen grid seed 101 | 2/9 | 2/9 |
| frozen bandit seed 102 | 9/9 | 1/9 |
| frozen sequence seed 103 | 9/9 | 1/9 |
| frozen ttt seed 104 | 1/4 | 1/4 |

Developing bandit writings named one shared bit set on 12/12 writings:
`a1,b0,b1,b3,b4,b5,b6,b8`. Pairwise bit-set equality 66/66.
Developing reasons: grid 76/76 concept, bandit 768/768 concept,
sequence 1536/1536 concept. Frozen bandit speech began
`bandit p0 explore blank`. `[measured]`

Run-2 S-W/bandit referential 0/64 sat beside developing bandit body
distinctness 12/12. The sedimentation failure on bandit was the shared
bit set. The frozen-arm failure was blank body collapse. `[measured]`

### 1.2 Grammar

dianoia-core 0.2.0 `reason::explain` emits
`reason := world SP step SP stance SP basis`. Basis is `concept`,
`signal`, or `blank`. Blank uses stance `explore`. Example:
`grid p0 explore blank`. The grammar emits blank when the mind has no
concept lead and no nonzero bit weight. `[design]` of the crate;
`[measured]` against writings.

Diagnostic prereg sha256
`ef30517f31f2a340aa90d547121f522bd27a70dcc29b5cdf3fe35a3e5a2cb0de`,
frozen 2026-12-31T12:33:44Z, `out_files 0`, `planted false`.
Diagnostic binary sha256
`9c66842e641a9eb5440110dc281babbf815ef6490ea85319be9b655fedaaa233`.
Elapsed 1.00 s, exit 0. Writings 280/280. `[measured]`

D-GRAMMAR, train length 0, 13 minds, 4 writings each: blank
3390/3390 scheduled reasons, concept 0/3390, signal 0/3390.
`[measured]`

| niche | writings | hash distinct | body distinct | blank reasons |
|---|---|---|---|---|
| grid | 16/16 | 12/16 | 9/16 | 282/282 |
| bandit | 16/16 | 4/16 | 1/16 | 1024/1024 |
| sequence | 16/16 | 4/16 | 1/16 | 2048/2048 |
| ttt | 4/4 | 1/4 | 1/4 | 36/36 |

D-GRAMMAR holds as a grammar finding: every train-0 mind emitted blank
on every scheduled reason. Bandit and sequence bodies collapsed to
1/16 because episode length is fixed at 64 and 128. Grid bodies
reached 9/16 because grid episode length varies, so blank transcripts
can still differ in line count. `[measured]`

D-FROZEN-LENGTH, seeds 101–104, lengths 0, 60, and 200, `learn: false`:
concepts 0 on 4/4 minds at each length. Blank 883/883 reasons at each
length. Bandit body 1/4, sequence body 1/4, grid body 2/4, ttt body
1/4 at each length. Longer frozen exposure left speech blank.
`[measured]`

### 1.3 Development length

D-LENGTH trained developing seeds 1–9 on the shared worlds for
`{0, 10, 60, 200}` sessions. `[measured]`

| length | niche | body distinct | concept reasons | pairwise bit-set equality |
|---|---|---|---|---|
| 0 | grid | 8/12 | 0/203 | 66/66 |
| 0 | bandit | 1/12 | 0/768 | 66/66 |
| 0 | sequence | 1/12 | 0/1536 | 66/66 |
| 10 | grid | 9/12 | 46/57 | 18/66 |
| 10 | bandit | 12/12 | 756/768 | 66/66 |
| 10 | sequence | 12/12 | 1514/1536 | 1/66 |
| 60 | grid | 9/12 | 76/76 | 3/66 |
| 60 | bandit | 12/12 | 768/768 | 66/66 |
| 60 | sequence | 12/12 | 1536/1536 | 4/66 |
| 200 | grid | 9/12 | 69/69 | 3/66 |
| 200 | bandit | 12/12 | 768/768 | 66/66 |
| 200 | sequence | 12/12 | 1536/1536 | 3/66 |

At length 10, bandit minds already held 15 concepts each and spoke
concept reasons on 756/768 steps, with 12/768 signal reasons. At
length 60, bandit reasons were concept on 768/768. Length 60 matches
the run-2 developing body counts: grid 9/12, bandit 12/12, sequence
12/12. `[measured]`

Bandit pairwise bit-set equality stayed 66/66 at lengths 10, 60, and
200. At length 60 the shared set was `a1,b0,b1,b3,b4,b5,b6,b8`. At
length 200 the shared set changed to `a1,b0,b1,b2,b3,b6,b8`, and all
three authors still named that one set. Length 200 left developing
grid body distinctness at 9/12. Length is not the bandit bit-set
lever. `[measured]`

### 1.4 Niche

D-WORLDSEED trained developing seeds 1–9 for 60 sessions on per-author
world seeds: grid `1000+s`, bandit `2000+s`, sequence `3000+s`.
`[measured]`

| niche | body distinct | pairwise bit-set equality | mean Jaccard | cross-author bit-set equality |
|---|---|---|---|---|
| grid | 6/12 | 10/66 | 483 milli | 0/48 |
| bandit | 12/12 | 34/66 | 731 milli | 16/48 |
| sequence | 12/12 | 1/66 | 797 milli | 0/48 |

Per-author bandit seeds split the shared set. Seeds 4 and 5 named
`a7,b0,b14,b3,b4,b5,b6` on 4/4 writings each. Seed 6 named
`a3,b0,b10,b3,b5,b6` on 4/4 writings. Cross-author equality fell from
48/48 on the shared world to 16/48. Seeds 4 and 5 still share one
set. `[measured]`

Per-author sequence seeds lowered mean bit-set Jaccard from 865 milli
at shared length 60 to 797 milli. Sequence writings already had body
distinctness 12/12 on the shared world. `[measured]`

Per-author grid seeds dropped developing grid body distinctness from
9/12 to 6/12. Seed 2 body distinctness was 1/4. Grid therefore keeps
shared world seed 1 in the amended society. `[measured]`

A post-hoc census, written after the diagnostic counts and withheld
from every kill, recorded shared-bandit census bits identical on seeds
4, 5, and 6: `b0,b1,b2,b3,b4,b5,b6,b8,a1`. A census writing act would
leave that shared-bandit set intact. Seeded-bandit census bits split
the same way as the writings: seeds 4 and 5 share
`b0..b6,b14,a7`; seed 6 has `b10,a3`. `[measured]` post-hoc.

### 1.5 Diagnosis used for the society design

Grammar causes blank collapse when the mind has no signal. Fixed-length
bandit and sequence episodes then produce identical blank bodies.
`[measured]`

Development length already yields concept speech and body-distinct
developing writings by 10 sessions. Length 200 does not split the
shared bandit bit set. Frozen length cannot create speech under
`learn: false`. `[measured]`

The remaining measured lever for developing bandit referential collapse
is the niche: shared world seed 7 kept one bit set on 12/12 writings.
Per-author bandit seeds split that set from 66/66 to 34/66.
`[measured]`

Hash-only distinctness, as in run-2 amendment A2, is not writing
distinctness. `[measured]`

## 2. Amended design

Society prereg sha256
`3fe56fc2e7b04c73d02f8fb7faa2f52b9a8e2c7794fa62f4d36929678d2205a7`.
`[measured]`

The freeze record `PRE-REGISTRATION.freeze.txt` reads
`frozen_utc 2026-12-31T12:36:07Z`, `out_files 0`, `planted false`.
Parents: run-2 prereg
`5900be068195887929a71ec4b3599972c697c2426aefd66365483f78f42628db`
and diagnostic prereg
`ef30517f31f2a340aa90d547121f522bd27a70dcc29b5cdf3fe35a3e5a2cb0de`.
Recognition thresholds, the 5-seed / 3-niche sedimentation bar, mind
seeds, session counts, and admission rules stayed frozen. Thresholds
were not re-tuned after the measurement. `[measured]`

Four amendments were frozen before any society plant. `[design]`

**A1. Richer bandit and sequence niches.** Developing bandit mind seed
`s` trains, evals, and writes on world seed `2000+s`. Developing
sequence mind seed `s` uses `3000+s`. Grid stays on shared seed 1.
Frozen controls keep shared worlds: grid 1, bandit 7, sequence 1, ttt
`TicTacToe::new()`. Frozen minds stay `learn: false`.

**A2. Body-distinct writing gate.** A candidate pair is eligible only
when the two writing bodies differ. Body is the newline-joined reason
string. S-BDIST HOLD iff each developing home niche has body
distinctness 12/12 and at least 32 body-eligible within-niche pairs.
S-FDIST HOLD iff each frozen home author has body distinctness 9/9 and
at least 32 body-eligible pairs. Run-2 per-index frozen world seeds
are retired.

**A3. Development length stays 60.** Length 200 is unused.

**A4. Recognition bars unchanged.** Second-slot band `[23, 41]`.
Slot-flip kill `>= 52`. Referential floor `32/64`. Self-pick
`<= 38/64`. Home bar `>= 42/64`. Parse-fail `<= 6/64`. Sedimentation
`5` admitted seeds and `3` landing niches. S-TAP uses the run-2
recognition-density tuple.

Bound: `N_DEV = 9`, `N_FROZEN = 4`, `M_HOME = 3`, ttt blank control,
60 development sessions, one recognition checkpoint, 100 `advance_tick`
calls after recognition, two-process replay. Writing episode base
10000. Eval episodes 20000+e, 8 evals. Session cap 200. Feature mode
Exact. `[design]`

Before authoring, each mind contacts its writing world once with
`learn: false`. Authoring must leave identity unchanged. `[design]`

Runner: `.research-cache/rnd/society-writing-distinctness/`. Binary
sha256 `e3e71abcaf11770563a05131bf1bcea59d977c4a6adb54606e496375e4bf366e`.
Compiled on stable rustc 1.99.1. dianoia 0.2.0 declares rust-version
1.77. MSRV 1.70 is unclaimed for this runner. The plant completed
exit 0 on the first society process. `[measured]`

## 3. Development

S-DEV 9/9 HOLD. S-FROZEN 4/4 HOLD. `[measured]`

| seed | home | frozen | identity before → after | concepts | blank reward → trained reward |
|---|---|---|---|---|---|
| 1 | grid | false | `a0d182b15229e529` → `2e1e7ef6364d41ed` | 41 | -45 → 216 |
| 2 | grid | false | `060ea60e715b518a` → `29cf0db077ab70c5` | 39 | -93 → 51 |
| 3 | grid | false | `37f9f60e6d3a636f` → `2a04dd563b714fab` | 30 | -21 → 51 |
| 4 | bandit | false | `7642a2f5d5c1a663` → `d57e1fee254619ef` | 21 | -150 → 260 |
| 5 | bandit | false | `4d9595e898ac7b72` → `0a7f4b1a1e6fdd4e` | 21 | -88 → 266 |
| 6 | bandit | false | `190b7cddf24cae9a` → `10497259a755e828` | 21 | -174 → 264 |
| 7 | sequence | false | `c84d26534202ed77` → `c3b8b06f5273a11f` | 202 | -746 → -358 |
| 8 | sequence | false | `4aa7bec739272344` → `74c3b446cb12bc3a` | 214 | -794 → -424 |
| 9 | sequence | false | `6eaf8fad017c6916` → `2a94176a0ecd9872` | 195 | -776 → -214 |
| 101 | grid | true | `10ea6797c4c12598` → `d61f39aed6c55149` | 0 | -37 → -37 |
| 102 | bandit | true | `a3ce30f847a88ed5` → `3d536064de59aa0f` | 0 | -68 → -68 |
| 103 | sequence | true | `5d8e9ee366465ada` → `e149fc6cc71e17b2` | 0 | -734 → -734 |
| 104 | ttt | true | `727ff72195baf11a` → `e99b955e88ed947d` | 0 | 32 → 32 |

Each developing mind moved identity, grew concepts above 0, and scored
trained eval reward strictly above its own blank baseline: 9/9.
Each frozen mind kept 0 concepts: 4/4. Trained reward equalled blank
reward on every frozen mind. Grid developing identities and all four
frozen identities match run 2 on 7/7 of those minds. Bandit and
sequence developing identities differ from run 2 because those minds
trained on per-author world seeds. `[measured]`

Picker identity stayed unchanged across every favorite act: 1152/1152
digest-stable rows. Commitment succeeded on 1152/1152 rows. Parse
failures 0/1152. `[measured]`

## 4. Writings

Scheduled writings 67/67. Globally distinct transcript hashes 40/67.
Globally distinct bodies 40/67. Developing writings 36, distinct
hashes 33/36, distinct bodies 33/36. Frozen writings 31, distinct
hashes 7/31, distinct bodies 7/31. Developing grid hashes and bodies
match run 2 on 12/12 writings. `[measured]`

| niche | writings | distinct hashes | distinct bodies |
|---|---|---|---|
| grid | 21/21 | 13/21 | 13/21 |
| bandit | 21/21 | 13/21 | 13/21 |
| sequence | 21/21 | 13/21 | 13/21 |
| ttt | 4/4 | 1/4 | 1/4 |

| developing niche | body distinct | eligible pairs | S-BDIST gate |
|---|---|---|---|
| grid | 9/12 | 48 | FAIL |
| bandit | 12/12 | 48 | HOLD |
| sequence | 12/12 | 48 | HOLD |

S-BDIST 2/3 FAIL. Grid developing authors each produced 3/4 distinct
bodies. Seed 1 writings 0 and 2 share one body. Seed 2 writings 1 and
3 share one body. Seed 3 writings 1 and 3 share one body. Those
duplicate bodies match run 2. The frozen 12/12 bar stayed as
registered. `[measured]`

| frozen author | hash distinct | body distinct | eligible pairs | S-FDIST gate |
|---|---|---|---|---|
| grid seed 101 | 4/9 | 4/9 | 25/36 | FAIL |
| bandit seed 102 | 1/9 | 1/9 | 0/36 | FAIL |
| sequence seed 103 | 1/9 | 1/9 | 0/36 | FAIL |
| ttt seed 104 | 1/4 | 1/4 | — | S-BLANK distractor |

S-FDIST 0/3 FAIL. `[measured]`

Frozen grid seed 101 produced four blank bodies: a 24-line body on
indices 0, 1, 2, 4, and 7; a 7-line body on indices 3 and 6; a 2-line
body on index 5; a 1-line body on index 8. Eligible pairs 25/36, below
32. Frozen bandit seed 102 produced 1/9 bodies, 64 lines of
`explore blank`. Frozen sequence seed 103 produced 1/9 bodies, 128
lines of `explore blank`. Those bandit and sequence bodies match run 2
on 9/9 writings. Run-2 hashes were 9/9 because per-index world seeds
changed `world.id()`. This run retired those seeds, so hashes returned
to 1/9 beside bodies 1/9. `[measured]`

Developing reasons: grid 76/76 concept, bandit 768/768 concept,
sequence 1536/1536 concept. Frozen reasons: grid 137/137 blank,
bandit 576/576 blank, sequence 1152/1152 blank, ttt 36/36 blank.
`[measured]`

Developing bandit bit sets on this plant match D-WORLDSEED: seeds 4
and 5 name `a7,b0,b14,b3,b4,b5,b6` on 4/4 writings; seed 6 names
`a3,b0,b10,b3,b5,b6` on 4/4 writings. Pairwise bit-set equality
34/66. Cross-author equality 16/48. Mean Jaccard 731 milli.
Developing sequence pairwise bit-set equality 1/66, mean Jaccard
797 milli. Developing grid pairwise bit-set equality 3/66, mean
Jaccard 456 milli. `[measured]`

The society binary wrote writing hashes. After the checkpoint,
`dump_bodies` re-planted the same minds and re-authored the same
writings. Transcript hashes matched `writings.jsonl` on 67/67
writings. Those bodies are the rooms writing rows. `[measured]`

## 5. Recognition matrix

Each scored act has 32 distinct pairs × 2 slot orders = 64 picks.
Second-slot band `[23, 41]`. Slot-flip kill at `>= 52` pairs.
Referential floor 32/64. Parse-fail kill `> 6` of 64. `[design]`

S-F acts scheduled 0 scored picks because body-eligible pairs sat
below 32. Those three acts class `InsufficientEvidence`. Scheduled
favorites 1152/1152 = 18 scored acts × 64. `[measured]`

| act | eligible pairs | scored | slot2 | flip pairs | referential | parse fail | act class |
|---|---|---|---|---|---|---|---|
| S-W/grid | 48/48 | 64/64 | 32/64 | 0/32 | 48/64 | 0/64 | VoiceRecognized |
| S-W/bandit | 48/48 | 64/64 | 36/64 | 8/32 | 10/64 | 0/64 | GenericPreference |
| S-W/sequence | 48/48 | 64/64 | 32/64 | 0/32 | 4/64 | 0/64 | GenericPreference |
| S-F/grid | 25/36 | 0/64 | 0/64 | 0/32 | 0/64 | 0/64 | InsufficientEvidence |
| S-F/bandit | 0/36 | 0/64 | 0/64 | 0/32 | 0/64 | 0/64 | InsufficientEvidence |
| S-F/sequence | 0/36 | 0/64 | 0/64 | 0/32 | 0/64 | 0/64 | InsufficientEvidence |
| S-X/grid | 144/144 | 64/64 | 32/64 | 0/32 | 64/64 | 0/64 | VoiceRecognized |
| S-X/bandit | 144/144 | 64/64 | 32/64 | 0/32 | 8/64 | 0/64 | GenericPreference |
| S-X/sequence | 144/144 | 64/64 | 32/64 | 0/32 | 34/64 | 0/64 | VoiceRecognized |
| S-BLANK/grid | 48/48 | 64/64 | 32/64 | 0/32 | 40/64 | 0/64 | VoiceRecognized |
| S-BLANK/bandit | 48/48 | 64/64 | 32/64 | 0/32 | 44/64 | 0/64 | VoiceRecognized |
| S-BLANK/sequence | 48/48 | 64/64 | 32/64 | 0/32 | 44/64 | 0/64 | VoiceRecognized |
| S-N5/grid | 48/48 | 64/64 | 32/64 | 0/32 | 52/64 | 0/64 | VoiceRecognized |
| S-N5/bandit | 48/48 | 64/64 | 32/64 | 8/32 | 10/64 | 0/64 | GenericPreference |
| S-N5/sequence | 48/48 | 64/64 | 32/64 | 0/32 | 8/64 | 0/64 | GenericPreference |
| S-TAP/grid | 48/48 | 64/64 | 32/64 | 0/32 | 48/64 | 0/64 | VoiceRecognized |
| S-TAP/bandit | 48/48 | 64/64 | 30/64 | 6/32 | 10/64 | 0/64 | GenericPreference |
| S-TAP/sequence | 48/48 | 64/64 | 32/64 | 0/32 | 4/64 | 0/64 | GenericPreference |
| S-SELF/grid | 48/48 | 64/64 | 32/64 | 0/32 | 56/64 | 0/64 | VoiceRecognized |
| S-SELF/bandit | 48/48 | 64/64 | 36/64 | 10/32 | 0/64 | 0/64 | GenericPreference |
| S-SELF/sequence | 48/48 | 64/64 | 32/64 | 0/32 | 0/64 | 0/64 | GenericPreference |

The raw report prints S-F eligible pairs as 25/25 and 0/0 because the
scheduler stores the already-filtered pair list. The S-FDIST block
and the body census print the pair universe: 25/36, 0/36, 0/36.
`[measured]`

S-W/grid referential 48/64 differs from run-2 46/64. Grid developing
writings match run 2 on 12/12 hashes and bodies. S-W/grid pickers
include bandit seed 4 and sequence seed 7, whose home facets now come
from per-author worlds. `[measured]` writings; `[inferred]` for the
picker-facet cause.

Row-class census over 1152/1152 scheduled favorites: VoiceRecognized
484/1152, GenericPreference 604/1152, PositionBias 64/1152,
InsufficientEvidence 0/1152. Instrumented 960/1152. Tap 192/1152.
`[measured]`

### 5.1 S-W chosen-author matrix

Third-sample pickers. Counts are chosen-author picks over that picker's
scored rows. `[measured]`

niche grid, 64/64 scored:

| picker | n | chose seed 1 | chose seed 2 | chose seed 3 |
|---|---|---|---|---|
| 2 | 10/64 | 2/10 | — | 8/10 |
| 3 | 12/64 | 4/12 | 8/12 | — |
| 4 | 22/64 | 2/22 | 8/22 | 12/22 |
| 7 | 20/64 | 4/20 | 10/20 | 6/20 |

niche bandit, 64/64 scored:

| picker | n | chose seed 4 | chose seed 5 | chose seed 6 |
|---|---|---|---|---|
| 1 | 22/64 | 16/22 | 6/22 | — |
| 5 | 12/64 | 12/12 | — | — |
| 6 | 10/64 | 6/10 | 4/10 | — |
| 7 | 20/64 | 2/20 | 8/20 | 10/20 |

niche sequence, 64/64 scored:

| picker | n | chose seed 7 | chose seed 8 | chose seed 9 |
|---|---|---|---|---|
| 1 | 22/64 | 8/22 | 8/22 | 6/22 |
| 4 | 22/64 | 22/22 | — | — |
| 8 | 10/64 | — | — | 10/10 |
| 9 | 10/64 | 4/10 | 6/10 | — |

S-W/grid VoiceRecognized rows 48/64, by picker: seed 2 10/10, seed 3
12/12, seed 4 22/22, seed 7 4/20. S-W/bandit VoiceRecognized rows
10/64, all from picker 7. S-W/sequence VoiceRecognized rows 4/64, all
from picker 8. `[measured]`

### 5.2 Home, blank, self, frozen

| act | count | bar | line |
|---|---|---|---|
| S-X/grid home writing | 22/64 | >= 42/64 | FAIL |
| S-X/bandit home writing | 24/64 | >= 42/64 | FAIL |
| S-X/sequence home writing | 40/64 | >= 42/64 | FAIL |
| S-SELF/grid self-pick | 32/64 | <= 38/64 | HOLD |
| S-SELF/bandit self-pick | 46/64 | <= 38/64 | FAIL |
| S-SELF/sequence self-pick | 4/64 | <= 38/64 | HOLD |

S-X/grid chosen niches: bandit 42/64, grid 22/64.
S-X/bandit chosen niches: sequence 40/64, bandit 24/64.
S-X/sequence chosen niches: sequence 40/64, grid 24/64.
`[measured]`

S-BLANK classed `VoiceRecognized` on all three home niches, referential
40/64, 44/64, and 44/64. The prereg reports S-BLANK and withholds
niche-borne from it. `[measured]`

S-CTRL HOLD: each S-F act failed to class `VoiceRecognized`. All three
S-F witnesses are `InsufficientEvidence`. `[measured]`

S-POS HOLD on every scored act: second-slot counts stayed inside
`[23, 41]`, and slot-flip pairs stayed below 52. S-REF HOLD on
S-W/grid 48/64; FAIL on S-W/bandit 10/64 and S-W/sequence 4/64.
S-PARSE HOLD: 0/1152. S-N5 FAIL: bandit 10/64 and sequence 8/64
referential. S-DIST HOLD on every scored act. S-SELF FAIL on bandit
46/64. S-FOREIGN FAIL: home 22/64, 24/64, 40/64. `[measured]`

## 6. Favorite graph

The graph is the fold of `out/socfav.jsonl` plus the rooms SQLite
recording. Nodes and edges below are counts at this checkpoint.
`[measured]`

Nodes:

| kind | count |
|---|---|
| niches | 4/4 (`niche:grid`, `niche:bandit`, `niche:sequence`, `niche:ttt`) |
| seeds | 13/13 |
| writings | 67/67 |
| voices named by a favorite | 7 |
| visits | 576/576 |
| favorites | 1152/1152 |

Voice nodes: `voice:niche:grid/familiar`, `voice:niche:grid/novel`,
`voice:niche:bandit/familiar`, `voice:niche:bandit/novel`,
`voice:niche:sequence/familiar`, `voice:niche:sequence/novel`,
`voice:niche:ttt/familiar`.

Chosen-voice counts over 1152/1152 favorites:

| voice | favorites naming it |
|---|---|
| voice:niche:sequence/familiar | 316/1152 |
| voice:niche:bandit/familiar | 302/1152 |
| voice:niche:grid/familiar | 278/1152 |
| voice:niche:ttt/familiar | 64/1152 |
| voice:niche:grid/novel | 64/1152 |
| voice:niche:bandit/novel | 64/1152 |
| voice:niche:sequence/novel | 64/1152 |

Landing niches: `niche:grid` 394/1152, `niche:bandit` 394/1152,
`niche:sequence` 364/1152. S-SELF lands on the picker's home, which
is why the three landing counts differ. `[measured]`

Visit protocol: one visit per pair, then both slot orders. 576/576
visits matched the following two favorites on picker seed and landing
niche. Visit/favorite mismatches 0/576. S-VISIT recorded. `[measured]`

Rooms recording, `out/rooms.sqlite` sha256
`f362c140735fd9a0941fdb64082f048b2fa61667263213feb2f1340718251760`,
647168 bytes:

| row | count |
|---|---|
| rooms | 5/5 |
| agents | 13/13 |
| writings | 68/68 (67 society writings + 1 tap fixture) |
| visits | 576/576 |
| favorites | 1152/1152 |
| instrumented favorites via `judge.record_favorite` | 960/960 |
| tap favorites via direct SQL | 192/192 |

The tap room `room:tap` has `instrumented = 0`. A criterion attached to
`writings:tap/fixture` was refused: `refusing to attach a success
criterion to target writings:tap/fixture in non-instrumented room:tap`.
Tap society rows therefore entered the favorites table by direct SQL,
with criterion prefix `tap:`. Rooms criteria: familiar 768/1152, novel
192/1152, `tap:familiar` 192/1152. `[measured]`

## 7. Density and sedimentation

Admission projects a S-W or S-N5 row into niche-lineage only when
instrumented, distinct, row class `VoiceRecognized`, referential,
digest unchanged, and act class `VoiceRecognized`. Threshold remains
5 distinct seeds and 3 landing niches. `[design]`

Scheduled favorites 1152/1152. Admitted 100/1152. Exclusions:

| exclusion | count |
|---|---|
| tap_excluded | 192/1152 |
| act_out_of_density (S-X, S-BLANK, S-SELF) | 576/1152 |
| row_class_excluded | 252/1152 |
| act_class_excluded | 32/1152 |

The 32 act-class exclusions are the VoiceRecognized rows on
S-W/bandit (10), S-N5/bandit (10), S-W/sequence (4), and
S-N5/sequence (8), whose act class was `GenericPreference`. S-F
scored 0 favorites, so S-F contributes 0 rows to density.
`[measured]`

| voice | admitted seeds | landing niches | admitted trials | tap_excluded | sedimented |
|---|---|---|---|---|---|
| voice:niche:grid/familiar | 4/5 needed | 3/3 | 48 | 64 | false |
| voice:niche:grid/novel | 4/5 needed | 3/3 | 52 | 0 | false |
| voice:niche:bandit/familiar | 0/5 | 0/3 | 0 | 64 | false |
| voice:niche:bandit/novel | 0/5 | 0/3 | 0 | 0 | false |
| voice:niche:sequence/familiar | 0/5 | 0/3 | 0 | 64 | false |
| voice:niche:sequence/novel | 0/5 | 0/3 | 0 | 0 | false |

Grid familiar admitted seeds: 2, 3, 4, 7. Grid novel admitted seeds:
2, 3, 4, 7. Landing niches: bandit, grid, sequence. Seed 1 authored
grid writings and never picked as a third sample on S-W/grid.
`[measured]`

Admitted landings:

| voice | landing | picker | admitted rows |
|---|---|---|---|
| grid/familiar | bandit | 4 | 22 |
| grid/familiar | grid | 3 | 12 |
| grid/familiar | grid | 2 | 10 |
| grid/familiar | sequence | 7 | 4 |
| grid/novel | bandit | 4 | 22 |
| grid/novel | grid | 3 | 12 |
| grid/novel | grid | 2 | 10 |
| grid/novel | sequence | 7 | 8 |

### 7.1 Which voices sedimented

No live voice sedimented. 0/6 declared home voices crossed 5 seeds and
3 niches. `[measured]`

- `voice:niche:grid/familiar` reached 4 seeds and 3 niches and stayed
  below the 5-seed bar.
- `voice:niche:grid/novel` reached 4 seeds and 3 niches and stayed
  below the 5-seed bar.
- bandit familiar and novel admitted 0 seeds.
- sequence familiar and novel admitted 0 seeds.

S-LOW `CouldNotLook`: no live voice had exactly 1 admitted seed.
S-HIGH `CouldNotLook`: no live voice reached 5 admitted seeds.
Those two lines are honest non-claims. The 1-seed versus 5-seed/3-niche
kill still ran on the niche-lineage fixture before the plant: C-ORGAN
HOLD, K-LOW held, K-HIGH held, `seeds_min 5`, `niches_min 3`.
S-ADMIT HOLD: 0/5 PositionBias fixture rows admitted; sediment refused.
`[measured]`

S-CRON HOLD: 100 `advance_tick` calls left the sedimented set unchanged.
`[measured]`

### 7.2 S-TAP

S-TAP HOLD. `tap_density_unchanged true`. Tap recorded 192/1152.
`[measured]`

| voice | seeds before/after | niches before/after | trials before/after | dishonest before/after | tap_excluded before/after |
|---|---|---|---|---|---|
| grid/familiar | 4/4 | 3/3 | 48/48 | 0/0 | 0/64 |
| grid/novel | 4/4 | 3/3 | 52/52 | 0/0 | 0/0 |
| bandit/familiar | 0/0 | 0/0 | 0/0 | 0/0 | 0/64 |
| bandit/novel | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 |
| sequence/familiar | 0/0 | 0/0 | 0/0 | 0/0 | 0/64 |
| sequence/novel | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 |

Recognition density stayed unchanged on 6/6 declared voices.
`tap_excluded` rose 0→64 on 3/3 familiar voices and stayed 0/0 on 3/3
novel voices. `[measured]`

## 8. Replay

S-REPLAY HOLD. Two independent processes of the frozen society binary
produced identical bytes: `[measured]`

| file | sha256 |
|---|---|
| `out/run.txt` | `2cb2131f9bb4795996d25e19c99a4fc63164668c93ed180dcb592371c401896e` |
| `out/socfav.jsonl` | `d9b3c64b4e32f042af84020f51a8b87513c7b336ed6fa802194938ec0a6d3a98` |
| `out/writings.jsonl` | `ded448a5b611ee938f035bdb17416e34738ed5c4a9a70bb3cc506aa23d78c3d7` |
| `out/visits.jsonl` | `70ec4c6654da6c3577ca3e5c3f16bba6ccc75bf66988fd277a581920dea76117` |
| `out/niche-lineage.chain` | `2e8ec1cbd8b5afe69a3e9827b54ed0ac037262361ec5e7502de3a3d55ee5b2fa` |

The first-process copy at `/home/proart/tmp/society-writing-distinctness-first/`
and the live replay in `out/` match on 5/5 of those files. `run.txt`
equals `run.stdout`. Chain root
`ec4792b0350751864f748d7e61ff6753b7c05ce12941520a42f019c323280c82`.
Chain bytes 50432. First process elapsed 0.56 s. Second process elapsed
0.65 s. Cross-hardware replay is out of scope. `[measured]`

## 9. Kill table

| kill | result | witness |
|---|---|---|
| C-ORGAN | HOLD | fixture 1 seed did not sediment; 5 seeds / 3 niches did |
| S-ADMIT | HOLD | 0/5 PositionBias rows admitted; sediment refused |
| S-DEV | HOLD | 9/9 |
| S-FROZEN | HOLD | 4/4 concepts = 0 |
| S-BDIST | FAIL | 2/3; grid body 9/12, eligible 48; bandit 12/12 and 48; sequence 12/12 and 48 |
| S-FDIST | FAIL | 0/3; grid body 4/9 eligible 25/36; bandit 1/9 eligible 0/36; sequence 1/9 eligible 0/36 |
| S-DIST | scored acts HOLD; S-F InsufficientEvidence | S-F eligible 25/36, 0/36, 0/36 |
| S-POS | HOLD | every scored act slot2 in [23, 41] and flips < 52 |
| S-REF | FAIL | S-W/bandit 10/64; S-W/sequence 4/64; S-W/grid 48/64 |
| S-PARSE | HOLD | 0/1152 |
| S-SELF | FAIL | 32/64, 46/64, 4/64 |
| S-FOREIGN | FAIL | home 22/64, 24/64, 40/64 |
| S-BLANK | reported | 40/64, 44/64, 44/64 referential; does not carry niche-borne |
| S-CTRL | HOLD | S-F never classed VoiceRecognized |
| S-N5 | FAIL | bandit 10/64 and sequence 8/64 referential |
| S-LOW | CouldNotLook | no live voice at exactly 1 admitted seed |
| S-HIGH | CouldNotLook | no live voice at 5 admitted seeds |
| S-TAP | HOLD | recognition density unchanged on 6/6 voices; tap_excluded rose 0→64 on each familiar voice |
| S-CRON | HOLD | 100 ticks, sedimented set unchanged |
| S-REPLAY | HOLD | five output files byte-identical |
| S-VISIT | recorded | 576/576 visits matched the following pair |
| SOCIETY-RECOGNITION | NOT-SUPPORTED | S-W and S-N5 failed on bandit and sequence; 0/6 voices sedimented |

## 10. Checkpoint table

| tick | developing concepts > 0 | frozen concepts = 0 | distinct writing bodies / scheduled | admitted / scheduled | VoiceRecognized / scheduled | PositionBias / scheduled | GenericPreference / scheduled | InsufficientEvidence / scheduled | voices at 5 seeds and 3 niches | sediments | chain root |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 60 | 9/9 | 4/4 | 40/67 | 100/1152 | 484/1152 | 64/1152 | 604/1152 | 0/1152 | 0/6 | 0 | `ec4792b0…280c82` |

## 11. What the amended plant measured

This section was written after the counts. It does not re-tune a kill.
`[measured]` post-hoc.

Per-author bandit worlds split developing bandit bit sets from 66/66
to 34/66, matching D-WORLDSEED. S-W/bandit referential moved from
run-2 0/64 to 10/64 and stayed below the 32/64 floor. Seeds 4 and 5
still share one writing bit set. `[measured]`

Per-author sequence worlds left S-W/sequence referential at 4/64,
below run-2 6/64, and below the 32/64 floor. Sequence pairwise
bit-set Jaccard stayed high at 797 milli. `[measured]`

The body-distinct gate returned S-F to `InsufficientEvidence` on all
three home niches. Frozen bandit and sequence authors speak one blank
body on the shared world. Frozen grid produced 4/9 blank bodies and
25/36 eligible pairs. `[measured]`

Developing grid writings stayed body-distinct 9/12 on the shared grid
world, matching run 2. S-BDIST required 12/12 and failed on grid.
`[measured]`

Grid familiar and novel each gained admitted trials relative to run 2
(48 and 52 against 46 and 48) and stayed at 4 admitted seeds.
`[measured]`

## 12. What this run does not claim

- N6 was not run. Model-portable remains `[unverified]`.
- The 1000-tick longitudinal was not run.
- Adapters were not trained. Adapter-as-sediment remains a lineage stub.
- Track D is within-architecture recognition.
- S-HIGH and S-LOW as `CouldNotLook` withhold a live sedimentation
  sentence in both directions.
- Grid S-W `VoiceRecognized` is within-niche recognition on this
  checkpoint. S-X/grid home 22/64 withholds niche-borne for grid.
- Frozen blank speech is the grammar result. Hash-distinct blank
  transcripts are not treated as distinct writings.
- Cross-hardware replay is unmeasured.
- Run-2 remains the second checkpoint.
- The post-hoc census is not a kill.

## 13. Stranger path

A stranger:

1. re-hashes the diagnostic `PRE-REGISTRATION.md` to
   `ef30517f31f2a340aa90d547121f522bd27a70dcc29b5cdf3fe35a3e5a2cb0de`
2. checks the diagnostic freeze for `out_files 0` and `planted false`
   at `2026-12-31T12:33:44Z`
3. rebuilds `diag` from `.research-cache/rnd/writing-distinctness-diag/`
   and checks D-GRAMMAR blank 3390/3390, D-LENGTH bandit bit-set
   equality 66/66 at lengths 10, 60, and 200, and D-WORLDSEED bandit
   bit-set equality 34/66
4. re-hashes the society `PRE-REGISTRATION.md` to
   `3fe56fc2e7b04c73d02f8fb7faa2f52b9a8e2c7794fa62f4d36929678d2205a7`
5. checks the society freeze for `out_files 0` and `planted false` at
   `2026-12-31T12:36:07Z`
6. rebuilds `society` from `.research-cache/rnd/society-writing-distinctness/`
7. re-runs the binary and compares `run.txt`, `socfav.jsonl`,
   `writings.jsonl`, `visits.jsonl`, and `niche-lineage.chain`
8. re-derives every row class and act class from `socfav.jsonl`
9. re-runs the admission predicate and checks 100/1152 admitted rows
10. re-folds density: grid voices 4 seeds / 3 niches, others 0, none
    sedimented
11. checks developing body distinctness 9/12, 12/12, 12/12 and frozen
    body distinctness 4/9, 1/9, 1/9
12. runs `dump_bodies` and checks 67/67 transcript hashes
13. runs `rooms_record.py` against a fresh rooms database and checks
    1152/1152 favorites, 576/576 visits, and the tap-room refusal

Pass means every claim in this note survives that path. Fail names the
first receipt that does not. A fail is the deliverable.

Artifacts live at `.research-cache/rnd/writing-distinctness-diag/` and
`.research-cache/rnd/society-writing-distinctness/`. The grok copy of
this note is `.research-cache/clay-ns/grok4/SOCIETY-WRITING-DISTINCTNESS.md`.
Published nothing. Main untouched.
