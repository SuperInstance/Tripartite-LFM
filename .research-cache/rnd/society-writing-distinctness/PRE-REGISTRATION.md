# PRE-REGISTRATION — society writing-distinctness checkpoint (2026-12-31)

**Frozen:** before any plant, development session, writing, or favorite of this society run.
**Parents:** SOCIETY-RUN-2 prereg sha256 `5900be068195887929a71ec4b3599972c697c2426aefd66365483f78f42628db`. Diagnostic prereg sha256 `ef30517f31f2a340aa90d547121f522bd27a70dcc29b5cdf3fe35a3e5a2cb0de`, frozen 2026-12-31T12:33:44Z, measured before this registration.
**Status:** recognition thresholds, the 5-seed / 3-niche sedimentation bar, mind seeds, session counts, and admission rules stay frozen. The writing and niche amendments below follow the diagnostic counts. They will not be re-tuned after this society measurement.
**Scope:** bounded society checkpoint at `.research-cache/rnd/society-writing-distinctness/`. One recognition checkpoint after 60 development sessions. Root gates and publishes. This lane publishes nothing.

A negative is a deliverable. No sentence here is a consciousness claim. "Society", "life", and "voice" are operational.

## Diagnosis used to choose the amendments

The diagnostic battery measured grammar, development length, and niche. Counts below are from that battery and from SOCIETY-RUN-2 writings. They are inputs to this design.

**Grammar.** Train-0 minds emitted blank on 3390/3390 scheduled reasons. Frozen minds at lengths 0, 60, and 200 kept concepts 0 and blank speech on 883/883 reasons at each length. The closed grammar emits `explore blank` when the mind has no signal.

**Development length.** Developing minds at 10 sessions already spoke concept reasons. Bandit body distinctness was 12/12 at lengths 10, 60, and 200. Bandit pairwise writing bit-set equality stayed 66/66 at lengths 10, 60, and 200. Length 200 did not split the shared bandit bit set.

**Niche.** On the shared bandit world seed 7, all 12 developing writings named one bit set, and cross-author bit-set equality was 48/48. Per-author bandit world seeds `2000 + mind seed` dropped pairwise bit-set equality to 34/66 and cross-author equality to 16/48. Per-author sequence world seeds lowered mean bit-set Jaccard from 865 to 797 milli. Per-author grid world seeds dropped developing grid body distinctness from 9/12 to 6/12. Grid therefore keeps shared world seed 1.

**Body versus hash.** SOCIETY-RUN-2 frozen bandit and sequence transcript hashes were 9/9 distinct while bodies stayed 1/9. Hash distinctness without body distinctness is not writing distinctness.

## Amendments, frozen before any plant

### A1. Richer bandit and sequence niches

Developing authors train, eval, and write on a per-author world seed:

| niche | developing mind seed `s` | world seed |
|---|---|---|
| grid | 1, 2, 3 | `1` (shared; unchanged) |
| bandit | 4, 5, 6 | `2000 + s` |
| sequence | 7, 8, 9 | `3000 + s` |

Frozen controls keep the shared worlds: grid `1`, bandit `7`, sequence `1`, ttt `TicTacToe::new()`. Frozen minds stay `learn: false`.

A niche remains the home family. Each developing bandit or sequence mind holds its own world instance inside that family. The picker still reads with its home facet.

### A2. Body-distinct writing gate

A candidate pair is eligible only when the two writing bodies differ. Body is the newline-joined reason string. Transcript-hash inequality alone does not make a pair eligible.

S-BDIST HOLD iff each developing home niche has developing body distinctness 12/12 and at least 32 body-eligible within-niche pairs.

S-FDIST HOLD iff each frozen home author has body distinctness 9/9 and at least 32 body-eligible pairs among its 9 writings. Frozen writings use the author's shared home world. The SOCIETY-RUN-2 per-index frozen world seeds are retired, because they changed hashes while leaving bandit and sequence bodies identical.

### A3. Development length stays 60

Train length remains 60. Length 200 is not used. The diagnostic measured no bandit bit-set split at length 200.

