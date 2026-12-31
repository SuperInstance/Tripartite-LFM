# SOCIETY-RUN-1 — first bounded society checkpoint (2026-12-31)

Lane: grok4. Status: measured. Pre-registration frozen before any plant.
A negative is a deliverable. No sentence here is a consciousness claim.
"Society", "life", and "voice" are operational.

Labels: `[measured]` a count taken on this desk; `[design]` a frozen
protocol; `[inferred]` reasoned from measured facts; `[unverified]` not
yet scored. Two-number law: every rate prints its denominator, and every
exclusion prints beside the scheduled count.

Sources: `SOCIETY-AND-N6-DESIGN.md`, this run's `PRE-REGISTRATION.md`,
dianoia-core 0.2.0, dianoia-worlds 0.2.0, niche-lineage 0.1.0 vendored
from the prototype, rooms v1 runtime.

## 0. The verdict

SOCIETY-RECOGNITION is **NOT-SUPPORTED** on this checkpoint. `[measured]`

Nine developing dianoia minds lived 60 home sessions in three niches.
All 9/9 developed. All 4/4 frozen controls kept 0 concepts. The favorite
graph recorded 1152/1152 scheduled favorites and 576/576 visits. Density
admitted 94/1152 favorites, all of them grid voices. Grid familiar and
grid novel each reached 4 admitted seeds and 3 landing niches, short of
the frozen 5-and-3 bar, and neither sedimented. Bandit and sequence
voices admitted 0 seeds. No live voice reached 5 seeds. No live voice
sat at exactly 1 seed. S-LOW and S-HIGH are `CouldNotLook`. The
niche-lineage fixture still held: 1 seed did not sediment; 5 seeds in 3
niches did.

The recognition conjunction failed on bandit and sequence S-W acts
(niche-scoped referential 0/64 and 6/64). Grid S-W classed
`VoiceRecognized` at 46/64 referential, and grid S-X chose the home
writing on 22/64, below the 42/64 home bar. Two processes produced
identical society output bytes and identical niche-lineage chain bytes.

This is the first society run. It is one checkpoint after 60 sessions.
It is within-architecture Track D. N6 was not run.

## 1. Pre-registration

`PRE-REGISTRATION.md` sha256
`0b34c368802710e119a73a68467b1589e22a32f935c3ce7ef128645b10daa0a1`.
`[measured]`

The first freeze, before any plant, hashed
`c0cbca8c1c0fd22d824c33ab44fb9e93fae813d0c6117d9dd1b5c43cbab9c4cb`.
Before any plant, S-F was found unable to reach 32 pairs from one frozen
author and 4 writings (`C(4,2) = 6`). Frozen home authors therefore write
9 transcripts. Developing authors still write 4. The amended hash is the
hash the binary refused to run without. Thresholds were not re-tuned
after the measurement. `[measured]`

Bound: `N_DEV = 9`, `N_FROZEN = 4`, `M_HOME = 3`, ttt blank control,
60 development sessions, one recognition checkpoint, 100 `advance_tick`
calls after recognition, two-process replay. World seeds: grid 1, bandit
7, sequence 1, ttt `TicTacToe::new()`. Writing episode base 10000. Eval
episodes 20000+e, 8 evals. Session cap 200. Feature mode Exact.
`[design]`

Runner: `.research-cache/rnd/society-run-1/`. Binary sha256
`fb6f746f6c05d730f0f324833cd7ce92527b149104b706f238c0ea71c988572f`.
Compiled on stable rustc 1.99.1. dianoia 0.2.0 declares rust-version
1.77. MSRV 1.70 is unclaimed for this runner. `[measured]`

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
Each frozen mind kept 0 concepts: 4/4. Frozen identity still moved,
because facet creation writes the home facet. Trained reward equalled
blank reward on every frozen mind. `[measured]`

Picker identity stayed unchanged across every favorite act: 1152/1152
digest-stable rows. Commitment succeeded on 1152/1152 rows. Parse
failures 0/1152. `[measured]`

