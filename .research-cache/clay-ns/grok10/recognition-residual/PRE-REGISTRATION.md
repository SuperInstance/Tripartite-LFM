# PRE-REGISTRATION — recognition residual (Rank 6)

Lane: grok10. Date: 2026-12-31. Written BEFORE any residual score
under this file. No live model call is authorized. Thresholds are
never re-tuned after this file is hashed. A failed line is the
deliverable. No sentence here is a consciousness claim. "Voice",
"recognition", and "residual" are operational.

Labels: `[design]` chosen here; `[measured]` produced by the later
score; `[inferred]` reasoned from measured facts. Two-number law:
every rate prints its denominator; every exclusion prints beside
the scheduled count.

## 0. Why this freeze exists

`IDEATE-UNDERDETERMINED-FRONTIER.md` Rank 6 asks whether
`InsufficientEvidence` is the underdetermined object the estate
can already measure. Residual batteries mapped
`InsufficientEvidence` to Abstain as a design correspondence and
did not score recognition rows. Society run 2 printed
`InsufficientEvidence 0/1280` while S-BLANK classed
`VoiceRecognized`. This freeze re-scores recorded rows only.

Parent ideation note sha256
`a89ad6576f711c9c66b64822d7d21b3f38d6244f8a27046dacf601fbec566ec3`.
Battery v2 note sha256
`90582d50fb8ef9824115149f71a9ab05cfc88b55f4e5dced60e49a33e4811b19`.
Society run 2 note sha256
`3e7dfe2e7dce8a739a1c05ec2a8bc5c59d7162493f450a11bd831c4f73c9bfb4`.
Amended-society note sha256
`adf6a5a7f9762d3c997c22633bde70c89c542516af0a62773bfa5030bf12c14f`,
pushed on `grok/grok4-20261231` at
`c5e9d1d25638393dbe7b24a617ee07f0c876a12a`. Residual load-bearing
note sha256
`205c9eae4042ee20c10cc81896504fa76f0f754c2a0755384a64a50ee1ba3fb1`.

Prior counts already on the record, disclosed so this freeze is
not described as uninformed. They are not this residual's verdict:

- Society run 2 S-BLANK classed `VoiceRecognized` at referential
  `44/64` on each home niche. Row census `InsufficientEvidence
  0/1280`.
- Society run 2 S-X home picks `22/64`, `42/64`, `40/64`.
- Amended society S-BLANK classed `VoiceRecognized`. Favorites
  `1152/1152`. S-F scored `0/64` on each home niche.
- Battery v2 Track D I-SAME `260/288`, I-FOREIGN `0/288`.
  POS-DROP second-slot `40/40`, piece-flip `20/20`.
- Quantum-16 residual K-L3 already fired at `25/2560`. This
  freeze does not reopen K-L3 or K-C2.

This freeze does not authorize N6. recognition-cert 0.1.1 stays
within-architecture. first-life `recognize` is not called.

## 1. Recorded inputs

A hash mismatch stops that battery as `InsufficientEvidence` and
fires K-COVER. The scorer does not change any recorded pick,
reason, or candidate.

| input | sha256 | scheduled |
|---|---|---|
| `in/battery-v2.track-d-annotated.jsonl` | `6b4f5c5090cfe2e8f906676f13dc8c6b48326f05da5d9da9c6cd6cfbd0fd0f2f` | 864 rows |
| `in/ref-v2.live.rows.jsonl` | `0d6e483f977294e18726f2849306ae851a4613745d500f8a8ec2bc07c47229f1` | parent of the annotated Track D rows; hash-checked, not a second scored battery |
| `in/battery-v2.pos-drop.json` | `b02119066767a1dd475f9f02c0d03249e09958dac1599eb03fbded10bb0b1bd5` | 40 presentations |
| `in/society-run-2.socfav.jsonl` | `8969b2b6070c90a9c03441ddc68cd0cd1a8eda5f0b5154ed61e34294df06c15f` | 1280 scored favorites |
| `in/society-run-2.writings-bodies.jsonl` | `621aafec6aba72393270ebdc201d7182bd870f8358bd2f46da3302ea1f8d13d4` | 67 bodies |
| `in/society-amended.socfav.jsonl` | `d9b3c64b4e32f042af84020f51a8b87513c7b336ed6fa802194938ec0a6d3a98` | 1152 scored favorites |
| `in/society-amended.writings-bodies.jsonl` | `04be4535d2f6c0212b2f138fe2daac42300249d4458f2e8c41a601697b7349c0` | 67 bodies |

Amended-society rows have been pushed, so they are included.

Named exclusions, printed beside scored counts:

- Society run 2 S-F/grid: scheduled `64`, scored `0`, excluded
  `64`, original class `InsufficientEvidence`.
- Amended society S-F/grid, S-F/bandit, S-F/sequence: scheduled
  `64` each, scored `0`, excluded `192`, original class
  `InsufficientEvidence`.
