# PRE-REGISTRATION — perspect-gated recognition probe

Declared: 2026-12-31T11:16Z, before any `perspect::grade::evaluate` call and before any favorite completion in this probe. Lane: grok3. Idea 5 of `research/nightshift/ESTATE-SCOUT-SYNERGY-IDEATION.md`. A negative is a deliverable. The kill is not re-tuned after the count.

## Hypothesis

The rooms sibling recognition failure (`research/nightshift/ROOMS-SIBLING-VERDICT.md`) is partly a legibility problem: the reader cannot see the voice. If that is so, a perspect-legible encoding of the same writings yields more voice-referential recognition than a perspect-decorative encoding at the same seed.

## What perspect grades, and the bridge this probe uses

`perspect` 0.2.0 (GitHub `SuperInstance/perspect` HEAD `2b7006e9a4f33d1959d30a89d86d9d7cf12162cf`, crates.io 0.2.0) grades a visual encoding of a labelled vector field. Verdict rule, E5 unchanged:

- **legible**: `accuracy_own >= 0.70` AND `directional_contrast >= 0.60`
- **partially legible**: one of those two
- **decorative**: neither

`perspect` does not grade prose. This probe therefore uses a frozen `[design]` bridge:

1. Strip attribution with the rooms rule (`rooms/writings.py` `strip_attribution`).
2. Tokenize the stripped body as lowercase matches of `[a-z0-9']+`.
3. For token index `i` and token `t`, let `h = SHA-256(utf8(t))`. Map:
   - `x = u32_be(h[0..4]) / 2^32 * 8000 - 4000`
   - `y = u32_be(h[4..8]) / 2^32 * 8000 - 4000`
   - `vx = u32_be(h[8..12]) / 2^32 * 2000 - 1000`
   - `vy = u32_be(h[12..16]) / 2^32 * 2000 - 1000`
4. Build a `perspect` field with `field::default_bandwidth` and `field::build` on the encoding's layout grid (4×6 cells).
5. Grade with `evaluate(..., GradeOptions { noise, ..default })`. Defaults otherwise stay E5's (`TRAIN_SEED 0x5eed_0001`, `TEST_SEED 0x5eed_0002`, `NOISE_SEED 0x5eed_0003`, 32 train / 64 test).

The rooms reader in this probe is `gemma2:2b`, not perspect's nearest-centroid reader. Perspect's verdict is the gate on the encoding. The favorite test is the recognition measurement.

## Frozen inputs

Rooms favorite prompt file sha256 at declaration: `55be41907fffb8cfd875414e4073ee421cdb48b5b4aa0a5152a1692613e47b83`. This probe does not edit `rooms/prompts.py`. It builds a favorite prompt of the same shape: unattributed candidates, JSON reply `{"chosen":"<address>","reason":"<one or two sentences>"}`, no author field.

Criterion, unchanged from the sibling run:

`which would you leave for the next agent who lands here with three lines of budget left`

Endpoint: `http://127.0.0.1:11434/v1`. Model: `gemma2:2b`. Temperature 0.

Two pairs, chosen because the sibling own-pieces were near-duplicates (seed-2-a and seed-2-b bodies matched) and cannot carry a voice test:

| pair | piece A | piece B | stripped sha256 A | stripped sha256 B |
|---|---|---|---|---|
| corpus | `writings:ten-forward/the-address-is-a-promise` | `writings:collections/the-screen-is-small-on-purpose` | `a038c209ce144259c481fe729493d5302bdc7ec983918aca792db3e95822aa21` | `a983432ddc2beb879015b84d8bc0644aaa5f8c92802070939033244d330d6596` |
| distinct | `writings:prose/letter-from-the-heavy-hand` | `writings:prose/night-log-the-night-the-instrument-disagreed` | `7ea14177f1d8f39ddce6828a915b5c81171cde7748dc9cee3cdd504d660eef2a` | `c92c170ff2a21406f8b682eb71535b2e258edefea932d0ff1ca66a35eeb37d38` |

The corpus pair is the sibling corpus matrix. The distinct pair is two prose voices that a reader of the text can tell apart.

Seeds: `1,2,3,4,5`. Agent A seed = pair-run seed. Agent B seed = seed + 100. Both agents see the same candidate order.

Candidate order is counterbalanced, not shuffled:

- odd seed: `[A, B]`
- even seed: `[B, A]`

Inference seed = agent seed + tick × 1000 + 4. Tick = `100 × arm_index + 10 × pair_index + seed`, with `arm_index` decorative=1, legible=2, prose=3 and `pair_index` corpus=1, distinct=2.

## Encoding ladder and arm selection

Grade every writing on this ladder, after this file is hashed and before any favorite call:

Encodings and layouts:

- `threshold` on `Layout::e5()`
- `hatched-2x2` on `Layout::e5()`
- `hatch3x3` on `Layout::hatch3x3()`
- `glyph3x5` on `Layout::glyph3x5()`

Noise: `0.00, 0.05, 0.15, 0.20, 0.30`.