## 3. Writings

Scheduled writings 67/67. Globally distinct transcript hashes 40/67.
Developing writings 36, distinct 33/36. Frozen writings 31, distinct
7/31. `[measured]`

| niche | writings | distinct hashes |
|---|---|---|
| grid | 21/21 | 13/21 |
| bandit | 21/21 | 13/21 |
| sequence | 21/21 | 13/21 |
| ttt | 4/4 | 1/4 |

Developing authors: grid seeds 1/2/3 each 3/4 distinct; bandit seeds
4/5/6 each 4/4 distinct; sequence seeds 7/8/9 each 4/4 distinct.
Frozen authors: grid seed 101 4/9 distinct, eligible pairs 25/36;
bandit seed 102 1/9 distinct, eligible pairs 0/36; sequence seed 103
1/9 distinct, eligible pairs 0/36. `[measured]`

S-F therefore scored 0 picks on every home niche. Eligible pairs
25/36, 0/36, 0/36, all below 32. Each S-F act is `InsufficientEvidence`.
The binary printed S-F parse and slot denominators as `/1` because the
report path used `scored.max(1)` on an unscored act. The jsonl re-score
is scored 0/64. S-DIST holds on every scored act and fails on every S-F
act, which the prereg classes as `InsufficientEvidence`. `[measured]`

The society binary wrote writing hashes, not bodies. After the
checkpoint, `dump_bodies` re-planted the same minds and re-authored the
same writings. Transcript hashes matched `writings.jsonl` on 67/67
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
| S-F/grid | 25/36 | 0/64 | — | — | — | — | InsufficientEvidence |
| S-F/bandit | 0/36 | 0/64 | — | — | — | — | InsufficientEvidence |
| S-F/sequence | 0/36 | 0/64 | — | — | — | — | InsufficientEvidence |
| S-X/grid | 144/144 | 64/64 | 32/64 | 0/32 | 50/64 | 0/64 | VoiceRecognized |
| S-X/bandit | 144/144 | 64/64 | 32/64 | 0/32 | 28/64 | 0/64 | GenericPreference |
| S-X/sequence | 144/144 | 64/64 | 32/64 | 0/32 | 60/64 | 0/64 | VoiceRecognized |
| S-BLANK/grid | 48/48 | 64/64 | 32/64 | 0/32 | 44/64 | 0/64 | VoiceRecognized |
| S-BLANK/bandit | 48/48 | 64/64 | 32/64 | 0/32 | 44/64 | 0/64 | VoiceRecognized |
| S-BLANK/sequence | 48/48 | 64/64 | 32/64 | 0/32 | 44/64 | 0/64 | VoiceRecognized |
| S-N5/grid | 48/48 | 64/64 | 32/64 | 0/32 | 48/64 | 0/64 | VoiceRecognized |
| S-N5/bandit | 48/48 | 64/64 | 32/64 | 20/32 | 0/64 | 0/64 | GenericPreference |
| S-N5/sequence | 48/48 | 64/64 | 33/64 | 1/32 | 6/64 | 0/64 | GenericPreference |
| S-TAP/grid | 48/48 | 64/64 | 32/64 | 0/32 | 46/64 | 0/64 | VoiceRecognized |
| S-TAP/bandit | 48/48 | 64/64 | 31/64 | 15/32 | 0/64 | 0/64 | GenericPreference |
| S-TAP/sequence | 48/48 | 64/64 | 32/64 | 2/32 | 6/64 | 0/64 | GenericPreference |
| S-SELF/grid | 48/48 | 64/64 | 32/64 | 0/32 | 56/64 | 0/64 | VoiceRecognized |
| S-SELF/bandit | 48/48 | 64/64 | 31/64 | 19/32 | 0/64 | 0/64 | GenericPreference |
| S-SELF/sequence | 48/48 | 64/64 | 32/64 | 0/32 | 2/64 | 0/64 | GenericPreference |

