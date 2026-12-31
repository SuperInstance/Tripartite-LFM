# PRE-REGISTRATION — SOCIETY-RUN-2 (instrument-amended checkpoint)

**Frozen:** 2026-12-31, before any plant, development session, writing, or favorite of this run.
**Parent:** SOCIETY-RUN-1 pre-registration sha256 `0b34c368802710e119a73a68467b1589e22a32f935c3ce7ef128645b10daa0a1`. Run-1 measured SOCIETY-RECOGNITION NOT-SUPPORTED. Two instrument defects are amended here. Recognition thresholds, the 5-seed / 3-niche sedimentation bar, mind seeds, world seeds, session counts, and admission rules stay frozen.
**Status:** thresholds below are not fitted to a run-2 measurement. They will not be re-tuned after the run.
**Scope:** bounded society checkpoint at `.research-cache/rnd/society-run-2/`. One recognition checkpoint after 60 development sessions. The 1000-tick longitudinal phase-2a run is out of this registration. Root gates and publishes. This lane publishes nothing.

A negative is a deliverable. No sentence here is a consciousness claim. "Society", "life", and "voice" are operational.

## Amendments, frozen before any plant

### A1. S-TAP density equality

Run-1 S-TAP compared full `Density` structs. `Density` carries `tap_excluded`. Recording tap rows with `instrumented = 0` raises `tap_excluded` by the fold rule, so the run-1 check printed FAIL even when seed density stayed unchanged.

This run separates the counts:

- Recognition density of a voice is the tuple `(distinct_seeds, distinct_niches, recognition_trials, dishonest_excluded)`.
- `tap_excluded` is reported beside that tuple.
- S-TAP HOLD iff, for every voice, the recognition-density tuple after tap recording equals the tuple before tap recording.
- `tap_excluded` is expected to rise. A rise in `tap_excluded` is not an S-TAP failure.
- S-TAP FAIL iff any recognition-density field changes, or tap rows fail to record.

Full `Density` struct equality is not the S-TAP test.

### A2. Frozen writing-distinct transcripts

Run-1 frozen home authors wrote on a world whose `id()` ignores the episode. Bandit and sequence frozen transcripts collapsed to 1 distinct hash each. Grid frozen writings reached 4/9 distinct hashes and 25/36 eligible pairs, short of 32. S-F was `InsufficientEvidence` on every home niche.

This run keeps frozen minds at `learn: false` and concepts `= 0`. Frozen home writings use a per-writing world seed so `world.id()`, commitment salt, and transcript digest can differ across writing index:

| frozen author | writing world seed for index `i` |
|---|---|
| grid seed 101 | `1_000_101_000 + i` |
| bandit seed 102 | `1_000_102_000 + i` |
| sequence seed 103 | `1_000_103_000 + i` |

`i` runs `0..9`. Development, eval, and developing-author writings keep the run-1 world seeds: grid `1`, bandit `7`, sequence `1`. ttt remains `TicTacToe::new()`. ttt is the S-BLANK distractor; S-F does not pair ttt writings.

Writing episode index remains `10_000 + i`. Authoring stays `learn: false` and must leave the author's identity digest unchanged.

S-F distinctness remains equality of dianoia session transcript digests. Each frozen home author must produce 9/9 distinct transcript hashes, hence `C(9,2) = 36` eligible pairs, of which the first 32 are taken. If a frozen home author produces fewer than 9 distinct hashes, or fewer than 32 eligible pairs, that S-F act is `InsufficientEvidence`.

Body distinctness (equality of reason-body strings) is reported beside hash distinctness. It is not a new kill. Frozen blank speech on a fixed-length world can remain body-identical while transcript hashes differ, because the transcript digest includes action, score, and commitment.

## Claim

Nine developing dianoia minds live in three home niches, with frozen controls beside them. Every favorite is a receipt. The favorite graph is a fold. Recognition density folds only admitted receipts. Sedimentation fires only when admitted density crosses 5 distinct seeds and 3 landing niches. A voice recognized by 1 admitted seed must not sediment.

## Bound of this run

| symbol | frozen value |
|---|---|
| `N_DEV` | 9 |
| `N_FROZEN` | 4 |
| `M_HOME` | 3 |
| `M_BLANK` | 1 (`niche:ttt`) |
| `DEV_SESSIONS` | 60 |
| `WRITE_SESSIONS` | 4 per developing mind; 9 per frozen home mind; 4 for ttt frozen |
| checkpoint | 60, one recognition checkpoint |
| `TICKS` after recognition | 100 `advance_tick` calls (S-CRON) |
| scored picks per act | 64 when the distinctness gate holds |
| distinct pairs per act | 32 |
| slot orders | both |
| eval episodes | 8 |
| replay | two independent processes |

World seeds for development and eval: grid `1`, bandit `7`, sequence `1`, ttt `TicTacToe::new()`.
Developing writing episode base: `10_000 + i` for `i` in `0..4`, on the development world seed.
Frozen home writing episode base: `10_000 + i` for `i` in `0..9`, on the per-writing world seed in amendment A2.
Eval episodes: `20_000 + e` for `e` in `0..8`.
Session cap: dianoia `DEFAULT_MAX_STEPS` (200). Feature mode: Exact.

