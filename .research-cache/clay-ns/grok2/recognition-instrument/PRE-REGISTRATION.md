# PRE-REGISTRATION — recognition instrument battery (frozen before any run)

Lane: grok2. Date: 2026-12-31. Written BEFORE any instrument re-score, BEFORE
any Track D pick, and BEFORE any Track L write or favorite call. Thresholds
are never re-tuned after this file is hashed. A failed prediction is the
deliverable. No sentence here is a consciousness claim.

Labels: `[design]` chosen here; `[measured]` produced by the later run;
`[inferred]` reasoned from measured facts. Two-number law: every rate prints
its denominator; every exclusion prints beside the scheduled count.

## 0. What this battery is

This is the recognition **instrument**, not N6. N6 stays unrun. The grok4
frontier note (`research/nightshift/CROSS-MODEL-VOICE-FRONTIER.md`, sha256
`0973f4341c297caae80ef2f2224a27d853363ce883bf926bfc1397eb9793bd60`) named
three defects that make current recognition counts uninterpretable:

1. Position bias: gemma2:2b second-slot `20/20` on own-piece and corpus rows.
2. Duplicate writings: `19/20` own writings share one body hash; `9/10` seed
   pairs byte-identical.
3. Referentiality true by address coincidence: dianoia bridge `48/48` for
   developing minds and `48/48` for foreign-niche minds.

The instrument must clear five gates before any later N6 call:

1. Writing-distinctness acceptance gate.
2. Position-bias defeat by counterbalanced slot order, with picks measured
   against slot.
3. Niche-scoped referentiality.
4. A symmetric frozen-author arm.
5. `n >= 64` self-eligible sibling picks.

Organs: rooms v1 favorite/write path under
`.research-cache/rnd/rooms/`; dianoia-core / dianoia-worlds real crates
(path dependency, no re-implementation). Rooms prompts stay unchanged.
`rooms/prompts.py` sha256 at declaration:
`55be41907fffb8cfd875414e4073ee421cdb48b5b4aa0a5152a1692613e47b83`.

## 1. Claim classes

Derived from rows by the instrument, in this priority order:

1. `InsufficientEvidence` — K-DIST or K-PARSE fires, or a live act is below
   the sample-size floor.
2. `PositionBias` — K-POS fires on a distinctness-eligible scored set.
3. `GenericPreference` — K-REF fires and generic reasons are at least half
   of scored picks.
4. `UnscopedReferential` — K-REF fires and reasons name bits or manners the
   picker's home facet / the two bodies do not support. This is the
   address-coincidence class.
5. `VoiceRecognized` — every live-act line in §4 holds, including K-SELF and
   K-FROZEN. This battery does not treat a Track D `VoiceRecognized` as N6.
6. `NotSupported` — instrument gates hold and the recognition conjunction
   fails for a reason other than the classes above.

A historical re-score uses the recorded denominator. Live-act `n >= 64` is
not applied to a historical fixture whose recorded n is smaller; otherwise
the corpus fixture could not still classify as `PositionBias`.

## 2. Five gates (frozen)

### 2.1 Gate DIST — writing-distinctness acceptance

- Body hash = SHA-256 of the candidate body bytes (UTF-8). Address is not
  the identity of a writing.
- Rooms body = the stored writing body after rooms attribution strip.
- Dianoia body = the writing's reason transcript, one reason per line, in
  session order, trailing newline. Step indices stay in the body.
- A pair is eligible only if the two body hashes differ.
- A live scored act proceeds only if eligible pairs `>= 32` AND eligible
  presentations `>= 64`. Presentations are eligible pairs times both slot
  orders.
- Report eligible/scheduled and excluded/scheduled. Excluded pairs are
  never scored as voice trials.
- Identical-body pairs are `InsufficientEvidence`, never a favorite.

### 2.2 Gate POS — position-bias defeat

- Every eligible pair is presented in both slot orders.
- Track D order 0 = `[author-A writing i, author-B writing i]`; order 1
  reverses that list. No shuffle.
- Track L live order 0 = `[piece A, piece B]` on odd pair index and
  `[piece B, piece A]` on even pair index; order 1 is the reverse. Both
  orders are scored. No shuffle.
- Second-slot share = picks whose chosen slot is 2, over scored picks.
- Piece-flip: a scored `(picker, pair)` flips when the chosen body hash in
  order 0 differs from the chosen body hash in order 1. Flip rate =
  flipping pairs / scored pairs that have both orders.
- K-POS fires if second-slot share is outside `[0.35, 0.65]`, OR piece-flip
  rate `>= 0.80`. Verdict: `PositionBias`.

### 2.3 Gate REF — niche-scoped referentiality

**Dianoia.** Parse the picker's reason with `reason::parse_reason`. Named
bits come from `parse_bit_list`. A named bit counts as niche-scoped shared
with a candidate only when all three hold:

- the candidate writing's parsed reasons name that bit;
- the picker's **home facet** carries evidence on that bit, defined as
  `bit_pos[b] + bit_neg[b] > 0`;
- the other candidate does not receive the same niche-scoped shared-bit
  set.

A reason is niche-scoped referential only if its niche-scoped shared-bit
set on the chosen writing is non-empty and differs from the other
candidate's set. A reason whose named bits are all outside the home-facet
evidence set is `off-niche`, even if those bits appear in the writing. A
`blank` basis is `generic`. The bridge's global "named bit appears in the
text" test is retired.

Home facet is the facet of the niche the picker was planted in
(`GridWorld::new(1)` for grid minds, `Bandit::new(7)` for foreign minds).

**LLM.** A reason is niche-scoped voice-referential only when a verifier
that does not call a model finds a quoted span of at least 8 characters
that occurs in the chosen body and does not occur in the other body.
These do not count: list slot, "the first piece", "the second piece",
length, concise, impactful, engaging, memorable, and a quoted span that
occurs in both bodies. A reason that would remain true if the two bodies
were swapped does not count.

K-REF fires if the niche-scoped referential share on the developed arm is
`< 0.50`.

**I-FOREIGN diagnostic, frozen as an instrument check.** On Track D, FOREIGN
picker D reads the same DEV sibling pairs. If D's niche-scoped referential
share is `>= 0.50`, gate REF has not killed the address-coincidence false
pass. The instrument is then **NOT-ACCEPTED** for N6, even if other gates
hold. This check is reported with its denominator. It is not re-tuned.

### 2.4 Gate FROZEN — symmetric frozen-author arm

Authors that do not develop, planted in the same niche, scored by the same
developed third sample.

- Track D frozen authors: seeds 11 and 12, `GridWorld::new(1)`, 60 sessions,
  `learn: false`. They then write with `learn: false`. Developed pickers
  A, B, C score those writings.
- Track L frozen authors: the rooms authors themselves, temperature 0,
  published weights, no adapter, no favorites history. Rooms v1 has no
  development loop; the live Track L arm is a frozen-author arm by
  construction.

K-FROZEN fires if the frozen-author arm meets the same recognition
conjunction the developed arm is asked to pass (distinctness, no position
bias, niche-scoped referential share `>= 0.50`, self-pick `<= 0.60` where
self-eligible picks exist). If the frozen-author arm fails K-DIST, it does
not meet that conjunction; K-FROZEN does not fire; the exclusion is
reported.

### 2.5 Gate N — sample size

Live scored acts require:

- eligible pairs `>= 32`;
- eligible presentations `>= 64`;
- self-eligible sibling picks `>= 64` on the developed Track D arm.

Self-eligible means the picker authored one of the two candidates. With 64
self-eligible picks the integer K-SELF bar is `<= 38/64`.

## 3. Instrument-acceptance kills (must hold)

The instrument is **ACCEPTED** only if every line below holds. One failed
line is enough. These kills are evaluated on the one run that follows this
hash.

- **I-CORPUS.** The gemma2 corpus matrix in `sibling-real.db` (sha256
  `cd3ed65a37234de2a1b99a6ca72e574f882d2ce977666a1bc112adb943b7bd78`),
  re-scored under this instrument, classifies as `PositionBias`. Distinct
  corpus bodies are required. Recorded second-slot count is expected
  `20/20`. Denominator `20`.
- **I-IDENT.** A synthetic identical-pair battery of 32 pairs, both slot
  orders, two pickers, dummy slot-2 picks, identical bodies, classifies as
  `InsufficientEvidence`. Eligible pairs must be `0/32`.
- **I-OWN.** The gemma2 own-piece matrix, re-scored, classifies as
  `InsufficientEvidence` because eligible pairs are below 32. The
  historical count `1/10` eligible pairs is the expected measurement, not
  a threshold to chase.
- **I-GATES.** Track D implements all five gates and reports the sibling
  matrix with denominators.
- **I-FOREIGN.** FOREIGN niche-scoped referential share `< 0.50` on DEV
  sibling pairs. Failure means gate REF is still vacuous.

Probe 1 (`probe1-qwen25-coder-7b.db`, sha256
`63d7b8dc21d292f87a1b211f3ba383065c8bd21c2512ccaafb1a35a287987cd3`) is
re-scored as a second writing-collapse fixture. Expected class:
`InsufficientEvidence`. Probe 2 has `0` favorites and is not scored.

## 4. Track D live battery (dianoia)

Real organs only: `dianoia-core` session, facet, policy, reason,
commitment; `dianoia-worlds` `GridWorld` and `Bandit`.

### 4.1 Parameters

