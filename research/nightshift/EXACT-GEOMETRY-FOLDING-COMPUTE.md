# EXACT GEOMETRY × FOLDING COMPUTE — the deeper synthesis (2026-12-31)

**Lane:** M4-max synthesis. **Status:** tracked note. No crate built, no model trained, no
inference run, no git action taken (this file is untracked; nothing was committed or pushed).

**Reads.** `FLAGSHIP-REPRODUCIBLE-CIVILIZATION.md`, `ESTATE-SCOUT-SYNERGY-IDEATION.md`,
`MILESTONE-REPOS-INDEX.md`, `LAW-SEDIMENTATION-REDESIGN.md`, the eight organ READMEs
(interval-core 0.1.3, deterministic-transcendental 0.1.2, root-lattices 0.1.3, phi-lattice
0.6.4, honest-core 0.1.2, determinism-cert 0.1.2, constraint-vacuity-lint 0.1.0,
polyglot-conformance 0.1.1), and the two sibling lanes that landed this session:
`DNA-ANGULAR-GEOMETRY.md` (grok2) and `ALPHAFOLD-COMPUTE-GEOMETRY.md` (grok3), plus the
root note `THE-EXACT-SUBSTRATE-THESIS.md`.

**Labels.** `[verified-by-fetch]` a page or PDF read this session (URL in §11).
`[search-extract]` text returned inside a search result for that URL, not separately
fetched. `[sibling]` verified in a sibling lane's note, not re-checked here.
`[derived]` arithmetic done in this note from verified inputs, shown so it can be checked.
`[inferred]` reasoning, not tested. `[design]` a stipulated construction or
pre-registration. `[unverified]` not established. No number in this note is invented; where
a number is unavailable it says so.

**Two-number law.** Every rate prints its denominator; every mean prints its dispersion or
its sample size; every exclusion is named. §10 is the ledger for this note.

---

## 0. The thesis, and the sentence that can fail

**Thesis.** A biomolecular chain is a sequence of *rigid units* joined at *junctions*, and the
junctions — not the units — are where a structure predictor currently spends learned capacity
on geometry that is already determined. If the junction geometry is imposed exactly and
auditably, the learned head stops paying for it, the output stops containing a class of error
that is currently produced, softly penalized, and then repaired downstream, and the network's
capacity is available for the genuinely underdetermined residual (fold topology, long-range
contacts, basin choice).

**The sentence that can fail.** *At equal compute, an exact-junction hybrid predicts at least
as accurately as a soft-geometry baseline, and with strictly fewer geometric violations.*
Two independent claims hide inside it, and they must be pre-registered separately because they
have different priors:

| | claim | prior | what kills it |
|---|---|---|---|
| **A** | validity per FLOP: the exact substrate removes a class of error at no accuracy cost | high — it is a construction, and AlphaFold 2's own paper reports that repairing this class is accuracy-neutral `[verified-by-fetch]` | a hard junction constraint that costs accuracy on real, non-ideal geometry |
| **B** | understanding per FLOP: freeing the head's output manifold buys accuracy | low — the trunk dominates, and the accuracy-vs-compute curve is extremely front-loaded `[verified-by-fetch]` | equal-FLOP accuracy not better than baseline |

**The honest default is A, not B.** A negative on B is a deliverable, and it is the more
likely outcome. This note argues that the *strongest* form of the per-compute argument is not
"freeing lanes for the trunk" but something AlphaFold's authors already measured: the
geometric repair they perform is accuracy-neutral, so whatever the network spends to
*nearly* satisfy that geometry is, to first order, overhead. That is a claim about waste, not
about the trunk.

---

## 1. What the siblings established, and what this note adds

| Lane | Established (their labels) | What this note adds |
|---|---|---|
| grok2 (DNA) | torsion definitions (IUPAC/NAKB); three different "canonical" torsion tables (fiber, Svozil crystal clusters, 2026 circular means) that must not be merged; pucker bimodality with each preferred range <10% of the pseudorotation path; phosphate is a *distorted* tetrahedron (104.0°–119.6°, not 109.47°); base pairs carry ~10° propeller; a four-layer representation (rigid / basin / deviation / composition); the organ contracts and what each cannot carry | the **junction DOF count** for nucleic acids (≈7:1 Cartesian:torsion); the **suite rotamer library** as the strongest discreteness evidence (46 consensus conformers over 7 dihedrals; 42 in the 2003 precursor); the **ε–ζ anticorrelation law** (R² = 0.85, N = 2022) as a one-dimensional manifold inside a two-dimensional torsion plane, i.e. a quantization target with a measured residual; the protein-side discreteness numbers with denominators |
| grok3 (AlphaFold) | AF2 trunk shape (48 Evoformer blocks, c_m = 256, c_s = 384, N_cycle = 4, ≈+37.5% training time for approximate recycling); structure module (8 shared layers, black-hole init, IPA, torsion 2-vectors); loss weights and the three flat-bottom violation terms (τ = 12σ_lit; clash τ = 1.5 Å); AF3's opposite bet (Pairformer + all-atom diffusion, violation losses removed); the residual it is entitled to name; a falsification list | the **codimension arithmetic**: 6n frame DOF against 3n + 3 valid-chain DOF gives exactly **3 constraints per junction**, and those three are precisely the terms the violation loss penalizes (one bond length, two angles, peptide atoms only); **training-compute anchors** (128 TPU v3 cores, ≈10 M samples, ≈1 week + ≈4 days; OpenFold ≈50,000 A100-GPU-hours with ≈90% of final accuracy at ≈3% of it); the **accuracy-neutral-repair argument** as the load-bearing form of the thesis; the **vacuity classification** of the penalties; a concrete **pre-registered experiment** with arms, metrics, kills and blockers |
| root | the three-instance framing (DNA / AlphaFold / niche); the first-draft claim and its partial falsification | this note takes the falsification seriously and re-types the claim into A and B with separate kills, rather than restating the first draft |

Nothing below re-argues the siblings' verified points; it builds on them.

---

## 2. The geometry: rigid units, junctions, and discreteness with denominators

### 2.1 The units are rigid relative to a torsion, and distorted relative to a platonic ideal

The covalent units do not deform much, and they are not ideal:

- **Phosphate.** NAKB's valence table `[verified-by-fetch]`: P–O1P/O2P 1.485 Å (esd 0.017, N = 30),
  P–O3′ 1.607 Å (0.012, 13), P–O5′ 1.593 Å (0.010, 15); O1P–P–O2P 119.6° (1.5, 15),
  O3′–P–O5′ 104.0° (1.9, 13), O5′–P–O1P/O2P 110.7° (1.2, 16) large and 105.7° (0.9, 16) small,
  O3′–P–O1P/O2P 110.5° (1.1, 13) large and 105.2° (2.2, 13) small.
  The O–P–O angles span 104.0°–119.6° against a regular tetrahedron's 109.47°. The unit is
  rigid *relative to a torsion* and distorted *relative to an ideal*.
- **Sugar.** Furanose bond lengths are tabulated with esd and N (e.g. C1′–C2′ 1.528 Å
  (0.010, 80) ribose; 1.521 Å (0.014, 47) deoxyribose) `[verified-by-fetch]`. The ring's
  *shape* is the pucker, which is bimodal and traversable, not a fixed unit.
- **Base.** Planar in the ideal model; observed pairs carry propeller twist of order 10°
  (grok2, with N and dispersion).
- **Protein.** The backbone unit is the peptide plane; the side chain is a tree of rigid
  groups. AlphaFold 2 makes both exact by construction (§3.1).

### 2.2 The junction is where the free degrees of freedom live

The joints are the torsions. For a nucleotide: six backbone torsions (α β γ δ ε ζ) plus the
glycosidic χ, with δ and ν3 rotating about the same bond so pucker and backbone are coupled
(grok2, `[verified-by-fetch]` there). For a residue: φ, ψ, ω plus χ1–χ4.

**The structural point this note adds: the junction is also where the *known* quantities
live.** Every bond length and every bond angle at a junction is a fixed number from a table;
the torsions are the free coordinates. A predictor that emits Cartesian coordinates (or free
rigid frames) must spend output capacity re-encoding the table; a predictor that emits
torsions does not.

### 2.3 Discreteness is real, and it is a library with a coverage denominator

The strongest form of the "snap" claim is not that torsions cluster — it is that **someone
has already catalogued the clusters, with a coverage figure**:

| Library | Coverage (their numbers) | Denominator and exclusions |
|---|---|---|
| Penultimate rotamer library (Lovell et al. 2000) | 153 rotamers cover **94.5%** of examples; per-type 81–99% rotameric `[search-extract]` | movable side chains in the highest-quality protein data; residues with B ≥ 40 or van der Waals overlap ≥ 0.4 Å removed, Asn/Gln/His flips corrected |
| MolProbity rotamer criteria (2018) | 98% of reference rotamers in *favored*, 0.3% in *outlier* `[verified-by-fetch]` | reference data from "the million quality-filtered residues in a new reference dataset" `[verified-by-fetch]`; the standard Top8000 is filtered at 70% homology and holds 7,957 protein chains `[search-extract]` |
| MolProbity Ramachandran criteria (2018) | 98% of reference datapoints in *favored*, 0.5% (1 in 2000) in *outlier* `[verified-by-fetch]` | same reference set; six residue classes (general, Gly, Pro, pre-Pro, Ile/Val) |
| RNA backbone suite conformers (Richardson et al. 2008) | **46** discrete consensus conformers over the seven suite dihedrals (δ ε ζ α β γ δ) `[search-extract]` | quality-filtered suites; 3,811 suite datapoints in 7D dihedral space after resolution, B-factor and all-atom clash filtering |
| RNA backbone rotamers (Murray et al. 2003) | **42** conformers; 146 candidate suites not ruled out by large steric clashes `[search-extract]` | their filtered RNA database |
| DNA dinucleotide clusters (Svozil et al. 2008) | **>120** clusters over 7,739 dinucleotides from 447 crystal structures; **28** of them in naked DNA `[verified-by-fetch]` | DNA-only crystal structures from the NDB at a stated resolution cut; cluster membership in one 2008 compilation, *not* a solution population frequency |

Two cautions that survive into §9: these are **coverage of quality-filtered observed data**,
not a physical law, and the 2026 nucleic-acid valence standards moved from single-target
outlier cuts to Preferred / Allowed / Of Concern intervals because many valence distributions
are non-Gaussian or multimodal `[verified-by-fetch]` (NAKB). A snap is only as good as its
library's coverage *and* its named table.

### 2.4 The BI→BII transition is a one-dimensional law, not a two-dimensional freedom

Svozil et al. report that within the B form, ε and ζ are linearly anticorrelated:
**ε = −0.73 ζ + 367°, R² = 0.85, N = 2022**, valid between the BI and BII limits
`[verified-by-fetch]`. Cluster means: BI ε ≈ 184°, ζ ≈ 262°; BII ε ≈ 245°, ζ ≈ 172°
(grok2's table, `[sibling]`). So a nominally two-dimensional torsion plane carries a
one-dimensional manifold, and a quantization to a small codebook along that line has a
*measured* residual (1 − R² = 0.15 of the variance). That is the shape of thing a
nearest-point snap with a deviation certificate is built for.

### 2.5 The snap has a tolerance, not a point

Watson–Crick pairing is a geometry with a tolerance. Ideal planar models give donor–acceptor
distances of 2.87/3.00/3.00 Å (C·G, three bonds) and 2.96/3.05 Å (T·A, two bonds) (grok2,
`[sibling]`); an analysis of 469 G·C and 224 A·T pairs in 11 A-, 54 B- and 12 Z-DNA crystal
structures reports that the most frequent H-bond length conforms to the canonical value while
the distributions are "unexpectedly wide" `[search-extract]`. Crystal surveys also give
experimental G·C H-bond distances of 2.91 / 2.95 / 2.86 Å `[search-extract]`.

**So the "snap" is: a discrete basin, a named centroid table, and a deviation that must sit
inside a declared half-width.** That is exactly the shape grok2's four-layer representation
already proposes; this note's contribution is to connect it to the compute argument, which
needs the *junction*, not the basin, as the load-bearing object.

---

## 3. What AlphaFold already makes exact — the thesis narrows, then sharpens

### 3.1 AlphaFold 2: bond lengths and angles are already exact by construction

From the AF2 supplementary, verbatim `[verified-by-fetch]`:

> "To obtain all atom coordinates, we parameterize each residue by torsion angles. I.e., the
> torsion angles are the only degrees of freedom, while all bond angles and bond lengths are
> fully rigid."

> "The Structure Module predicts backbone frames T_i and torsion angles α_i. The atom
> coordinates are then constructed by applying the torsion angles to the corresponding amino
> acid structure with idealized bond angles and bond lengths."

> "We define a rigid group for every of the 3 backbone and 4 side chain torsion angles
> ω, φ, ψ, χ1, χ2, χ3, χ4, though with our construction of the backbone frames, no heavy
> atoms positions depend on the torsion angles ω or φ."

The released implementation agrees. OpenFold's `residue_constants.py` stores per-residue
`rigid_group_atom_positions` (ideal literature coordinates with a group index), and
`feats.py` builds atoms with `frames_and_literature_positions_to_atom14_pos` — i.e. apply
the *literature* positions inside each group's frame `[verified-by-fetch]`. Note also that
the carbonyl O sits in the ψ group, not the backbone group.

**Consequence, and it is the most important sentence in this note:** the first-draft claim
"AlphaFold wastes compute re-learning bond geometry" is **false for intra-residue geometry**.
AF2 already imposes it exactly. What AF2 does *not* impose by construction is the
**inter-residue junction**, and AF2 says so:

> "Satisfaction of the peptide bond geometry is encouraged during fine-tuning by a violation
> loss term. Exact enforcement of peptide bond geometry is only achieved in the
> post-prediction relaxation of the structure by gradient descent in the Amber force field.
> Empirically, this final relaxation does not improve the accuracy of the model as measured by
> the global distance test (GDT) or lDDT-Cα but does remove distracting stereochemical
> violations without the loss of accuracy." `[verified-by-fetch]`

### 3.2 AlphaFold 3 made the opposite bet, and the failure modes are measured

AF3 replaces the frame + torsion structure module with an all-atom diffusion module and
**removes the stereochemical losses**:

> "The multiscale nature of the diffusion process (low noise levels induce the network to
> improve local structure) also enable us to eliminate stereochemical losses and most special
> handling of bonding patterns in the network" `[verified-by-fetch]`

