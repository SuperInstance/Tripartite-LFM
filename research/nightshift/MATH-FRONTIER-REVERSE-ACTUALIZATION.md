# MATH-FRONTIER REVERSE-ACTUALIZATION — better crates from the use back to the math

Date: 2026-12-31. Root synthesis. Companion to the M4 survey
(MATH-FRONTIER-DEEP-DIVE.md, in flight) and the night's grok verdicts.
Evidence labels: [verified-by-fetch] a primary source read this session;
[search-extract] a search snippet not yet opened; [measured] a count from
this repo's own runs; [inferred] reasoned from those; [unverified] not yet
checked. Two-number law: every rate prints its denominator.

## The central judgment

The mathematical frontier is converging on one discipline: **machine-checked,
replayable verification that a stranger can re-run without trusting the
author.** That is not a neighboring trend; it is the exact-substrate thesis
and the reproducible-civilization flagship stated at the scale of the field.
Three verified events make the case, and tonight's own verdicts sharpen where
we should build.

The strongest signal is the Lean proof of the Riemann Hypothesis, announced
20 November 2026 and independently checked by Andrew Sutherland (MIT)
[verified-by-fetch, https://math.mit.edu/~drew/grh/]. The published source is
175,187 modules / 17,374,215 lines; it compiles with zero errors; the five
headline theorems depend only on the three standard axioms (propext,
Classical.choice, Quot.sound); two independently written kernels (nanoda,
con-leche) accept the full export; lean4lean accepts every module; and an
independent sandboxed `lake build` reproduces the export **byte for byte**.
The verification is not "the author says it checks" — it is an axiom audit,
independent-kernel cross-checks, and a byte-exact rebuild. That is a receipt
chain for a proof. [verified-by-fetch]

The second signal is FloatLib (George, Adkisson, Anandkumar; arXiv 2609.19352,
submitted 16 Sep 2026, revised 4 Dec 2026) [verified-by-fetch,
https://arxiv.org/abs/2609.19352]: a Lean 4 framework unifying IEEE binary and
decimal, posits, P3109, and low-precision/block-scaled formats behind
certified backends proved equal to an encoded specification, with parameterized
rounding, exactness, and error theorems; its conformance testing reports more
than 102 million TestFloat evaluations with zero differences under the tested
relation (the vendor's own claim). Verified numerics is moving from "trust the
float" to "certify the rounding." [verified-by-fetch; the 102M figure is the
authors' own]

The third signal is ClaimReceipt (Zhu, Chang; arXiv 2609.01992, 2 Sep 2026)
[verified-by-fetch, https://arxiv.org/abs/2609.01992]: a claim-relative receipt
specification and selective verifier that separates two evidentiary questions —
**sufficiency** (is the claim recomputable from retained evidence?) and
**coverage** (do the retained records cover the committed experiment set?) —
and returns PASS / INVALID / INCONCLUSIVE per claim, with the spec frozen
before implementation. It reports 11/11 semantic faults caught and 0/8 false
positives on its battery (the authors' own). This is squarely our
receipt-ledger / honest-core territory, and it names a gap we have not yet
filled: claim-relative sufficiency-plus-coverage, not just a hash chain.
[verified-by-fetch]

Around these sits the AI-formalization wave: google-deepmind/formal-papers
(machine-checked Lean 4 formalizations) [verified-by-fetch,
https://github.com/google-deepmind/formal-papers], goldbach-proofs and
solved-conjectures (AI agents submitting Lean-verified proofs)
[search-extract], and geometry-aware structure models such as PRIME
(physics-informed multiscale equivariant hierarchies, arXiv 2605.01625)
[search-extract, https://arxiv.org/abs/2605.01625]. The quasicrystal corner is
already in our family: phi-lattice 0.6.4 (Penrose P3 cut-and-project, exact
Z[phi] arithmetic) [verified-by-fetch, https://crates.io/crates/phi-lattice].

## What tonight's verdicts add

The night's own experiments split the thesis in two [measured, this repo]:

- The **determined** holds. grok3's whole-life GPU replay v2 reproduced the
  bandit eval (−142 blank / 230 trained, 8/8 episodes each) and a second world
  (grid, root e6eb3410, 2445 bytes, 20/20 receipts, apply_terminal 19/19) on
  the RTX 4050, 0/100 divergent launches. grok5's sm_89 spasim arena entry
  verified decision=PASS strength=controlled, KAT 10/10 on two byte-identical
  warm passes. life-replay-cert 0.1.1 shipped the certificate.
- The **underdetermined** is the hard frontier. grok2's recognition battery v2
  is NOT-ACCEPTED: the position bias did not drop (counterbalanced second-slot
  40/40), K-SELF 128/192 = 0.667 against a ≤0.60 bar, K-DIST eligible 1/32.
  grok4's society run 2 is NOT-SUPPORTED: the frozen writings collapsed to 1/9
  distinct hashes ("explore blank"), so no voice sedimented (0/6). grok6's
  residual is not load-bearing: it changes the outcome on 25/2560 steps of the
  best life, below the frozen 1/20 bar.

The strategic reading [inferred]: our comparative advantage is the
verification/reproducibility layer — the determined substrate, the device
certificates, the receipt chains — which is exactly where the frontier is
heading. The recognition/voice/residual frontier is real but currently blocked
by instrument defects (position bias, writing distinctness) and by lives too
determined to exercise the residual. We should (a) build the crates that make
our verification strength composable and frontier-aligned, and (b) attack the
recognition blocker with a better instrument rather than more of the same.

## Reverse-actualization projects (ranked)

Each starts from a real use, reverse-derives the math, plans a simulation with
a pre-registered kill, then specs a crate composing OUR published organs. A
negative is a deliverable; no kill is re-tuned after measuring.

### 1. claim-sufficiency-cert — the closest frontier match

Use: an agent evaluation or audit where a stranger must check, per claim,
"is this recomputable from the retained evidence, and does the evidence cover
the committed experiment set?" A hash chain alone answers neither (ClaimReceipt's
point). Math: claim-relative receipt binding; sufficiency = a re-fold from the
evidence recomputes the claimed value; coverage = the evidence set is a superset
of the committed manifest; per-claim PASS / INVALID / INCONCLUSIVE. Simulation:
a pre-registered semantic-fault battery (plant faults, verify each is caught;
ablate each declared field group, verify non-redundancy), with the false-positive
count printed beside the fault count. Crate: composes receipt-ledger 0.1.0 +
honest-core 0.1.2 + determinism-cert 0.1.3; extends the two-number law to
sufficiency/coverage. This fills a named gap and rides the closest frontier
work. [inferred from verified-by-fetch ClaimReceipt + our estate]

### 2. proof-verification-receipt — ride the formalization wave

Use: a stranger verifies that an AI-generated Lean proof is genuinely
machine-checked, not sorry-smuggled or axiom-cheated. Math: the axiom audit
(depend only on the standard axioms), independent-kernel cross-check, and
byte-exact rebuild — the Riemann verification discipline, packaged as a
receipt certificate. Simulation: a corpus of formalized theorems; plant
sorry/axiom cheats and verify each is caught; replay the rebuild byte-exact.
Crate: composes lean-trust-scan + lean-export-index + manifest-audit-verifier +
receipt-ledger (all already published). The Riemann event shows the demand is
real and the discipline is exactly ours. [inferred from verified-by-fetch
Sutherland page + formal-papers]

### 3. float-rounding-cert — verified numerics meets device certs

Use: mixed-precision LLM / scientific kernels where rounding must be certified
and reproducible across devices. Math: rounding contracts, guard-and-sticky
invariants, error bounds, exactness conditions (FloatLib's vocabulary), with
the exact-substrate split — the determined part by construction, the residual
bounded. Simulation: TestFloat-style conformance vectors plus our own E4 float
control (order-sensitive reduction) as the discriminating control; the fraction
of orderings that change bits printed with its denominator. Crate: composes
determinism-cert 0.1.3 + fidelity-cert + interval-core. Honest default: claim A
(validity/reproducibility-per-FLOP), not a claim of understanding. [inferred
from verified-by-fetch FloatLib + measured E4]

### 4. position-invariant recognition — attack the N6 blocker

Use: recognize a developing mind's voice without the two-alternative
forced-choice position bias that defeated battery v2 (second-slot 40/40).
Math: signal detection theory — single-stimulus accept/reject, d' from hit rate
vs false-alarm rate, no second slot to bias. Simulation: pre-registered probe
on gemma2:2b and a larger model; the acceptance lines frozen before running.
Crate: recognition-cert with the position-invariant instrument (the builder is
in flight on the verdict machinery). N6 runs if and only if the instrument is
ACCEPTED. [inferred from measured battery-v2 negative]

### 5. residual-abstain on contested regimes — lower priority tonight

Use: honest uncertainty in a developing mind's decisions. Math: the two-number
balance+doubt object with a typed Abstain. Simulation: genuinely contested /
underdetermined regimes (near-tied arms, ambiguous worlds), since the easy
lives stayed below the 1/20 bar (25/2560). Crate: the residual-balance object,
connected to recognition-cert (InsufficientEvidence ~ Abstain). grok6 is on the
contested-regime probe now. [inferred from measured residual negatives]

## Gaps and synergies

The estate already owns the verification studs (honest-core, receipt-ledger,
determinism-cert, manifest-audit-verifier, lean-trust-scan) and the exact
substrate (interval-core, deterministic-transcendental, dna-snap, phi-lattice
in the family). The frontier gap is not the studs but the **claim-relative and
proof-level certificates** built on them: sufficiency+coverage (project 1),
proof-verification receipts (project 2), and certified rounding (project 3).
These compose what we have; they do not require new foundations. The
recognition/residual frontier (projects 4-5) is where the science is unresolved,
and tonight's negatives are the map of what to fix.

## Unverified / pending

- The M4 breadth survey (MATH-FRONTIER-DEEP-DIVE.md) is in flight; merge its
  candidate table when it lands.
- PRIME details are [search-extract], not opened; the folding claim-A spike
  (in flight) tests our own torsion-basin angle, not PRIME.
- The 102M TestFloat and 11/11 fault figures are the respective authors' own
  claims, not independently re-run here.

## Sources

- https://math.mit.edu/~drew/grh/ (Riemann Lean proof verification, Sutherland)
- https://arxiv.org/abs/2609.19352 (FloatLib)
- https://arxiv.org/abs/2609.01992 (ClaimReceipt)
- https://github.com/google-deepmind/formal-papers
- https://arxiv.org/abs/2605.01625 (PRIME, search-extract)
- https://crates.io/crates/phi-lattice (family quasicrystal crate)