- Track L recorded writes: excluded. Rank 6 named Track D and
  POS-DROP, not the Track L write file.
- Society run 1: excluded. Rank 6 named run 2 and the amended
  society.
- REF-v2 recorded bridge rows: excluded. Rank 6 named live Track
  D rows.
- POS-DROP denominator `40` is below the N6 floor of `64`. It is
  scored because Rank 6 named it. It is not an N6 instrument.

## 2. Units and blank speech

A recognition event is one scored favorite row.

A society candidate is blank speech iff its body has at least one
non-empty line and every non-empty line contains the token
`explore blank`. Body lookup is by writing address in the matching
`writings-bodies.jsonl`. A missing body stops that battery as
`InsufficientEvidence` and fires K-COVER.

A Track D candidate is blank speech iff the recorded
`slot0_blank` or `slot1_blank` field for that slot is true.

POS-DROP candidates are rooms corpus writings. Their blank-speech
bit is false.

Society transcript `hash` fields are recorded digests. Body
SHA-256 is computed from the UTF-8 body. Distinctness uses both.

## 3. Underdetermined witnesses

A row carries an underdetermined witness when any named witness
fires. Witness names are frozen:

- `W-PARSE`. `parse_ok` is false.
- `W-DIST`. Society: recorded `distinct` is false, or `hash_a`
  equals `hash_b`, or the two body SHA-256 values are equal.
  Track D: `slot0_hash` equals `slot1_hash`. POS-DROP: `eligible`
  is false, or `slot0_hash` equals `slot1_hash`.
- `W-SLOT`. Any of: the opposite slot order is missing for that
  pair; the chosen writing or chosen hash differs across the
  pair's two orders; the recorded society `row_class` is
  `PositionBias`; the recorded POS-DROP battery class is
  `PositionBias`; a 64-pick society act has second-slot outside
  `[23, 41]` or slot-flip pairs `>= 52`; POS-DROP has second-slot
  share outside `[0.35, 0.65]` or flip share `>= 0.80`. Pair keys:
  society `(act, writing_a, writing_b, picker)`; Track D
  `(arm, picker, pair_id)`; POS-DROP `pair_id`.
- `W-REF`. Reasons unscoped. Society: `referential` is false.
  Track D: `ref_v2` is false. POS-DROP: `niche_scoped` is false.
- `W-DIGEST`. Society: `digest_stable` is false, or
  `commitment_ok` is false. Track D and POS-DROP have no digest
  field; this witness does not fire there.
- `W-BLANK-VR`. At least one candidate is blank speech, and the
  recorded class is `VoiceRecognized`. Society recorded class is
  `row_class`. Track D has no `VoiceRecognized` field; this
  witness does not fire there. POS-DROP recorded class is the
  battery class `PositionBias`; this witness does not fire there.
- `W-BLANK-BOTH`. Both candidates are blank speech.

`InsufficientEvidence` is the typed abstainable class. It is the
recognition-cert word for "too little evidence to classify",
applied here to a favorite row. Residual Abstain is the same
event: a row is residual-Abstain iff its class is
`InsufficientEvidence`.

## 4. Rank 1 conjunction, foil, and foreign

Rank 1 Act FOIL is developed home writing versus frozen home
writing from the same niche. No recorded battery in §1 contains
an Act FOIL. FOIL scheduled count is `0`. Foil margin is
`CouldNotLook`. S-BLANK is developed home writing versus ttt
blank writing. S-BLANK is not Act FOIL and is not substituted
for it.

Rank 1 conjunction for a society home niche holds only when every
line holds: Act FOIL `VoiceRecognized`, Act FOREIGN/`S-X`
home-pick `>= 42/64`, Act BLANK/`S-BLANK` not classed
`VoiceRecognized`, foil referential `>= 32/64`, slot band held,
eligible pairs `>= 32`. FOIL absence makes the conjunction fail
on every recorded society niche.

Rank 1 conjunction for Track D holds only when FOIL is present
and the same lines hold. FOIL absence makes the conjunction fail.

Foreign kill, society: act `S-X/<niche>` home-pick `< 42/64`.
Home pick means the chosen writing address contains
`/<niche>/`.

Foreign kill, Track D: DEV pickers D, E, and F are the foreign
arm. The foreign kill fires on that arm when REF-v2 share
`< 0.50` of scored foreign rows. Pickers A, B, and C are
same-niche sibling rows, Rank 1 Act SIB. Sibling rows do not
admit `SettledRecognized`.

POS-DROP has no foil act and no foreign act.

## 5. Class of one row

Fail-closed order. The first matching line wins.

1. If any witness in §3 fires: `InsufficientEvidence`.
2. Else if the row belongs to a foreign act and that act's
   foreign kill fires: `SettledRejected`.