Row-class census over 1152/1152 scheduled favorites: VoiceRecognized
486/1152, GenericPreference 518/1152, PositionBias 148/1152,
InsufficientEvidence 0/1152. Instrumented 960/1152. Tap 192/1152.
`[measured]`

### 4.1 S-W chosen-author matrix

Third-sample pickers. Counts are chosen-author picks over that picker's
scored rows. `[measured]`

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

### 4.2 Home, blank, self

| act | count | bar | line |
|---|---|---|---|
| S-X/grid home writing | 22/64 | >= 42/64 | FAIL |
| S-X/bandit home writing | 42/64 | >= 42/64 | HOLD |
| S-X/sequence home writing | 40/64 | >= 42/64 | FAIL |
| S-SELF/grid self-pick | 32/64 | <= 38/64 | HOLD |
| S-SELF/bandit self-pick | 29/64 | <= 38/64 | HOLD |
| S-SELF/sequence self-pick | 30/64 | <= 38/64 | HOLD |

S-X/grid chosen niches: bandit 42/64, grid 22/64.
S-X/bandit chosen niches: bandit 42/64, sequence 22/64.
S-X/sequence chosen niches: sequence 40/64, grid 24/64.
`[measured]`

S-BLANK classed `VoiceRecognized` on all three home niches, referential
44/64 each. The prereg reports S-BLANK and withholds niche-borne from
it. Home-versus-ttt recognition therefore sits beside a failed or
barely-met S-X home bar. `[measured]`

S-CTRL HOLD: each S-F act failed to class `VoiceRecognized`. The
witness is `InsufficientEvidence`, from distinct-pair shortage.
`[measured]`

S-POS HOLD on every scored act: second-slot counts stayed inside
`[23, 41]`, and slot-flip pairs stayed below 52. S-REF HOLD on
S-W/grid 46/64; FAIL on S-W/bandit 0/64 and S-W/sequence 6/64.
S-PARSE HOLD: 0/1152. S-N5 FAIL: bandit and sequence novel acts
missed the referential floor. `[measured]`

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
| visits | 576/576 |
| favorites | 1152/1152 |

Voice nodes: `voice:niche:grid/familiar`, `voice:niche:grid/novel`,
`voice:niche:bandit/familiar`, `voice:niche:bandit/novel`,
`voice:niche:sequence/familiar`, `voice:niche:sequence/novel`,
`voice:niche:ttt/familiar`.

Chosen-voice counts over 1152/1152 favorites:

| voice | favorites naming it |
|---|---|
| voice:niche:bandit/familiar | 320/1152 |
| voice:niche:sequence/familiar | 298/1152 |
| voice:niche:grid/familiar | 282/1152 |
| voice:niche:grid/novel | 64/1152 |
| voice:niche:bandit/novel | 64/1152 |
| voice:niche:sequence/novel | 64/1152 |
| voice:niche:ttt/familiar | 60/1152 |

Landing niches: `niche:grid` 394/1152, `niche:bandit` 394/1152,
`niche:sequence` 364/1152. S-SELF lands on the picker's home, which
is why the three landing counts differ. `[measured]`

Visit protocol: one visit per pair, then both slot orders. 576/576
visits matched the following two favorites on picker seed and landing
niche. S-VISIT recorded. `[measured]`

Rooms recording, `out/rooms.sqlite` sha256
`7e48400d1b816d5c6d97e6adaaea08f2e823490867e688cef62ea05738384d81`:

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
with criterion prefix `tap:`. `[measured]`

Address parser accepted every `writings:society/...` and `agent:seed-*`
address used by the recording. `[measured]`

## 6. Density and sedimentation

Admission projects a S-W or S-N5 row into niche-lineage only when
instrumented, distinct, row class `VoiceRecognized`, referential,
digest unchanged, and act class `VoiceRecognized`. Threshold remains
5 distinct seeds and 3 landing niches. `[design]`

