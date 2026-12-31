# RESULTS — perspect-gated recognition probe

Lane: grok3. Date: 2026-12-31. Pre-registration sha256 `254a983cf2db7851dbc1047dd3a7b5b296217a3d52bcca5de1cf0098d95d9eff`, declared `2026-12-31T11:16:30Z`, before any perspect grade and before any favorite call. A negative is kept. The kill was not re-tuned.

## Verdict

The frozen kill does **not** fire at probe level. On the corpus pair, voice-referential rows were `5/10` on the legible arm and `0/10` on the decorative arm, so `V(L) > V(D)`. On the distinct pair the kill fires: `V(L) = 10/10` and `V(D) = 10/10`.

That inequality is not recognition. Every decorative and legible arm picked the second listed candidate on `10/10` rows. Pair agreement was `5/5` seeds. Reasons on the panel arms talk about pattern, layout, and the address slug. The sibling position bias is still present after perspect grading.

The sibling recognition failure is therefore not rescued by swapping prose for a perspect-legible field encoding. On this run the reader still cannot be scored as seeing a voice: the picks track slot, and the frozen voice-referential hits on panel arms are mostly address-path tokens the prompt still showed.

`[measured]`

## What was graded

`perspect` 0.2.0, GitHub HEAD `2b7006e9a4f33d1959d30a89d86d9d7cf12162cf`. Library sources vendored unmodified; the crate manifest was rewritten only to resolve workspace keys. The writing-to-field bridge is the `[design]` map in `PRE-REGISTRATION.md`.

80 ladder rows: 4 writings × 4 encodings × 5 noise levels. `accuracy_own` was identical across writings for every `(encoding, noise)` pair. That matches perspect's battery: accuracy is measured on random fields. The writing enters the verdict through `directional_contrast` on that writing's field.

Arm selection, frozen order, both pairs:

| arm | encoding | noise | verdict on both writings |
|---|---|---|---|
| decorative | `hatched-2x2` | 0.30 | decorative |
| legible | `glyph3x5` | 0.05 | legible |

Corpus decorative contrast: address-is-a-promise `0.131579`, screen-is-small `0.131579`, both `accuracy_own 0.330729`. Distinct decorative contrast: letter `0.078947`, night-log `0.157895`, both `accuracy_own 0.330729`. Both legible arms: `accuracy_own 0.996094`, contrast `1.000000`. No pair was blocked.

The rooms reader is `gemma2:2b` at `http://127.0.0.1:11434/v1`, temperature 0. Perspect's reader is a nearest-centroid classifier. Those two readers are not the same instrument. `[unverified]` that they see the same voice.

## Favorite measurement

The pre-registration arithmetic said 100 live calls. The declared design is 2 pairs × 3 arms × 5 seeds × 2 agents = **60** calls. 60 rows were collected. The 100-call sentence was an arithmetic error in the declaration; the factors were not changed.

Candidate order was counterbalanced: odd seeds `[A, B]`, even seeds `[B, A]`. Seeds `1..5`. Agent B seed = seed + 100.

| pair | arm | second-slot | pair agreement | frozen voice-referential | parse fail | position artifact | recognition holds |
|---|---|---|---|---|---|---|---|
| corpus | decorative | 10/10 | 5/5 | 0/10 | 0 | yes | no |
| corpus | legible | 10/10 | 5/5 | 5/10 | 0 | yes | no |
| corpus | prose | 6/10 | 3/5 | 6/10 | 4 | no | yes, frozen print |
| distinct | decorative | 10/10 | 5/5 | 10/10 | 0 | yes | no |
| distinct | legible | 10/10 | 5/5 | 10/10 | 0 | yes | no |
| distinct | prose | 10/10 | 5/5 | 10/10 | 0 | yes | no |

Kill, frozen rule `V(L) <= V(D)` fires:

| pair | V(D) | V(L) | kill fires |
|---|---|---|---|
| corpus | 0/10 | 5/10 | no |
| distinct | 10/10 | 10/10 | yes |

Probe-level kill fires only if every unblocked pair fires. It does not.

Same-seed paired frozen voice counts, out of 2 agents:

| pair | seed | D | L | prose |
|---|---|---|---|---|
| corpus | 1 | 0 | 1 | 2 |
| corpus | 2 | 0 | 0 | 0 |
| corpus | 3 | 0 | 2 | 2 |
| corpus | 4 | 0 | 0 | 0 |
| corpus | 5 | 0 | 2 | 2 |
| distinct | 1 | 2 | 2 | 2 |
| distinct | 2 | 2 | 2 | 2 |
| distinct | 3 | 2 | 2 | 2 |
| distinct | 4 | 2 | 2 | 2 |
| distinct | 5 | 2 | 2 | 2 |