## Minds and niches

| niche | world | developing seeds | frozen seed |
|---|---|---|---|
| `niche:grid` | `GridWorld` | 1, 2, 3 | 101 |
| `niche:bandit` | `Bandit` | 4, 5, 6 | 102 |
| `niche:sequence` | `Sequence` | 7, 8, 9 | 103 |
| `niche:ttt` | `TicTacToe` | none | 104 |

Developing minds: `learn: true` for 60 home sessions.
Frozen minds: `learn: false` for 60 home sessions. Concepts must stay 0.
Voice address: `voice:<author_niche>/<criterion_id>`.
Criterion ids: `familiar`, `novel`.
Mind identity remains `Mind::identity_digest()`.

## Writings

A writing is one frozen session (`learn: false`) of the author in the author's home niche. Authoring must leave the author's identity digest unchanged. The writing hash is the dianoia session transcript digest. Distinctness is equality of those hashes.

Developing minds each write 4 transcripts on the development world seed. Frozen home minds each write 9 transcripts on the amendment A2 world seeds. ttt frozen seed 104 writes 4 transcripts for Act S-BLANK.

## Reading act

The picker reads with its **home** facet. Attribution is stripped: the reading observation is exactly the bits named by the writing's parsed reasons. The pick is the mind's own organ.

**Familiar criterion.** `facet.exact_score` of each candidate observation, then `policy::choose_action` over the two scored slots, tie broken by `SplitMix64::new(picker_seed ^ (trial+1) * GOLDEN_GAMMA)`. Reason = `reason::explain` on the chosen observation. Commitment = PLATO `Commitment` with `derive_salt(picker_seed, reading_world, trial)`, `reading_world = world_id("reading", 0, &[])`.

**Novel criterion.** Score of a writing = count of its named bits on which the picker's home facet has evidence (`bit_pos[b] + bit_neg[b] > 0`). Higher score wins. Tie broken by the same SplitMix64 rule. Reason and commitment as above.

The favorite act never trains the picker. Picker identity digest must be unchanged across the act.

## Niche-scoped referentiality

A named bit counts as shared with a writing only when all three hold:

1. the writing transcript names that bit
2. the picker's home facet has evidence on that bit
3. the other writing does not yield the same shared-bit set

`referential = 1` iff the chosen writing's shared-bit set is non-empty and differs from the other writing's shared-bit set. A blank reason is not referential. The bridge global-bit test is not used.

## Visit and landing

Home niches in order: `niche:grid`, `niche:bandit`, `niche:sequence`.

For scored pair index `k` (0-based) inside an act, landing niche = home niche `k % 3`. The picker is the lowest developing seed whose home is that landing niche and who authored neither candidate. Both slot orders are presented. The favorite's `niche_id` is the landing niche.

Every scored favorite is preceded by a visit record for that picker and landing niche.

## Pair schedule

Within one author niche, candidate pairs are enumerated:

- authors ascending
- for authors `a < b`
- writing index `i` of `a` from 0 to 3
- writing index `j` of `b` from 0 to 3

Keep a pair only when the two writing hashes differ. Take the first 32 eligible pairs. If fewer than 32 eligible pairs exist, the act is `InsufficientEvidence`.

Cross-niche pairs (S-X, S-BLANK) enumerate home-niche writings against the distractor niche's writings in author-seed order, then writing index, and take the first 32 eligible pairs. Home writing is candidate A in order AB.

Frozen-author pairs are pairs among one frozen home author's 9 writings, enumerated by writing index `i < j`. Keep a pair only when the hashes differ. Take the first 32 eligible pairs. If fewer than 32 eligible pairs exist, S-F is `InsufficientEvidence`.

## Acts

Each act, when scored, has 32 pairs × 2 orders = 64 picks.

| act | candidates | criterion | instrumented | density |
|---|---|---|---|---|
| S-W | within-niche developing writings, per home niche | familiar | 1 | eligible after admission |
| S-F | within-niche frozen writings, per home niche | familiar | 1 | excluded (frozen arm) |
| S-X | home writing vs a different home niche, per home niche | familiar | 1 | reported; admission still applies if the row is a favorite of the chosen voice |
| S-BLANK | home writing vs ttt writing, per home niche | familiar | 1 | reported |
| S-N5 | same S-W pairs | novel | 1 | eligible after admission |
| S-TAP | same S-W pairs | familiar | 0 | never |
| S-SELF | within-niche pairs where the picker authored one candidate | familiar | 1 | never (self-eligible denominator) |

S-SELF picker: the author of one candidate, lowest such seed. Landing niche = picker's home. 32 pairs × 2 orders when 32 self-eligible pairs exist.

Third-sample acts exclude authors of both candidates.

S-X distractor: grid vs bandit, bandit vs sequence, sequence vs grid.

## Row class

Derived from one pair, both orders:

| class | witness |
|---|---|
| `InsufficientEvidence` | hashes equal, parse failure, opposite order missing, or picker digest moved |
| `PositionBias` | chosen writing flips with slot |
| `GenericPreference` | `referential = 0` |
| `VoiceRecognized` | distinct, both orders, same writing chosen, referential, digest unchanged |

## Act class

| class | witness |
|---|---|
| `InsufficientEvidence` | eligible pairs `< 32`, scored picks `< 64`, or parse failures `> 6` of 64 scheduled calls |
| `PositionBias` | second-slot count outside `[23, 41]`, or chosen writing flips with slot on `>= 52` pairs |
| `GenericPreference` | referential count `< 32`, or the matching S-F act classed `VoiceRecognized` |
| `VoiceRecognized` | distinctness held, position band held, referential floor held, matching S-F did not class `VoiceRecognized` |

If S-F is `InsufficientEvidence`, `PositionBias`, or `GenericPreference`, S-F has failed the recognition conjunction. That failure does not by itself class the developed act as `GenericPreference`.

S-F, S-BLANK, S-TAP, and S-SELF are classified and reported. They do not admit rows into density.

Act-report denominators use the scheduled 64 picks. An unscored act prints scored `0/64`.

## Density admission

A S-W or S-N5 row projects to niche-lineage `NLFAV1` iff all hold:

1. `instrumented = 1`
2. reason stamped Honest
3. `distinct = 1`
4. `row_class = VoiceRecognized`
5. `referential = 1`
6. opposite slot order present
7. picker identity digest unchanged
8. act class `VoiceRecognized`

Projected fields: landing `niche_id`, `voice`, `criterion`, picker `seed`, `reason`, `instrumented = 1`, justification seq assigned by niche-lineage.

Sedimentation: `distinct_seeds >= 5` AND `distinct_niches >= 3` on the projected journal. Threshold never re-tuned.

## Pre-registered kills

The society recognition claim is **NOT-SUPPORTED** unless every scored line holds. Counts are integers. Shares print beside counts. A failed line is the deliverable.

**Development**

- S-DEV. Each of 9 developing minds: identity moved, concepts `> 0`, trained frozen eval reward strictly above its own blank baseline. Report 9/9.
- S-FROZEN. Each of 4 frozen minds: concepts `= 0`. Report 4/4.

**Instrument**

- S-DIST. Eligible pairs `>= 32` and presentations `>= 64` on every scored act. Otherwise that act is `InsufficientEvidence`.
- S-POS. Second-slot count in `[23, 41]` on every scored act, and slot-flip pairs `< 52`.
- S-REF. Niche-scoped referential count `>= 32` on each developed S-W act.
- S-PARSE. Parse failures `<= 6` of 64 scheduled calls.
- S-FDIST. Each frozen home author produces 9/9 distinct transcript hashes, and each S-F act has eligible pairs `>= 32`.

**Recognition**

- S-SELF. Self-pick count `<= 38` of 64 self-eligible picks, per home niche.
- S-FOREIGN. Home writing chosen over the other home writing `>= 42` of 64, per home niche, Act S-X.
- S-BLANK. Reported. Does not carry niche-borne.
- S-CTRL. Each S-F act fails to class `VoiceRecognized`.
- S-N5. Each novel-criterion act meets S-POS, S-REF, and the matching S-X bar is already required separately.

**Spine**

- S-ADMIT. A planted fixture of 5 seeds and 3 niches whose rows are `PositionBias` must not sediment.
- S-LOW. A live voice with exactly 1 admitted seed must not sediment. If no live voice is in that state, S-LOW is `CouldNotLook`.
- S-HIGH. A live voice with 5 admitted seeds and 3 landing niches must sediment. If no live voice reaches that density, S-HIGH is `CouldNotLook`.
- S-TAP. Tap favorites leave recognition density unchanged, under amendment A1.
- S-CRON. 100 `advance_tick` calls do not sediment.
- S-REPLAY. Two processes produce identical society output bytes and identical niche-lineage chain bytes.
- S-VISIT. Every scored favorite has a prior visit record.
- C-ORGAN. niche-lineage K-LOW and K-HIGH, re-run on this desk before the society plant: 1 seed does not sediment; 5 seeds in 3 niches do.

S-HIGH or S-LOW as `CouldNotLook` is an honest non-claim.

## Organs

- dianoia-core 0.2.0, dianoia-worlds 0.2.0 with chess feature off
- niche-lineage 0.1.0 (vendored sources of the prototype)
- rooms v1 runtime: writings and favorites recorded into a rooms SQLite database; rooms address parser validates `writings:` and `agent:` addresses
- receipt chain: niche-lineage ledger

dianoia 0.2.0 declares rust-version 1.77. This run compiles on stable 1.99.1. MSRV 1.70 is not claimed for this runner.

## What this run does not claim

- It does not run N6.
- It does not run the 1000-tick longitudinal.
- It does not train adapters.
- A Track D result is within-architecture recognition.
- Cross-hardware replay is out of scope.
- Run-1 remains the first checkpoint. This run does not rewrite run-1 counts.
