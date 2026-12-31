# PREREG — residual balance and doubt (2026-12-31)

Lane: residual-balance. Status: frozen before the probe. The kill text is
not to be edited after the first life run. A negative is a deliverable.

## Object

The sidecar observes the recorded first-life bandit life. It does not
change the mind's action. At each decision it emits one typed residual:

- `balance`: grid margin of the unique leader over the runner-up, in
  units of the policy quantum 16. Zero when the grid leader is not unique.
- `doubt`: number of other legal actions that share the best grid score.
  Zero when the grid leader is unique.
- `verdict`: `Attract` when `balance > doubt` and exactly one legal action
  holds the best grid score; `Abstain` when `doubt >= balance` and at
  least two legal actions exist; `Ground` when fewer than two legal
  actions exist.
- `evidence_mass`: sum of `pos+neg` on the set bits of the decided
  observation, plus `pos+neg` of concepts active on the chosen action.
- `open_kind`: `settled` when verdict is `Attract`; `unknown` when verdict
  is `Abstain` and `evidence_mass == 0`; `contested` when verdict is
  `Abstain` and `evidence_mass > 0`.

qthe rule used here: a verdict is settled only when balance is larger
than doubt. Abstain is a first-class verdict. A tie is not rewritten as
a confidence of one half.

`InsufficientEvidence` in the recognition-cert vocabulary maps to
`Abstain`. This probe does not emit `VoiceRecognized`.

The life under test is first-life bandit, seed 1, 20 training sessions.
The sidecar must reproduce chain root
`a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e`.
If the chain root differs, the probe is invalid and no kill is scored.

## Kill, frozen

The hypothesis fails if any of these hold.

- **K-R1.** The residual chain does not replay byte-exactly across two
  independent processes. Print both SHA-256 digests and the byte lengths.
- **K-R2.** Abstain does not separate open decisions from settled ones:
  either every scored step abstains, or no scored step abstains. Print
  Abstain count beside Attract count beside Ground count, with the scored
  step denominator. Ground steps are excluded from the mixed-evidence
  test and printed beside the scheduled count.
- **K-R3.** A settled `Attract` verdict is overturned by a within-cell
  completion: raise every rival score by the largest amount that leaves
  that rival on its own grid point, recompute the grid leader, and count
  overturns. Any overturn fires K-R3. Print overturns beside Attract
  steps checked.
- **K-R4.** The two-number residual does not beat the mind's existing
  argmax-plus-tie-break on this understanding measure: the residual must
  mark every grid tie as `Abstain`, and the life must contain all three
  of `settled`, `unknown`, and `contested`. Print the three counts with
  the scored-step denominator. K-R4 fires if any of the three counts is
  zero, or if Abstain disagrees with the grid-tie predicate on any scored
  step. A sidecar that only restates the tie-break, with no contested
  open step, does not beat the existing mark.
- **K-R5.** The same steps, scored by a cheaper object, match or beat the
  residual on the raw-tie label. The raw-tie label is 1 when two or more
  legal actions share the maximum raw score. The residual predicts open
  when the verdict is `Abstain`. The cheaper object is a laundered noul
  that cannot abstain: it predicts open on zero steps, the empty-state
  failure mode. Print both agreements with the raw-tie label, with the
  scored-step denominator. K-R5 fires if the laundered noul agreement is
  greater than or equal to the residual Abstain agreement. A noul that
  equals 500 exactly on a grid tie is printed as a diagnostic and is not
  a kill arm, because that equality is the grid-tie bit under another
  name. The raw-margin rule is printed as a diagnostic and is not a kill
  arm, because it is the label. The quilt-jepa latent arm is excluded:
  this life has no latent. Print that exclusion beside the scheduled arms.

## Amendment before the run

The first K-R5 text made the raw-margin rule a kill arm. That rule is the
raw-tie label, so the arm could not fail. This amendment replaces that
arm before any life run. The earlier text is kept above only in this
sentence's history: the kill arm is the laundered noul that never
abstains.

A pass on K-R1 through K-R3 with a fail on K-R4 or K-R5 is still a
deliverable: the residual can be receipted, and it does not buy the
registered understanding.

## Not claimed

N6. A society. A changed policy. GPU replay on this desk. That certain
means right. That qthe 2.0.0 already sits inside dianoia.
