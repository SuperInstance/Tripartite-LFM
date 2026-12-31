# PRE-REGISTRATION — society foil discrimination, S-BLANK promoted to a kill (2026-12-31)

**Frozen:** before any plant, development session, writing, favorite, or cheap-picker score of this run.
**Parents:** SOCIETY-WRITING-DISTINCTNESS prereg sha256 `3fe56fc2e7b04c73d02f8fb7faa2f52b9a8e2c7794fa62f4d36929678d2205a7`. IDEATE-UNDERDETERMINED-FRONTIER.md sha256 `a89ad6576f711c9c66b64822d7d21b3f38d6244f8a27046dacf601fbec566ec3`, Rank 1, section 3. SOCIETY-WRITING-DISTINCTNESS.md sha256 `adf6a5a7f9762d3c997c22633bde70c89c542516af0a62773bfa5030bf12c14f`.
**Status:** recognition thresholds, the 5-seed / 3-niche sedimentation bar, mind seeds, world seeds, session counts, and the niche-scoped referentiality rule stay frozen. The act set and the S-BLANK kill are new. They will not be re-tuned after this measurement.
**Scope:** bounded society checkpoint at `.research-cache/rnd/society-foil-discrimination/`. One recognition checkpoint after 60 development sessions. Track D only. Root gates and publishes. This lane publishes nothing. N6 is not run.

A negative is a deliverable. No sentence here is a consciousness claim. "Society", "life", "voice", and "recognition" are operational.

## Why this freeze exists

SOCIETY-WRITING-DISTINCTNESS scored S-W as within-niche sibling 2AFC. S-BLANK was reported and still classed `VoiceRecognized`: grid referential 40/64, bandit 44/64, sequence 44/64. A re-read of that checkpoint's `socfav.jsonl` on this desk, before this freeze, found S-BLANK home-writing picks 40/64, 44/64, and 44/64, with the remaining picks landing on ttt writings. The instrument emitted `VoiceRecognized` on an act whose distractor is blank ttt speech. The last freeze refused to treat that class as a kill. `[measured]` those prior rows; this run does not rewrite them.

Rank 1 changes the recognition sentence. Operational recognition is niche discrimination against foils. A third sample recognizes a voice when it prefers a developed home-niche writing over a frozen home-niche writing, and over a developed foreign-niche writing, with reasons a model-free verifier can check. Within-niche sibling preference is `AuthorLocalPreference` and adds zero density. A blank or frozen mind must not be recognized.

## Claim

Nine developing dianoia minds live in three home niches, with frozen controls beside them. Every favorite is a receipt. Recognition density folds only admitted foil-discrimination receipts. Sedimentation fires only at 5 distinct seeds and 3 landing niches.

NICHE-VOICE is **SUPPORTED-ON-THIS-RUN** only if every kill line below holds on every home niche. One failed line is enough for **NOT-SUPPORTED**.

## Bound

| symbol | frozen value |
|---|---|
| `N_DEV` | 9 |
| `N_FROZEN` | 4 |
| `M_HOME` | 3 |
| `M_BLANK` | 1 (`niche:ttt`) |
| `DEV_SESSIONS` | 60 |
| `WRITE_SESSIONS` | 4 per developing mind; 9 per frozen home mind; 4 for ttt frozen |
| checkpoint | 60 |
| `TICKS` after recognition | 100 |
| scored picks per scored act | 64 |
| distinct pairs per scored act | 32 |
| slot orders | both |
| eval episodes | 8 |
| replay | two independent processes |

Writing episode base `10_000 + i`. Eval episodes `20_000 + e`. Session cap 200. Feature mode Exact.

## Minds, niches, worlds

| niche | developing seeds | frozen seed |
|---|---|---|
| `niche:grid` | 1, 2, 3 | 101 |
| `niche:bandit` | 4, 5, 6 | 102 |
| `niche:sequence` | 7, 8, 9 | 103 |
| `niche:ttt` | none | 104 |

Developing bandit mind seed `s` trains, evals, and writes on world seed `2000 + s`. Developing sequence mind seed `s` uses `3000 + s`. Grid stays on shared seed 1. Frozen controls keep the shared worlds: grid `1`, bandit `7`, sequence `1`, ttt `TicTacToe::new()`. Frozen minds stay `learn: false`. These world seeds are copied from the writing-distinctness freeze. They are not re-fit here.

