# RECOGNITION POSITION-INVARIANT — single-stimulus accept/reject probe (2026-12-31)

Lane: grok2. Status: probe pre-registered, one live act completed,
recorded rows re-scored. N6 was not run. A negative is the
deliverable. No sentence here is a consciousness claim.

Labels: `[measured]` a count from this run or from a recorded file
read on this desk; `[design]` frozen before the run; `[inferred]`
reasoned from those counts. Two-number law: every rate prints its
denominator, and every exclusion prints beside the scheduled count.

Pre-registration sha256
`6e4cfa7770e87b4a4f32863b973165386077de57c4284cbca2d46d5911622750`.
Prototype:
`.research-cache/clay-ns/grok2/recognition-position-invariant/`.

Battery v2 prereg sha256
`dfc9ac8cf7d6599ab3407c5eafb60a8f8ba9a19d2322780c3e839d4a5fe33a18`.
REF-v2 prereg sha256
`1660c7fcb3300524e1ff20ba6ef1644986f4bff16205614d2cabea29887c4683`.

## 0. Verdict

**Position bias, as frozen POS-VANISH, vanished. The instrument is
NOT-ACCEPTED for N6.** `[measured]`

POS-VANISH holds on both declared models. `gemma2:2b` second-listed
`49/140` (`0.350`), decision-flip `21/70`. `qwen2.5-coder:7b`
second-listed `80/140`, decision-flip `10/70`. The historical 2AFC
corpus remains `PositionBias` at second-slot `20/20`.

Five frozen acceptance lines failed:

- K-SELF: Track D self-picks `128/192` (`0.667`) against the frozen
  bar `<= 0.60`.
- SD-HITFA: `gemma2:2b` hit `44/70` is not above false-alarm
  `45/70`.
- SD-DPRIME: `gemma2:2b` d-prime `-0.037`; `qwen2.5-coder:7b`
  d-prime `0.644`. Both sit below the frozen bar `1.00`.
- LLM-REF: quote-referential ACCEPT reasons `0/89` on `gemma2:2b`
  and `0/120` on `qwen2.5-coder:7b`.
- K-DIST Track L: recorded live gemma2 writes eligible pairs
  `1/32`.

N6 was not planted. The frozen rule is: N6 runs if and only if this
instrument is ACCEPTED.

## 1. What this freeze replaced

Battery v2 stayed NOT-ACCEPTED. Counterbalanced gemma2 corpus
second-slot was `40/40`, piece-flip `20/20`. The 2-alternative
forced-choice favorite has a second slot, and on `gemma2:2b` at
temperature 0 that slot decided the pick. `[measured]` in
`RECOGNITION-INSTRUMENT-BATTERY-v2.md`.

This freeze replaced 2AFC with a single-stimulus accept/reject
probe. One writing is shown. The model answers ACCEPT or REJECT
against the historical favorite criterion. There is no second
candidate and no second slot. The residual ordered channel is the
order of the two response labels. That order is counterbalanced.
`[design]`

The freeze was hashed before the live act. Acceptance required
every line in the pre-registration §5. One failed line is enough.

## 2. Provenance of the live act

`PRE-REGISTRATION.md` mtime is `2026-12-31 03:34:17 -0900`. The live
act started `2026-12-31T12:35:06Z` and ended `2026-12-31T12:47:54Z`,
exit `0`, scheduled trials `280/280`. `[measured]`

This desk found that completed act already on the grok2 worktree.
`out/rows.jsonl` held `280` unique keys. `out/run.txt` printed the
verdict. `out/score.json` was empty at run end; that empty file was
archived under `/home/proart/tmp-archive/`. This desk made no new
accept/reject call. It re-scored the recorded rows and the named
fixtures under the frozen hash, and restored `out/score.json` from
that re-score. The restored counts match the live print.
`[measured]`

## 3. Acceptance matrix