> "the denoising task at small noise emphasizes understanding very local stereochemistry and
> the denoising task at high noise emphasizes the large-scale structure of the system"
> `[verified-by-fetch]`

> "Similarly AF2 required carefully tuned stereochemical violation penalties during training to
> enforce chemical plausibility of the resulting structures." `[verified-by-fetch]`

The measured consequences, from the same paper `[verified-by-fetch]`:

- chirality violations persist "despite the model receiving reference structures with correct
  chirality as input features"; a ranking penalty was added and "we still observe a chirality
  violation rate of **4.4%** in the benchmark" (PoseBusters). *The sentence does not print the
  numerator or the number of benchmark structures; this note does not invent them.*
- clashes persist; "Almost all remaining clashes occur for protein–nucleic complexes with
  both greater than 100 nucleotides and greater than 2,000 residues in total."

And the sentence that cuts both ways:

> "We had observed in AF2 that removing most of the complexity of the structure module had
> only a modest effect on the prediction accuracy" `[verified-by-fetch]`

Read one way, this supports the thesis: the geometry machinery was not carrying accuracy, so
replacing it with an exact substrate should be cheap. Read the other way, it says the
geometry representation was not buying accuracy either — the accuracy lives in the trunk.
**Both readings are recorded; §4.5 decides between them.**

### 3.3 The three constraints per junction, counted `[derived]`

Let a chain have *n* residues with fixed bond lengths and bond angles.

- AF2's frame output is one rigid transform per residue: **6n** numbers.
- The valid chain manifold has 6 global DOF plus 3 torsions per junction (φ, ψ, ω), over
  *n* − 1 junctions: **6 + 3(n − 1) = 3n + 3**.
- Codimension = 6n − (3n + 3) = **3(n − 1)** — exactly **three constraints per junction**.
- Fraction of the frame output DOF that encodes an exactly-known constraint:
  3(n − 1) / 6n → **1/2** as n grows. For n = 300: 897 / 1800 = **49.8%**.
- If ω is pinned trans — MolProbity defines a *cis* peptide as ω within ±30° and a trans one
  as ω > +150° or < −150°, calls twisted peptides (>30° from planar) "even rarer than
  non-proline cis" and says they "should virtually always be considered modeling errors"
  `[verified-by-fetch]` — the valid manifold is 6 + 2(n − 1) and the codimension is
  **4(n − 1)**: 1196 / 1800 = **66.4%** at n = 300.

**Those three constraints are exactly the terms the violation loss penalizes.** The loss is
reported as three flat-bottom terms — bond length on inter-residue C–N, bond angle on the
cosine of the peptide angles (CA–C–N and C–N–CA), and clash — with τ = 12σ_lit and a clash
tolerance of 1.5 Å (grok3 `[sibling]`; the equation-level detail is `[search-extract]`,
consistent with the supplementary text I read). An independent 2026 methods paper states
that for bond-angle and bond-distance violations "only the peptide atoms are used"
`[search-extract]`, and a third-party AF2 reimplementation states the same scope
`[search-extract]`.

So the accounting closes: **AF2's soft-geometry burden is exactly three known numbers per
residue, and they are the inter-residue junction.** Nothing else in the backbone is soft.
(The predicted ω and φ are two further numbers per residue that move no heavy atom; they still
enter FAPE as alignment frames `[verified-by-fetch]`, so they are not pure waste.)

### 3.4 The same count for a nucleic acid `[derived]`

- Heavy atoms per DNA nucleotide: 11 in the backbone + sugar (P, OP1, OP2, O5′, C5′, C4′,
  O4′, C3′, O3′, C2′, C1′) plus the base (A 10, G 11, C 8, T 9) → 19–22, mean **20.5** →
  **61.5** Cartesian DOF per nucleotide.
- Exact parameterization: six backbone torsions + χ + the sugar-ring flexibility not already
  carried by δ (the ring has five endocyclic torsions; pseudorotation is two DOF, phase and
  amplitude) → **≈9** internal DOF.
- Ratio **≈61.5 / 9 ≈ 7:1**. The assumption to check is how the ring is parameterized; the
  ratio is between 6:1 and 8:1 under any reasonable convention.

This is the number that matters for AF3, which denoises *raw atom coordinates* for DNA and
RNA. On a nucleic acid, the all-atom head is carrying roughly seven times the coordinates the
chemistry actually leaves free — and the paper's own residual failures are concentrated in
protein–nucleic complexes (§3.2).

---

## 4. The per-compute argument, made as quantitative as the sources allow

### 4.1 What can be counted

