# SOCIETY-RUN-2 — instrument-amended society checkpoint (2026-12-31)

Lane: grok4. Status: measured. Amendment pre-registration frozen before any plant.
A negative is a deliverable. No sentence here is a consciousness claim.
"Society", "life", and "voice" are operational.

Labels: `[measured]` a count taken on this desk; `[design]` a frozen
protocol; `[inferred]` reasoned from measured facts; `[unverified]` not
yet scored. Two-number law: every rate prints its denominator, and every
exclusion prints beside the scheduled count.

Sources: `SOCIETY-RUN-1.md`, this run's `PRE-REGISTRATION.md`,
dianoia-core 0.2.0, dianoia-worlds 0.2.0, niche-lineage 0.1.0 vendored
from the prototype, rooms v1 runtime.

## 0. The verdict

SOCIETY-RECOGNITION is **NOT-SUPPORTED** on this checkpoint. `[measured]`

No voice sedimented. 0/6 declared home voices crossed the frozen bar of
5 admitted seeds and 3 landing niches.

Nine developing dianoia minds lived 60 home sessions in three niches.
All 9/9 developed. All 4/4 frozen controls kept 0 concepts. The favorite
graph recorded 1280/1280 scheduled favorites and 640/640 visits. Density
admitted 94/1280 favorites, all of them grid voices. Grid familiar and
grid novel each reached 4 admitted seeds and 3 landing niches, short of
the frozen 5-and-3 bar. Bandit and sequence voices admitted 0 seeds. No
live voice reached 5 seeds. No live voice sat at exactly 1 seed. S-LOW
and S-HIGH are `CouldNotLook`. The niche-lineage fixture still held:
1 seed did not sediment; 5 seeds in 3 niches did.

The two instrument amendments were frozen before any plant. S-TAP now
holds: recognition density stayed unchanged after 192/192 tap rows, and
`tap_excluded` rose 0→64 on each familiar voice. S-F could look on
bandit and sequence: each frozen author produced 9/9 distinct transcript
hashes and 36/36 eligible pairs, then scored 64/64 picks. Both S-F acts
classed `GenericPreference` at referential 0/64. Frozen bandit and
sequence bodies stayed 1/9 distinct; the speech remained `explore blank`.
Grid frozen writings reached 2/9 distinct hashes and 20/36 eligible
pairs, so S-F/grid stayed `InsufficientEvidence` and S-FDIST is 2/3 FAIL.

The recognition conjunction still failed on bandit and sequence S-W acts
(niche-scoped referential 0/64 and 6/64). Grid S-W classed
`VoiceRecognized` at 46/64 referential, and grid S-X chose the home
writing on 22/64, below the 42/64 home bar. Two processes produced
identical society output bytes and identical niche-lineage chain bytes.

This is the second society checkpoint after 60 sessions. It is
within-architecture Track D. N6 was not run. Run-1 counts stay as
recorded in `SOCIETY-RUN-1.md`.

## 1. Pre-registration

`PRE-REGISTRATION.md` sha256
`5900be068195887929a71ec4b3599972c697c2426aefd66365483f78f42628db`.
`[measured]`

The freeze record `PRE-REGISTRATION.freeze.txt` reads
`frozen_utc 2026-12-31T12:21:03Z`, `out_files 0`, `planted false`.
Parent run-1 prereg sha256
`0b34c368802710e119a73a68467b1589e22a32f935c3ce7ef128645b10daa0a1`.
Recognition thresholds, the 5-seed / 3-niche sedimentation bar, mind
seeds, development world seeds, session counts, and admission rules
stayed frozen. Thresholds were not re-tuned after the measurement.
`[measured]`

Two amendments were frozen before any plant. `[design]`

**A1. S-TAP density equality.** Recognition density of a voice is the
tuple `(distinct_seeds, distinct_niches, recognition_trials,
dishonest_excluded)`. `tap_excluded` is reported beside that tuple.
S-TAP HOLD iff every voice keeps that tuple unchanged after tap
recording. A rise in `tap_excluded` is the expected fold result.