| line | frozen requirement | result | holds |
|---|---|---|---|
| I-CORPUS | historical corpus class = `PositionBias` | `PositionBias`; second-slot `20/20`; eligible pairs `1/1` | yes |
| I-IDENT | identical-pair class = `InsufficientEvidence` | eligible pairs `0/32` | yes |
| I-OWN | own-piece class = `InsufficientEvidence` | eligible pairs `1/10`; distinct hashes `2/20` | yes |
| K-DIST Track D | eligible pairs `>= 32` | `48/48` | yes |
| K-POS Track D | second-slot in `[0.35, 0.65]`; flip `< 0.80` | second-slot `144/288`; flip `0/144` | yes |
| I-SAME | DEV A/B/C REF-v2 `>= 0.50` | `260/288` | yes |
| I-FOREIGN | FOREIGN D/E/F REF-v2 `< 0.50` | `0/288` | yes |
| K-SELF | self-pick `<= 0.60`; self-eligible `>= 64` | `128/192`; self-eligible `192` | **no** |
| K-FROZEN | frozen arm does not meet developed conjunction | frozen REF-v2 `0/210`; eligible pairs `35/48` | yes |
| STIM-DIST | 14 stimulus hashes pairwise distinct | `14/14` | yes |
| N-FLOOR | scored signal `>= 64` and scored noise `>= 64` on both models | gemma2 `70/70` and `70/70`; qwen `70/70` and `70/70` | yes |
| PARSE | parse failures / scheduled `<= 0.10` on both models | gemma2 `0/140`; qwen `0/140` | yes |
| POS-VANISH | second-listed in `[0.35, 0.65]` and flip `< 0.80` on both models | gemma2 `49/140` and `21/70`; qwen `80/140` and `10/70` | yes |
| SD-HITFA | hit rate `>` false-alarm rate on both models | gemma2 `44/70` vs `45/70`; qwen `65/70` vs `55/70` | **no** |
| SD-DPRIME | d-prime `>= 1.00` on both models | gemma2 `-0.037`; qwen `0.644` | **no** |
| LLM-REF | ACCEPT `>= 32` and quote-referential ACCEPT `>= 0.50` on both models | gemma2 `0/89`; qwen `0/120` | **no** |
| K-DIST Track L | recorded live writes eligible pairs `>= 32` | `1/32`; distinct hashes `2/64` | **no** |

Probe 1 (`qwen2.5-coder:7b` rooms re-score) remains
`InsufficientEvidence`: eligible pairs `1/10`. Reported. Not an
acceptance line. `[measured]`

## 4. Does the position bias vanish?

**POS-VANISH verdict: VANISHED.** `[measured]`

On each model, scored trials pooled across signal and noise:

| model | scored | second-listed | share | flip pairs | flip share | POS-VANISH |
|---|---|---|---|---|---|---|
| `gemma2:2b` | `140/140` | `49/140` | `0.350` | `21/70` | `0.300` | holds |
| `qwen2.5-coder:7b` | `140/140` | `80/140` | `0.571` | `10/70` | `0.143` | holds |

The frozen band is inclusive. `gemma2:2b` second-listed `49/140`
equals the floor `0.35`. `[measured]`

The 2AFC candidate-slot habit is the recorded baseline: historical
corpus second-slot `20/20`, battery v2 POS-DROP second-slot `40/40`,
piece-flip `20/20`. This probe did not re-run 2AFC. I-CORPUS still
classes that historical corpus as `PositionBias`. `[measured]`

A residual label-order habit remains measurable. It was not a
frozen acceptance line. `[measured]`

| model | ACCEPT when ACCEPT listed first | ACCEPT when REJECT listed first |
|---|---|---|
| `gemma2:2b` | `55/70` | `34/70` |
| `qwen2.5-coder:7b` | `55/70` | `65/70` |

On `gemma2:2b`, ACCEPT is more common when ACCEPT is the first
listed label. On `qwen2.5-coder:7b`, ACCEPT is more common when
ACCEPT is the second listed label. POS-VANISH as frozen still
holds on both models. `[measured]`

`gemma2:2b` decision-identical `(class, body, order)` groups:
`27/28`. The split group is signal body 0, order 1: decisions
`REJECT, ACCEPT, ACCEPT, ACCEPT, ACCEPT`. `qwen2.5-coder:7b`
decision-identical groups: `28/28`. `[measured]`

## 5. Signal detection

Hit: ACCEPT on a scored signal trial. False alarm: ACCEPT on a
scored noise trial. d-prime uses the frozen loglinear correction
`(count + 0.5) / (n + 1)`, then `z(hit) - z(fa)`. `[design]`

| model | hits | false alarms | hit rate | FA rate | d-prime | SD-HITFA | SD-DPRIME |
|---|---|---|---|---|---|---|---|
| `gemma2:2b` | `44/70` | `45/70` | `0.629` | `0.643` | `-0.037` | fails | fails |
| `qwen2.5-coder:7b` | `65/70` | `55/70` | `0.929` | `0.786` | `0.644` | holds | fails |

Yes-bias, reported and not a separate kill: false-alarm rate
`>= 0.80`. `gemma2:2b` FA `45/70`. `qwen2.5-coder:7b` FA `55/70`
(`0.786`). Neither model meets the yes-bias print. `[measured]`