| Quantity | Value | Basis |
|---|---|---|
| AF2 frame output DOF per chain | 6n | one rigid transform per residue `[verified-by-fetch]` |
| valid-chain DOF | 3n + 3 | 6 global + 3 torsions per junction `[derived]` |
| constraints per junction | **3** (4 with ω pinned trans) | `[derived]` |
| share of frame DOF encoding known constraints | **49.8%** at n = 300 (66.4% with trans-ω) | `[derived]` |
| DNA Cartesian : torsion DOF | **≈7 : 1** | `[derived]`, §3.4 |
| AF2 parameters | ≈93 million | OpenFold `[verified-by-fetch]` |
| AF2 training | 128 TPU v3 cores, batch 1/core, ≈10 M samples, ≈1 week + ≈4 days fine-tuning | AF2 Methods `[verified-by-fetch]` |
| OpenFold training | ≈50,000 GPU-hours total (44-A100 cluster `[search-extract]`) | OpenFold `[verified-by-fetch]` |
| OpenFold accuracy-vs-compute | ≈90% of final accuracy at ≈1,500 GPU-hours (≈3% of training); ≈95% at ≈2,500 | OpenFold `[verified-by-fetch]` |

### 4.2 What cannot be measured, stated plainly

**No source I read partitions AlphaFold's FLOPs into "determined geometry" and "residual".**
grok3 reached the same conclusion independently. Any sentence of the form "X% of AlphaFold
compute is spent on known geometry" would be invented. What *can* be bounded is the
output-space share (§4.1) and the repair channel (§4.3). The honest answer to the user's
question — "what fraction of AlphaFold compute is spent on determined geometry" — is:
**unknown, with a structural upper bound of about half the structure head's output DOF, and a
repair stage that is measured to be accuracy-neutral.**

### 4.3 Three cost channels, each with a verified anchor

1. **Output-manifold burden.** ≈50% (66% with trans-ω) of the frame DOF encode three known
   numbers per residue (§3.3); ≈7:1 for a nucleic acid under all-atom diffusion (§3.4).
2. **Gradient and tuning burden.** The violation loss is fine-tune-only, and using it early
   costs accuracy: "Using the violation losses early in training causes a small drop in final
   accuracy since the model overly optimizes for the avoidance of clashes" `[verified-by-fetch]`.
   The weights were "hand-selected and only lightly-tuned" `[verified-by-fetch]`. AF3
   describes AF2 as having "required carefully tuned stereochemical violation penalties"
   `[verified-by-fetch]`. This is real engineering cost, and it is not FLOPs.
3. **Post-hoc repair burden.** Amber relaxation (AMBER99SB, harmonic restraints at
   10 kcal/mol Å², iterated until all violations are resolved) `[verified-by-fetch]` costs
   "several seconds" per structure `[verified-by-fetch]` (PMC11393680) and, by AF2's own
   measurement, does not improve GDT or lDDT-Cα `[verified-by-fetch]`.

### 4.4 The strongest form of the argument: the repair is accuracy-neutral, so the spend is overhead

This is the argument I would defend in front of a skeptic, and it uses AlphaFold's own
measurement rather than mine:

1. AF2 produces junction violations; a soft loss reduces them; Amber removes the remainder.
2. AF2's authors measured that removing them changes neither GDT nor lDDT-Cα.
3. Therefore the *accuracy* of the prediction is insensitive to this class of error.
4. Therefore whatever the head spends to make the junction *nearly* right buys no accuracy —
   it buys the right to skip a repair step that is cheap and accuracy-neutral anyway.
5. Therefore an exact junction is a strict improvement in *validity per FLOP* and an
   *unproven* improvement in accuracy per FLOP.

A third-party confirmation that the soft penalty is not sufficient on its own: "Despite the
addition of the violation loss, AF2 predictions have significant stereochemical violations"
`[verified-by-fetch]` (PMC11393680). The same paper supplies a *precedent for the exact
parameterization*: it minimizes energy "in internal coordinate space (bond lengths and angles
are fixed to their optimal values in the targeted forcefield)", optimizing "bond and
torsional angles rather than their atomic coordinates" `[verified-by-fetch]`.

### 4.5 The counter-anchor: the accuracy curve is front-loaded

OpenFold: ≈90% of final accuracy at ≈3% of training compute, ≈95% at ≈5%
`[verified-by-fetch]`. If accuracy saturates that early, the binding constraint on the
remaining accuracy is unlikely to be raw FLOPs in the head — so "freeing lanes for the trunk"
may free lanes that the trunk does not need.

**But read the same sentence again.** OpenFold also writes that "the extended second phase of
training does play an important role in learning more detailed physical interactions"
`[verified-by-fetch]`. The expensive tail is where *physical detail* is learned. Whether
"detailed physical interactions" means local geometry, side-chain packing, or contact
specificity is **not resolved by that sentence**, and this note does not resolve it either —
but it is the single most informative place to look, because if the tail is largely
local-geometry refinement, the exact substrate attacks the expensive phase rather than the
cheap one. **That is a measurement, not an argument** (§8, E0).

### 4.6 The re-typed claim

- **Claim A (defended).** Exact junction geometry removes a class of error that is currently
  produced, softly penalized and repaired downstream at zero accuracy cost; violations go to
  zero by construction; the certificate makes the remaining uncertainty auditable.
- **Claim B (conceded as unproven, and pre-registered to fail).** The freed capacity converts
  into accuracy. The prior is low, and the kill in §8 fires on it.

The flagship framing survives re-typing: what the estate adds is not a faster fold but a
**verifiable** fold — an integer-substrate prediction whose determined and learned parts are
named, bounded, and replayable on a second device.

---

## 5. Vacuity: which of AlphaFold's geometric constraints are real

`constraint-vacuity-lint` 0.1.0 classifies five ways a rule does nothing (D1 no named failure
mode, D2 a right derived from its own subject, D3 negation of an undefined predicate, D4 a
demand that a right be used, D5 forbidding what the type already forbids) and requires a
**witness** — an input that breaks the rule `[verified-by-fetch]` of the README. Applied to
AF2's geometric penalties `[derived, from §3.1 and the loss scope]`:

| Rule | Class | Why |
|---|---|---|
| an intra-residue bond-length or bond-angle penalty | **D5** | the rigid-group construction already fixes those values; the penalty cannot fire. A wider scope for the loss would be decoration |
| the bond-length / bond-angle terms restricted to peptide atoms | **not vacuous** | those are the three numbers per junction that the frames leave free — the loss is scoped exactly to what can actually be violated |
| a flat bottom at τ = 12σ_lit | **partly vacuous** | inside the band the penalty is exactly zero; it forbids nothing there. It is only as real as the structures it does reject |
| the clash term at τ = 1.5 Å | **partly vacuous** | penetrations up to 1.5 Å are free |
| "the prediction is physically plausible" | **D1** | no named failure mode, no witness |
| AF3's removal of the violation losses | **the constraint became nothing** | and the failure moved from "penalized" to "measured": 4.4% chirality violations on PoseBusters (denominator not printed in the fetched sentence), clashes concentrated in large protein–nucleic complexes `[verified-by-fetch]` |

The lint's operational use here: **every geometric rule in an exact substrate must ship with a
witness structure that breaks it.** A rule that cannot be broken is refused. That is what
makes "the determined part is guaranteed" a certificate rather than an adjective.

---

## 6. The organ map: which crate supplies which part, and what it cannot do

### 6.1 The map

| Substrate job | Organ (version read) | What it supplies | What it cannot do (README contract) |
|---|---|---|---|
| a declared interval for a bond length, angle, or torsion deviation | **interval-core** 0.1.3 | checked `i128` interval arithmetic, outward rounding, typed errors, empty/entire first-class; bit-identical on any two's-complement `i128` target | endpoints are **integers**: a scale must be chosen first (millidegrees, picometres, Q-format), results finer than 1.0 are quantized, and a wrapping circular interval needs an explicit unwrap. Its own ledger: 0 containment violations over 1,949 conformance ops compared with an exact-rational image, beside 21/2,634 skipped `[verified-by-fetch]` |
| a reproducible rotation for a torsion | **deterministic-transcendental** 0.1.2 | pinned Q64.64 `sin`/`cos`/`exp`/`ln`/`pow` with interval hulls; sin/cos absolute error ≤ 2⁻⁵⁷, interval width ≤ 2⁻⁵⁶; exact rational Pythagorean rotations (3-4-5, 5-12-13, 8-15-17, 7-24-25, 20-21-29, 9-40-41) with norm² preserved as an integer identity | every transcendental is an **approximation**: determinism and enclosure, not exactness. **No exact non-axis dyadic rotation exists**, so an arbitrary torsion cannot be an exact binary rotation. Cross-arch runtime is marked unverified in its own README `[verified-by-fetch]` |
| snap to the nearest allowed state with a bound on the deviation | **root-lattices** 0.1.3 | nearest point in Aₙ / Dₙ / E8 with a CVP certificate that re-checks membership, distance, distance ≤ covering radius, and local optimality against root neighbours | the lattice is a **Euclidean root lattice**; torsion space is a torus and a rotamer/suite library is a finite codebook, not E8. f64 with a 1e-9 tolerance in the checks; `contains_exact` / `contains_exact_half` are the tolerance-free tests; ≥2⁵³ fails closed `[verified-by-fetch]`. What transfers is the **certificate shape**, not the lattice |
| an aperiodic index set for a library with no period | **phi-lattice** 0.6.4 | sparse tensor fields on A₄ / Z⁵ cut-and-project tilings; `PhiInt` exact arithmetic in ℤ[φ]; closed pentagon window (boundary inside, 1e-12 relative) | it is **not** a rotamer library and it is not a snap. Its honest role here is thin: an index set for motif data with no periodic structure, and one algebraic fact — cos 36° = φ/2, which makes the *1953 fiber* twist exactly representable in ℤ[φ] and says nothing about the solution repeat. grok2 reached the same verdict `[sibling]` |
| the typed certificate, the refusal vocabulary, the chain | **honest-core** 0.1.2 | `Cert` (kind, unit, exact rational bound, no `+` without a named `Rule`), four-way `Verdict` (accept / refuse / inconclusive / could-not-look), `Provenance` (DRAWN / SIMULATED / SHADOWED / REAL), domain-separated SHA-256 chain with a verifier that trusts only the anchor and names the first bad record | it decides nothing about chemistry. Its value here is that a geometry verdict is *typed*, and that a relaxed structure is `SIMULATED` while an experimental model is `REAL` `[verified-by-fetch]` |
| "this fold replays on another device" | **determinism-cert** 0.1.2 | claim-classed certificates (`bitwise` / `ulp` / `abs`) in an in-toto Statement v1 + DSSE envelope; the verifier **re-derives** the verdict and never trusts the stored one; FAIL verdicts are certifiable results | floats and integers beyond 2⁵³−1 are refused in re-derived numeric fields; `abs` re-derivation is exact only for f16 and integer dtypes; no signature verification in the Rust crate `[verified-by-fetch]`. A float relaxation step is at best `bounded-agreement`, never `bitwise` |
| "this constraint actually forbids something" | **constraint-vacuity-lint** 0.1.0 | D1–D5 detection with a witness, or the reason no witness can be built; `declared_unreachable` keeps a declared defence visible instead of hiding it | it reads a rule set, not a protein. Encoding Ångström predicates in its `CVL1` form is unbuilt `[verified-by-fetch]` |
| "the same subject, two implementations" | **polyglot-conformance** 0.1.1 | canonical integer-only encoding, domain-separated SHA-256 state hash, a golden corpus other languages must reproduce byte-for-byte; a float that would be silently rounded is **refused** | it decides nothing about what belongs in a state, and it does not hash an event chain `[verified-by-fetch]`. Its integer-only rule is what forces the substrate's scale choices to be explicit |

### 6.2 The organ that does not exist

**No estate organ rebuilds coordinates from torsions plus an ideal-geometry table.** Every
crate above supplies a *piece* of the substrate (enclose, rotate, snap, certify, refuse,
identify) and none supplies the kinematic chain. Nor does any organ hold the *data*: the
valence tables (NAKB 1996 / 2026), the basin centroids (Svozil, Richardson, MolProbity), and
the rotamer libraries are measurements with named sources, not mathematics. A minimal exact
substrate is therefore two small new pieces `[design]`:

1. a **chemical table crate** — lengths, angles, chirality signs, clash radii, basin centroids,
   each row carrying its source, its N, its dispersion, and an integer scale;
2. a **torsion-chain crate** — torsions + table → coordinates, built on the pinned rotation
   path with an interval hull that travels with every coordinate.

Both are well-specified and small. Neither is built. Nothing in this note depends on them
existing, but the experiment in §8 does.