**A2. Frozen writing-distinct transcripts.** Frozen home writings use a
per-writing world seed: grid `1_000_101_000 + i`, bandit
`1_000_102_000 + i`, sequence `1_000_103_000 + i`, for `i` in `0..9`.
S-FDIST requires 9/9 distinct transcript hashes and at least 32 eligible
pairs per frozen home author. Body distinctness is reported beside hash
distinctness. Body distinctness is not a kill.

Bound: `N_DEV = 9`, `N_FROZEN = 4`, `M_HOME = 3`, ttt blank control,
60 development sessions, one recognition checkpoint, 100 `advance_tick`
calls after recognition, two-process replay. Development world seeds:
grid 1, bandit 7, sequence 1, ttt `TicTacToe::new()`. Writing episode
base 10000. Eval episodes 20000+e, 8 evals. Session cap 200. Feature
mode Exact. `[design]`

Runner: `.research-cache/rnd/society-run-2/`. Binary sha256
`c71936d155f851074a4ae44c6a528d0ff2aa3142bba267fe3ab97c7105ac7c79`.
Compiled on stable rustc 1.99.1. dianoia 0.2.0 declares rust-version
1.77. MSRV 1.70 is unclaimed for this runner. `[measured]`

### 1.1 First plant crash and writing-world contact

The first plant after the freeze panicked exit 101. Stdout was empty.
Stderr: `frozen writing moved identity for seed 102`. The crash is
archived at
`/home/proart/tmp-archive/society-run-2-crash-20261231T1222Z/`.
`[measured]`

Bandit and sequence `world.id()` include the world seed. First contact
with a new writing-world id creates a facet and moves identity even
under `learn: false`. Grid `world.id()` ignores seed. The already-frozen
rule required authoring to leave identity unchanged. After the crash,
the runner contacts each frozen home writing world once with
`learn: false` before authoring. The prereg hash stayed
`5900be068195887929a71ec4b3599972c697c2426aefd66365483f78f42628db`.
This contact is an implementation of the frozen identity-stable
authoring rule. It is disclosed here. It is not a threshold re-tune.
The second plant completed exit 0. `[measured]`

The mind table below records identity after the 60 development
sessions, before that writing-world contact. Frozen identity still
moved during development, because facet creation writes the home facet.
`[measured]`

## 2. Development

S-DEV 9/9 HOLD. S-FROZEN 4/4 HOLD. `[measured]`

| seed | home | frozen | identity before → after | concepts | blank reward → trained reward |
|---|---|---|---|---|---|
| 1 | grid | false | `a0d182b15229e529` → `2e1e7ef6364d41ed` | 41 | -45 → 216 |
| 2 | grid | false | `060ea60e715b518a` → `29cf0db077ab70c5` | 39 | -93 → 51 |
| 3 | grid | false | `37f9f60e6d3a636f` → `2a04dd563b714fab` | 30 | -21 → 51 |
| 4 | bandit | false | `7642a2f5d5c1a663` → `b0db84d9f91a1ec8` | 21 | -106 → 250 |
| 5 | bandit | false | `4d9595e898ac7b72` → `269fbab9d3f9afd8` | 21 | -108 → 250 |
| 6 | bandit | false | `190b7cddf24cae9a` → `64b5b29ac12d1f10` | 21 | -98 → 250 |
| 7 | sequence | false | `c84d26534202ed77` → `466eeb7efad83b1c` | 226 | -762 → -164 |
| 8 | sequence | false | `4aa7bec739272344` → `607418b922123e24` | 230 | -732 → -234 |
| 9 | sequence | false | `6eaf8fad017c6916` → `66e78ceec6a9f460` | 209 | -782 → -264 |
| 101 | grid | true | `10ea6797c4c12598` → `d61f39aed6c55149` | 0 | -37 → -37 |
| 102 | bandit | true | `a3ce30f847a88ed5` → `3d536064de59aa0f` | 0 | -68 → -68 |
| 103 | sequence | true | `5d8e9ee366465ada` → `e149fc6cc71e17b2` | 0 | -734 → -734 |
| 104 | ttt | true | `727ff72195baf11a` → `e99b955e88ed947d` | 0 | 32 → 32 |

