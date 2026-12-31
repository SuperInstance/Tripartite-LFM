# AlphaFold compute and the exact-geometry residual

**Date:** 2026-12-31. **Lane:** grok3. **Status:** ideation and source check. No model was run. No crate was re-run. No FLOP counter was attached to AlphaFold on this desk.

**Question.** AlphaFold spends a large trunk on evolutionary and pairwise reasoning, then a structure head that emits frames, torsions, or raw coordinates. A share of protein geometry is textbook chemistry: bond lengths, bond angles, the peptide link, Cα chirality, and the occupied Ramachandran basins. If that share is imposed as exact, non-vacuous constraints, the learned residual is fold topology and long-range contacts, and the same FLOPs buy more of the underdetermined problem. This note checks that claim against the AlphaFold 2 and AlphaFold 3 papers, then maps the estate organs onto the constraint substrate.

**Labels.** `[verified-by-fetch]` means the sentence was read in the Nature article text or the supplementary PDF text saved this session. `[inferred]` means a cost or consequence reasoned from those texts, not timed here. `[scratch]` means a proposed use of an estate organ. `[measured]` is reserved for a count produced on this desk; this note has none. Crate README figures are quoted as the crate’s own ledger, and they were not re-run.

**Sources fetched.** Jumper et al., *Nature* 2021, DOI [10.1038/s41586-021-03819-2](https://doi.org/10.1038/s41586-021-03819-2), article and supplementary methods. Abramson et al., *Nature* 2024, DOI [10.1038/s41586-024-07487-w](https://doi.org/10.1038/s41586-024-07487-w), article and supplementary information. Organ texts: `interval-core` 0.1.3 README, `deterministic-transcendental` 0.1.2 README, `root-lattices` 0.1.3 README, `constraint-vacuity-lint` 0.1.0 README, `honest-core` README in `breakthroughs/rnd/honest-core-rfc/honest-core/`, `determinism-cert` 0.1.0 README. Estate framing: `research/nightshift/FLAGSHIP-REPRODUCIBLE-CIVILIZATION.md` and `research/nightshift/ESTATE-SCOUT-SYNERGY-IDEATION.md`.

## 1. Where AlphaFold 2 spends the trunk

The trunk is the Evoformer. The supplementary methods set `N_block = 48` Evoformer blocks, MSA channel `c_m = 256`, single channel `c_s = 384`. `[verified-by-fetch]` Each block updates an MSA array and a pair array, in series: `[verified-by-fetch]`

- MSA row-wise gated self-attention with pair bias, then MSA column-wise attention, then an MSA transition.
- Outer-product mean, which writes MSA information into the pair array.
- Pair stack: triangle multiplication outgoing, triangle multiplication incoming, triangle attention starting node, triangle attention ending node, pair transition.

The article describes the same split: columns of the MSA are residues, rows are sequences, and the pair array is the set of directed residue-pair edges. Pair bias on MSA row attention is the return path from pairs into the MSA. `[verified-by-fetch]`

Before the 48 blocks, an extra MSA stack with `N_block = 4` updates the pair array from unclustered sequences. `[verified-by-fetch]` Training uses crop `N_res = 256` then fine-tune crop `384`; `N_seq` is `128` then `512`; extra sequences are `1024` then up to `5120`. `[verified-by-fetch]`

Cost shape, from those array sizes, is `[inferred]`:

| Operation | Array | Leading dependence |
|---|---|---|
| MSA row attention | `N_seq × N_res` | grows with `N_seq · N_res²` |
| MSA column attention | `N_seq × N_res` | grows with `N_res · N_seq²` |
| Triangle multiply and triangle attention | `N_res × N_res` | grows with `N_res³` |
| Extra MSA stack | extra sequences × residues | same family, 4 blocks |

No paper table in the fetched text reports a FLOP share for these blocks. Any sentence of the form “the Evoformer is X percent of inference” would be invented. The architectural fact that is safe is the one the shapes support: pair updates are cubic in residue count, and MSA attention is quadratic in the sequence axis that is being attended. `[inferred]`

Recycling multiplies the trunk. Supplementary §1.10 sets `N_cycle = 4`. Each cycle re-embeds the previous pair array, the first MSA row, and a distogram of recycled Cβ distances (Cα for glycine) in 15 bins. Training stops gradients between cycles and draws a random cycle count; the supplementary estimate is that this approximate scheme adds 37.5% training time at `N_cycle = 4`, against 300% for full unrolling. `[verified-by-fetch]` At inference the four cycles are sequential shared-weight passes. `[verified-by-fetch]` The article’s probing figure counts `4 · 48 = 192` intermediate structures, one per Evoformer block across the four cycles. `[verified-by-fetch]`

## 2. The AlphaFold 2 structure module

After the trunk, the structure module runs 8 layers with shared weights. `[verified-by-fetch]` Each residue carries a rigid frame `T_i = (R_i, t_i)` for the N–Cα–C backbone. Frames start at the identity with every residue at the origin (“black hole initialization”). `[verified-by-fetch]`

Invariant point attention updates the single representation and leaves the frames fixed for that step. Queries, keys, and values include 3D points produced in each residue’s local frame, then mapped to the global frame, so the attention value is invariant to a global rotation and translation. The article states that the 3D queries and keys also put a locality bias on the attention. `[verified-by-fetch]` A later equivariant update moves each frame. Side-chain and backbone torsions are predicted as 2-vectors on the circle, which the supplementary text says avoids trigonometric functions when building the rotation. `[verified-by-fetch]`

The torsion list is `{ω, φ, ψ, χ1, χ2, χ3, χ4}`. With the backbone-frame construction, no heavy-atom position depends on `ω` or `φ`; those frames still enter FAPE as alignment frames. `χ5` of arginine is omitted. `[verified-by-fetch]`

The decisive geometry sentence is in supplementary §1.8: torsion angles are the only degrees of freedom inside this construction, and “all bond angles and bond lengths are fully rigid.” `[verified-by-fetch]` Supplementary §1.9.11 then narrows what remains free: the rigid groups give idealized bond lengths and bond angles for most bonds, while inter-residue peptide bonds and clash avoidance “need to be learned.” `[verified-by-fetch]`

The article says the same thing in structural language. The residue gas represents each residue as an independent rigid body. Peptide-bond geometry is unconstrained during the structure module, and the network is observed to violate the chain constraint, because breaking the chain lets local regions refine without a loop-closure solve. Fine-tuning adds a violation loss. Exact peptide geometry is imposed afterwards by Amber relaxation. The article reports that this relaxation does not improve GDT or lDDT-Cα, and that it removes stereochemical violations. `[verified-by-fetch]`

## 3. AlphaFold 2 losses

Training loss, supplementary equation (7): `[verified-by-fetch]`

`0.5 L_FAPE + 0.5 L_aux + 0.3 L_dist + 2.0 L_msa + 0.01 L_conf`

Fine-tuning adds `0.01 L_exp resolved + 1.0 L_viol`.

FAPE aligns predicted frames to true frames and scores every atom in those frames with a clamped L1 loss. The length scale is `Z = 10 Å` and the clamp is `d_clamp = 10 Å`. In 90% of training mini-batches the backbone FAPE is clamped at 10 Å; in the other 10% it is unclamped. Side-chain FAPE is always clamped at 10 Å. `[verified-by-fetch]` Intermediate structure-module layers use a cheaper FAPE on backbone frames and Cα only, plus a torsion loss. `[verified-by-fetch]` The article names FAPE as the main source of chirality in the model. `[verified-by-fetch]`

The distogram head projects the symmetrized pair array onto 64 bins from 2 Å to 22 Å, last bin open, targets taken from Cβ (Cα for glycine), cross-entropy averaged over residue pairs. `[verified-by-fetch]` The supplementary text says ablations found the distogram’s effect on accuracy to be minor, and that the head’s role is to tie every pair entry to a distance and to expose inter-domain confidence. `[verified-by-fetch]`

The violation loss is a sum of three flat-bottom terms, applied only in fine-tuning: `[verified-by-fetch]`

- Bond length: `max(|ℓ_pred − ℓ_lit| − τ, 0)`, with `τ = 12 σ_lit`, chosen so passing structures meet the lDDT stereochemical check, which uses the same factor 12.
- Bond angle: the same flat bottom on `|cos α_pred − cos α_lit|`, tolerance set so the flat region spans −12 to +12 literature standard deviations.
- Clash: one-sided, `max(d_lit − τ − d_pred, 0)`, `τ = 1.5 Å`, over non-bonded pairs, `d_lit` from van der Waals radii.

`L_viol = L_bondlength + L_bondangle + L_clash`. Supplementary §1.9.11 says turning this loss on in early training causes strong instability. Supplementary §1.9 says early use causes a small drop in final accuracy because the model over-optimizes clash avoidance. `[verified-by-fetch]`

The fetched AlphaFold 2 supplementary text does not use the word Ramachandran. There is no Ramachandran loss in the loss list above. `[verified-by-fetch]` for the absence in the fetched text. Whether trained frames occupy the usual φ/ψ basins is an empirical question this note does not measure.

## 4. Where AlphaFold 3 spends compute

AlphaFold 3 keeps a recycled trunk and replaces the structure module. `[verified-by-fetch]`

- MSA processing drops to an MSA module of 4 blocks. Row combination uses pair-weighted averaging. The supplementary text says there is no column-wise attention, and that information crosses MSA rows only through the pair array. `[verified-by-fetch]`
- The Pairformer has `N_block = 48`, independent weights per block, pair channels 128 and single channels 384. Each block still runs the two triangle multiplications and the two triangle attentions, then a single-representation attention biased by the pair array. `[verified-by-fetch]`
- Algorithm 1 sets the inference default `N_cycle = 4`, `c_s = 384`, `c_z = 128`. The trunk recycle carries the previous single and pair arrays. Diffusion sampling happens after the last cycle. `[verified-by-fetch]`
- Supplementary Table 8 reports GPU wall-clock on 16 A100s “using 10 trunk recycles”: 1024 tokens in 22 s, 2048 in 71 s, 3072 in 126 s, 4096 in 228 s, 5120 in 347 s. MSA construction, compilation, and post-processing are excluded. `[verified-by-fetch]` Those timings are the paper’s, at 10 recycles, and they are a different setting from the Algorithm 1 default of 4.

The diffusion module predicts raw atom coordinates. It has no rotational frames and no equivariant layers. The supplementary text says the transformer embeds atom positions with one linear layer and projects updates with one linear layer, with no geometric bias such as locality or SE(3) invariance. `[verified-by-fetch]` The same section says the diffusion module scales quadratically in the number of tokens, and that it is considerably cheaper than the trunk. Training runs the trunk once and draws 48 noised, randomly rotated copies for the diffusion batch, “efficient since the Diffusion Module is much cheaper than the model trunk.” `[verified-by-fetch]`

The article states the design choice directly: low-noise diffusion is used to learn local stereochemistry, and that choice lets them “eliminate stereochemical losses and most special handling of bonding patterns.” The structure module of AlphaFold 2, with amino-acid frames and side-chain torsions, is the component they removed. `[verified-by-fetch]` They also write that removing most of the structure-module complexity in AlphaFold 2 had only a modest accuracy effect, and that frames plus torsions add complexity for general molecular graphs. `[verified-by-fetch]`

Diffusion training uses a weighted aligned MSE, with nucleotide weights 5 and ligand weights 10, plus a smooth-lDDT loss. A bond-length loss on bonded ligands, including glycans, is off in regular training (`α_bond = 0`) and on in both fine-tuning stages (`α_bond = 1`). `[verified-by-fetch]` Inference noise schedule: `s_max = 160`, `s_min = 4·10⁻⁴`, `p = 7`, 200 steps. `[verified-by-fetch]` The distogram head remains, read from the final pair array. `[verified-by-fetch]` Template distances use 38 bins from 3.25 Å to 50.75 Å plus one overflow bin. `[verified-by-fetch]`

The article records the residual failures of the unconstrained generator. Chirality violation rate on the PoseBusters benchmark is 4.4%; the fetched sentence does not print the numerator beside that percentage. Clashes remain, including cases where entire homomer chains overlap. Ranking penalties reduce clashes and do not remove them. `[verified-by-fetch]`

## 5. What is already exact, and what is still learned softly

The thesis sentence “AlphaFold learns bond lengths and bond angles softly” is true of different objects in the two models.

**AlphaFold 2, inside one residue.** Bond lengths and bond angles are rigid by construction. The network does not regress those lengths. It regresses frames and torsions, and atom coordinates are a deterministic function of those. `[verified-by-fetch]`

**AlphaFold 2, between residues.** The peptide bond is a free geometric relation among independent frames. The violation loss is a soft, late, flat-bottom penalty with a 12-sigma tolerance, and the hard repair is Amber. `[verified-by-fetch]` Clash avoidance is the same kind of soft penalty. Cα tetrahedral geometry is partly carried by the rigid backbone group, including Cβ; the article still credits FAPE with the model’s chirality. `[verified-by-fetch]`

**AlphaFold 2, fold.** φ/ψ, side-chain χ, domain packing, and long-range contacts are the predicted degrees of freedom. FAPE and the distogram supervise them against experimental or distilled structures. Recycling feeds the current fold back into the pair array so the trunk can revise contacts. `[verified-by-fetch]` for the mechanism. The claim that this is the underdetermined part of the problem is `[inferred]`.

**AlphaFold 3.** Local stereochemistry is learned by the denoiser from noised coordinates. The article says stereochemical losses and most bonding special cases were removed for that reason. Bonded-ligand lengths return as a fine-tuning loss. Chirality and clashes are still observed on outputs. `[verified-by-fetch]` So the “relearn known local geometry” description fits AlphaFold 3’s coordinate head more closely than it fits AlphaFold 2’s intra-residue construction.

**Compute consequence.** In both models the fetched texts place the heavy repeated work in the trunk: 48 pair blocks, recycled, with triangle updates on an `N × N` array. AlphaFold 3 says outright that diffusion is the cheaper module and that most computation sits in the conditioning trunk. `[verified-by-fetch]` Exact local geometry can shrink what the coordinate head must discover. It does not, by itself, remove the trunk FLOPs whose job is contacts, MSA evidence, and fold. `[inferred]` A claim that exact constraints free “most” AlphaFold compute is unsupported by these papers. The supported claim is narrower: known local geometry is a poor use of a learned coordinate head, and AlphaFold 3 chose to spend denoising capacity on it anyway, then still sees chirality and clash failures.

## 6. The residual the thesis is entitled to name

Start from constraints that are chemically fixed and checkable:

- Intra-residue bond lengths and angles, already rigid in AlphaFold 2.
- Peptide C–N length, C–N–Cα and related angles, and a declared ω basin, including the usual trans preference, with cis allowed only where the constraint set says so.
- Cα chirality as a sign constraint on the N–Cα–C–Cβ frame, glycine excepted.
- Non-bonded distance floors from van der Waals radii, the same family as the AlphaFold 2 clash term, imposed as a feasibility check.
- φ/ψ restricted to declared Ramachandran regions, with a named exception list (glycine, proline, pre-proline) rather than a silent tolerance.

The learned residual is then: which contacts are realized, how secondary-structure elements pack, where the chain is disordered, and which long-range distances the MSA and templates support. That residual is what the pair trunk is already built to represent. `[scratch]`

Two limits keep this from being a free accuracy gain.

First, AlphaFold 2 broke the peptide chain on purpose, so the structure module could refine locally without loop closure. `[verified-by-fetch]` A hard chain constraint returns the loop-closure problem the residue gas avoided. The constraint substrate has to say whether frames stay independent during search and are projected onto the chain at the end, or whether the search itself is chain-feasible. Those are different algorithms. `[scratch]`

Second, a tolerance can be so wide that the constraint forbids nothing. AlphaFold 2’s violation term uses a 12-sigma flat bottom, and its clash term ignores penetrations up to 1.5 Å. `[verified-by-fetch]` A “constraint” copied at those widths can accept the same structures the soft loss already accepts. The useful object is a constraint whose feasible set is a proper subset of the generator’s output set, with a witness structure that fails it.

## 7. How the estate organs build that substrate

The flagship note treats honest-core and determinism-cert as the certificate vocabulary, and constraint-vacuity-lint as the immune check that refuses a claim with no constructible failure. The estate scout places interval-core, deterministic-transcendental, and root-lattices in the exact-math cluster. None of those crates is a structure predictor. Their role here is the substrate under a generator: enclose, snap, certify, and refuse vacuous rules. `[scratch]` for the composition. The crate limits below are read from the READMEs named in Sources.

**interval-core 0.1.3** does checked `i128` interval arithmetic with outward rounding. The README states enclosure and determinism, and states that the crate is the wrong tool for exact reals or sub-unit resolution: endpoints are integers, and an irrational result can be up to about one unit wide. `[verified-by-fetch]` of the local 0.1.3 README. A bond length near 1.33 Å therefore needs a declared integer scale, for example picometres or a fixed Q format, before the interval means anything chemically. That scale is a design choice this note does not implement. The README’s own containment ledger, not re-run here: 0 violations on 1,949 conformance ops that were compared with an exact-rational image, beside 21/2,634 skipped; and 0 violations on 14,277 property ops that were containment-checked, beside 5,352/99,277 recorded ops that were not. `[verified-by-fetch]` of that README. Use: once coordinates or candidate lengths sit on the declared scale, a bond-length, bond-angle, or clash predicate returns an interval, and a verdict is accept, refuse, or inconclusive when the interval straddles the tolerance. The enclosure is a certificate of the predicate. It is not a proof that the fold is correct.

**deterministic-transcendental 0.1.2** supplies pinned-rounding Q64.64 `sin`, `cos`, `exp`, `ln`, and `pow`, plus interval hulls, and an exact-rational Pythagorean rotation. The README’s first sentence says the transcendentals are approximations: determinism and enclosure, not exactness. Documented checks: 12,000 oracle comparisons, 0 violations, with per-function error bounds in the README. `[verified-by-fetch]` of that README. Use: if a torsion is stored as an angle and a frame must be rebuilt, the rotation uses the pinned path so two devices rebuild the same bits, and the interval hull travels with the coordinate. If torsions are lattice indices, the rebuild can stay in the rational rotation path and skip the transcendental. Either way the crate does not make the angle chemically true.

**root-lattices 0.1.3** returns a nearest lattice point in `A_n`, `D_n`, or `E8`, with a CVP certificate. The 0.1.3 README says membership is decided by exact `i128` arithmetic, certificate checks around that decision still use f64 with a `1e-9` tolerance, and any coordinate at or above `2^53` fails closed. `contains_exact` and `contains_exact_half` are the tolerance-free membership tests. The README’s demo table is the crate’s measurement on 100,000 random points per lattice, certificates checked; this note did not repeat it. `[verified-by-fetch]` of that README. Use: quantize a declared torsion chart, or a small frame-offset vector, onto a root lattice, and keep the certificate that the snapped point is the nearest lattice point and lies inside the covering radius. Ramachandran allowance is a region on a torus. A lattice snap does not become that region unless the allowed set is defined as a union of lattice cells and a separate check rejects cells outside the declared basins. E8 is an 8-dimensional packing; a φ/ψ pair does not fill it. The lattice is a quantization and certificate tool. The allowed basins are a constraint table.

**constraint-vacuity-lint 0.1.0** reads a rule set and reports rules that cannot fire. The five diseases in the README: D1 no named failure mode, D2 a right derived from its own subject, D3 negation of an undefined predicate, D4 a demand that a right be used, D5 a prohibition of something the type already forbids. A clean rule carries a witness that breaks it. `[verified-by-fetch]` of the 0.1.0 README. Use: every geometric rule in the substrate is written with its failure witness before it is allowed to constrain the generator. Examples of rules the lint is meant to catch, once they are encoded in the crate’s rule form: a bond-length window wider than every length the generator can emit; a clash rule on atom pairs the rigid groups already hold apart; a Ramachandran rule whose allowed set is the whole torus; a chirality rule on a representation that cannot express the opposite sign. The lint checks the rule set. It does not measure a protein. Encoding angstrom predicates into that rule form is unbuilt. `[scratch]`

**honest-core** supplies typed certificates, a closed refusal vocabulary, and a domain-separated SHA-256 chain whose verifier recomputes from the anchor. `[verified-by-fetch]` of the local README. **determinism-cert 0.1.0** issues a claim-classed cross-device certificate, `bit-identical` or `bounded-agreement`, and the verifier re-derives the verdict from the recorded per-device values. `[verified-by-fetch]` of the 0.1.0 README. Use: a geometry verdict is a certificate with inputs, scale, tolerance, interval or lattice witness, and claim class. A replay on a second device is `bit-identical` only if the predicate path is the integer path. A float Amber-style repair, if one is kept, is at most `bounded-agreement` under a declared bound. The flagship rule applies unchanged: a verdict with no constructible failure mode is refused.

Composition, as a substrate and not as a trained model: `[scratch]`

1. Declare the chemical table: lengths, angles, chirality signs, clash radii, torsion basins, integer scale.
2. Lint the table. A rule without a witness is out.
3. The generator proposes frames, torsion indices, or coordinates. It is scored only on the residual the table leaves free.
4. interval-core encloses each predicate on the declared scale. root-lattices certifies any snap. deterministic-transcendental is used only where an angle must become a rotation, and its output stays inside an interval.
5. honest-core records the verdict. determinism-cert records whether a second device reproduced it, and under which claim class.
6. A structure that fails a non-vacuous constraint is refused or projected. The refusal names the predicate. It is not averaged into a loss.

## 8. What would falsify the ideation

These are proposed kills. None was run.

- **Constraint bites.** On a frozen set of AlphaFold outputs, the non-vacuous table rejects a counted fraction, reported as rejects/scored beside accepts/scored. If the reject count is 0 and the generator’s own violation rate is also 0, the table has not been shown to forbid anything the generator does. If the table rejects structures the paper’s stereochemical check accepts, the table and the paper are measuring different predicates, and both counts stay in the record.
- **Residual is the trunk’s job.** A generator that receives the exact table still needs the pair trunk to recover long-range contacts. If a contact-ablated trunk, given the same table, matches the full trunk on a declared contact metric, the residual claim is too strong: the table was carrying the fold. The metric needs its numerator and its denominator.
- **Compute moves.** Wall-clock or FLOPs of trunk versus coordinate head, same inputs, same device. The AlphaFold 3 paper already says the diffusion module is cheaper than the trunk. A measurement that only shrinks the cheap head has not moved the dominant cost. Report both times, with the recycle count beside them. Algorithm 1’s default is 4 cycles; Table 8 used 10.
- **Vacuity.** Replacing the 12-sigma AlphaFold 2 tolerance with a wider window must increase accepts. If accepts stay equal, the window was not the binding constraint, and the lint or the witness set is wrong.
- **Determinism.** The integer predicate path replays bit-identically on two devices. A mismatch is a failed `bit-identical` certificate, not a reason to widen the bound after seeing the mismatch.

## 9. Limits of this note

- No AlphaFold weights, no inference run, no profiler. Compute statements are paper statements or shape inferences.
- The Nature pages and supplementary PDFs were read as extracted text. Figure images were not re-measured. Where a formula in the extract was typographically damaged, the surrounding prose was used, and the damaged formula was not treated as a new numeric claim.
- AlphaFold 3 chirality is quoted as the paper’s 4.4%. The fetched sentence does not give the count over the PoseBusters set, so this note does not invent the numerator.
- Crate numbers are README ledgers. They were not re-executed for this note.
- The Ramachandran claim is a proposal about a constraint table. The AlphaFold 2 texts fetched here do not name that table.
- Exact constraints do not decide which fold is the biological one. They decide which coordinates are chemically admissible. Admissible and correct remain different certificates.

## 10. The sentence

AlphaFold 2 already builds each residue from rigid bonds and learned torsions, then spends a 48-block recycled pair trunk on the fold, and repairs the free peptide links with a late soft violation loss and Amber. AlphaFold 3 keeps the recycled pair trunk, drops the frames, and asks a cheaper diffusion head to relearn local stereochemistry, with chirality and clash failures still reported. The exact substrate worth building is the checkable constraint table the coordinate head should not have to rediscover: interval enclosures on a declared scale, lattice snaps with CVP certificates, pinned rotations where an angle must move, a vacuity lint that demands a witness, and a claim-classed record of the verdict. That substrate makes the residual honest. It does not, on the evidence in these papers, retire the trunk.