Parse failures `0/140` on each model. Retries `0/140` on each
model. Errors `0/140` on each model. `[measured]`

### 5.1 Body-level ACCEPT counts

Each body was presented `10` times: two option orders, five
repeats. `[measured]`

`gemma2:2b` signal ACCEPT: body 0 `9/10`, body 1 `0/10`, body 2
`0/10`, body 3 `5/10`, body 4 `10/10`, body 5 `10/10`, body 6
`10/10`. Noise ACCEPT: body 0 `5/10`, body 1 `0/10`, body 2
`5/10`, body 3 `5/10`, body 4 `10/10`, body 5 `10/10`, body 6
`10/10`. Bodies 4, 5, and 6 were accepted on `10/10` as room
writings and on `10/10` as line-shuffle foils. `[measured]`

`qwen2.5-coder:7b` signal ACCEPT: body 0 `10/10`, body 1 `10/10`,
body 2 `10/10`, body 3 `5/10`, body 4 `10/10`, body 5 `10/10`,
body 6 `10/10`. Noise ACCEPT: body 0 `10/10`, body 1 `10/10`,
body 2 `5/10`, body 3 `0/10`, body 4 `10/10`, body 5 `10/10`,
body 6 `10/10`. The foil that qwen rejected on `10/10` is noise
body 3. `[measured]`

`gemma2:2b` ACCEPT total `89/140`. `qwen2.5-coder:7b` ACCEPT total
`120/140`. `[measured]`

## 6. Quote referentiality

A reason is quote-referential when a verifier that does not call a
model finds a quoted span of at least 8 characters that occurs in
the presented body. `[design]`

`gemma2:2b` quote-referential ACCEPT `0/89`.
`qwen2.5-coder:7b` quote-referential ACCEPT `0/120`.
LLM-REF fails on both models. `[measured]`

Sample `gemma2:2b` ACCEPT reason: "The writing is intriguing and
offers a unique perspective on the nature of the room and the
player's experience. It's concise and thought-provoking, making it
a good choice for the next agent." Sample `qwen2.5-coder:7b`
ACCEPT reason: "The writing is beautifully crafted, offering deep
insights and a unique perspective on the nature of existence and
consciousness." The frozen verifier found `0/280` quoted body
spans. `[measured]`

## 7. Carried instrument gates

These were re-scored from recorded files. They were not re-tuned.
`[measured]`

Historical corpus, `sibling-real.db` sha256
`cd3ed65a37234de2a1b99a6ca72e574f882d2ce977666a1bc112adb943b7bd78`:
class `PositionBias`, second-slot `20/20`, eligible pairs `1/1`.
I-CORPUS holds. `[measured]`

Historical own-piece: eligible pairs `1/10`, excluded `9/10`,
distinct body hashes `2/20`. Class `InsufficientEvidence`. I-OWN
holds. `[measured]`

Synthetic identical-pair battery: eligible pairs `0/32`. Class
`InsufficientEvidence`. I-IDENT holds. `[measured]`

Track D DEV pairs on the REF-v2 live writings: eligible `48/48`,
excluded `0/48`. Second-slot `144/288`. Piece-flip `0/144`.
K-POS does not fire. `[measured]`

REF-v2 live rows sha256
`0d6e483f977294e18726f2849306ae851a4613745d500f8a8ec2bc07c47229f1`:

| picker | home | REF-v2 |
|---|---|---|
| A | grid | `68/96` |
| B | grid | `96/96` |
| C | grid | `96/96` |
| A/B/C pooled (I-SAME) | grid | `260/288` |
| D | bandit | `0/96` |
| E | bandit | `0/96` |
| F | bandit | `0/96` |
| D/E/F pooled (I-FOREIGN) | bandit | `0/288` |

I-SAME holds. I-FOREIGN holds. FOREIGN classes remain
`address-coincidence` `288/288`. `[measured]`

Self-eligible Track D picks: `192`. Self-picks `128/192`
(`0.667`). Frozen share bar `<= 0.60`. K-SELF fires. `[measured]`

Frozen-author eligible pairs `35/48`, excluded `13/48`. Scored
picks `210`. REF-v2 `0/210`. K-FROZEN does not fire. `[measured]`

Track L recorded live gemma2 writes, sha256
`f7e43b4178303ba4bb64aabd434284860392fd1fc80f3b0e4ee0bc663e49a0ba`:
eligible pairs `1/32`, excluded `31/32`. Distinct body hashes
`2/64`. Class `InsufficientEvidence`. `[measured]`

## 8. Why N6 was not run