Each developing mind moved identity, grew concepts above 0, and scored
trained eval reward strictly above its own blank baseline: 9/9.
Each frozen mind kept 0 concepts: 4/4. Trained reward equalled blank
reward on every frozen mind. These identity, concept, and reward
counts match run 1 on 13/13 minds. `[measured]`

Picker identity stayed unchanged across every favorite act: 1280/1280
digest-stable rows. Commitment succeeded on 1280/1280 rows. Parse
failures 0/1280. `[measured]`

## 3. Writings

Scheduled writings 67/67. Globally distinct transcript hashes 54/67.
Developing writings 36, distinct 33/36. Frozen writings 31, distinct
21/31. Developing transcript hashes match run 1 on 36/36 writings.
`[measured]`

| niche | writings | distinct hashes |
|---|---|---|
| grid | 21/21 | 11/21 |
| bandit | 21/21 | 21/21 |
| sequence | 21/21 | 21/21 |
| ttt | 4/4 | 1/4 |

Developing authors: grid seeds 1/2/3 each 3/4 distinct; bandit seeds
4/5/6 each 4/4 distinct; sequence seeds 7/8/9 each 4/4 distinct.
`[measured]`

| frozen author | hash distinct | body distinct | eligible pairs | S-FDIST gate |
|---|---|---|---|---|
| grid seed 101 | 2/9 | 2/9 | 20/36 | FAIL |
| bandit seed 102 | 9/9 | 1/9 | 36/36 | HOLD |
| sequence seed 103 | 9/9 | 1/9 | 36/36 | HOLD |
| ttt seed 104 | 1/4 | 1/4 | — | S-BLANK distractor |

S-FDIST 2/3 FAIL. `[measured]`

Grid frozen seed 101 produced two transcript hashes. Indices 0, 2, 4,
and 6 share hash `92408b8d…` and an 8-line `explore blank` body.
Indices 1, 3, 5, 7, and 8 share hash `7edca0f6…` and a 24-line
`explore blank` body. Eligible pairs 20/36, below 32. S-F/grid scored
0/64 and classed `InsufficientEvidence`. Run-1 grid frozen writings
were 4/9 distinct hashes and 25/36 eligible pairs. Amendment A2 left
the grid gate short of 32. The frozen seeds stayed as registered.
`[measured]`

Bandit seed 102 produced 9/9 distinct transcript hashes and 1/9
distinct bodies. Sequence seed 103 produced 9/9 distinct transcript
hashes and 1/9 distinct bodies. Both bodies are `explore blank` on
every step. The transcript digest includes `world.id()`, action, score,
and commitment, so hashes can differ while reason bodies stay
identical. The prereg reports body distinctness and withholds a kill
from it. `[measured]`

S-F/bandit scored 64/64. S-F/sequence scored 64/64. Both acts classed
`GenericPreference` at referential 0/64. `[measured]`

The society binary wrote writing hashes. After the checkpoint,
`dump_bodies` re-planted the same minds and re-authored the same
writings. Transcript hashes matched `writings.jsonl` on 67/67
writings. Those bodies are the rooms writing rows. `[measured]`

## 4. Recognition matrix

Each scored act has 32 distinct pairs × 2 slot orders = 64 picks.
Second-slot band `[23, 41]`. Slot-flip kill at `>= 52` pairs.
Referential floor 32/64. Parse-fail kill `> 6` of 64. `[design]`