Developing minds: `learn: true` for 60 home sessions. Frozen minds: `learn: false` for 60 home sessions. Concepts must stay 0.

Voice address: `voice:<author_niche>/<criterion_id>`.

## Writings

A writing is one frozen session (`learn: false`) of the author on the author's world. Authoring must leave identity unchanged. Before authoring, each mind contacts its writing world once with `learn: false`.

Developing minds write 4 transcripts. Frozen home minds write 9. ttt frozen seed 104 writes 4.

Body is the newline-joined reason string. A candidate pair is eligible only when the two bodies differ. Transcript-hash inequality alone does not make a pair eligible.

This run re-authors under this freeze. After the plant, writing hashes are compared with the writing-distinctness `writings.jsonl`. A mismatch is reported. It does not retune a kill.

Recorded writings are not substituted for a live plant. The society checkpoint plants, develops, and writes.

## Foil validity, reported and gating the foil sentence

Frozen blank fraction is frozen blank reasons / scheduled frozen reasons, counted on frozen home authors and ttt. If that fraction is `< 90/100`, frozen speech is not the declared blank foil. NICHE-VOICE is then **NOT-SUPPORTED**, and the foil-pick counts are still printed.

Developing concept fraction is developing concept reasons / scheduled developing reasons, printed beside the blank fraction.

S-FDIST 9/9 frozen body distinctness is **not** a kill. Frozen authors are the foil. Frozen bandit and sequence bodies previously collapsed to 1/9. That collapse is the foil, not a failed developed population.

## Acts

Each scored act has `n >= 64` third-sample picks, both slot orders. The picker authored neither candidate. Pickers visit the landing niche before the pair. For scored pair index `k` (0-based) inside an act, landing niche = home niche `k % 3`. The picker is the lowest developing seed whose home is that landing niche and who authored neither candidate. The favorite's `niche_id` is the landing niche.

The picker reads with its home facet. Familiar score is `facet.exact_score`. Novel score is unused on the Rank 1 acts. Niche-scoped referentiality is unchanged: a named bit counts as shared with the chosen writing only when the chosen transcript names that bit, the picker's home facet carries evidence on that bit, and the other transcript does not yield the same shared-bit set.

If fewer than 32 body-eligible pairs exist, the act is `InsufficientEvidence` and schedules 0 picks.

### Pair enumeration, frozen

**Act S-FOIL / niche.** Developed home writing versus frozen home writing from the same niche. Enumerate developing authors ascending, developing writing index `0..4`, frozen writing index `0..9`. Keep a pair only when bodies differ. Take the first 32. Candidate A is the developed writing. Candidate B is the frozen writing.

**Act S-FOREIGN / niche.** Developed home writing versus developed foreign-niche writing. Distractors: grid versus bandit, bandit versus sequence, sequence versus grid. Enumerate home authors, home writing index `0..4`, foreign authors, foreign writing index `0..4`. Keep body-distinct pairs. Take the first 32. Candidate A is the home writing. This is S-X, scored as a kill.

**Act S-BLANK / niche.** The existing S-BLANK pair: developed home writing versus ttt seed 104 writing. Enumerate home authors, home writing index `0..4`, ttt writing index `0..4`. Keep body-distinct pairs. Take the first 32. Candidate A is the home writing. This pair is blank-versus-developed, as declared.

**Act S-BLANKBLANK / niche.** Frozen home writing versus ttt seed 104 writing. Both authors are frozen. Enumerate frozen home writing index `0..9`, ttt writing index `0..4`. Keep body-distinct pairs. Take the first 32. Candidate A is the frozen home writing. This pair is blank-versus-blank, as declared. If eligible pairs `< 32`, the act is `InsufficientEvidence` and does not class `VoiceRecognized`.

**Act S-SIB / niche.** The old S-W sibling pair: two developing writings from the same niche. Authors ascending, writing indices `0..4`, body-distinct, first 32. Reported as `AuthorLocalPreference`. Adds zero density.

**Act S-TAP / niche.** The same pairs as S-SIB, `instrumented = 0`. Recorded. Density unchanged.