### A4. Recognition bars unchanged

Second-slot band `[23, 41]`. Slot-flip kill `>= 52`. Referential floor `32/64`. Self-pick `<= 38/64`. Home bar `>= 42/64`. Parse-fail `<= 6/64`. Sedimentation `5` admitted seeds and `3` landing niches. S-TAP uses the SOCIETY-RUN-2 recognition-density tuple and reports `tap_excluded` beside it.

## Claim

Nine developing dianoia minds live in three home niches, with frozen controls beside them. Every favorite is a receipt. Recognition density folds only admitted receipts. Sedimentation fires only at 5 distinct seeds and 3 landing niches.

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
| scored picks per act | 64 when the body-distinctness gate holds |
| distinct pairs per act | 32 |
| slot orders | both |
| eval episodes | 8 |
| replay | two independent processes |

Writing episode base `10_000 + i`. Eval episodes `20_000 + e`. Session cap 200. Feature mode Exact.

## Minds and niches

| niche | developing seeds | frozen seed |
|---|---|---|
| `niche:grid` | 1, 2, 3 | 101 |
| `niche:bandit` | 4, 5, 6 | 102 |
| `niche:sequence` | 7, 8, 9 | 103 |
| `niche:ttt` | none | 104 |

Developing minds: `learn: true` for 60 home sessions on the amendment A1 world.
Frozen minds: `learn: false` for 60 home sessions on the shared world. Concepts must stay 0.
Voice address: `voice:<author_niche>/<criterion_id>`.

## Writings

A writing is one frozen session (`learn: false`) of the author on the author's amendment A1 world. Authoring must leave identity unchanged. Before authoring, each mind contacts its writing world once with `learn: false`.

Developing minds write 4 transcripts. Frozen home minds write 9. ttt frozen seed 104 writes 4.

## Reading, visits, pairs, acts, admission

Unchanged from SOCIETY-RUN-2, except pair eligibility uses body inequality.

The picker reads with its home facet. Familiar score is `facet.exact_score`. Novel score is the count of named bits on which the home facet has evidence. Niche-scoped referentiality is unchanged.

Landing niche for scored pair `k` is home niche `k % 3`. Third-sample picker is the lowest developing seed whose home is that landing niche and who authored neither candidate.

Within-niche pairs: authors ascending, writing indices `0..4`, keep a pair only when bodies differ, take the first 32. Frozen-author pairs: writing index `i < j`, keep a pair only when bodies differ, take the first 32.

Acts: S-W, S-F, S-X, S-BLANK, S-N5, S-TAP, S-SELF. S-F, S-BLANK, S-TAP, and S-SELF do not admit rows into density.

Admission and sedimentation are unchanged. Threshold never re-tuned.

## Pre-registered kills

SOCIETY-RECOGNITION is **NOT-SUPPORTED** unless every scored S-W and S-N5 act classes `VoiceRecognized`. A failed line is the deliverable.

- S-DEV. 9/9 developing minds: identity moved, concepts `> 0`, trained eval reward strictly above blank baseline, each on that mind's amendment A1 world.
- S-FROZEN. 4/4 frozen minds concepts `= 0`.
- S-BDIST. Each developing home niche body distinct 12/12 and body-eligible pairs `>= 32`.
- S-FDIST. Each frozen home author body distinct 9/9 and body-eligible pairs `>= 32`.
- S-DIST, S-POS, S-REF, S-PARSE, S-SELF, S-FOREIGN, S-BLANK, S-CTRL, S-N5 as in SOCIETY-RUN-2.
- S-LOW, S-HIGH, S-TAP, S-CRON, S-REPLAY, S-VISIT, S-ADMIT, C-ORGAN as in SOCIETY-RUN-2.

S-HIGH or S-LOW as `CouldNotLook` is an honest non-claim.

## What this run does not claim

- It does not run N6.
- It does not rewrite SOCIETY-RUN-2 counts.
- Frozen blank speech is the grammar result. This run does not treat hash-distinct blank transcripts as distinct writings.
- Cross-hardware replay is out of scope.