| act | eligible pairs | scored | slot2 | flip pairs | referential | parse fail | act class |
|---|---|---|---|---|---|---|---|
| S-W/grid | 48/48 | 64/64 | 32/64 | 0/32 | 46/64 | 0/64 | VoiceRecognized |
| S-W/bandit | 48/48 | 64/64 | 35/64 | 15/32 | 0/64 | 0/64 | GenericPreference |
| S-W/sequence | 48/48 | 64/64 | 32/64 | 2/32 | 6/64 | 0/64 | GenericPreference |
| S-F/grid | 20/36 | 0/64 | 0/64 | 0/32 | 0/64 | 0/64 | InsufficientEvidence |
| S-F/bandit | 36/36 | 64/64 | 27/64 | 17/32 | 0/64 | 0/64 | GenericPreference |
| S-F/sequence | 36/36 | 64/64 | 34/64 | 20/32 | 0/64 | 0/64 | GenericPreference |
| S-X/grid | 144/144 | 64/64 | 32/64 | 0/32 | 50/64 | 0/64 | VoiceRecognized |
| S-X/bandit | 144/144 | 64/64 | 32/64 | 0/32 | 28/64 | 0/64 | GenericPreference |
| S-X/sequence | 144/144 | 64/64 | 32/64 | 0/32 | 60/64 | 0/64 | VoiceRecognized |
| S-BLANK/grid | 48/48 | 64/64 | 32/64 | 0/32 | 44/64 | 0/64 | VoiceRecognized |
| S-BLANK/bandit | 48/48 | 64/64 | 32/64 | 0/32 | 44/64 | 0/64 | VoiceRecognized |
| S-BLANK/sequence | 48/48 | 64/64 | 32/64 | 0/32 | 44/64 | 0/64 | VoiceRecognized |
| S-N5/grid | 48/48 | 64/64 | 32/64 | 0/32 | 48/64 | 0/64 | VoiceRecognized |
| S-N5/bandit | 48/48 | 64/64 | 32/64 | 16/32 | 0/64 | 0/64 | GenericPreference |
| S-N5/sequence | 48/48 | 64/64 | 33/64 | 1/32 | 6/64 | 0/64 | GenericPreference |
| S-TAP/grid | 48/48 | 64/64 | 32/64 | 0/32 | 46/64 | 0/64 | VoiceRecognized |
| S-TAP/bandit | 48/48 | 64/64 | 34/64 | 12/32 | 0/64 | 0/64 | GenericPreference |
| S-TAP/sequence | 48/48 | 64/64 | 32/64 | 2/32 | 6/64 | 0/64 | GenericPreference |
| S-SELF/grid | 48/48 | 64/64 | 32/64 | 0/32 | 56/64 | 0/64 | VoiceRecognized |
| S-SELF/bandit | 48/48 | 64/64 | 34/64 | 14/32 | 0/64 | 0/64 | GenericPreference |
| S-SELF/sequence | 48/48 | 64/64 | 32/64 | 0/32 | 2/64 | 0/64 | GenericPreference |

S-W is scheduled before S-F. S-W counts match run 1 on all three home
niches. S-F/bandit and S-F/sequence added 128 scored favorites, so
later trial indices advanced. Some post-S-F counts differ from run 1:
S-SELF/bandit self-pick 34/64 here and 29/64 in run 1; S-N5/bandit
flip pairs 16/32 here and 20/32 in run 1; S-TAP/bandit slot2 34/64
here and 31/64 in run 1. Thresholds stayed frozen. `[measured]`

Row-class census over 1280/1280 scheduled favorites: VoiceRecognized
486/1280, GenericPreference 596/1280, PositionBias 198/1280,
InsufficientEvidence 0/1280. Instrumented 1088/1280. Tap 192/1280.
`[measured]`

### 4.1 S-W chosen-author matrix

Third-sample pickers. Counts are chosen-author picks over that picker's
scored rows. The matrix matches run 1. `[measured]`

niche grid, 64/64 scored:

| picker | n | chose seed 1 | chose seed 2 | chose seed 3 |
|---|---|---|---|---|
| 2 | 10/64 | 2/10 | — | 8/10 |
| 3 | 12/64 | 4/12 | 8/12 | — |
| 4 | 22/64 | 6/22 | 6/22 | 10/22 |
| 7 | 20/64 | 6/20 | 10/20 | 4/20 |

niche bandit, 64/64 scored:

| picker | n | chose seed 4 | chose seed 5 | chose seed 6 |
|---|---|---|---|---|
| 1 | 22/64 | 10/22 | 6/22 | 6/22 |
| 5 | 12/64 | 9/12 | — | 3/12 |
| 6 | 10/64 | 6/10 | 4/10 | — |
| 7 | 20/64 | 4/20 | 8/20 | 8/20 |

niche sequence, 64/64 scored:

| picker | n | chose seed 7 | chose seed 8 | chose seed 9 |
|---|---|---|---|---|
| 1 | 22/64 | 2/22 | 12/22 | 8/22 |
| 4 | 22/64 | 4/22 | 8/22 | 10/22 |
| 8 | 10/64 | 4/10 | — | 6/10 |
| 9 | 10/64 | 6/10 | 4/10 | — |

S-W/grid VoiceRecognized rows 46/64, by picker: seed 2 10/10, seed 3
12/12, seed 4 16/22, seed 7 8/20. S-W/bandit VoiceRecognized rows 0/64.
S-W/sequence VoiceRecognized rows 6/64, all from picker 4. `[measured]`

### 4.2 Home, blank, self, frozen

| act | count | bar | line |
|---|---|---|---|
| S-X/grid home writing | 22/64 | >= 42/64 | FAIL |
| S-X/bandit home writing | 42/64 | >= 42/64 | HOLD |
| S-X/sequence home writing | 40/64 | >= 42/64 | FAIL |
| S-SELF/grid self-pick | 32/64 | <= 38/64 | HOLD |
| S-SELF/bandit self-pick | 34/64 | <= 38/64 | HOLD |
| S-SELF/sequence self-pick | 30/64 | <= 38/64 | HOLD |

S-X/grid chosen niches: bandit 42/64, grid 22/64.
S-X/bandit chosen niches: bandit 42/64, sequence 22/64.
S-X/sequence chosen niches: sequence 40/64, grid 24/64.
`[measured]`

S-BLANK classed `VoiceRecognized` on all three home niches, referential
44/64 each. The prereg reports S-BLANK and withholds niche-borne from
it. `[measured]`

S-CTRL HOLD: each S-F act failed to class `VoiceRecognized`. Grid S-F
witness is `InsufficientEvidence`. Bandit and sequence S-F witnesses
are `GenericPreference` at referential 0/64. `[measured]`

S-POS HOLD on every scored act: second-slot counts stayed inside
`[23, 41]`, and slot-flip pairs stayed below 52. S-REF HOLD on
S-W/grid 46/64; FAIL on S-W/bandit 0/64 and S-W/sequence 6/64.
S-PARSE HOLD: 0/1280. S-N5 FAIL: bandit 0/64 and sequence 6/64
referential. S-DIST HOLD on every scored act. S-F/grid remains
`InsufficientEvidence` at eligible pairs 20/36. `[measured]`

## 5. Favorite graph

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
| visits | 640/640 |
| favorites | 1280/1280 |

Voice nodes: `voice:niche:grid/familiar`, `voice:niche:grid/novel`,
`voice:niche:bandit/familiar`, `voice:niche:bandit/novel`,
`voice:niche:sequence/familiar`, `voice:niche:sequence/novel`,
`voice:niche:ttt/familiar`.

Chosen-voice counts over 1280/1280 favorites:

| voice | favorites naming it |
|---|---|
| voice:niche:bandit/familiar | 384/1280 |
| voice:niche:sequence/familiar | 362/1280 |
| voice:niche:grid/familiar | 282/1280 |
| voice:niche:grid/novel | 64/1280 |
| voice:niche:bandit/novel | 64/1280 |
| voice:niche:sequence/novel | 64/1280 |
| voice:niche:ttt/familiar | 60/1280 |

Bandit familiar rose from run-1 320/1152 to 384/1280, and sequence
familiar rose from 298/1152 to 362/1280, because S-F/bandit and
S-F/sequence each added 64 familiar favorites. `[measured]`

Landing niches: `niche:grid` 438/1280, `niche:bandit` 438/1280,
`niche:sequence` 404/1280. S-SELF lands on the picker's home, which
is why the three landing counts differ. `[measured]`