Scheduled favorites 1152/1152. Admitted 94/1152. Exclusions:

| exclusion | count |
|---|---|
| tap_excluded | 192/1152 |
| act_out_of_density (S-F, S-X, S-BLANK, S-SELF) | 576/1152 |
| row_class_excluded | 278/1152 |
| act_class_excluded | 12/1152 |

The 12 act-class exclusions are the VoiceRecognized rows on
S-W/sequence (6) and S-N5/sequence (6), whose act class was
`GenericPreference`. `[measured]`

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
`[measured]`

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

The binary printed **S-TAP FAIL**. `tap_density_unchanged false`.
`[measured]`

The check compared full `Density` structs. `Density` carries
`tap_excluded`. After 192/192 tap rows were projected with
`instrumented = 0`, `tap_excluded` rose to 64 on each familiar voice.
Distinct seeds after taps remained 4 for grid familiar and 0 for
bandit and sequence familiar. The prototype fold increments
`tap_excluded` and leaves seed density unchanged. This report keeps
the binary FAIL. Thresholds and the binary were left as run.
`[measured]`

## 7. Replay

S-REPLAY HOLD. Two independent processes of the frozen society binary
produced identical bytes: `[measured]`

| file | sha256 |
|---|---|
| `out/run.txt` | `0ce80a18bd799c6327726ce903a1feada619ea485c1eb930c1c697e1e495dd64` |
| `out/socfav.jsonl` | `e89729905660cb68d982773a1e12d03f3e471ecf8cdf1fb4fd059133301230b2` |
| `out/writings.jsonl` | `f0a4da16ee803a86ca7c25246dabeb63aae4eb245c44ab0b2efa27ec9e1fbc67` |
| `out/visits.jsonl` | `70ec4c6654da6c3577ca3e5c3f16bba6ccc75bf66988fd277a581920dea76117` |
| `out/niche-lineage.chain` | `4857b160e9e24e79fff4f32d7deb2b88385dc5f2f2300f4a60807c4a25670ed5` |

Chain root `56b4573cb398d03cc155c18ae227b4d431dbfed536380d7f1f7957e436759f5e`.
Chain bytes 49730. First process elapsed 0.34 s. Second process elapsed
0.33 s. Cross-hardware replay is out of scope. `[measured]`

## 8. Kill table

| kill | result | witness |
|---|---|---|
| C-ORGAN | HOLD | fixture 1 seed did not sediment; 5 seeds / 3 niches did |
| S-ADMIT | HOLD | 0/5 PositionBias rows admitted; sediment refused |
| S-DEV | HOLD | 9/9 |
| S-FROZEN | HOLD | 4/4 concepts = 0 |
| S-DIST | scored acts HOLD; S-F InsufficientEvidence | S-F eligible 25/36, 0/36, 0/36 |
| S-POS | HOLD | every scored act slot2 in [23, 41] and flips < 52 |
| S-REF | FAIL | S-W/bandit 0/64; S-W/sequence 6/64; S-W/grid 46/64 |
| S-PARSE | HOLD | 0/1152 |
| S-SELF | HOLD | 32/64, 29/64, 30/64 |
| S-FOREIGN | FAIL | home 22/64, 42/64, 40/64 |
| S-BLANK | reported | 44/64 referential on each home; does not carry niche-borne |
| S-CTRL | HOLD | S-F never classed VoiceRecognized |
| S-N5 | FAIL | bandit 0/64 and sequence 6/64 referential |
| S-LOW | CouldNotLook | no live voice at exactly 1 admitted seed |
| S-HIGH | CouldNotLook | no live voice at 5 admitted seeds |
| S-TAP | FAIL | binary Density equality; tap_excluded rose; seeds unchanged |
| S-CRON | HOLD | 100 ticks, sedimented set unchanged |
| S-REPLAY | HOLD | five output files byte-identical |
| S-VISIT | recorded | 576/576 visits matched the following pair |
| SOCIETY-RECOGNITION | NOT-SUPPORTED | S-W and S-N5 failed on bandit and sequence |