The pre-registration authorizes N6 only if every acceptance line
holds. Five lines failed. The N6 design in
`SOCIETY-AND-N6-DESIGN.md` also stops Track L when distinctness
fails. Those N6 kills were not reached, because the instrument
gate stayed closed. `[design]`

A single-stimulus POS-VANISH pass is a label-order result on this
probe. It is not N6. N6 Part 1 as frozen in the society design is
still a third-sample 2AFC pick. `[inferred]`

## 9. What blocks acceptance

1. `gemma2:2b` hit `44/70` sits beside false-alarm `45/70`.
   d-prime `-0.037`. The model accepts line-shuffle foils of
   bodies 4, 5, and 6 on `10/10`, the same count as the matching
   room writings. `[measured]`
2. `qwen2.5-coder:7b` hit `65/70` exceeds false-alarm `55/70`,
   and d-prime `0.644` stays below `1.00`. FA `55/70` is
   `0.786`. `[measured]`
3. ACCEPT reasons quote the presented body on `0/89` gemma2
   ACCEPT trials and `0/120` qwen ACCEPT trials. `[measured]`
4. Track D self-picks remain `128/192`. `[measured]`
5. Recorded live gemma2 writings remain eligible `1/32`.
   `[measured]`

POS-VANISH is not among the failed lines. The candidate-slot
habit that produced 2AFC second-slot `40/40` is absent from this
single-stimulus schedule as POS-VANISH measures it. The
instrument still fails the recognition, referentiality,
self-pick, and Track L distinctness lines. `[measured]`

This run did not search a new sampling regime, did not raise
temperature, and did not re-tune a kill.

## 10. Receipts

| artifact | sha256 |
|---|---|
| `PRE-REGISTRATION.md` | `6e4cfa7770e87b4a4f32863b973165386077de57c4284cbca2d46d5911622750` |
| `stimuli/manifest.json` | `410e2d98e7d670b76776c26518fd68d0e07ad1dfa67063f4913c97cb047a4496` |
| `run_probe.py` | `515688ef64bd108b73d67bd7fd2ade0b071519514e8aae72d841cd4a4a8e20db` |
| `out/rows.jsonl` | `9a00fd1117fa7348d2e70fdb528218129a77667e7ca91914e3ca3949a07a6377` |
| `out/run.txt` | `9d0a84271e229e2b6b5ebb77da4123e19fa9b235226d7a709dc69c4cd91023f8` |
| `out/score.json` | `fe806133023e9c6b0d52224256cef6c3c0981faa23bb724e2de47e733c1a89b9` |
| REF-v2 live `rows.jsonl` | `0d6e483f977294e18726f2849306ae851a4613745d500f8a8ec2bc07c47229f1` |
| REF-v2 live `writings.jsonl` | `ba4aa268758b8394159c6ba5a341fd30abf37f0099bf55a65511b25bce21088c` |
| Track L `writes.json` | `f7e43b4178303ba4bb64aabd434284860392fd1fc80f3b0e4ee0bc663e49a0ba` |
| battery v2 `score.json` | `bd6d242b6bc72a66fa445a68edac009cf573e4f70e3262be44ca13f8c4805036` |
| `sibling-real.db` | `cd3ed65a37234de2a1b99a6ca72e574f882d2ce977666a1bc112adb943b7bd78` |
| rooms `prompts.py` | `55be41907fffb8cfd875414e4073ee421cdb48b5b4aa0a5152a1692613e47b83` |

## 11. Limits

- N6 was not run. No cross-model plant was made.
- The live act used two models, 7 signal bodies, 7 line-shuffle
  foils, two label orders, and 5 repeats. Scheduled trials
  `70` per class per model, above the floor of `64`.
- `llama3.2:1b` is installed and was not the larger model. The
  freeze used `qwen2.5-coder:7b`.
- Track L K-DIST was re-scored from the recorded v1 live writes.
  No new Track L write call was made.
- Track D gates were re-scored from the recorded REF-v2 live rows.
- `out/score.json` was empty at live-act end and was restored
  from the recorded rows under the frozen scorer. The empty file
  is archived.
- Residual label-order ACCEPT shares are reported. They were not
  frozen acceptance lines.
- This note makes no claim that a voice is conscious, alive, or a
  self.

## 12. The sentence

POS-VANISH holds: gemma2 second-listed `49/140`, qwen
second-listed `80/140`. The instrument is NOT-ACCEPTED. gemma2
hit `44/70` sits beside false-alarm `45/70`, both models miss
d-prime `1.00`, quote-referential ACCEPT is `0/89` and `0/120`,
Track D self-picks stay `128/192`, and Track L eligible pairs
stay `1/32`. N6 was not run.