Visit protocol: one visit per pair, then both slot orders. 640/640
visits matched the following two favorites on picker seed and landing
niche. Visit/favorite mismatches 0/640. S-VISIT recorded. `[measured]`

Rooms recording, `out/rooms.sqlite` sha256
`7101003b600afd1b6e1544f9c046ba023924981ba57857bd8111b2186dba987c`,
675840 bytes:

| row | count |
|---|---|
| rooms | 5/5 |
| agents | 13/13 |
| writings | 68/68 (67 society writings + 1 tap fixture) |
| visits | 640/640 |
| favorites | 1280/1280 |
| instrumented favorites via `judge.record_favorite` | 1088/1088 |
| tap favorites via direct SQL | 192/192 |

The tap room `room:tap` has `instrumented = 0`. A criterion attached to
`writings:tap/fixture` was refused: `refusing to attach a success
criterion to target writings:tap/fixture in non-instrumented room:tap`.
Tap society rows therefore entered the favorites table by direct SQL,
with criterion prefix `tap:`. Rooms criteria: familiar 896/1280, novel
192/1280, `tap:familiar` 192/1280. `[measured]`

Address parser accepted every `writings:society/...` and `agent:seed-*`
address used by the recording. `[measured]`

## 6. Density and sedimentation

Admission projects a S-W or S-N5 row into niche-lineage only when
instrumented, distinct, row class `VoiceRecognized`, referential,
digest unchanged, and act class `VoiceRecognized`. Threshold remains
5 distinct seeds and 3 landing niches. `[design]`

Scheduled favorites 1280/1280. Admitted 94/1280. Exclusions:

| exclusion | count |
|---|---|
| tap_excluded | 192/1280 |
| act_out_of_density (S-F, S-X, S-BLANK, S-SELF) | 704/1280 |
| row_class_excluded | 278/1280 |
| act_class_excluded | 12/1280 |

The 12 act-class exclusions are the VoiceRecognized rows on
S-W/sequence (6) and S-N5/sequence (6), whose act class was
`GenericPreference`. S-F rows stay out of density: 128/1280 scored
S-F favorites sit inside act_out_of_density 704/1280. `[measured]`

| voice | admitted seeds | landing niches | admitted trials | tap_excluded | sedimented |
|---|---|---|---|---|---|
| voice:niche:grid/familiar | 4/5 needed | 3/3 | 46 | 64 | false |
| voice:niche:grid/novel | 4/5 needed | 3/3 | 48 | 0 | false |
| voice:niche:bandit/familiar | 0/5 | 0/3 | 0 | 64 | false |
| voice:niche:bandit/novel | 0/5 | 0/3 | 0 | 0 | false |
| voice:niche:sequence/familiar | 0/5 | 0/3 | 0 | 64 | false |
| voice:niche:sequence/novel | 0/5 | 0/3 | 0 | 0 | false |

Grid familiar admitted seeds: 2, 3, 4, 7. Grid novel admitted seeds:
2, 3, 4, 7. Landing niches: bandit, grid, sequence. Seed 1 authored
grid writings and never picked as a third sample on S-W/grid.
Admitted counts match run 1: 94 admitted rows, same seeds, same
landings. `[measured]`

Admitted landings:

| voice | landing | picker | admitted rows |
|---|---|---|---|
| grid/familiar | bandit | 4 | 16 |
| grid/familiar | grid | 3 | 12 |
| grid/familiar | grid | 2 | 10 |
| grid/familiar | sequence | 7 | 8 |
| grid/novel | bandit | 4 | 16 |
| grid/novel | grid | 3 | 12 |
| grid/novel | grid | 2 | 10 |
| grid/novel | sequence | 7 | 10 |

### 6.1 Which voices sedimented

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

### 6.2 S-TAP

S-TAP HOLD under amendment A1. `tap_density_unchanged true`.
Tap recorded 192/1280. `[measured]`

