# DIANOIA x ROOMS BRIDGE — developmental recognition in a niche (2026-12-31)

**Idea 1 of `ESTATE-SCOUT-SYNERGY-IDEATION.md` (the STRONGEST), prototyped and run once
under a pre-registered kill.** Nothing published, nothing committed.

**Verdict: NOT-SUPPORTED on this run.** The pre-registered rule was conjunctive and K1
failed (10/16 = 0.625 against a frozen bar of <= 0.60). A negative is the deliverable; it was
not re-tuned. Two real signals and one instrument defect came out of the same run and are
reported below with their denominators.

Artifacts (all under `.research-cache/rnd/dianoia-rooms-bridge/`, gitignored):

| file | what |
|---|---|
| `PREREG.md` | the kill, frozen before the run — sha256 `06aa1617bf47f46a2dde405bd4b49e41e35a46cffef0af37412a5f967ea4ae73` |
| `DESIGN-NOTE.md` | organ map, reading act, claim classes, full results, honest defects |
| `prototype/` | Rust binary `bridge` — **real dianoia organs** (path dep on fetched `dianoia-core`/`dianoia-worlds` + `plato-room-core`) |
| `out/run.txt`, `out/rows.jsonl` | the verdict run, 144 picks — rows sha256 `aca3f2201312c42e3f5fe04a4cf115bd4ccb27c811808466c41163ed0ea83336` |
| `refs/` | fetched dianoia source (GitHub tarball) |

## 1. The thesis [design]

`ROOMS-SIBLING-VERDICT.md` measured a negative on **frozen** gemma2:2b — 20/20 second-slot
position bias, identical generic reasons, no voice recognition. `ROOMS-V2-PLANNING.md`
(iteration 4) reframes: the unit of development is the **niche**, voice is a property of the
niche/context family, and a frozen model cannot develop.

The bridge: run the same favorite/recognition act with **developing dianoia minds** planted in
a shared niche. Identity digest = voice address; closed-grammar reason commitments are
voice-referential by construction (they name discovered concepts + evidence counts, not
generic praise); a third mind recognizes the concept vocabulary.

## 2. Organ map (condensed — full table in the design note) [design]