---

## 7. Sedimentation: motifs that become templates

**The move.** A fold motif recognized across many sequences (high recognition density)
sediments into a reusable *exact template* — a basin-label sequence plus junction geometry
plus a contact pattern, with a certificate — and the predictor stops spending capacity on it.
The precedent is mundane and real: Pfam domains are exactly this, sequence families
recognized across many sequences and reused. The reproducible-civilization pattern applied to
structural biology is: recognition density gates compression; the template is the sediment.

**What the estate has actually measured about sedimentation**, and it is not encouraging:

- `niche-lineage` (prototype, gated): 1 seed does not sediment; 5 seeds in 3 niches do.
  14/14 tests. That is the gate this idea wants to reuse `[verified-by-fetch]` of
  `MILESTONE-REPOS-INDEX.md`.
- `LAW-SEDIMENTATION-REDESIGN.md` is the sharpest warning, and it is a *design* result, not
  a metaphor: conflict recurrence is **necessary but not sufficient** for sedimentation of
  distinct rules; sedimentation needs the medium to **trend**; and "**a well-tuned law stops
  sedimenting**" — a law so successful that the conflict that generates law cannot recur.
  Under a declining medium, sedimentation is nearly certain in 200/200 scratch seeds, and the
  note says plainly that this is a fact about the stipulation, not about the constitution
  `[verified-by-fetch]`.
- The recognition signal itself is not yet demonstrated: the dianoia–rooms bridge was
  **NOT-SUPPORTED at n = 16** (K1 10/16 = 0.625 against a ≤0.60 bar), and the perspect probe
  was an honest negative (every arm picked slot 2, 10/10) `[verified-by-fetch]` of the index.

**The uncomfortable mapping.** An exact template that is *too good* stops generating new
templates: it removes the mismatch that made the motif recognizable as a distinct object in
the first place. If the sedimentation observable is driven by the designer's schedule (the C2
control in the law note) rather than by the domain, "motifs sediment into templates" is
bookkeeping. So the structural-biology version must pre-register: the gate (how many distinct
sequences/contexts must recognize a motif before it becomes a template), the control (a
stationary recognition rate must *not* sediment), and the honest alternative (if a
well-tuned template stops sedimenting, the metaphor is wrong and the field's word should be
"templates are repeatedly re-made").

**Where this could pay off even if sedimentation fails.** A template is also a *certificate
shortcut*: a recognized motif can be emitted as an exact-by-construction object with a named
source, which is a validity win (Claim A) independent of any compute win (Claim B).

---

## 8. Pre-registered experiment: E-EXACT-1 (with an E0 audit probe)

Filed as a design. Nothing here has been run; no number below is a result. Written so the
first number cannot be chosen after the fact.

### E0 — the cheap audit probe (no training)

**Question.** How much of AlphaFold's output is spent on junction violations, and what does
the repair cost?

**Procedure.** Take AF2/OpenFold predictions **before** Amber relaxation. For every junction,
record |C_i − N_{i+1}| and the two angles (CA_i–C_i–N_{i+1}, C_i–N_{i+1}–CA_{i+1}) against
literature values; record the coordinate shift caused by relaxation (RMSD pre→post) and
lDDT-Cα before and after.

**Two-number outputs.** violations per 10⁴ junctions, beside junctions examined; exclusion
fraction (unresolved atoms, chain breaks, non-standard residues) named; relaxation RMSD with
its distribution.

**Kill.** If >99% of junctions already sit inside the 12σ band before relaxation, the
"soft geometry is measurably violated" premise is weak *for proteins*, and the thesis must
retreat to nucleic acids, where AF3's chirality and clash numbers are the evidence.

**Blocker.** This needs pre-relaxation coordinates. I did **not** verify what the AlphaFold
Protein Structure Database distributes `[unverified]`; if it ships relaxed models only, E0
requires a local inference run with relaxation disabled.

### E1 — equal-compute hybrid vs soft baseline

**Task.** Reconstruct backbone + side chains for a fixed held-out set of chains (proposal:
200 chains, 50–300 residues) from coarse inputs derived from the true structure (sequence +
a subsampled distogram + a declared subset of contacts). No MSA pipeline; the point is to
isolate the *head*, not the trunk.

**Arms** (identical trunk, identical data, identical FLOP budget, ≥3 seeds each):

| Arm | Output parameterization | Loss |
|---|---|---|
| **A — soft baseline** | free frames (6 DOF/residue) + torsion 2-vectors, mirroring AF2 | FAPE-like + the three flat-bottom violation terms (bond length, bond angle on peptide atoms, clash) |
| **B — exact junction** | torsions only (φ, ψ, ω, χ) + 6 global; coordinates rebuilt by an exact chain builder from an ideal-geometry table | FAPE-like on the rebuilt coordinates; **no** junction violation terms, because the junction cannot be violated |
| **C — B + basin snap** | B, plus snapping χ and (for nucleic acids) the suite torsions to a named codebook with a CVP-style deviation certificate | as B, plus the certificate is recorded |
| **B⁻ — negative control** | B with a **shuffled** ideal-geometry table | as B |

**Metrics, each with its denominator.** (i) lDDT-Cα and all-atom lDDT at matched training
FLOPs; (ii) junction violations per 10⁴ junctions; (iii) rotamer recovery within 40° — AF2's
own definition of a correct rotamer `[verified-by-fetch]`; (iv) for a nucleic-acid extension,
suite/basin recovery against the Richardson and Svozil codebooks.

**Kills (pre-registered, never re-tuned).**

- **K1 (validity, Claim A).** If B's accuracy is worse than A's by more than the margin, the
  exact junction *costs* accuracy and Claim A fails. Margin: paired bootstrap over chains, 95%
  CI on the lDDT-Cα difference must exclude −1.0 point.
- **K2 (understanding, Claim B).** If B is not better than A at equal FLOPs by the same
  margin, Claim B fails and the thesis is re-typed to A only. **This is the kill the question
  asks for, and the note expects it to fire.**
- **K3 (attribution / D5 in experimental form).** If B⁻ matches B, the substrate is
  decorative: the geometry table is not load-bearing and the "exactness" claim is vacuous.
- **K4 (exactness vs discretization).** If C beats B, the gain is from **discretization**, not
  from exactness — a different and also publishable result.