| voice | seeds before/after | niches before/after | trials before/after | dishonest before/after | tap_excluded before/after |
|---|---|---|---|---|---|
| grid/familiar | 4/4 | 3/3 | 46/46 | 0/0 | 0/64 |
| grid/novel | 4/4 | 3/3 | 48/48 | 0/0 | 0/0 |
| bandit/familiar | 0/0 | 0/0 | 0/0 | 0/0 | 0/64 |
| bandit/novel | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 |
| sequence/familiar | 0/0 | 0/0 | 0/0 | 0/0 | 0/64 |
| sequence/novel | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 |

Recognition density stayed unchanged on 6/6 declared voices.
`tap_excluded` rose 0→64 on 3/3 familiar voices and stayed 0/0 on 3/3
novel voices. Run-1 S-TAP printed FAIL because the check compared full
`Density` structs, and those structs carry `tap_excluded`. This run
separates the counts as frozen in A1. `[measured]`

## 7. Replay

S-REPLAY HOLD. Two independent processes of the frozen society binary
produced identical bytes: `[measured]`

| file | sha256 |
|---|---|
| `out/run.txt` | `8005aedc304cbb36c188a294a4a4633b059c70ea37013d71cc3086e3b767b8f2` |
| `out/socfav.jsonl` | `8969b2b6070c90a9c03441ddc68cd0cd1a8eda5f0b5154ed61e34294df06c15f` |
| `out/writings.jsonl` | `51e73fa32a68b23906d46dcfcbf23780f064ce9cc63585ab540f546ea1f881db` |
| `out/visits.jsonl` | `20d4ce1190806280a5360988aed74e20956ef1e09611d89fa098266c341019cd` |
| `out/niche-lineage.chain` | `46ad2c651fdcfb4d629720e1b51dc279eecd3b8af52f2d655d8d31838108fc3f` |

The first-process copy at `/home/proart/tmp/society-run-2-first/` and
the live replay in `out/` match on 5/5 of those files. `run.txt` equals
`run.stdout`. Chain root
`53a920a2194db895a669f4e260e8badac4d9b3f488a75cf7feca02d8882e73c3`.
Chain bytes 49730. First process elapsed 0.41 s. Second process elapsed
0.38 s. Cross-hardware replay is out of scope. `[measured]`

## 8. Kill table

| kill | result | witness |
|---|---|---|
| C-ORGAN | HOLD | fixture 1 seed did not sediment; 5 seeds / 3 niches did |
| S-ADMIT | HOLD | 0/5 PositionBias rows admitted; sediment refused |
| S-DEV | HOLD | 9/9 |
| S-FROZEN | HOLD | 4/4 concepts = 0 |
| S-FDIST | FAIL | 2/3; grid hash 2/9, eligible 20/36; bandit 9/9 and 36/36; sequence 9/9 and 36/36 |
| S-DIST | scored acts HOLD; S-F/grid InsufficientEvidence | S-F eligible 20/36, 36/36, 36/36 |
| S-POS | HOLD | every scored act slot2 in [23, 41] and flips < 52 |
| S-REF | FAIL | S-W/bandit 0/64; S-W/sequence 6/64; S-W/grid 46/64 |
| S-PARSE | HOLD | 0/1280 |
| S-SELF | HOLD | 32/64, 34/64, 30/64 |
| S-FOREIGN | FAIL | home 22/64, 42/64, 40/64 |
| S-BLANK | reported | 44/64 referential on each home; does not carry niche-borne |
| S-CTRL | HOLD | S-F never classed VoiceRecognized |
| S-N5 | FAIL | bandit 0/64 and sequence 6/64 referential |
| S-LOW | CouldNotLook | no live voice at exactly 1 admitted seed |
| S-HIGH | CouldNotLook | no live voice at 5 admitted seeds |
| S-TAP | HOLD | recognition density unchanged on 6/6 voices; tap_excluded rose 0→64 on each familiar voice |
| S-CRON | HOLD | 100 ticks, sedimented set unchanged |
| S-REPLAY | HOLD | five output files byte-identical |
| S-VISIT | recorded | 640/640 visits matched the following pair |
| SOCIETY-RECOGNITION | NOT-SUPPORTED | S-FDIST 2/3; S-W and S-N5 failed on bandit and sequence; 0/6 voices sedimented |