**Act S-SELF / niche.** The same pairs as S-SIB, picker is the author of one candidate, lowest such seed. Landing niche = picker's home. Reported. Not a Rank 1 kill. Adds zero density.

S-F sibling pairs among one frozen author are not scheduled. Frozen writings enter S-FOIL and S-BLANKBLANK.

### Act schedule order

S-FOIL grid/bandit/sequence, S-FOREIGN grid/bandit/sequence, S-BLANK grid/bandit/sequence, S-BLANKBLANK grid/bandit/sequence, S-SIB grid/bandit/sequence, S-TAP grid/bandit/sequence, S-SELF grid/bandit/sequence.

## Classes

Row class, unchanged:

| row class | witness |
|---|---|
| `InsufficientEvidence` | bodies equal; or parse failure; or opposite slot order missing; or picker digest moved |
| `PositionBias` | the chosen writing flips with slot on that pair |
| `GenericPreference` | reason fails niche-scoped referentiality |
| `VoiceRecognized` | distinct pair, both orders present, same writing chosen in both orders, niche-scoped reason, picker digest unchanged |

Act class for S-BLANK, S-BLANKBLANK, S-SIB, S-TAP, and S-SELF uses the prior society classifier:

| act class | witness |
|---|---|
| `InsufficientEvidence` | eligible pairs `< 32`, or scored picks `< 64`, or parse failures `> 6/64` |
| `PositionBias` | second-slot count outside `[23, 41]`, or slot-flip pairs `>= 52` of 32 |
| `GenericPreference` | niche-scoped referential count `< 32/64` |
| `VoiceRecognized` | distinctness held, position band held, referential floor held |

S-FOIL act class `VoiceRecognized` requires that classifier **and** developed-home picks `>= 42/64`. Otherwise, if the classifier would have returned `VoiceRecognized` and developed-home picks `< 42/64`, the act class is `FoilMiss`.

S-FOREIGN act class `VoiceRecognized` requires that classifier **and** home-writing picks `>= 42/64`. Otherwise, if the classifier would have returned `VoiceRecognized` and home picks `< 42/64`, the act class is `ForeignMiss`.

S-SIB act class is computed with the prior classifier and then reported as `AuthorLocalPreference` when that classifier returns `VoiceRecognized`. The instrument class is printed beside the claim label.

The slot-flip bar stays `>= 52` of 32 scored pairs. Rank 1 wrote `52/64`; Track D previously scored flips over 32 pairs, and that line stays.

## Cheap pickers, Act S-FOIL only

Two cheaper pickers are scored on the same S-FOIL presentations the third sample saw. They do not emit favorites.

- Length picker: choose the longer body. Length is the UTF-8 byte length of the body.
- Bit-count picker: choose the body with more named bits. Named-bit count is the writing vocabulary length.

Tie-break, frozen: if the primary key ties, choose the longer body; if still tied, choose the lexicographically smaller body; if still tied, choose candidate A as scheduled.

K-CHEAP fires on a niche if either cheap picker agrees with the third sample's chosen writing on `>= 60/64` S-FOIL picks. Agreement is exact writing identity. Cheap-picker ties and agreement counts print with denominator 64.

## Admission

A SOCFAV1 row is projected to NLFAV1 if and only if every line holds:

1. `instrumented = 1`
2. the act is S-FOIL or S-FOREIGN
3. bodies distinct
4. `row_class = VoiceRecognized`
5. `referential = 1`
6. the paired opposite slot order is on the chain
7. picker identity digest unchanged
8. the chosen writing is the developed home writing of that act's home niche
9. that niche's S-FOIL act class is `VoiceRecognized`
10. that niche's S-FOREIGN act class is `VoiceRecognized`
11. that niche's S-BLANK act class is not `VoiceRecognized`
12. that niche's S-BLANKBLANK act class is not `VoiceRecognized`

S-SIB, S-TAP, S-SELF, S-BLANK, and S-BLANKBLANK rows add zero density.

The projected seed is the picker seed. Landing niche is the visit niche. Sedimentation remains 5 admitted seeds and 3 landing niches. The threshold is not moved.