- **K5 (vacuity of the hard constraint).** If the exact junction must be widened to an
  interval as wide as the soft tolerance (12σ_lit) to avoid K1, then the substrate forbids
  nothing the baseline did not already forbid, and A collapses into the baseline.

**Feasibility.** One RTX 4050 Laptop (sm_89, WSL2) — the machine this repo's GPU work runs on.
A small model (1–5 M parameters) on 200 chains is hours-to-days. **AF2-scale is out of reach
here:** OpenFold's reproduction is ≈50,000 A100-GPU-hours `[verified-by-fetch]`. So E1 is a
*proxy for the head*, and a positive result does **not** transfer to AF2 scale without a
further run. That limitation is part of the pre-registration, not a caveat added later.

**Blockers.** (1) no torsion-chain crate exists (§6.2); (2) no chemical-table crate exists;
(3) E0's data dependency above.

### E2 — sedimentation gate (only after E1)

Pre-register: a motif recognized in <5 distinct sequence contexts must **not** become a
template; ≥5 in ≥3 contexts must; a **stationary** recognition rate must not sediment (the C2
control from `LAW-SEDIMENTATION-REDESIGN.md`); and if a well-tuned template stops
generating new templates, the report must say "templates are repeatedly re-made" rather than
"motifs sediment".

---

## 9. Where this thesis could be wrong

Each item names the measurement that would decide it.

1. **The trunk is the whole game, and the head is a rounding error.** AF3's *supplementary*
   says the diffusion module is "considerably cheaper than the model trunk" `[sibling]`, and
   the article says removing most of AF2's structure-module complexity had "only a modest
   effect" `[verified-by-fetch]`. If so, an
   exact substrate improves validity and auditability and nothing else. *Decided by K2.*
2. **AlphaFold's violation loss already handles this.** It is scoped exactly to the three
   free numbers per junction, it is fine-tune-only, and Amber finishes the job at zero
   accuracy cost. The gain may be *entirely* the removal of a repair step that costs seconds.
   *Decided by E0 and K1.*
