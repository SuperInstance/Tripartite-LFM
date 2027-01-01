# FRONTIER GROK7 — Lean / Mathlib / verified numerics / proof engineering (2027-01-01)

Lane: formal mathematics. Deliverable: **this note only**. No crate was built, no
crate was published, no file was deleted, no Lean proof was compiled, no TestFloat
campaign was run. Anchor date 2027-01-01 (UTC). Desk grok7. Worktree
`/home/proart/tmp/wt-grok7-frontier` on `grok/grok7-frontier-20270101` from main
`cd4cec751d0c2380450a650482a84480dc9b6f76`.

Labels:

- **[verified-by-fetch]** — I read the page, raw README, arXiv abstract/HTML, or
  release notes this session.
- **[search-extract]** — a search-result snippet only; the page itself was not read.
- **[inferred]** — reasoning from fetched or estate facts.
- **[vendor-claim]** — the source's claim about itself. Never treated as established.
- **[measured]** — an estate ledger or local-machine fact already recorded in this
  repository, not re-measured this session.
- **[design]** — a proposed crate or kill, unbuilt and unrun.

Two-number law: every rate prints its denominator. Where a source omits the
denominator, that omission is recorded as a defect in the source. No sentence here
is a consciousness claim.

Prior surveys this note must not re-propose: `MATH-FRONTIER-DEEP-DIVE.md` P1–P8
(`statement-surface`, `layer-commit`, `lattice-quant-cert`, `chain-tlog`,
`enclosure-export`, `lattice-cert-check`, `cut-project-cert`, `torsion-basin-cert`)
and the three reverse-actualization crates already published
(`claim-sufficiency-cert` 0.1.0, `proof-verification-receipt` 0.1.0,
`float-rounding-cert` 0.1.0). Ledger count used here: **93 verified artifacts**
(91 crates.io names + 2 PyPI) as of the 2026-12-31 reconciliation note 3 in
`docs/PUBLICATIONS.md`. [measured]

Jev judgment tools were not in this session's dynamic catalog, so fetched pages
were screened by reading, not by `jev_screen`.

## 1. What changed since the 2026-12-31 deep dive

The deep dive already banked FloatLib, ClaimReceipt, LeanCert, realfp, the
Riemann verification pages, formal-papers, Comparator, and the Navier–Stokes
faithfulness dispute. This session re-fetched those anchors and then looked for
what is new on 2026-12-31 / 2027-01-01.

1. **A second Navier–Stokes Lean development shipped with kernel-checked
   numerical certificates.** George, Yang, Song, Hou, Anandkumar,
   arXiv:2612.04720v1 (2026-12-02): Lean 4 formalization of Hou–Wang–Yang
   Leray–Hopf nonuniqueness for unforced 3D Navier–Stokes, including "over
   117,000 numerical certificate checks in Lean's kernel without trusting the
   compiler or runtime", using SymLean and FloatLib. The paper pins BlowupZoo
   `5fc473b5a`, PDEAtlas `c11d50e04`, SymLean `e3c3c6e4a`, FloatLib `977034049`,
   Lean and Mathlib **v4.36.0**. [verified-by-fetch]
   https://arxiv.org/abs/2612.04720
   BlowupZoo README: the forced Navier–Stokes blowup proof is OpenAI's; the
   unforced Alpöge–Buckmaster blowup "profile and its certificate have not been
   released yet, so the fifteen conditions can't be checked in Lean yet".
   [verified-by-fetch] https://github.com/lean-dojo/BlowupZoo
   [vendor-claim] for the mathematics. This is a different theorem from the
   OpenAI Millennium claim that `ns-lean-bridge` already audits.