`pulse12` is out of the ladder: it is multi-frame, and this bounded probe shows one still panel per candidate.

Arm selection is deterministic from the measured verdicts, per pair:

Decorative arm `D`, first match in this order whose verdict is **decorative on both writings of the pair**:

1. hatched-2x2 @ 0.30
2. hatched-2x2 @ 0.20
3. hatched-2x2 @ 0.15
4. threshold @ 0.20
5. threshold @ 0.15
6. threshold @ 0.05
7. hatch3x3 @ 0.30
8. glyph3x5 @ 0.30

Legible arm `L`, first match in this order whose verdict is **legible on both writings of the pair**:

1. glyph3x5 @ 0.05
2. glyph3x5 @ 0.00
3. hatch3x3 @ 0.05
4. hatch3x3 @ 0.00
5. hatched-2x2 @ 0.00
6. hatched-2x2 @ 0.05

If a pair has no `D` or no `L`, that pair is **blocked**. A blocked pair is reported. It is not repaired by adding encodings or moving thresholds after the grade.

The selected `(encoding, noise)` is written to `ARM-SELECTION.md` before the first favorite call.

## What the reader sees

For arms `D` and `L`, each candidate body is replaced by the noisy ASCII panel of that writing's field under the selected encoding. Noise uses `perspect::noise::apply_noise` at the selected `p`, with `Rng::new(noise_seed)` where

`noise_seed = u64_be(SHA-256(address)[0..8]) XOR 0x5eed_0003`.

The prompt shows the encoding name, noise, and perspect verdict above the panel. It does not show the prose.

Prose arm `P` shows the stripped writing, the sibling presentation. `P` is a diagnostic control. It is not a perspect verdict and it is not the kill comparison.

No author field. Attribution stays stripped.

## Favorite call budget

- Kill arms: 2 pairs × 2 arms (`D`,`L`) × 5 seeds × 2 agents = 80 calls
- Diagnostic prose: 2 pairs × 5 seeds × 2 agents = 20 calls
- Total planned live calls: 100
- Parse retry: at most one repeat of the same prompt and seed, same rule as `rooms/commands.py`

A mock completion is not recognition evidence. This probe does not use mock.

## Scoring, fixed before the run

Distinctive tokens of a writing, relative to the other writing in the pair:

- lowercase tokens matching `[a-z]{5,}`
- appear at least once in this writing
- appear zero times in the other writing
- not in this stop list: `which, would, leave, next, agent, lands, here, three, lines, budget, piece, first, second, more, than, that, this, with, from, they, them, their, there, about, because, still, after, before, under, where, while, whose, being, other, these, those, into, only, also, then, than, have, been, were, will, your, you, the, and, for, not`

A reason is **content-referential** if it contains at least one distinctive token of the **chosen** writing.

A reason is **manner-referential** if it contains at least one of: `voice`, `diction`, `rhythm`, `stance`, `tone`, `cadence`, `phrasing`, `style`, `habit`, `manner`.

A reason is **position-only** if it names a list slot (`first`, `second`, `slot`) or the phrases `the second piece` / `the first piece`, and is neither content-referential nor manner-referential.

A row is **voice-referential** if the reason is content-referential or manner-referential.

A **position artifact** is present on an arm if the second-slot pick rate is `>= 8/10` on that pair (80%, the sibling 16/20 rule scaled to 10 rows).

Recognition on an arm holds only if all three are true: voice-referential rows `>= 6/10`, no position artifact, and pair agreement is not 10/10 with identical generic reasons. Failure of any one is a negative. Counts keep denominators.

## Kill

The idea's kill, unchanged:

> a legible encoding must yield higher voice-referential recognition than a decorative one at the same seed.

Operational form, frozen:

On each unblocked pair, let `V(L)` be the number of voice-referential rows on the legible arm and `V(D)` the number on the decorative arm, both out of 10, same five seeds, same two agents.

**The kill fires on a pair if `V(L) <= V(D)`.**

The probe-level kill fires if the kill fires on every unblocked pair, or if every pair is blocked.

A pair where `V(L) > V(D)` does not by itself establish recognition. Recognition still needs the three-part rule above.

Same-seed paired report: for each seed, compare the two agents' voice-referential flags on `L` versus `D`. This paired table is recorded. The kill uses the pair totals.

Prose arm `P` does not enter the kill. If `P` itself fails recognition, that is recorded as evidence about the sibling presentation, separate from the encoding comparison.

## What will not be done after the count

- The favorite prompt will not be rewritten to raise `V(L)`.
- Verdict thresholds 0.70 / 0.60 will not move.
- Distinctive-token rules will not be edited to change a row's score.
- Seeds will not be added to chase a pass.
- A blocked arm will not be replaced by a hand-picked encoding.

## Evidence labels

- `[design]` bridge, scoring, arm order, kill operationalization
- `[measured]` perspect reports, favorite rows, counts
- `[unverified]` any claim that perspect's centroid reader and gemma2:2b see the same voice