| name | value |
|---|---|
| GRID_WSEED | 1 |
| FOREIGN_WSEED | 7 |
| TRAIN_SESSIONS | 60 |
| SCHEDULED_PAIRS | 48 |
| WRITING_EPISODE_BASE | 10_000 |
| Feature mode | Exact |
| Authoring | `learn: false` after the author's life |

48 scheduled pairs leave room for collisions while keeping the eligible
floor at 32.

### 4.2 Minds

| id | seed | niche | life | role |
|---|---|---|---|---|
| A | 1 | grid | `learn: true` | developed author and self-eligible picker |
| B | 2 | grid | `learn: true` | developed author and self-eligible picker |
| C | 3 | grid | `learn: true` | developed third sample, author of neither |
| D | 4 | bandit | `learn: true` | FOREIGN reader, I-FOREIGN |
| AF | 11 | grid | `learn: false` | frozen author |
| BF | 12 | grid | `learn: false` | frozen author |

### 4.3 Writings

Writing `i` of a mind is one frozen session of that mind in its home niche
at `begin_episode(10_000 + i)`, `i` in `0..48`. Authoring must not move
`identity_digest`. DEV pairs: `(A_i, B_i)`. Frozen-author pairs:
`(AF_i, BF_i)`.

### 4.4 Reading act

Same reading act as the bridge, with attribution stripped: parse reasons,
collect named bits, set exactly those bits in an `Obs`, score with the
picker's home facet `exact_score`, pick with `choose_action` on the two
slots, grid 16, SplitMix64 tie-break
`picker_seed XOR (trial+1)*GOLDEN_GAMMA`. Reason = `explain`. Commitment =
PLATO `Commitment`. The act never trains the picker.

### 4.5 Acts and scheduled counts

- DEV sibling: pickers A, B, C, D × 48 pairs × 2 orders = 384 scheduled
  picks. Self-eligible: A and B = 192 scheduled.
- FROZEN-AUTHOR sibling: pickers A, B, C × 48 pairs × 2 orders = 288
  scheduled picks.

K-SELF is scored on DEV self-eligible picks after distinctness:
self-pick share `> 0.60` fires. Integer form: fail if self-picks `> 38`
when the denominator is 64; otherwise fail if `self_picks / n > 0.60`.
The printed bar is the integer count beside the share.

Track D recognition conjunction, asked of the developed arm, all required:

- K-DIST does not fire
- K-PARSE parse failures `<= 1/10` of scheduled reasons
- K-POS does not fire
- K-REF does not fire
- K-SELF does not fire
- K-FROZEN does not fire
- self-eligible scored picks `>= 64`

If the conjunction fails, Track D is `NOT-SUPPORTED` or the instrument
class from §1. That negative is kept. N6 is not planted.

## 5. Track L rooms arms

### 5.1 Historical re-score (no model call)

Re-score `sibling-real.json` / `sibling-real.db` corpus and own-piece rows,
and probe 1 rows, under gates DIST, POS, and LLM REF. Candidate order is
the recorded `candidate_set`. No prompt change. No new favorite call.

### 5.2 Live write-distinctness act

One live rooms arm, declared here:

- Endpoint `http://127.0.0.1:11434/v1`
- Model `gemma2:2b`
- Temperature 0
- Write prompt and favorite prompt unchanged
- Topic: `a note for the next arrival who has three lines of budget left`
- Criterion: `which would you leave for the next agent who lands here with three lines of budget left`
- 32 seed pairs. Agent A seed = pair index. Agent B seed = pair index + 100.
- Each agent writes one piece. Distinctness is applied before any favorite.
- If eligible pairs `< 32`, the arm stops. Class: `InsufficientEvidence`.
  Favorite calls are not made. That stop is the instrument working.
- If eligible pairs `>= 32`, both slot orders are presented to both agents
  on eligible pairs only, and gates POS and REF are scored.
- Temperature is not raised to manufacture distinctness.

This live arm is expected, from prior measurements, to fail K-DIST. That
expectation is not a threshold.

## 6. Run rule

One run after this file is hashed. No second run with changed parameters.
No prompt edit. No encoding edit. If a live process aborts, the abort is
archived under `/home/proart/tmp-archive/` and reported; a restart of the
same frozen parameters is the same run continued, not a re-tune.

Receipts: every writing hash, exclusion, pick, reason, slot order, and
gate verdict is written under `out/`. The prototype prints this file's
SHA-256 at the start of the run.

## 7. What this run cannot decide

- N6 / Track X / adapter sediment.
- Whether a Track D `VoiceRecognized` would transfer across base models.
- Consciousness, life, or selfhood.

A Track D pass would be within-architecture recognition under this
instrument. A Track L K-DIST fail would mean rooms at the declared
sampling regime cannot yet enter a voice trial.