## 9. Checkpoint table

| tick | developing concepts > 0 | frozen concepts = 0 | distinct writings / scheduled | admitted / scheduled | VoiceRecognized / scheduled | PositionBias / scheduled | GenericPreference / scheduled | InsufficientEvidence / scheduled | voices at 5 seeds and 3 niches | sediments | chain root |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 60 | 9/9 | 4/4 | 54/67 | 94/1280 | 486/1280 | 198/1280 | 596/1280 | 0/1280 | 0/6 | 0 | `53a920a2…82e73c3` |

## 10. Post-hoc diagnostic

This section was written after the counts. It does not re-tune a kill.
`[measured]` post-hoc.

S-F/bandit reasons contained `explore blank` on 64/64 scored picks.
S-F/sequence reasons contained `explore blank` on 64/64 scored picks.
Referential stayed 0/64 on both acts. The frozen authors produced
hash-distinct transcripts and body-identical blank speech. S-F could
look, and the recognition conjunction failed on referentiality.
`[measured]` post-hoc.

Grid frozen writings remained two blank patterns: 8-line bodies on
4/9 writings and 24-line bodies on 5/9 writings. Hash distinctness
followed body distinctness on grid: both 2/9. Bandit and sequence
hash distinctness 9/9 sat beside body distinctness 1/9. `[measured]`
post-hoc.

S-W counts match run 1, including S-W/grid referential 46/64,
S-W/bandit 0/64, and S-W/sequence 6/64. The run-1 body-token
diagnostic for those S-W acts is left in `SOCIETY-RUN-1.md`.
`[measured]`

## 11. What this run does not claim

- N6 was not run. Model-portable remains `[unverified]`.
- The 1000-tick longitudinal was not run.
- Adapters were not trained. Adapter-as-sediment remains a lineage stub.
- Track D is within-architecture recognition.
- S-HIGH and S-LOW as `CouldNotLook` withhold a live sedimentation
  sentence in both directions.
- Grid S-W `VoiceRecognized` is within-niche recognition on this
  checkpoint. S-X/grid home 22/64 withholds niche-borne for grid.
- Bandit and sequence S-F `GenericPreference` is a scored frozen-arm
  result. Hash-distinct blank transcripts did not yield referential
  recognition.
- Grid S-FDIST FAIL leaves S-F/grid unable to look.
- Cross-hardware replay is unmeasured.
- Run-1 remains the first checkpoint.

## 12. Stranger path

A stranger:

1. re-hashes `PRE-REGISTRATION.md` to
   `5900be068195887929a71ec4b3599972c697c2426aefd66365483f78f42628db`
2. checks `PRE-REGISTRATION.freeze.txt` for `out_files 0` and
   `planted false` at `2026-12-31T12:21:03Z`
3. rebuilds `society` from `.research-cache/rnd/society-run-2/`
4. re-runs the binary and compares `run.txt`, `socfav.jsonl`,
   `writings.jsonl`, `visits.jsonl`, and `niche-lineage.chain`
5. re-derives every row class and act class from `socfav.jsonl`
6. re-runs the admission predicate and checks 94/1280 admitted rows
7. re-folds density: grid voices 4 seeds / 3 niches, others 0, none
   sedimented
8. checks S-TAP recognition-density tuples unchanged and
   `tap_excluded` 0→64 on each familiar voice
9. checks frozen hash distinctness 2/9, 9/9, 9/9 and body
   distinctness 2/9, 1/9, 1/9
10. runs `dump_bodies` and checks 67/67 transcript hashes
11. runs `rooms_record.py` against a fresh rooms database and checks
    1280/1280 favorites, 640/640 visits, and the tap-room refusal

Pass means every claim in this note survives that path. Fail names the
first receipt that does not. A fail is the deliverable.

Artifacts live at `.research-cache/rnd/society-run-2/`. The grok copy
of this note is `.research-cache/clay-ns/grok4/SOCIETY-RUN-2.md`.
Published nothing. Main untouched.