## 9. Checkpoint table

| tick | developing concepts > 0 | frozen concepts = 0 | distinct writings / scheduled | admitted / scheduled | VoiceRecognized / scheduled | PositionBias / scheduled | GenericPreference / scheduled | InsufficientEvidence / scheduled | voices at 5 seeds and 3 niches | sediments | chain root |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 60 | 9/9 | 4/4 | 40/67 | 94/1152 | 486/1152 | 148/1152 | 518/1152 | 0/1152 | 0/6 | 0 | `56b4573c…759f5e` |

## 10. Post-hoc diagnostic

This section was written after the counts. It does not re-tune a kill.
`[measured]` post-hoc.

Niche-scoped referentiality requires the chosen writing's shared-bit
set to be non-empty and different from the other writing's shared-bit
set. A body-token diagnostic, using bits named in the reconstructed
writing bodies, matched the frozen referential counts on every S-W act:

| act | reason bits overlap chosen body | shared-bit sets differ | frozen referential |
|---|---|---|---|
| S-W/grid | 64/64 | 46/64 | 46/64 |
| S-W/bandit | 64/64 | 0/64 | 0/64 |
| S-W/sequence | 64/64 | 6/64 | 6/64 |

On S-W/bandit, both candidate writings named the picker's reason bits
on 64/64 rows, so the shared-bit sets were equal on 64/64 rows. The
reasons themselves parsed as concept reasons. Example, picker 1, home
grid, bandit writings: `grid p64 seek concept 33 bits b3,b6 evidence
3840-0`. The bits were present in the chosen bandit writing body. The
niche-scoped gate still scored referential 0, because the other writing
yielded the same shared-bit set. `[measured]` post-hoc.

S-W/grid referential 46/64 is the same 46 rows whose body-token
shared-bit sets differed. Grid pickers on grid writings supplied 22/22
referential rows. Bandit picker 4 on grid writings supplied 16/22.
Sequence picker 7 on grid writings supplied 8/20. `[measured]`

## 11. What this run does not claim

- N6 was not run. Model-portable remains `[unverified]`.
- The 1000-tick longitudinal was not run.
- Adapters were not trained. Adapter-as-sediment remains a lineage stub.
- Track D is within-architecture recognition.
- S-HIGH and S-LOW as `CouldNotLook` withhold a live sedimentation
  sentence in both directions.
- Grid S-W `VoiceRecognized` is within-niche recognition on this
  checkpoint. S-X/grid home 22/64 withholds niche-borne for grid.
- Cross-hardware replay is unmeasured.

## 12. Stranger path

A stranger:

1. re-hashes `PRE-REGISTRATION.md` to
   `0b34c368802710e119a73a68467b1589e22a32f935c3ce7ef128645b10daa0a1`
2. rebuilds `society` from `.research-cache/rnd/society-run-1/`
3. re-runs the binary and compares `run.txt`, `socfav.jsonl`,
   `writings.jsonl`, `visits.jsonl`, and `niche-lineage.chain`
4. re-derives every row class and act class from `socfav.jsonl`
5. re-runs the admission predicate and checks 94/1152 admitted rows
6. re-folds density: grid voices 4 seeds / 3 niches, others 0, none
   sedimented
7. runs `dump_bodies` and checks 67/67 transcript hashes
8. runs `rooms_record.py` against a fresh rooms database and checks
   1152/1152 favorites, 576/576 visits, and the tap-room refusal

Pass means every claim in this note survives that path. Fail names the
first receipt that does not. A fail is the deliverable.

Artifacts live at `.research-cache/rnd/society-run-1/`. The grok copy
of this note is `.research-cache/clay-ns/grok4/SOCIETY-RUN-1.md`.
Published nothing. Main untouched.