| rooms v2 layer | dianoia organ |
|---|---|
| Addresses (`niche:` / `voice:`) | `World::id()` is the facet key — `GridWorld`'s id is **layout-independent**, so every trap layout is one niche with fresh episodes; `Mind::identity_digest()` is the voice address |
| Niches | a `World` impl (thinner than v2's room+shelf+codex — a stated gap) |
| Recognition (typed favorite act) | `policy::choose_action` over `Facet::exact_score` + `reason::explain` + `plato_room_core::Commitment` |
| Lineages | mind files (`Mind::encode/decode`, growth continues bit-exactly) — not built here |
| Sedimentation | **no dianoia organ** — would have to be built on recognition receipts |
| Cross-model recognition (N6) | a mind developed in a different world id reading the same writings (the FOREIGN arm) |

## 3. What was run [measured]

Three arms, frozen in the prereg: **DEV** (seeds 1/2/3, 60 sessions, `learn: true`, grid
niche), **FROZEN** (same seeds/niche/sessions, `learn: false` — no counter ever moves),
**FOREIGN** (seeds 4/5/6, 60 sessions, bandit niche — a different world id, a different
niche). 12 writings authored (frozen sessions, so authoring does not develop the author).
**144 picks**, every candidate pair presented in **both** slot orders. The act never trains
the picker (identity digests unchanged across the whole phase; 0/144 commitment verify
failures; 0 parse failures over 313 reasons).

A **reading act** was needed, because a dianoia mind has no text channel: parse each reason of
a candidate writing with dianoia's own `parse_reason`, take the **bit addresses it names** as
the writing's vocabulary, and present exactly those bits as the observation. Attribution is
stripped — the world name, the author, the evidence counts and the step index never enter the
observation. The pick is the mind's own `choose_action` on its own grid of 16 with its own
seeded tie-break; **no recognition metric is invented for the pick**.

### Act 1 — sibling cross-pick matrix (picker \\ author of the chosen writing)

| arm | picker | A | B | total |
|---|---|---|---|---|
| DEV | A | 4 | 4 | 8 |
| DEV | B | 2 | 6 | 8 |
| DEV | C | 4 | 4 | 8 |
| FROZEN | A0 | 5 | 3 | 8 |
| FROZEN | B0 | 1 | 7 | 8 |
| FROZEN | C0 | 3 | 5 | 8 |
| FOREIGN | D | 4 | 4 | 8 |
| FOREIGN | E | 5 | 3 | 8 |
| FOREIGN | F | 4 | 4 | 8 |

### Act 2 — niche discriminability (the picker never sees its own writing)

| arm | own-niche | other-niche | total |
|---|---|---|---|
| DEV | 20 | 4 | 24 |
| FROZEN | 14 | 10 | 24 |
| FOREIGN | 24 | 0 | 24 |

### Metrics (two-number law; exclusions: **none**)

| metric | DEV | FROZEN | FOREIGN |
|---|---|---|---|
| picks | 48 | 48 | 48 |
| referential reasons | 48/48 (1.000) | 0/48 (0.000) | 48/48 (1.000) |
| generic (`explore blank`) | 0/48 | **48/48 (1.000)** | 0/48 |
| slot-2 share | 24/48 (0.500) | 25/48 (0.521) | 23/48 (0.479) |
| act2 own-niche | 20/24 (0.833) | 14/24 (0.583) | 24/24 (1.000) |
| act1 self-pick (self-eligible only) | **10/16 (0.625)** | n/a | n/a |

Sample reasons as emitted: DEV `"grid p0 seek concept 15 bits b6,a0 evidence 4740-32"`;
FROZEN `"grid p24 explore blank"`; FOREIGN `"bandit p48 seek concept 15 bits b1,a1 evidence
6208-1472"`.

## 4. Pre-registered criteria [measured]

| criterion (frozen before the run) | result | |
|---|---|---|
| K1 DEV self-pick share <= 0.60 | **10/16 (0.625)** | **FAIL** (by one pick) |
| K2 DEV referential share >= 0.50 | 48/48 (1.000) | PASS |
| K3 DEV slot-2 share in [0.35, 0.65] | 24/48 (0.500) | PASS |
| K4 DEV act2 own-niche share >= 0.60 | 20/24 (0.833) | PASS |
| C frozen control must fail | referential 0/48, slot-2 25/48 | PASS |

**VERDICT: NOT-SUPPORTED.**

## 5. Reading the negative honestly

- **The K1 failure is marginal on a tiny denominator.** 10/16 vs a bar admitting 9/16; one
  pick moves the share by 0.0625. The third sample C, which authored neither candidate, split
  **4/4** — the v2 prediction that two seeds in one niche sound alike. The diagonal excess comes
  entirely from picker B (6/8). Not evidence of self-preference collapse; also not a pass.
- **My own K2 criterion turned out to be near-vacuous** — exactly the D1/D2 disease
  `ROOMS-V2-PLANNING.md` §6 warns about. K2 passed 48/48 for DEV and the FOREIGN control
  scores **48/48 too**. Cause (post-hoc diagnostic, rows digest unchanged so the frozen run is
  reproduced bit-for-bit): **dianoia's bit namespace is global and anonymous.** The bandit
  writings name `[b0,b1,b3,b4,b5,b6,b8,a1]`, the grid writings
  `[b1,b2,b3,b4,b6,b7,b11,b13,b15,b16,b24,b25,a0,a1]` — they share b1, b3, b4, b6 and a1
  because both worlds use low bit indices for one-hot/bucket encodings. "The reason names a bit
  that appears in the text" is satisfied by **address coincidence**, not shared understanding.
  A referentiality measure must be **niche-scoped** (a bit counts only if the picker's own home
  facet carries evidence on it) before it can support a VoiceRecognized claim.
- **Two real signals did separate the arms** (measured, not pre-registered kills):
  development produces non-generic concept-naming speech (DEV/FOREIGN 48/48 vs FROZEN 48/48
  `explore blank` — the *GenericPreference* class made concrete, and the cleanest reproduction
  of the rooms v1 negative we have); and own-niche discrimination (DEV 20/24, FOREIGN 24/24 vs
  FROZEN 14/24 at pure tie-break). Post-hoc mean candidate scores: DEV own-niche 32327 vs
  other-niche 18165; FOREIGN 23685 vs 5639 — a preference, not a clean separation, because the
  other-niche writing resonates through the shared bit addresses.
- **No position artifact in any arm** (DEV 24/48 = 0.500). The frozen LLM's 20/20 second-slot
  bias does not reproduce here.
- **Apparatus limits confirmed by the run:** the FROZEN arm has no self-authored candidate (a
  frozen mind's writings would be blank), so the sibling act as built compares *developing*
  authors and controls the *reader*; 2 of 12 writings are duplicates (A#0 == A#2, B#1 == B#3),
  so A and B contribute 3 distinct texts each, though all four sibling pairs are distinct;
  `exact_score` is signed, so an unknown writing scoring 0 can beat an own-niche writing whose
  named bits carry net negative evidence (K4 is the criterion that catches this; it passed).

## 6. Design vs measured

**[design]** the organ map, the reading act, the three arms, the metrics, the criteria, the
claim-class mapping. **[measured]** identity digests differ across seeds while concept tables
overlap (Jaccard A-B 0.404, A-C 0.392, B-C 0.725); DEV holds 41/39/30 concepts and FROZEN
holds 0; every concept satisfies `pattern == mask` (so the reading observation reconstructs
the author's conjunction faithfully); determinism (two runs, byte-identical rows).
**Not built:** recognition-cert verifier, lineage, sedimentation, voice breeding. **Needs more
than dianoia:** a rooms v2 niche (room + prompt family + shelf + codex + favorites history) is
richer than a `World` impl. **Prototype vs the real thing:** the real dianoia crates were used
throughout; nothing was re-implemented.

## 7. Next concrete build step [design]

**Fix the instrument before re-measuring the thesis.** One bounded piece of work: add a
**niche-scoped referentiality** measure (a named bit counts as shared only if the picker's own
home facet carries evidence on it), then re-freeze a *new* pre-registration with (a) a sibling
battery large enough that one pick cannot decide a criterion (n >= 64 self-eligible picks),
(b) writing-distinctness as a pre-run acceptance gate, and (c) a symmetric frozen-author
sibling arm. Run it once. Everything downstream (recognition-cert verifier, sedimentation,
lineage) waits on a referentiality measure that address coincidence cannot satisfy.