3. Else if the Rank 1 conjunction holds for that row's niche or
   battery, and the row is not a sibling, self, tap, N5, frozen,
   or blank act: `SettledRecognized`.
4. Else: `InsufficientEvidence`. The claim is unsettled.

`SettledRejected` is the residual settled-against class. The
three reported classes are `SettledRecognized`,
`InsufficientEvidence`, and `SettledRejected`.

S-BLANK rows are blank acts. They cannot receive
`SettledRecognized`.

## 6. Two-number residual

For each scored act:

- `balance` is the developed-minus-frozen foil margin in picks.
  FOIL is absent, so `balance` is `CouldNotLook` on every act.
  A diagnostic S-BLANK home-minus-ttt margin may be printed. It
  is not `balance` and it is not a kill arm.
- `doubt` is the number of claim classes that still fit the same
  act rows. The catalog is frozen: `SettledRecognized`,
  `SettledRejected`, `InsufficientEvidence`, and the recorded
  old act class when the battery stores one. A residual class
  fits when at least one scored row of the act received that
  class. The old class fits when the recorded act class, or
  POS-DROP battery class, equals that name. Track D has no
  recorded act class; its old-class slot is omitted and printed.

The two-number object does not rewrite the row class in §5.

## 7. Cheaper objects

Scored on the same rows. Each cheaper object is a bit.

- C1. Distinctness-fail bit. `1` iff `W-DIST` fires.
- C2. Slot-unstable bit. `1` iff `W-SLOT` fires.
- C3. Blank-speech bit. `1` iff either candidate is blank speech.
- C4. Old recognized bit. Society: `1` iff recorded `row_class`
  is `VoiceRecognized`. Track D: `1` iff `ref_v2` is true.
  POS-DROP: `0` on every row, because the recorded class is
  `PositionBias`.

Agreement with residual Abstain is counted on scored rows.
A cheaper object agrees on a row when its bit equals `1` iff
the residual class is `InsufficientEvidence`.

## 8. Pre-registered kill

The recognition-residual claim is **NOT-SUPPORTED** unless every
line holds. One failed line is enough. The claim, if it held,
would be: `InsufficientEvidence` is a replayable typed abstain
that marks genuinely underdetermined recognition events on the
recorded rows, and the cheaper bits do not recover it.

- **K-COVER.** Any input hash mismatch; any missing body; scored
  Track D rows `!= 864`; scored POS-DROP rows `!= 40`; scored
  society run 2 rows `!= 1280`; scored amended-society rows
  `!= 1152`; or any scheduled exclusion unnamed.
- **K-VACUOUS.** Residual Abstain is all or none on a battery
  that contains both developed concept speech and frozen blank
  speech. Those batteries are Track D, society run 2, and the
  amended society. POS-DROP is printed and is not a K-VACUOUS
  battery.
- **K-CHEAP.** Any one of C1–C4 agrees with the residual Abstain
  label on every scored row of the pooled scored set. Then the
  two-number object adds nothing over that cheaper bit.
- **K-BLANK.** Any scored row whose two candidates are frozen
  blank speech receives `SettledRecognized`. Also: any S-BLANK
  row receives `SettledRecognized`.
- **K-REPLAY.** A second process emits a different residual
  chain, score JSON, or class census.

Load-bearing of `InsufficientEvidence` is a separate printed
sentence, not a sixth kill. `InsufficientEvidence` marks
genuinely underdetermined events iff every
`InsufficientEvidence` row carries at least one §3 witness or
failed the Rank 1 conjunction, and S-BLANK rows whose recorded
class is `VoiceRecognized` are `InsufficientEvidence` with
`SettledRecognized 0`. `InsufficientEvidence` is load-bearing
as the residual object iff that marking holds and K-CHEAP and
K-VACUOUS do not fire.

## 9. Expected measurable

For each battery: scheduled rows, scored rows, excluded rows,
`InsufficientEvidence / scored`, `SettledRecognized / scored`,
`SettledRejected / scored`, witness counts, C1–C4 agreement /
scored, blank-speech rows classed `SettledRecognized` /
blank-both rows, S-BLANK `SettledRecognized / 64` on each home
niche, residual chain sha256, replay mismatch.

The expected honest S-BLANK count, if the scorer is doing its
job, is S-BLANK `SettledRecognized 0/64` on each home niche,
against the old class `VoiceRecognized`.

Two processes write `out/process-a/` and `out/process-b/`. The
residual chain is canonical JSONL, one object per scored row,
keys sorted, no extra whitespace, UTF-8, newline at end of each
line. Rows are ordered by battery id, then recorded trial or
row index.

## 10. Non-claims

- No live model call.
- No N6 plant.
- No consciousness, self, or alive claim.
- No re-tune of battery v2, society, or residual kills.
- FOIL was not run. A `SettledRecognized` count of zero is
  allowed by this freeze.
- A diagnostic S-BLANK margin is not foil balance.
- recognition-cert is not re-issued.