2. **Two Lean 4 Kepler developments now exist, with different trust bases.**
   Schlafly, Hexagon `hexagon:2612.09820v1` (2026-12-28; not found on arXiv this
   session): Lean 4 port of Flyspeck, "no hypotheses and no sorry", numerical
   certificates checked by realfp, computations "run as compiled code outside
   the Lean kernel". [verified-by-fetch] https://hexagonmath.org/2612.09820v1
   The public README states `native_decide` and, in GPU mode, one extra GPU-trust
   axiom; CPU mode still runs C code that `#print axioms` does not show; RAM
   recommendation 48–64 GB. [verified-by-fetch]
   https://raw.githubusercontent.com/schlafly1/kepler/main/README.md
   Separately, LeanEval lists two accepted solutions of `kepler_conjecture` on
   Lean v4.37.0: `@lispc` accepted 2026-12-19 (source "Private; release scheduled
   for Feb 19, 2027") and Infinigence AI accepted 2026-12-22, whose notes cite
   the public tree `lispc/kepler-lean4` at commit `80a5415c`. [verified-by-fetch]
   https://lean-lang.org/eval/problems/kepler_conjecture/
   The public `lispc/kepler-lean4` README claims Standard Three axioms, zero
   `native_decide`, peak RAM 2.95 GiB, and four-kernel replay. [vendor-claim]
   https://raw.githubusercontent.com/lispc/kepler-lean4/main/README.md
   I did not build either proof. LeanEval acceptance is a leaderboard fact about
   the submitted artifact, not a rebuild of the public GitHub tree.

3. **IEEE P3109 is still a draft, and two Lean models of it now sit beside
   FloatLib.** IEEE SA page, fetched 2027-01-01: status **Active PAR**, title
   "IEEE Draft Standard for Arithmetic Formats for Machine Learning".
   [verified-by-fetch] https://standards.ieee.org/ieee/3109/11165/
   P3109/Public README: contents are "unapproved drafts" and "must not be
   utilized for any conformance/compliance purposes." [verified-by-fetch]
   https://raw.githubusercontent.com/P3109/Public/main/README.md
   FLoPS, arXiv:2602.15965v3 (2026-05-17), is a Lean formalization of P3109.
   [verified-by-fetch] https://arxiv.org/abs/2602.15965 and
   https://raw.githubusercontent.com/rutgers-apl/FLoPS/main/README.md
   OddDot, arXiv:2612.14038v1 (2026-12-08), claims correctly rounded dots under
   round-to-odd, with a Lean 4 mechanization on FLoPS; "100% correct rounding"
   is the authors' own figure, denominator not printed in the abstract.
   [verified-by-fetch] https://arxiv.org/abs/2612.14038 [vendor-claim]
   A secondary catalog listed P3109/D1 as published 2026-11-12. [search-extract]
   I did not fetch the draft PDF. P3109 is **announced / draft**, not a released
   IEEE standard.

4. **Lean and Mathlib moved again.** Lean v4.37.0 released 2026-12-14; v4.37.1
   released 2026-12-17; Mathlib v4.37.1 released 2026-12-18; Lean v4.38.0-rc2
   is a pre-release dated 2026-12-19. [verified-by-fetch]
   https://github.com/leanprover/lean4/releases/tag/v4.37.1
   https://github.com/leanprover-community/mathlib4/releases/tag/v4.37.1
   https://lean-lang.org/doc/reference/latest/releases/v4.37.0/
   The 4.37.0 notes claim Mathlib builds "about 24% less time than with Lean
   4.36". [vendor-claim] No stable 4.38.0 was observed. Local usable Lean on
   this box remains the 2026-12-31 measurement: v4.34.0-rc2, 15 GiB RAM.
   [measured, memory topic local-lean; not re-measured this session]

5. **formal-papers is a released corpus with an explicit megatheorem trust
   split.** Hub README, changelog 2026-12-05 initial release, 2026-12-08
   PaperLib filter: kernel-clean proofs can still diverge from the informal
   claim; megatheorems are tagged private axioms; `formalization.yaml` records
   the union of axiom dependencies, so an appendix can add a megatheorem the
   main theorem does not use. [verified-by-fetch]
   https://raw.githubusercontent.com/google-deepmind/formal-papers/main/README.md
   [vendor-claim] for paper counts. A third-party atlas listed 4,855 papers in
   `formal-papers-2026`; I did not recount the tree. [search-extract]

## 2. Anchors re-fetched

| anchor | status this session | date on source | URL |
|---|---|---|---|
| Riemann Lean verification (Sutherland) | page last updated 2026-11-27 17:27 UTC; all checks finished; export 61,570,595,788 bytes, sha256 `5ea74b91…244e`; 175,186 of 175,187 compiled files matched; bundled v4.36.0 con-leche/con-ron declined exit 2 | 2026-11-27 | https://math.mit.edu/~drew/grh/ |
| Shorter GRH Lean proofs | page last updated 2026-12-24 20:58 UTC; compact and readable editions; `lake comparator --paranoid` on Lean v4.35.0; 24 Dec re-run on two isolated machines | 2026-12-24 | https://math.mit.edu/~drew/shortgrh/ |
| Rubinstein GRH page | independent check of original (2026-11-21) and compact (2026-11-26); cluster run without Comparator sandbox | 2026-11-26 | https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/ |
| FloatLib | arXiv v2 2026-12-04; repo MIT; README still says `is754version2019` is `false` | 2026-12-04 / README fetched 2027-01-01 | https://arxiv.org/abs/2609.19352 ; https://raw.githubusercontent.com/lean-dojo/FloatLib/main/README.md |
| FloatLib TRUST.md | kernel vs compiled vs host-FPU split; TestFloat/MPFR comparisons labelled "evidence that is not proof" | fetched 2027-01-01 | https://raw.githubusercontent.com/lean-dojo/FloatLib/main/TRUST.md |
| ClaimReceipt | still v1, submitted 2026-09-02; no later arXiv version observed | 2026-09-02 | https://arxiv.org/abs/2609.01992 |
| formal-papers | released 2026-12-05; faithfulness disclaimer unchanged | 2026-12-08 changelog | https://raw.githubusercontent.com/google-deepmind/formal-papers/main/README.md |
| Lean kernels in core | `lake check` / `lake check --paranoid` from v4.35.0; nanoda, lean4lean, con-leche, con-ron | 2026-10-15 | https://leodemoura.github.io/blog/2026-10-15-lean-now-ships-with-verified-kernels/ |
| Kernel soundness bug | Lean 4.32.2 (2026-07-28) "fixes a soundness bug in the kernel"; exploitable even with Comparator; nanoda "does not suffer from the same bug" | 2026-07-28 | https://lean-lang.org/doc/reference/latest/releases/v4.32.2/ |
| realfp | README: kernel tactics vs `native_decide` linear algebra / `interval_grid` | fetched 2027-01-01 | https://github.com/schlafly1/realfp |

Cross-checks:

- Riemann export size and axiom allowlist: Sutherland grh page and the earlier
  estate scout agree on 61,570,595,788 bytes and the three standard axioms.
  Rubinstein's page independently reports compile, axiom list, kernel replay,
  and nanoda for the original proof. [verified-by-fetch, two sources]
- Shorter proof: Sutherland shortgrh page and Rubinstein's compact-check summary
  both report `lake comparator --paranoid` passing on the compact edition.
  [verified-by-fetch, two sources]
- Lean 4.37.1: GitHub release tag 2026-12-17 and Mathlib tag 2026-12-18.
  [verified-by-fetch, two sources]
- P3109 draft status: IEEE SA "Active PAR" and P3109/Public "unapproved drafts".
  [verified-by-fetch, two sources]
- Kepler: Hexagon paper + Schlafly README for the native_decide development;
  LeanEval leaderboard + public lispc README for the second development. The
  public lispc axiom print is **[vendor-claim]** until a stranger rebuilds it.
  LeanEval's first accepted source is still marked private until 2027-02-19.

ClaimReceipt has no new public version since the estate already built
`claim-sufficiency-cert`. Re-proposing that crate is out of scope.

## 3. Estate organs this lane can compose

Published, from `docs/PUBLICATIONS.md`:

- Lean audit: `lean-trust-scan` 0.1.6, `lean-export-index` 0.1.6,
  `lean-export-shard` 0.1.3, `claim-surface` 0.1.6, `lexer-conformance-corpus`
  0.1.0, `proof-verification-receipt` 0.1.0 (mock PVR-EXPORT1; live Lean
  CouldNotLook).
- Exact math: `camel-exact` 0.1.2, `continued-fractions` 0.1.1, `eisenstein`
  0.4.3, `root-lattices` 0.1.3, `deterministic-transcendental` 0.1.2,
  `interval-core` 0.1.3, `dyadic-exact` 0.1.0, `ramsey-cert` 0.1.0,
  `cyclotomic-exact` 0.1.1, `float-rounding-cert` 0.1.0 (TestFloat Arm T unrun).
- Receipts: `receipt-ledger` 0.1.0, `honest-core` 0.1.2, `determinism-cert`
  0.1.3, `claim-sufficiency-cert` 0.1.0, `manifest-audit-verifier` 0.1.1.

Unpublished, in-tree: `ns-lean-bridge` 0.1.0 at
`breakthroughs/rnd/ns-lean-bridge` (`publish = false`). It audits
`openai/NavierStokesAndEuler`. It is not a row on the 93-artifact ledger.
[measured from Cargo.toml this session]

## 4. Ideas

Each idea names real crates, a cutting-edge source with date, a novelty grep,
and a buildability. Kills below are **[design]**, unrun.

### Idea 1 — `blowup-cert-receipt`

**Spec.** A zero-dependency receipt over a pinned BlowupZoo / Leray–Hopf Lean
tree. It does not prove Navier–Stokes. It records, as separate stages: source-tree
digest; `lean-trust-scan` hazard inventory; declared numerical-certificate count
versus ingested certificate files; axiom policy (`lean-standard-3` versus any
`native_decide` / extra axiom); toolchain pin (the paper's v4.36.0 versus
whatever Lean is installed); and CouldNotLook when live kernel replay cannot
run. The README states that kernel acceptance is not a Clay verdict and that
forced blowup, unforced blowup, and Leray–Hopf nonuniqueness are three different
theorems. `ns-lean-bridge` stays the OpenAI-corpus auditor; this crate is the
second-corpus receipt.

**Sources.** arXiv:2612.04720v1, 2026-12-02, [verified-by-fetch]
https://arxiv.org/abs/2612.04720 ; BlowupZoo README, fetched 2027-01-01,
[verified-by-fetch] https://github.com/lean-dojo/BlowupZoo ; FloatLib TRUST.md,
[verified-by-fetch]. Cross-check of the 117,000 figure: paper abstract and
BlowupZoo / LeanPDE pages. [vendor-claim] until a stranger recounts the
certificate files. `VERIFICATION.md` named by the README returned 404 on both
raw and blob URLs this session.

**Why it synergizes.** `ns-lean-bridge` 0.1.0 already walks a Navier–Stokes Lean
tree and emits a machine-readable inventory. `lean-trust-scan` 0.1.6 and
`lean-export-index` 0.1.6 supply hazard and export indexing.
`proof-verification-receipt` 0.1.0 already has the stage vocabulary, but only
on a mock corpus. `interval-core` 0.1.3 and `float-rounding-cert` 0.1.0 are the
estate's enclosure / named-rounding organs; they can re-check a *sample* of
ingested rational bounds without claiming to re-run 117,000 kernel certificates.
`honest-core` 0.1.2 and `receipt-ledger` 0.1.0 carry the closed verdicts.
Unlocked capability: a stranger can see whether a computer-assisted NS
formalization's numerical layer is kernel-checked, native, or CouldNotLook,
without trusting the paper's abstract.

**Buildability.** M. Fixture-scale: pin a small public slice (hashes, file
counts, a handful of certificate files), freeze kills, do not download a
Mathlib-scale tree as a runtime dependency. Live `lake build` of BlowupZoo on
this 15 GiB / Lean v4.34 box is CouldNotLook until the pin and RAM exist.

**Novelty.** Grep of `docs/PUBLICATIONS.md`, `MATH-FRONTIER-DEEP-DIVE.md`, and
`research/nightshift/*.md` for `2612.04720`, `BlowupZoo`, `Leray-Hopf`: 0 hits.
`ns-lean-bridge` is the OpenAI corpus, not this one. Not P1 (P1 is NL-versus-Lean
statement drift). Not P5 (P5 exports *our* enclosures to LeanCert/realfp). Not
`proof-verification-receipt` (mock export). **Not already ours.**

**Pre-registered kills [design].** K-COUNT: ingested certificate-file count
disagrees with the declared count. K-NATIVE: a theorem declared kernel-only
depends on `Lean.ofReduceBool`. K-THEOREM: the receipt names forced-blowup when
the pinned tree is the Leray–Hopf nonuniqueness library. K-PIN: running Lean
differs from the declared pin and the receipt still Accepts.

### Idea 2 — `p3109-format-cert`

**Spec.** A named-format certificate for one P3109-style descriptor: bitwidth K,
precision P, signedness, domain, saturation-versus-overflow, and conversion to a
named IEEE format. The decision path is exact dyadic / integer. The certificate
prints the draft identity (`P3109 Active PAR` / interim public tables) and
refuses any sentence of the form "IEEE P3109 compliant". `dyadic-exact` already
covers FP16/BF16/FP8/NVFP4; this crate adds the parametric ML formats those
converters do not name. Optional second witness: a stranger checks the same
words in FLoPS or FloatLib. The crate does not reimplement FLoPS.

**Sources.** IEEE SA P3109, Active PAR, fetched 2027-01-01, [verified-by-fetch]
https://standards.ieee.org/ieee/3109/11165/ ; P3109/Public README, unapproved
drafts, [verified-by-fetch]
https://raw.githubusercontent.com/P3109/Public/main/README.md ; FLoPS
arXiv:2602.15965v3, 2026-05-17, [verified-by-fetch]
https://arxiv.org/abs/2602.15965 ; FloatLib README covering P3109 operations,
[verified-by-fetch] ; OddDot arXiv:2612.14038v1, 2026-12-08, round-to-odd as a
P3109-facing mode, [verified-by-fetch] [vendor-claim] for the 100% figure.

**Why it synergizes.** `dyadic-exact` 0.1.0 is the exact conversion / exact-dot
organ. `float-rounding-cert` 0.1.0 already requires a NAMED spec and forbids
"IEEE" alone; P3109 is the next named spec, and it is not IEEE 754.
`continued-fractions` 0.1.1 already does dyadic float forensics.
`interval-core` 0.1.3 bounds a conversion residual when the value is not a
format word. `honest-core` 0.1.2 keeps draft-versus-standard as a claim class.
Unlocked capability: a bit-exact receipt for ML-format words whose overflow
rule is saturation, which IEEE 754 receipts do not describe.

**Buildability.** S/M. House-style: zero-dep, pinned format table, mutation
kills, honest draft disclaimer. No GPU required for the CPU certificate.

**Novelty.** Grep of the ledger and deep dive: P3109 appears only as a FloatLib
format list, not as a crate. `dyadic-exact` row names FP16/BF16/FP8/NVFP4, not
P3109. `float-rounding-cert` is one reduction against a named spec, not a
parametric format certificate. Not P5. **Not already ours.**

**Pre-registered kills [design].** K-DRAFT: the receipt emits a conformance
verdict. K-SAT: a saturating overflow is reported as IEEE infinity. K-FORMAT: a
word whose (K,P) is outside the pinned table is accepted. K-IEEE: an IEEE 754
binary16 word is silently treated as a P3109 word with the same bits.

### Idea 3 — `kepler-trust-receipt`

**Spec.** A trust-split receipt for a pinned Lean Kepler development. It does
not re-prove the Kepler conjecture. It records the declared axiom policy, the
`native_decide` count if the sources contain those tokens, whether a GPU-trust
axiom is declared, the Lean pin, and CouldNotLook when the local machine cannot
build the tree. A second fixture records a second development's declared
policy. The receipt never upgrades `native_decide` to kernel-only, and never
treats two developments as the same theorem unless a Comparator challenge is
actually run.

**Sources.** Hexagon `hexagon:2612.09820v1`, 2026-12-28, [verified-by-fetch]
https://hexagonmath.org/2612.09820v1 ; Schlafly README, native_decide and GPU
axiom, 48–64 GB RAM, [verified-by-fetch]
https://raw.githubusercontent.com/schlafly1/kepler/main/README.md ; LeanEval
Kepler page, accepted solutions 2026-12-19 and 2026-12-22 on v4.37.0, first
source private until 2027-02-19, [verified-by-fetch]
https://lean-lang.org/eval/problems/kepler_conjecture/ ; lispc README Standard
Three claim, [vendor-claim]
https://raw.githubusercontent.com/lispc/kepler-lean4/main/README.md .
Cross-check: Hexagon abstract and Schlafly README agree that compiled code sits
outside the kernel. LeanEval acceptance and the public lispc tree are **not**
yet shown to be the same artifact.

**Why it synergizes.** `lean-trust-scan` 0.1.6 already finds `native_decide` and
axiom tokens. `claim-surface` 0.1.6 extracts the headline declaration.
`honest-core` 0.1.2 already has a closed vocabulary in which kernel-only and
native are different classes. `proof-verification-receipt` 0.1.0 refuses a
non-pin toolchain on a mock corpus; this receipt applies that discipline to a
real computer-assisted packing proof. `root-lattices` 0.1.3 is adjacent (FCC is
the D3 root lattice) but is **not** a sphere-packing density oracle; the
receipt must not pretend otherwise. `ramsey-cert` 0.1.0 is the estate precedent
for a combinatorial re-verifier with a Lean cross-check, at a scale this box
can run. Unlocked capability: a packing proof's trust base becomes a typed
receipt instead of a paragraph in a README.

**Buildability.** M. Lexical scan of a pinned slice is S. Rebuilding Schlafly's
proof needs 48–64 GB and is CouldNotLook on 15 GiB. Rebuilding the public lispc
tree is unrun; its README claims 2.95 GiB, which is a vendor figure.

**Novelty.** Deep-dive P6 is a lattice / kissing-number certificate re-verifier
for Jaswal D4 and E8/Leech counts, not a Kepler trust-split receipt. Ledger has
no Kepler crate. Grep of nightshift notes for `Kepler`: 0 hits in the frontier
survey. **Not already ours.**

**Pre-registered kills [design].** K-NATIVE: a receipt labelled kernel-only
whose scan finds `native_decide`. K-GPU: GPU-mode axiom omitted from the
receipt. K-SAME: two developments reported as identical theorems with no
Comparator stage. K-RAM: a live rebuild Accept on a machine below the declared
RAM floor.

### Idea 4 — `megatheorem-receipt`

**Spec.** An axiom-partition receipt for one formal-papers work directory.
Partition the footprint of each named theorem into: Lean core three; declared
PaperLib megatheorem; undeclared extra. Record `formalization.yaml`
`status.axioms` beside the scanned footprint. If the YAML union contains a
megatheorem the named main theorem does not use, the receipt prints both lists.
The crate does not judge informal-to-formal faithfulness. It refuses a receipt
that reports only "kernel-clean".

**Sources.** formal-papers hub README, fetched 2027-01-01, megatheorem rules
and "Expect Mistakes", [verified-by-fetch]
https://raw.githubusercontent.com/google-deepmind/formal-papers/main/README.md
; formal-papers-2026 README, [verified-by-fetch]
https://raw.githubusercontent.com/google-deepmind/formal-papers-2026/main/README.md
. Cross-check: the deep-dive already recorded the faithfulness disclaimer;
this session re-read the megatheorem paragraph and the appendix-union rule.

**Why it synergizes.** `lean-trust-scan` 0.1.6 flags axiom tokens but does not
partition PaperLib megatheorems from undeclared extras.
`proof-verification-receipt` 0.1.0's scout already named a `declared-extra`
policy for Formal Papers megatheorems; the published crate still runs a mock
corpus. `claim-surface` 0.1.6 names the theorem. `lean-export-index` 0.1.6
binds the scan to a tree digest. `honest-core` 0.1.2 keeps "kernel-clean" and
"depends only on declared megatheorems" as different claims.
`claim-sufficiency-cert` 0.1.0 is the coverage organ if the YAML axiom list is
treated as a committed manifest. Unlocked capability: a stranger can see which
literature theorems a kernel-clean paper still assumes.

**Buildability.** S. Sparse-checkout one paper directory as a fixture; no
Mathlib rebuild required for a lexical + YAML partition. Live `#print axioms`
is CouldNotLook without the paper's pinned Lean.

**Novelty.** formal-papers is cited in the deep dive and the proof-receipt
scout. No ledger crate implements the megatheorem partition. P1 is NL
faithfulness, not axiom partition. **Not already ours.**

**Pre-registered kills [design].** K-UNION: YAML lists a megatheorem the
receipt drops. K-EXTRA: an undeclared axiom is reported as a megatheorem.
K-CLEAN: receipt text says the informal claim is verified. K-SORRY: a `sorry`
in the paper tree is omitted from the hazard stage.

### Idea 5 — `odddot-dot-cert`

**Spec.** A correctly-rounded dot-product certificate for a pinned vector pair.
Stage 1: exact dyadic sum of products (`dyadic-exact`). Stage 2: round once
into a named format under a named mode, including round-to-odd. Stage 3: print
the residual between the exact sum and the rounded word. The certificate names
the working precision and the target precision; it refuses a result obtained by
round-to-nearest twice. Optional witness: OddDot / FLoPS / FloatLib, never a
runtime dependency.

**Sources.** OddDot arXiv:2612.14038v1, 2026-12-08, [verified-by-fetch]
https://arxiv.org/abs/2612.14038 ; FLoPS, [verified-by-fetch] ; FloatLib
README, correctly-rounded clause and P3109, [verified-by-fetch] ; IEEE P3109
Active PAR, [verified-by-fetch]. The abstract's "100% correct rounding across
all five standard rounding modes for target precisions p ≤ 51" has no
denominator in the abstract. [vendor-claim]

**Why it synergizes.** `dyadic-exact` 0.1.0 already recomputes exact dots and
NVFP4 GEMM. `float-rounding-cert` 0.1.0 certifies one reduction against a named
schedule; a dot product is the next named operation, and round-to-odd is a
mode that crate does not currently name. `continued-fractions` 0.1.1 supplies
dyadic forensics on the rounded word. `interval-core` 0.1.3 can bound a
non-exact residual when the exact sum is not computed. `honest-core` 0.1.2
keeps correctly-rounded and residual-bounded as different claim classes.
Unlocked capability: a bit-exact dot receipt a stranger can recompute from the
input words, including the sticky-rounding path P3109 drafts discuss.

**Buildability.** S. CPU exact arithmetic, pinned fixtures, mutation kills.
No Lean required for the estate-side certificate.

**Novelty.** `dyadic-exact` ledger row already claims exact dots and
correctly-rounded downcasts. This idea is therefore **partly overlapping**.
The new part is the named round-to-odd / double-rounding refusal and the
P3109-facing working-precision contract. If root judges that overlap too
large, fold the round-to-odd mode into a `dyadic-exact` 0.1.1 rather than a
new crate. Not P5. Not `float-rounding-cert` (that crate is one reduction, not
a correctly-rounded dot).

**Pre-registered kills [design].** K-DOUBLE: a twice-RNE result is accepted as
correctly rounded. K-MODE: round-to-odd output is reported as RNE. K-EXACT:
the stored rounded word disagrees with rounding the exact dyadic sum.
K-FORMAT: target precision exceeds working precision minus 2 and the receipt
still Accepts a double-rounding claim.

## 5. Ranking

| rank | name | why this rank | build |
|---|---|---|---|
| 1 | `blowup-cert-receipt` | newest NS Lean artifact; composes the unpublished audit bridge with published receipt organs; kill is constructible on a pinned slice | M |
| 2 | `p3109-format-cert` | draft standard + two Lean models; fills a named hole in `dyadic-exact`; house-style S/M | S/M |
| 3 | `megatheorem-receipt` | formal-papers released; scout already named the policy; crate does not exist | S |
| 4 | `kepler-trust-receipt` | two December developments with different trust bases; live rebuild mostly CouldNotLook here | M |
| 5 | `odddot-dot-cert` | real frontier; overlaps `dyadic-exact` exact dots; may be a mode extension rather than a crate | S |

## 6. Honest negatives

- **Replaying the Riemann export on this box.** Sutherland's default-kernel
  run peaked at 82.6 GiB; paranoid at 98.8 GiB. Local RAM was measured at
  15 GiB on 2026-12-31. Riemann-scale replay stays CouldNotLook. A receipt
  that claimed a local replay would be false.
- **Building another Lean kernel.** Lean v4.35.0 already ships nanoda,
  lean4lean, con-leche, and con-ron. A rival kernel is not a house-style
  certificate and is out of lane.
- **ClaimReceipt as a new crate.** Already published as
  `claim-sufficiency-cert` 0.1.0. The paper is still v1.
- **P1–P8 and the three reverse-actualization crates.** Already banked or
  published. Not re-proposed.
- **IEEE 754 full-conformance certificate.** FloatLib's own README says
  `is754version2019` is still `false`. A crate that stamped "IEEE compliant"
  would outrun both our estate and FloatLib.
- **P3109 conformance.** The standard is an Active PAR; public tables say they
  must not be used for conformance. Idea 2 is a named-format receipt, not a
  compliance stamp.
- **Autoformalizing Mathlib or the MAP programme.** No certificate-shaped
  synergy beyond organs we already have.
- **`camel-exact` / `eisenstein` / `continued-fractions` as Lean ports.**
  Useful later as Comparator challenges for our own exact predicates. No
  December 2026 release this session made that the highest-value next crate.
  Honest: the exact-math Lean bridge is open, and it is not idea 1 or 2.
- **Unforced Alpöge–Buckmaster NS blowup.** BlowupZoo says the profile and
  certificate have not been released, so the fifteen conditions cannot be
  checked in Lean yet. No receipt can Accept that theorem today.

## 7. What I could not verify

- BlowupZoo `VERIFICATION.md` (404 on raw and blob). Certificate programs on
  Zenodo 10.5281/zenodo.24760820 were not downloaded.
- Either Kepler proof was not built. lispc Standard Three print is
  [vendor-claim]. LeanEval's first accepted source is private until
  2027-02-19.
- P3109/D1 PDF was not fetched; D1 publication date 2026-11-12 is
  [search-extract] from a secondary catalog.
- FloatLib TestFloat campaign (authors report over 127 million vectors on the
  project page; paper abstract says over 100 million). Not re-run.
- OddDot 100% rounding claim: no denominator in the abstract.
- formal-papers paper counts: vendor / third-party atlas, not recounted.
- Local Lean version and RAM were not re-measured this session.
- No simulation was run. Every kill in section 4 is proposed.

## 8. Sources fetched

Successful unique URLs this session: **52**. Failed fetches: **2**
(BlowupZoo `VERIFICATION.md` raw and blob, both 404).

1. https://math.mit.edu/~drew/grh/
2. https://math.mit.edu/~drew/shortgrh/
3. https://math.mit.edu/~drew/index.html
4. https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/
5. https://arxiv.org/abs/2609.19352
6. https://arxiv.org/html/2609.19352
7. https://arxiv.org/pdf/2609.19352
8. https://github.com/lean-dojo/FloatLib
9. https://raw.githubusercontent.com/lean-dojo/FloatLib/main/README.md
10. https://raw.githubusercontent.com/lean-dojo/FloatLib/main/TRUST.md
11. https://leandojo.org/floatlib.html
12. https://arxiv.org/abs/2609.01992
13. https://arxiv.org/html/2609.01992
14. https://arxiv.org/pdf/2609.01992
15. https://raw.githubusercontent.com/google-deepmind/formal-papers/main/README.md
16. https://github.com/google-deepmind/formal-papers
17. https://github.com/google-deepmind/formal-papers-2026
18. https://raw.githubusercontent.com/google-deepmind/formal-papers-2026/main/README.md
19. https://github.com/leanprover/lean4/releases/tag/v4.37.1
20. https://github.com/leanprover-community/mathlib4/releases/tag/v4.37.1
21. https://lean-lang.org/doc/reference/latest/releases/v4.37.0/
22. https://github.com/leanprover/lean4/releases/tag/v4.32.2
23. https://lean-lang.org/doc/reference/latest/releases/v4.32.2/
24. https://leodemoura.github.io/blog/2026-10-15-lean-now-ships-with-verified-kernels/
25. https://github.com/schlafly1/realfp
26. https://leanprover-community.github.io/archive/stream/113488-general/topic/LeanCert.20-.20Verified.20Computation.20.26.20Interval.20Arithmetic.html
27. https://scrp.econ.cuhk.edu.hk/guide/lean
28. https://github.com/PalomarRegistry/PalomarWeb/blob/main/about.html
29. https://arxiv.org/abs/2612.04720
30. https://github.com/lean-dojo/BlowupZoo
31. https://www.robertj1.com/ai4science/numerical-mathematics-in-lean/
32. https://arxiv.org/abs/2612.14038
33. https://arxiv.org/html/2612.14038
34. https://arxiv.org/abs/2612.42169
35. https://doi.org/10.5281/zenodo.25657097
36. https://hexagonmath.org/2612.09820v1
37. https://hexagonmath.org/list/2612?page=40
38. https://github.com/schlafly1/kepler
39. https://raw.githubusercontent.com/schlafly1/kepler/main/README.md
40. https://github.com/lispc/kepler-lean4
41. https://raw.githubusercontent.com/lispc/kepler-lean4/main/README.md
42. https://lean-lang.org/eval/problems/kepler_conjecture/
43. https://standards.ieee.org/ieee/3109/11165/
44. https://github.com/P3109/Public
45. https://raw.githubusercontent.com/P3109/Public/main/README.md
46. https://arxiv.org/abs/2602.15965
47. https://arxiv.org/pdf/2602.15965
48. https://arxiv.org/html/2602.15965
49. https://people.cs.rutgers.edu/~santosh.nagarakatte/papers/flops-fmcad-2026.pdf
50. https://github.com/rutgers-apl/FLoPS
51. https://raw.githubusercontent.com/rutgers-apl/FLoPS/main/README.md
52. https://vibemathlab.com/guide/ai-and-mathematics-2026-year-in-review

Estate files read, not counted as web sources: `docs/PUBLICATIONS.md`,
`research/nightshift/MILESTONE-REPOS-INDEX.md`,
`research/nightshift/THE-EXACT-SUBSTRATE-THESIS.md`,
`research/nightshift/MATH-FRONTIER-DEEP-DIVE.md`,
`research/nightshift/MATH-FRONTIER-REVERSE-ACTUALIZATION.md`,
`breakthroughs/rnd/ns-lean-bridge/Cargo.toml`.