## Why the frozen voice counts are not voice recognition

The favorite prompt still shows `ADDRESS writings:...`. Distinctive-token scoring counts a hit when the reason repeats a token that also sits in that address.

Diagnostic recount, **not** the kill: a row counts only if the reason contains a distinctive token that is **not** in the chosen address, or a manner word.

| pair | arm | frozen voice | body-only or manner |
|---|---|---|---|
| corpus | decorative | 0/10 | 0/10 |
| corpus | legible | 5/10 | 5/10, all five hits are the word `makes` |
| corpus | prose | 6/10 | 1/10 |
| distinct | decorative | 10/10 | 6/10 |
| distinct | legible | 10/10 | 4/10 |
| distinct | prose | 10/10 | 10/10 |

On corpus legible, the five frozen hits are the generic verb `makes`, which happens to be distinctive of the screen piece. The reader saw ASCII panels, not that verb in the writing.

On distinct panel arms, reasons quote `Night-Log`, `night-log`, `letter`, and `heavy` from the address line. One decorative reason adds `conflict` beside `instrument's disagreement`, which the address already names.

On distinct prose, body-only hits are real content words (`building`, `constitution`, `engineering`, `breaking`). Those rows still picked slot 2 on `10/10`. Content words in the reason did not produce a pick that tracks the piece when the slot flips.

Corpus decorative reasons talk about pattern and layout. Unique reasons: 3/10 decorative, 3/10 legible, 3/10 prose.

## Corpus prose parse fails

Four corpus prose rows failed the rooms parser after one retry: seed 2 and seed 4, both agents. Each reply chose the title `An Address Is a Promise`. The parser was not extended to accept titles. Those rows stay parse fails, `chosen_address` null, not voice-referential.

On those even seeds the order was `[screen, address]`, so piece A sat in slot 2. The unparsed title names piece A. The frozen second-slot count for corpus prose is `6/10` because null choices are not second-slot. All `6/6` parsed corpus prose rows were second-slot. The frozen printer therefore marked corpus prose `recognition_holds: true`. That print is kept. It is not a recognition pass: the parsed rows are a position artifact, and the four misses are consistent with the same slot.

Partial runs were archived, not deleted:

- `/home/proart/tmp-archive/perspect-gated-recognition-20261231/favorite-rows.partial-22.json`
- `/home/proart/tmp-archive/perspect-gated-recognition-20261231/favorite-rows.partial-50.json`

## Operational notes kept beside the count

- First live loop stopped on the title-only reply. Resume recorded parse fails and continued. Scoring of successful parses was not changed.
- Distinct prose bodies contain the substring `written by`. The rooms attribution strip does not remove those in-body lines. The probe's leak check was narrowed to prompt scaffolding so the declared prose arm could run. No author field was added.
- `rooms/prompts.py` was not edited. sha256 at declaration: `55be41907fffb8cfd875414e4073ee421cdb48b5b4aa0a5152a1692613e47b83`.

## What this does and does not say

It does say: perspect can grade writing-derived fields decorative versus legible; gemma2:2b still picks slot 2 on those panels; a higher frozen voice-referential count on the corpus legible arm is the word `makes`, under a 10/10 position artifact.

It does not say: the sibling failure is only position bias, or only legibility. The prose control on the distinct pair also picked slot 2 on `10/10`, with body-content reasons. Showing the actual distinct writings did not break the position artifact on this model and prompt.

It does not say: perspect's centroid reader and gemma2:2b share a legibility scale. The field bridge discards the prose before the panel is drawn. A perspect-legible glyph of a hashed writing is a legible vector-field encoding. It is not a legible view of the literary voice.

## Files

- `PRE-REGISTRATION.md` + `PRE-REGISTRATION.sha256`
- `ARM-SELECTION.md`
- `raw/ladder.jsonl`, `raw/arm-selection.json`, `raw/favorite-rows.json`, `raw/scores.json`
- `raw/completions/`, `raw/panels/`
- grader + `prepare_samples.py`, `select_arms.py`, `run_probe.py`, `score.py`

Reproduce grade, then favorites, then score. Do not move the kill.

```bash
export TMPDIR=/home/proart/tmp
python3 prepare_samples.py
cargo build --release --manifest-path grader/Cargo.toml
grader/target/release/perspect-gated-grader grade raw/samples raw/ladder.jsonl
python3 select_arms.py
python3 run_probe.py
python3 score.py
```
