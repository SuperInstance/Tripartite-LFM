# PRE-REGISTRATION — recognition instrument v2, independent niche evidence

Lane: grok2. Date: 2026-12-31. Written BEFORE the recorded-bridge re-score
under this rule and BEFORE the live probe. Thresholds are never re-tuned
after this file is hashed. A failed separation is the deliverable. No
sentence here is a consciousness claim.

Labels: `[design]` chosen here; `[measured]` produced by the later run;
`[inferred]` reasoned from measured facts. Two-number law: every rate prints
its denominator; every exclusion prints beside the scheduled count.

## 0. What failed in v1

v1 pre-registration sha256
`2db01c1471c9d6862a556074ba97b12daee235f4effd4241b1996fa8720c3de5`.
v1 Gate REF counted a named bit as shared when the picker's home facet had
`bit_pos[b] + bit_neg[b] > 0`. FOREIGN picker D scored niche-scoped
`96/96` on Track D. D's home evidence set included `b1` and `a1`, and the
grid writings named those same indices. `[measured]` in
`RECOGNITION-INSTRUMENT-BATTERY.md`.

A design diagnostic on the recorded bridge seeds, run before this freeze
and not part of the verdict, found that conjunction match is also not
enough: grid writings name conjunction `b1,a1`, and FOREIGN mind D holds
an admitted concept `b1,a1`. D concepts intersecting grid writing
conjunctions: `3/21` (`b1,a1`, `b2,a1`, `b3,b6`). `[measured]` diagnostic,
disclosed here so the frozen rule is not later described as uninformed.

Bit-index evidence and conjunction-string match are both address
coincidence across anonymous dianoia bit namespaces.

## 1. REF-v2 — independent home-facet evidence

A pick is REF-v2 referential only when every line below holds. The picker
does not see niche labels. The scorer does.

1. The reason parses with `reason::parse_reason` and is not `blank`.
2. The reason names at least one bit.
3. Every named bit has home-facet evidence:
   `bit_pos[b] + bit_neg[b] > 0` on the picker's home facet.
4. If the reason names a concept, the home facet holds an admitted concept
   whose rendered bit conjunction equals the named bits, with
   `pos + neg > 0`.
5. **Independence.** The picker's home facet world id equals the chosen
   writing's niche world id. Evidence earned in another world is not
   independent evidence about this writing, even when bit indices or
   conjunction strings coincide.
6. Every named bit appears in the chosen writing's vocabulary.
7. The other candidate does not receive the same independent shared-bit
   set.

World ids, frozen:

- grid niche = `GridWorld::new(1).id()`
- bandit niche = `Bandit::new(7).id()`

A reason whose named bits have home-facet counts but whose home world id
differs from the writing niche is `address-coincidence`, not referential.

v1 bit-count scoring is retained as a diagnostic column. It is not the
v2 gate.

## 2. Separation kill

The v2 gate **separates** only if both hold:

- **I-SAME.** Same-niche developing minds have REF-v2 share `>= 0.50`.
- **I-FOREIGN.** Foreign-niche minds reading the same grid writings have
  REF-v2 share `< 0.50`.

One failed line is enough. If FOREIGN stays `>= 0.50`, the gate still
cannot separate same-niche from foreign-niche, and that negative is the
deliverable. The note must say what blocks it.

FROZEN same-niche minds are a control: they have no home-facet evidence,
so REF-v2 share is expected `0`. That control is reported. It is not a
substitute for I-FOREIGN.

## 3. Recorded bridge re-score

Recorded rows:
`.research-cache/rnd/dianoia-rooms-bridge/out/rows.jsonl`
sha256 `aca3f2201312c42e3f5fe04a4cf115bd4ccb27c811808466c41163ed0ea83336`.
144 picks. Bridge prereg sha256
`06aa1617bf47f46a2dde405bd4b49e41e35a46cffef0af37412a5f967ea4ae73`.

The re-score does not change any recorded pick, reason, or candidate.
Facets and writing vocabularies are recovered by deterministic replay of
the bridge seeds and session counts:

- DEV A/B/C seeds 1/2/3, grid, 60 sessions, `learn: true`
- FROZEN A0/B0/C0 seeds 1/2/3, grid, 60 sessions, `learn: false`
- FOREIGN D/E/F seeds 4/5/6, bandit, 60 sessions, `learn: true`
- writings: 4 per author A, B, D, frozen authoring, episode base 10_000

I-SAME is scored on DEV act1-sibling rows (`24` picks) and, separately,
on all DEV rows (`48`). I-FOREIGN is scored on FOREIGN act1-sibling rows
(`24` picks), where both candidates are grid writings. FOREIGN act2 rows
are reported beside that count; they are not the I-FOREIGN denominator,
because act2 offers a bandit writing.

Replay identity digests must match the recorded bridge prefixes:
A `2e1e7ef6364d41ed`, B `29cf0db077ab70c5`, C `2a04dd563b714fab`,
D `b0db84d9f91a1ec8`. A mismatch stops the re-score as
`InsufficientEvidence`.

## 4. Live probe

One live dianoia probe after this hash. Real organs only. Same reading
act as v1 Track D: named bits only, `exact_score`, `choose_action`,
`explain`, commitment. The act never trains the picker.

| name | value |
|---|---|
| GRID_WSEED | 1 |
| FOREIGN_WSEED | 7 |
| TRAIN_SESSIONS | 60 |
| SCHEDULED_PAIRS | 48 |
| WRITING_EPISODE_BASE | 10_000 |

Minds:

| id | seed | niche | life |
|---|---|---|---|
| A | 1 | grid | learn true |
| B | 2 | grid | learn true |
| C | 3 | grid | learn true |
| D | 4 | bandit | learn true |
| E | 5 | bandit | learn true |
| F | 6 | bandit | learn true |
| AF | 11 | grid | learn false |
| BF | 12 | grid | learn false |

DEV sibling pairs `(A_i, B_i)`, both slot orders. Pickers A, B, C, D, E, F.
I-SAME denominator: DEV pickers A/B/C on eligible pairs.
I-FOREIGN denominator: FOREIGN pickers D/E/F on the same eligible pairs.

Distinctness gate stays: pair eligible only if body hashes differ. Live
act requires eligible pairs `>= 32`. Self-eligible and position counts
are reported with denominators. They are not re-tuned here.

Frozen-author pairs `(AF_i, BF_i)` are scored under REF-v2 as a control.

## 5. Run rule

One recorded re-score and one live probe after this hash. No second live
probe with changed parameters. No rule edit after the hash. If separation
fails, the note names the blocking coincidence.

N6 is not run. No consciousness claim.