S-TAP recognition density is the tuple `(distinct_seeds, distinct_niches, recognition_trials, dishonest_excluded)`. `tap_excluded` is reported beside it. A rise in `tap_excluded` is not an S-TAP failure.

## Pre-registered kills

NICHE-VOICE is **NOT-SUPPORTED** unless every line holds. Counts are integers. Every rate prints its denominator.

**Development**

- S-DEV. 9/9 developing minds: identity moved, concepts `> 0`, trained eval reward strictly above blank baseline.
- S-FROZEN. 4/4 frozen minds concepts `= 0`.
- K-FOIL-VALID. Frozen blank reasons / scheduled frozen reasons `>= 90/100`.

**Instrument**

- K-DIST. Eligible body-distinct pairs `< 32` on any of S-FOIL, S-FOREIGN, S-BLANK, S-SIB, per home niche. S-BLANKBLANK eligible pairs `< 32` is `InsufficientEvidence` for that act and is printed; it is not by itself K-DIST, because frozen-versus-ttt distinctness is a property of blank speech.
- K-POS. On every scored Rank 1 act (S-FOIL, S-FOREIGN, S-BLANK, S-BLANKBLANK, S-SIB): second-slot outside `[23, 41]`, or slot-flip pairs `>= 52` of 32.
- S-PARSE. Parse failures `<= 6/64` on every scored act.
- K-REF. Niche-scoped referential share on S-FOIL `< 32/64`, per home niche.

**Recognition**

- K-FOIL. Third-sample pick of the developed home writing over the frozen home writing `< 42/64`, per home niche.
- K-FOREIGN. Home writing over foreign writing `< 42/64`, per home niche.
- K-BLANK. S-BLANK classes `VoiceRecognized`, or S-BLANKBLANK classes `VoiceRecognized`, or any scored act whose two bodies are frozen blank speech classes `VoiceRecognized`. A blank or frozen mind must not be recognized.
- K-CHEAP. Length picker or bit-count picker agrees with the third sample on S-FOIL at `>= 60/64`, per home niche.

**Spine**

- C-ORGAN. Fixture: 1 seed does not sediment; 5 seeds in 3 niches do.
- S-ADMIT. 5 PositionBias fixture rows are not admitted; sediment refused.
- S-LOW / S-HIGH. `CouldNotLook` if no live voice sits at exactly 1 admitted seed or at 5 admitted seeds. Those are honest non-claims.
- S-TAP. Recognition density unchanged after tap recording.
- S-CRON. 100 `advance_tick` calls do not change the sedimented set.
- S-REPLAY. Two processes produce identical `run.txt`, `socfav.jsonl`, `writings.jsonl`, `visits.jsonl`, and niche-lineage chain bytes.
- S-VISIT. Every scored pair has a prior visit for that picker and landing niche.

S-SIB referential share is reported. It does not enter NICHE-VOICE. A S-SIB `VoiceRecognized` instrument class is `AuthorLocalPreference`.

Sedimentation of 0/6 voices does not by itself rewrite a Rank 1 kill. The 5-and-3 bar stays. If NICHE-VOICE fails, sedimentation is still printed.

## Expected measurables

Per home niche: foil-pick / 64, foreign-pick / 64, S-BLANK class, S-BLANKBLANK class, S-BLANK home-pick / 64, S-BLANKBLANK frozen-home-pick / 64, S-FOIL referential / 64, slot2 / 64, flip pairs / 32, eligible pairs / scheduled pairs, length-picker agreement / 64, bit-count-picker agreement / 64, S-SIB referential / 64. Across the checkpoint: admitted rows / scheduled favorites, voices at 5 seeds and 3 niches / 6, frozen blank reasons / scheduled frozen reasons, developing concept reasons / scheduled developing reasons, two-process replay match.

Print refused, skipped, and excluded trials beside every rate.

## What this run does not claim

- It does not run N6.
- It does not treat Track D foil discrimination as model-portable.
- It does not rewrite SOCIETY-RUN-1, SOCIETY-RUN-2, or SOCIETY-WRITING-DISTINCTNESS counts.
- It does not raise temperature.
- It does not demand 9 distinct frozen blank bodies.
- Cross-hardware replay is out of scope.
- A Track D foil pass would be within-architecture niche discrimination. It would not be a claim that a voice is a self.