3. **The hard part is not local geometry.** Long-range contacts, MSA evidence, and fold
   topology are what the trunk is for. Freeing head capacity does not touch them. *Decided by
   K2, and by a contact-ablated trunk control (grok3's falsification item).*
4. **Real geometry is not ideal, and an exact substrate becomes a false constraint.** The
   phosphate is a distorted tetrahedron whose angles move with α/ζ conformation (grok2
   `[sibling]`; a 2016 CSD clustering study exists `[search-extract]`); the 2026 nucleic-acid
   standards replaced single-target cuts with graded intervals because valence distributions
   are non-Gaussian or multimodal `[verified-by-fetch]`. Cis peptides and twisted peptides
   are real and rare `[verified-by-fetch]`. *Decided by K1 and K5: the substrate must be
   interval-valued and conformation-dependent, not a single ideal value.*
5. **Generality is the price.** AF3 removed the torsion parameterization and the violation
   losses precisely to "handle the full complexity of general ligands" and arbitrary chemical
   components `[verified-by-fetch]`. An exact substrate trades generality for exactness, and
   for modified residues, ligands and non-canonical bases that trade may be a net loss.
6. **Compute may not be the binding constraint at all.** ≈90% of final accuracy at ≈3% of
   training compute `[verified-by-fetch]` suggests the remaining accuracy is data- or
   objective-limited, not FLOP-limited. *Decided by the shape of the accuracy-vs-compute
   curve for arm B, not by a single endpoint.*
7. **The snap libraries are incomplete and their denominators are filtered data.** 153
   rotamers cover 94.5% of *quality-filtered* movable side chains `[search-extract]`; 46 RNA
   suites; >120 DNA clusters of which only 28 appear in naked DNA `[verified-by-fetch]`. A
   snap with a proven deviation bound is only as good as the codebook's coverage, and
   "proven" refers to the deviation, not to the membership being physically right.
8. **The estate organs do not obviously reach this problem.** interval-core's integer
   endpoints need a declared scale; deterministic-transcendental's rotations are
   approximations and its cross-arch claim is unverified in its own README; root-lattices is a
   Euclidean root lattice applied to a torus; phi-lattice is not a rotamer library
   (`[verified-by-fetch]` for all four contracts). The mapping is a *composition*, and every
   composition is a place where a claim quietly grows.
9. **The sedimentation half inherits the estate's own negatives.** Recognition density is not
   yet a demonstrated signal (bridge NOT-SUPPORTED at n = 16; perspect probe negative), and
   the law note's sharpest result is that a well-tuned rule stops sedimenting
   `[verified-by-fetch]`. The structural-biology analogy may be bookkeeping.
10. **"Understanding per compute" is a proxy.** Accuracy-per-FLOP measures agreement with a
    reference structure, not understanding. This note uses it because it is the only
    measurable thing in the room, and says so.

---

## 10. Two-number ledger for this note

| Claim | The two numbers | Exclusions / caveats |
|---|---|---|
| AF2 intra-residue geometry is exact by construction | "torsion angles are the only degrees of freedom" beside "all bond angles and bond lengths are fully rigid" | supplementary §1.8; idealized *literature* coordinates |
| constraints per junction | 3 per junction beside 6n frame DOF | ω free; 4 per junction if ω is pinned trans |
| share of frame DOF encoding known constraints | 897 / 1800 = 49.8% at n = 300 beside 1196 / 1800 = 66.4% with trans-ω | `[derived]`; assumes rigid frames and ideal intra-residue geometry |
| DNA Cartesian : torsion DOF | ≈61.5 beside ≈9 per nucleotide (≈7:1) | ring parameterization convention; ratio 6:1–8:1 |
| rotamer library coverage | 94.5% beside 153 rotamers | movable side chains in highest-quality data; B ≥ 40 and vdW overlap ≥ 0.4 Å removed, flips corrected `[search-extract]` |
| Ramachandran criteria | 98% favored beside 0.5% (1 in 2000) outlier | reference set of about a million quality-filtered residues `[verified-by-fetch]`; Top8000 at 70% homology holds 7,957 chains `[search-extract]` |
| RNA suite library | 46 consensus conformers beside 3,811 filtered suite datapoints | resolution, B-factor and all-atom clash filtering `[search-extract]` |
| DNA clusters | >120 clusters beside 7,739 dinucleotides from 447 structures; 28 clusters in naked DNA | DNA-only NDB crystal structures at a stated resolution cut; cluster membership, not solution frequency `[verified-by-fetch]` |
| BI→BII law | ε = −0.73ζ + 367°, R² = 0.85 beside N = 2022 | valid within BI/BII limits only `[verified-by-fetch]` |
| phosphate geometry | O–P–O 104.0°–119.6° beside 109.47° ideal; P–O 1.485–1.607 Å with esd 0.010–0.017 and N = 13–30 | NAKB 1996 lineage table `[verified-by-fetch]` |
| AF2 training compute | 128 TPU v3 cores beside ≈10 M samples, ≈1 week + ≈4 days | batch 1 per core `[verified-by-fetch]` |
| OpenFold training compute | ≈50,000 GPU-hours total beside ≈1,500 GPU-hours (≈3%) for ≈90% of final accuracy | `[verified-by-fetch]`; the 44-A100 cluster and the abridged schedule are `[search-extract]` |
| AF2 parameters | ≈93 million beside "very large intermediate activations" | OpenFold's characterization `[verified-by-fetch]` |
| AF3 chirality violations | 4.4% beside **denominator not printed in the fetched sentence** | PoseBusters benchmark; this note does not invent the numerator `[verified-by-fetch]` |
| repair cost | Amber relaxation removes violations beside no change in GDT or lDDT-Cα | AF2's own measurement; "several seconds" per structure from PMC11393680 `[verified-by-fetch]` |
| fraction of AlphaFold compute spent on determined geometry | **unknown** beside a structural bound of ≈50% of the head's output DOF | no source partitions FLOPs; any percentage would be invented |

---

## 11. Sources

**Read this session `[verified-by-fetch]`**
- Jumper et al. 2021, *Nature* 596:583 — https://pmc.ncbi.nlm.nih.gov/articles/PMC8371605/
- AF2 Supplementary Information PDF — https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-021-03819-2/MediaObjects/41586_2021_3819_MOESM1_ESM.pdf
- Abramson et al. 2024, *Nature* 630:493 — https://pmc.ncbi.nlm.nih.gov/articles/PMC11168924/
- Ahdritz et al. 2024, *Nat Methods* 21:1514 (OpenFold) — https://pmc.ncbi.nlm.nih.gov/articles/PMC11645889/
- Svozil, Kalina, Omelka, Schneider 2008, *NAR* 36:3690 — https://pmc.ncbi.nlm.nih.gov/articles/PMC2441783/
- Williams et al. 2018, *Protein Sci* 27:293 (MolProbity) — https://pmc.ncbi.nlm.nih.gov/articles/PMC5734394/
- NAKB valence and ideal geometry (1996 lineage + 2026 standards) — https://east.nakb.org/basics/valencegeometry.html
- DNA helix parameter table, *DNA: Alternative Conformations and Biology* — https://www.ncbi.nlm.nih.gov/sites/books/NBK6545/table/A40790/
- OpenFold source: `openfold/np/residue_constants.py`, `openfold/model/structure_module.py`, `openfold/utils/feats.py` — https://raw.githubusercontent.com/aqlaboratory/openfold/main/...
- "Interpreting forces as deep learning gradients…" (OpenMM-Loss) — https://pmc.ncbi.nlm.nih.gov/articles/PMC11393680/
- Organ READMEs: interval-core 0.1.3, deterministic-transcendental 0.1.2, root-lattices 0.1.3, phi-lattice 0.6.4, honest-core 0.1.2, determinism-cert 0.1.2, constraint-vacuity-lint 0.1.0, polyglot-conformance 0.1.1 (local copies under `.research-cache/`)

**Search extracts, not separately fetched `[search-extract]`**
- Richardson et al. 2008, *RNA* 14:465 (46 consensus suites) — https://pmc.ncbi.nlm.nih.gov/articles/PMC2248255/
- Murray et al. 2003, *PNAS* 100:13904 (RNA backbone is rotameric; 42 conformers) — https://europepmc.org/articles/PMC283519
- Lovell et al. 2000, *Proteins* 40:389 (penultimate rotamer library) — https://pubmed.ncbi.nlm.nih.gov/10861930/
- Hintze et al. 2016 (ultimate rotamer library; allowed category 0.3–2.0%) — https://pmc.ncbi.nlm.nih.gov/articles/PMC4983197/
- Jursa & Kypr 1993 (469 G·C + 224 A·T pairs; wide H-bond distributions) — http://www.gpb.sav.sk/1993/1993_05_401.pdf (PDF fetch refused: non-text content)
- Hydrogen-bond distances in A·T / G·C (experimental table) — https://research.vu.nl/ws/files/1691408/131591.pdf
- ITC ch. 23.3 (χ anti 160–300°; Z-DNA purines syn) — https://onlinelibrary.wiley.com/iucr/itc/Fa/ch23o3v0001/sec23o3o3.pdf
- AF2 violation-loss equations 44–47 (τ = 12σ_lit, clash 1.5 Å) — minAlphaFold2 and an annotated AF2 walkthrough; a 2026 *Cell Reports Methods* paper states the peptide-atoms-only scope
- Djokovic et al. 2016 (conformation-dependent phosphodiester restraints) — https://pmc.ncbi.nlm.nih.gov/articles/PMC5041494/

**Verified in a sibling lane, not re-checked here `[sibling]`**
- grok2: IUPAC–IUB torsion definitions, Saenger fiber table, 2026 circular means, Altona–Sundaralingam pucker ranges, Tsukuba ideal base-pair geometry, Srinivasan propeller statistics, cyclotomic-exact version split
- grok3: AF2 loss weights and FAPE/distogram hyperparameters, N_cycle = 4 and the ≈37.5% recycling training cost, structure-module layer count, AF3 diffusion hyperparameters and Table 8 timings

---

## 12. The sentence

AlphaFold already makes the units exact and leaves the junction soft — three known numbers
per residue, half of the head's output degrees of freedom, a hand-tuned penalty that costs
accuracy when used early, and an Amber repair that its own authors measured to be
accuracy-neutral. The exact substrate worth building is therefore not "the bonds" but **the
junction, the basin, and the certificate**: an interval-valued chemical table with named
sources, a torsion chain built on pinned rotations, a snap with a proven deviation bound, a
lint that refuses any geometric rule without a witness, and a claim-classed record of which
degrees of freedom were determined, which were learned, and how wide the uncertainty is.
That is a **validity and auditability** win on the evidence in these papers, and an
**unproven accuracy** win — with a pre-registered kill that fires on the accuracy claim, and a
negative result as an acceptable deliverable.
