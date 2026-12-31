# DNA angular geometry — snap-to-shape at the bond (2026-12-31)

Lane: grok2. Higher-level ideation and source check. No crate was built, no
structure was refined, no molecular-dynamics run was started.

Labels used here: `[verified-by-fetch]` a page or tarball read this session;
`[measured]` a number printed by a fetched source (the measurement is theirs,
not a re-run on this machine); `[inferred]` reasoned from those numbers;
`[design]` a proposed representation, untested; `[scratch]` ideation only.
Crate RESULTS counts stay crate self-reports. Two-number law: every rate
prints its denominator, and every helix or torsion mean prints its dispersion
or its sample size beside it.

Estate organs this note sits next to, from
`research/nightshift/FLAGSHIP-REPRODUCIBLE-CIVILIZATION.md` and
`research/nightshift/ESTATE-SCOUT-SYNERGY-IDEATION.md`: the exact-math
substrate (interval-core, continued-fractions, cyclotomic-exact,
deterministic-transcendental, root-lattices, phi-lattice) and the honesty
discipline (two-number companions, constructible failure modes). The
flagship itself is a byte-exact developmental run. This note asks a prior
question: when a physical chain snaps into a predictable shape, which of
those organs can carry the snap without claiming more exactness than the
crate actually has.

## 1. The claim, stated so it can fail

A DNA strand is a chain of rigid covalent units (phosphate tetrahedra,
sugar rings, planar bases) joined at torsions whose observed values sit in
a small number of basins. The helix is the composition of those snaps.
A freely jointed chain with uniform torsion distributions would not produce
A-, B-, or Z-DNA, and would not produce the solution helical repeat.

The claim fails if any of the following hold:

1. The six backbone torsions plus χ are spread uniformly on the circle.
2. Sugar pucker occupies the full pseudorotation path with comparable
   weight.
3. Watson–Crick pairing is one of many equally populated H-bond schemes
   in duplex DNA.
4. Helix twist and rise are single numbers with no measurement family.

Sections 2–6 check those four against fetched sources. Section 7 maps the
surviving claim onto the estate crates, with each crate’s actual contract.
Section 8 is the representation that survives the mapping. Section 9 is
what this note does not claim.

## 2. The angular degrees of freedom

IUPAC–IUB 1982 (`https://iupac.qmul.ac.uk/misc/pnuc2.html`) and NAKB
(`https://nakb.org/basics/nucleotides.html`) agree on the definitions.
`[verified-by-fetch]`

| Torsion | Bond | Atom sequence |
|---|---|---|
| α | P–O5′ | O3′(i−1)–P–O5′–C5′ |
| β | O5′–C5′ | P–O5′–C5′–C4′ |
| γ | C5′–C4′ | O5′–C5′–C4′–C3′ |
| δ | C4′–C3′ | C5′–C4′–C3′–O3′ |
| ε | C3′–O3′ | C4′–C3′–O3′–P(i+1) |
| ζ | O3′–P | C3′–O3′–P(i+1)–O5′(i+1) |
| χ | N-glycosidic | purine O4′–C1′–N9–C4; pyrimidine O4′–C1′–N1–C2 |

Sugar-ring endocyclic torsions are ν0–ν4. δ and ν3 are rotations about the
same bond, C4′–C3′. IUPAC records that both are needed for a complete
description. `[verified-by-fetch]`

χ regions: syn = 0° ± 90°, anti = 180° ± 90°. `[verified-by-fetch]` NAKB
and IUPAC. Duplex Watson–Crick helices use anti; Z-DNA uses syn on
guanine.

A regular helix, in the same IUPAC note, has the same torsion set on every
nucleotide, with helix symbols n (residues per turn), h (rise), t = 360°/n
(unit twist). `[verified-by-fetch]` That is the composition rule: identical
snaps, repeated.

The 2026 NAR survey (Archambault et al., NAR 54:gkag668, PMC13365949)
counts eight torsional degrees of freedom per nucleotide once sugar
puckering is included beside the six backbone torsions and χ.
`[verified-by-fetch]` The covalent bond lengths and bond angles are the
rigid part. The torsions are the joints.

## 3. The joints sit in basins

### 3.1 Fiber averages, crystal cluster means, and 2026 circular means are three tables

Saenger 1984 fiber averages, as reprinted in the Vanderbilt course PDF
`https://structbio.vanderbilt.edu/~eglim/journals/109.pdf` Table 2.5
`[verified-by-fetch]`:

| Form | α | β | γ | δ | ε | ζ | χ |
|---|---|---|---|---|---|---|---|
| A-DNA fibers | −50 | 172 | 41 | 79 | −146 | −78 | −154 |
| B-DNA fibers | −41 | 136 | 38 | 139 | −133 | −157 | −102 |
| Z-DNA, C | −137 | −139 | 56 | 138 | −95 | 80 | −159 |
| Z-DNA, G | 47 | 179 | −169 | 99 | −104 | −69 | 68 |
| Drew dodecamer CGCGAATTCGCG | −63 | 171 | 54 | 123 | −169 | −108 | −117 |

Svozil, Kalina, Omelka, Schneider 2008 (NAR 36:3690, PMC2441783) clustered
7739 dinucleotides from 447 crystal structures. Canonical cluster means,
0–360° convention, with N the dinucleotide count of that cluster
`[verified-by-fetch]`:

| Cluster | N | γ | δ | ε | ζ | α+1 | β+1 | γ+1 | δ+1 | χ | χ+1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| AI, canonical A | 192 | 54 | 82 | 205 | 285 | 294 | 172 | 55 | 83 | 201 | 202 |
| BI, canonical B | 1531 | 47 | 136 | 184 | 262 | 302 | 179 | 45 | 138 | 251 | 260 |
| BII | 340 | 46 | 143 | 245 | 172 | 297 | 142 | 46 | 141 | 269 | 259 |
| Z, Y–R step | 21 | 54 | 147 | 264 | 76 | 66 | 186 | 179 | 95 | 205 | 61 |
| ZI, R–Y step | 40 | 177 | 96 | 242 | 292 | 210 | 233 | 54 | 144 | 63 | 205 |

Archambault et al. 2026, circular means of the dominant X-ray peaks
`[verified-by-fetch]`:

| Helix | α | β | γ | δ | ε | ζ | χ |
|---|---|---|---|---|---|---|---|
| A | −66.2 | 171.7 | 56.1 | 81.6 | −153.2 | −71.4 | −159.3 |
| B | −59.8 | 172.6 | 49.4 | 144.1 | −172.6 | −92.6 | −106.7 |
| Z, purine | 69.9 | −172.5 | 176.5 | 92.2 | −119.8 | −69.3 | 63.6 |
| Z, pyrimidine | −153.9 | −123.6 | 54.3 | 142.3 | −95.0 | 76.6 | −151.1 |

The same paper reports that the w3DNA ideal B-helix sits 0.7°–67.9° from
those B circular means (mean deviation 27.6°), with the largest gap on ζ
(67.9°) and the next on β (36.2°). `[measured]` in that paper. A single
“canonical B torsion table” is already a family of tables. The BI and BII
peaks are distinct; the 2026 authors state that a circular mean across both
is less informative than the two peaks. `[verified-by-fetch]`

Svozil Dataset 1 is 7739 dinucleotides. The BI cluster is 1531/7739 of
that set; BII is 340/7739. `[inferred]` from the printed N values. Those
fractions are cluster membership in one 2008 compilation, not a population
frequency in solution.

### 3.2 BI / BII is a crankshaft inside the B basin

Svozil BI has ε ≈ 184°, ζ ≈ 262°. BII has ε ≈ 245°, ζ ≈ 172°. The pair
(ε, ζ) swaps. `[verified-by-fetch]` Table 4. JenaLib’s BI/BII cut on
(ε − ζ) timed out on two fetches this session, so that cut is not used
here.

The 2026 survey’s B-helix ε and ζ circular means (−172.6°, −92.6°) sit
near the BI side of that crankshaft, and the paper itself flags BI/BII as
the reason a single B mean is incomplete. `[verified-by-fetch]`

### 3.3 Sugar pucker is bimodal, and δ tracks it

Altona and Sundaralingam 1972 (JACS 94:8205; PDF fetched from
`williams.chemistry.gatech.edu`) define P and τm. With their P = 0°
convention, preferred ranges for β-sugars in the solid are 0–36° and
144–180°, and each preferred range occupies less than 10% of the
pseudorotation path. `[verified-by-fetch]` The abstract states the
less-than-10% figure for each of the two ranges.

Gelbin et al. 1996 (PDF fetched) restates N as 0° ≤ P ≤ 36° and S as
144° ≤ P ≤ 190°. In that survey of 127 mononucleoside and mononucleotide
structures, 78/127 sit in the C2′-endo range, 31/127 in the C3′-endo
range, and 18/127 in neither. `[measured]` in Gelbin 1996.

NAKB: C3′-endo is the most common RNA pucker; C2′-endo is the most
common DNA pucker. `[verified-by-fetch]`

δ tracks pucker. Fiber A-DNA δ = 79°; fiber B-DNA δ = 139° (Saenger
table above). Svozil AI δ = 82°; BI δ = 136°. Drew 1981 (PMC319307):
dodecamer δ is approximately Gaussian about the C1′-exo position, mean
123°, range 79°–157°. `[verified-by-fetch]` The B-form sugar in that
crystal is a distribution, and the range 79°–157° already reaches the
A-like δ of 79°.

IUPAC: N-type is the northern half P = 0° ± 90°; S-type is the southern
half P = 180° ± 90°. Symmetric twist forms fall at even multiples of 18°
of P; envelope forms at odd multiples. `[verified-by-fetch]`

The barrier between N and S is low enough that deoxyribose in the Drew
dodecamer is described as less restricted than the bases (mean B factors
42 for sugar, 51 for phosphate, 28 for base-pair atoms). `[verified-by-fetch]`
Drew abstract and body. Pucker is a preferred basin with a traversable
path, and the path is part of the geometry.

## 4. The rigid units

### 4.1 Phosphate is a distorted tetrahedron

NAKB 1996 valence standards, Gelbin / Parkinson lineage
(`https://nakb.org/basics/valencegeometry.html`) `[verified-by-fetch]`:

| Quantity | Mean | esd | N |
|---|---|---|---|
| P–O1P/O2P | 1.485 Å | 0.017 | 30 |
| P–O3′ | 1.607 Å | 0.012 | 13 |
| P–O5′ | 1.593 Å | 0.010 | 15 |
| O1P–P–O2P | 119.6° | 1.5 | 15 |
| O3′–P–O5′ | 104.0° | 1.9 | 13 |
| O5′–P–O1P/O2P large | 110.7° | 1.2 | 16 |
| O5′–P–O1P/O2P small | 105.7° | 0.9 | 16 |
| P–O5′–C5′ | 120.9° | 1.6 | 15 |
| C3′–O3′–P | 119.7° | 1.2 | 13 |

A regular tetrahedron has 109.47° angles. The phosphodiester O–P–O angles
in this table run from 104.0° to 119.6°. The unit is rigid relative to a
torsion, and it is a distorted tetrahedron relative to 109.47°. NAKB also
records that the 2026 Working Group (Černý et al., NAR 54(1), PMC12791123)
replaced single-target outlier cuts with Preferred / Allowed / Of Concern
intervals, because many valence distributions are non-Gaussian or
multimodal. `[verified-by-fetch]` That 2026 paper is a validation-interval
result. It is the same shape of claim as an interval enclosure: a value
is judged against a named interval, and the interval has a grade.

Djokovic et al. 2016 (PMC5041494) clustered 238 CSD phosphodiester
fragments into conformation-dependent O–P–O restraints. `[verified-by-fetch]`
Phosphate bond angles move with α/ζ conformation. The rigid unit is
conformation-dependent at the degree scale.

### 4.2 Bases are planar; pairs are near-planar with propeller twist

Watson and Crick 1953 (Nature 171:737; NHGRI scan fetched)
`[verified-by-fetch]`:

- two helical chains, phosphodiester, β-D-deoxyribofuranose, 3′,5′ links
- one residue every 3.4 Å in z
- 36° between adjacent residues, 10 residues per turn, pitch 34 Å
- phosphorus 10 Å from the fiber axis
- base planes perpendicular to the fiber axis
- pairing: purine position 1 to pyrimidine position 1; purine position 6
  to pyrimidine position 6
- specific pairs adenine–thymine and guanine–cytosine

The 1953 paper names those two hydrogen-bond positions. It does not print
the modern counts “A–T two bonds, G–C three bonds.” The third G–C bond
is later geometry. Bansal 2003 (IISc eprint, fetched) states the modern
counts: three hydrogen bonds in G–C, two in A–T. `[verified-by-fetch]`

Olson, Bansal, Burley, Dickerson et al. 2000 (Tsukuba workshop; NAKB
PDF `https://www.nakb.org/basics/stds/tsukuba.pdf`) Table 2, ideal planar
models `[verified-by-fetch]`:

| Pair | H-bond donor–acceptor distances | Propeller | Buckle |
|---|---|---|---|
| C·G | 2.87, 3.00, 3.00 Å (three bonds) | 0° | 0° |
| T·A | 2.96, 3.05 Å (two bonds) | 0° | 0° |

The same table’s ideal C1′···C1′ distances are 10.8 Å (C·G) and 10.7 Å
(T·A). Ideal models set propeller and buckle to 0. Crystal pairs do not.

Srinivasan et al. 2009 (PMC3016052), 3DNA analysis of 78 B-DNA crystal
structures at ≤ 2.0 Å `[verified-by-fetch]`:

| | A·T, N = 181 | G·C, N = 168 |
|---|---|---|
| Propeller | −13.8° (± 5.4) | −8.7° (± 5.9) |
| Buckle | +1.5° (± 5.6) | +4.6° (± 6.6) |

Drew 1981: central A·T propeller 17.3° ± 0.4°; terminal C·G propeller
11.5° ± 5.1°. `[verified-by-fetch]` PMC319307. Planarity is the reference
state of the ideal model. Observed pairs carry a propeller of order 10°.

IUPAC names a Watson–Crick pair by the atoms that hydrogen-bond, and
records reversed Watson–Crick as a different scheme. `[verified-by-fetch]`
The snap is a named atom-pair scheme, not a generic attraction.

## 5. Helix parameters are a measurement family

The textbook triple “~10.5 bp/turn, 3.4 Å rise, ~36° twist” mixes four
measurements. They stay separate.

| Measurement | n (bp/turn) | twist | rise | Source this session |
|---|---|---|---|---|
| Watson–Crick 1953 model | 10 | 36° | 3.4 Å | Nature 171:737, fetched |
| B-DNA fiber | 10.0 | 36° | ~3.4 Å | Wang 1979 abstract contrasts solution with fiber 10.0; Bansal 2003 reprints 10 residues, 36°, 3.4 Å |
| B-DNA fiber, Arnott lineage | 10 | — | 3.37 Å = 33.7/10 | Arnott geometry review, fetched excerpt |
| A-DNA fiber | 11 | — | 2.56 Å | Bansal 2003, fetched |
| Solution, mixed sequence | 10.4 ± 0.1 | — | — | Wang 1979, PubMed abstract 284332, fetched; PNAS page timed out |
| Solution, alternating C–G, B form | 10.5 ± 0.1 | — | — | Peck & Wang 1983, PubMed abstract, fetched |
| Solution, alternating C–G, Z form | 11.6 ± 0.3 | — | — | same 1983 abstract |
| Olson 1998 B-DNA crystal steps | — | 35.4° (σ 6.3) | 3.32 Å (σ 0.19) | N = 724 steps, PMC21613 Table 1, fetched |
| Drew 1981 dodecamer, center | 9.8 | 36.9° ± 3.3° | — | five central steps, PMC319307, fetched |
| Drew 1981, whole helix | 10.1 | 35.8° | — | same paper; 19° axis bend over 11 steps |

Wang 1979 measured closed circular DNA of about 4350 bp, inserts of 1–58
bp, and reported 10.4 ± 0.1 bp/turn under physiological conditions,
distinct from fiber 10.0. `[verified-by-fetch]` PubMed abstract. The
commonly repeated 10.5 is the later alternating-C–G solution value from
Peck & Wang 1983, 10.5 ± 0.1, beside Z-form 11.6 ± 0.3. `[verified-by-fetch]`

Olson et al. 1998, B-DNA unrestricted sample, N = 724 dimer steps
`[verified-by-fetch]` PMC21613 Table 1:

| Parameter | Mean | Dispersion |
|---|---|---|
| Twist | 35.4° | 6.3° |
| Tilt | 0° | 3.4° |
| Roll | 1.4° | 5.1° |
| Shift | 0 Å | 0.51 Å |
| Slide | 0.35 Å | 0.78 Å |
| Rise | 3.32 Å | 0.19 Å |

Sequence splits twist further. Same table, protein–DNA culled sample:
AT twist 29.3° (σ 4.5, N = 140); TA twist 37.8° (σ 5.5, N = 134).
`[verified-by-fetch]` A 36° step is the fiber ideal. Crystal steps occupy
a band several degrees wide, and the band depends on the dimer.

Drew 1981 reports a 19° bend of the helix axis over the 11 steps of the
dodecamer, attributed to end-to-end packing, and states that the bend
costs less than 0.5 kcal/mol relative to a straight helix.
`[verified-by-fetch]` The helix is stiff enough to have a repeat, and
flexible enough to bend by 19° at that cost.

Derived twists from the repeats, for comparison only `[inferred]`:
360/10.0 = 36.0°; 360/10.4 ≈ 34.6°; 360/10.5 ≈ 34.3°; 360/9.8 ≈ 36.7°.
Olson’s crystal mean 35.4° sits between the fiber 36° and the solution
~34.6°. None of these replaces the others.

## 6. What “constrained angles” means, after the sources

The chain has covalent units whose bond lengths and bond angles sit in
narrow, tabulated intervals (NAKB esds of 0.01–0.02 Å and 1–2°). The
torsions that join those units occupy named basins: A, BI, BII, Z, with
N/S pucker coupled to δ, and with syn/anti coupled to χ. The helix
parameters are the composition of those basins, and the composition has
a measured dispersion (Olson twist σ = 6.3° on 724 B-DNA steps).

That is the constrained-angle picture. The constraints are basins with
widths, secondary peaks (BI/BII, α/γ switches in Svozil and in the 2026
survey), and a pucker path that Drew already saw spanning 79°–157° in δ
inside one B-DNA crystal. A representation that stores only the fiber
centroid loses the dispersion the sources print. A representation that
stores only a continuous torsion loses the basins the sources print.

Svozil’s own summary matches this: complexes broaden the conformational
space, and the conformers still remain inside the limits defined by the
A- and B-forms. `[verified-by-fetch]` Abstract.

## 7. What the estate math actually is

Live versions, crates.io API with a User-Agent, 2026-12-31
`[verified-by-fetch]`:

| Crate | crates.io max | README / Cargo note |
|---|---|---|
| interval-core | 0.1.3 (updated 2026-12-31T11:14:54Z) | GitHub README still says Round-2 v0.1.0 |
| deterministic-transcendental | 0.1.2 | README states interval-bounded / pinned-rounding, not exact |
| root-lattices | 0.1.3 | README: f64 checks, 1e-9 tolerance |
| phi-lattice | 0.6.4 | README latest release 0.6.4 |
| penrose-lattice | 0.1.1 | binary crate, no library target |
| cyclotomic-exact | 0.1.1 | GitHub HEAD Cargo.toml still prints 0.1.0 |
| continued-fractions | 0.1.1 | exact rational continued fractions |

GitHub READMEs fetched from `raw.githubusercontent.com/SuperInstance/<crate>/HEAD/README.md`.
`[verified-by-fetch]`

### 7.1 interval-core — enclosure of a basin, after a scale is chosen

Contract, from the live README: checked i128 interval arithmetic,
outward rounding, integer endpoints, no floating point. The README’s
own sentence: endpoints are integers; results finer than 1.0 are
quantized; the enclosure is a superset of the true image and can be up
to about 1 unit wide per irrational endpoint. `[verified-by-fetch]`

A torsion in degrees is not an i128 endpoint. To put a basin into
interval-core, a scale has to be chosen first. Millidegrees make 36°
into 36000, and a 6.3° dispersion into 6300. That scale is a
`[design]` choice. The crate then encloses the scaled integers.

What interval-core can carry:

- a named basin as `[lo, hi]` in the chosen integer unit
- a measured torsion, scaled, tested for membership
- a valence interval from NAKB or from the 2026 Preferred/Allowed/Of
  Concern grades, once those grades are scaled

What it cannot carry, on the README contract:

- a circular interval that wraps ±180° without an explicit unwrap
- sub-unit resolution below the chosen scale
- a snap. Membership in `[lo, hi]` is enclosure. The snap is a separate
  decision that picks one basin.

Live README validation print, two-number form: 0 containment violations
over the 14,277 ops where containment was checked, beside 5,352/99,277
recorded ops not containment-checked. `[verified-by-fetch]` of the
crate’s own README. Those counts were not re-run here.

### 7.2 deterministic-transcendental — pinned rotation, with an exact rational side door

Contract, from the live README: Q64.64 fixed point; pinned sin/cos/exp/log;
bit-identical on x86_64 over a fixed input lattice; every transcendental
is an approximation; the crate guarantees determinism and enclosure.
sin/cos absolute error ≤ 2^−57; interval Q64 width ≤ 2^−56. Cross-arch
runtime is marked unverified in the README. `[verified-by-fetch]`

The rotation module is the part that touches DNA composition. It applies
Pythagorean-triple rotations as reduced rationals: 3-4-5, 5-12-13,
8-15-17, 7-24-25, 20-21-29, 9-40-41. Norm squared is preserved as an
exact integer identity. The README states that no exact non-axis dyadic
rotation exists. `[verified-by-fetch]`

36° is not among those triples. cos 36° = (1+√5)/4, which is irrational.
A helical step of 36° therefore cannot be an exact rotation in this
crate’s rational module. The pinned sin/cos path can evaluate sin 36°
and cos 36° with a documented enclosure, and two machines that share the
pinned constants get the same bits. That is replay of an approximate
rotation. It is the right organ for “the same helix on two devices.”
It is the wrong organ for “the twist is exactly 36°.”

Solution twist is not 36°. Wang 10.4 bp/turn is about 34.6°. A pinned
rotation of the measured twist, with the measurement family named, is
the honest use.

### 7.3 root-lattices — the certificate shape of a snap

Contract, from the live README: nearest-point quantization in A_n, D_n,
E8, with a CVP certificate. Membership of the returned lattice point is
exact integer arithmetic on rounded coordinates. The checks around that
run in f64 with a 1e-9 tolerance. A coordinate at or above 2^53 makes a
certificate fail closed. `contains_exact` and `contains_exact_half` are
the tolerance-free membership tests. `[verified-by-fetch]`

The certificate re-checks lattice membership, distance arithmetic,
distance ≤ covering radius, and local optimality against root neighbors.
That is the shape of a snap certificate: a nearest allowed point, a
deviation, and a bound the deviation must satisfy.

The lattice in the crate is a Euclidean root lattice. DNA torsion space
is a torus, and the allowed points are a finite codebook of rotamer
centroids (A, BI, BII, ZI, ZII, N, S, syn, anti), not the roots of E8.
Mapping a 7-torsion nucleotide onto E8 would be a `[scratch]` analogy
with no source in the crate README and no source in the DNA papers
fetched here.

What transfers is the certificate shape:

- codebook membership of the snapped label, decided exactly
- deviation from the snapped centroid, with a named bound
- fail closed when the deviation exceeds the bound, or when the
  measurement cannot support the bound

The 1e-9 f64 tolerance stays on the certificate. A DNA snap certificate
that reused this crate as-is would inherit that tolerance, and would
have to say so. An integer millidegree codebook with integer distance
would be a different crate.

README demo, 100k random points, certificate verified every time:
E8 covering radius 1.0000, worst observed 0.9422. `[verified-by-fetch]`
of the crate self-report. Not re-run here.

### 7.4 phi-lattice and penrose-lattice — quasicrystal order, and one algebraic contact

phi-lattice 0.6.4 README: sparse tensor algebra on Penrose cut-and-project
quasilattices; A4 / Z5 model sets; `PhiInt` arithmetic in Z[φ]; pentagon
window closed, boundary inside, tolerance 1e-12 relative to the window
radius. The README states that a quasicrystal has no Bloch momentum, and
that the crate does not establish the infinite-volume spectrum.
`[verified-by-fetch]`

penrose-lattice 0.1.1 README: a binary. Fibonacci substitution, midpoint
inflation of a seed graph, Jacobi eigenvalues, Farey and Stern–Brocot.
No library target. The tests do not check that the inflated graph is a
Penrose rhomb tiling. `[verified-by-fetch]`

DNA fiber B-DNA is a periodic helix with a 10-fold screw in the
Watson–Crick model. A periodic helix is a crystal along the axis.
Penrose order is aperiodic, with Bragg peaks from a cut-and-project
window. The shared integer 10 is a coincidence of two different
constructions: 10 residues per turn, and 10-fold diffraction of a
Penrose tiling (phi-lattice README: 81 peaks above 0.01, each with a
partner after a 36° turn). `[verified-by-fetch]` of the README’s own
diffraction print. A 36° turn appears in both places. In DNA it is the
fiber twist. In the Penrose diffraction print it is the rotational
symmetry of the peak set. Those are different 36° facts.

The algebraic contact that does survive: cos 36° = (1+√5)/4 = φ/2.
The fiber twist of the 1953 model is an angle whose cosine lies in
Q(√5) = Q(φ). phi-lattice’s `PhiInt` is exact arithmetic in Z[φ].
That lets a fiber-model rotation be written with an exact cosine in
the golden field. It does not make the helix a quasicrystal, and it
does not apply to the solution repeat 10.4, whose twist 360/10.4 is
not 36°.

cyclotomic-exact is the other exact-angle organ: arithmetic in
Q(ζ_n). A 10-fold fiber twist is a cyclotomic angle. crates.io lists
0.1.1; GitHub HEAD Cargo.toml prints 0.1.0. `[verified-by-fetch]`
That version split stays on the record. The crate was not opened
beyond the manifest this session.

continued-fractions 0.1.1 is exact rational approximation. A helical
repeat such as 10.4 is already a rational measurement with a ±0.1
error. Continued fractions can name the convergent. They do not
supply the torsion basins.

### 7.5 Mapping table

| Snap ingredient | interval-core | deterministic-transcendental | root-lattices | phi / penrose |
|---|---|---|---|---|
| Basin as a named interval | yes, after an integer scale | enclosure of sin/cos of the angle | no | no |
| Snap to nearest allowed rotamer | membership only | no | certificate shape yes; E8 codebook no | no |
| Bound on deviation after snap | width of the enclosure | sin/cos error bound | covering radius / local optimality, f64 1e-9 | window tolerance 1e-12 on phi-lattice |
| Compose a helical step | no rotation | pinned sin/cos; exact only for listed triples | no | PhiInt can hold cos 36° exactly |
| Replay the same bits on two devices | integer path, bit-identical by contract | x86_64 measured; cross-arch unverified | f64 path | f64 path |
| Aperiodicity | no | no | no | yes, and DNA fiber helices are periodic |

## 8. The representation that survives

`[design]` A nucleotide conformation is a record with four layers.

1. **Rigid layer.** Bond lengths and bond angles, each as a scaled
   integer interval taken from a named valence table (NAKB 1996, or the
   2026 Preferred/Allowed/Of Concern grade). interval-core holds the
   interval. A value outside the named grade fails.

2. **Basin layer.** A discrete label for the joint state: pucker N or S,
   χ anti or syn, phosphate BI or BII, helix family A or B or Z. The
   label is the snap. The centroid of the label is taken from a named
   table (fiber Saenger, Svozil cluster mean, or 2026 circular mean),
   and the table name travels with the centroid. Mixing tables without
   naming them is how 36° and 10.5 got collapsed.

3. **Deviation layer.** The measured torsion, scaled to the same integer
   unit as the basin interval. The certificate prints the label, the
   centroid, the measured value, the deviation, and the basin half-width.
   The snap holds when the deviation is inside the half-width. The snap
   fails closed when it is outside every basin, or when two basins both
   claim it (the BI/BII boundary is the first such case).

4. **Composition layer.** Helix twist and rise are derived from the
   snapped labels plus the measured step parameters, and the receipt
   prints the measurement family: fiber, solution mixed-sequence,
   solution alternating C–G, or crystal survey, with N and dispersion.
   A pinned rotation may evaluate the step. An exact rotation is
   available for the 1953 fiber model through Q(ζ_10) or Q(φ), and is
   unavailable for a Pythagorean triple at 36°.

The CVP certificate from root-lattices is the template for layer 3.
The integer interval from interval-core is the template for layers 1
and 3 after scaling. The pinned transcendental is the template for
replaying layer 4. PhiInt / cyclotomic-exact are the template for the
special case of the 10-fold fiber model.

Two best bets, both `[design]`, neither built:

**Bet A — rotamer-basin certificate.** Input: one nucleotide’s seven
torsions and a named centroid table. Output: a label, a deviation
vector, and a pass/fail against pre-registered half-widths. Kill: a
torsion placed outside every half-width must fail; a torsion placed on
a Svozil BI centroid must pass with deviation 0 in the scaled unit; a
torsion on the BI/BII boundary must fail closed rather than pick a
label by rounding.

**Bet B — helix-family receipt.** Input: a claimed triple
(n, twist, rise). Output: the measurement family, N, and dispersion,
or a refusal. Kill: a receipt that prints 10.5 / 3.4 / 36 with no
family and no dispersion must be refused. Wang 10.4 ± 0.1, Olson
35.4° (σ 6.3, N = 724), and Watson–Crick 10 / 36° / 3.4 Å must remain
three receipts.

## 9. Limits of this note

- No DNA coordinate file was parsed. All structural numbers are
  source prints.
- JenaLib torsion and BI/BII pages timed out twice; those pages are
  unused.
- PNAS HTML for Wang 1979 and Drew 1981 timed out; PubMed abstracts
  and the Drew PMC page were fetched instead. The docksci reprint of
  Wang 1979 was also fetched and agrees on 10.4 ± 0.1.
- Crate tests were not re-run. README contracts are source reads.
- cyclotomic-exact was version-checked only.
- yang expand, counterpoint, and reframe returned tool errors; the
  ideation in sections 7–8 is from the fetched contracts and papers.
- This is not a molecular model, not a force field, and not a claim
  that DNA is a root lattice or a Penrose tiling.
- The flagship civilization is unchanged by this note. The transferable
  piece is the receipt shape: a discrete snap, a named table, a
  deviation, and a bound.

## 10. Sources fetched this session

- IUPAC pnuc2, `https://iupac.qmul.ac.uk/misc/pnuc2.html`
- NAKB nucleotides, `https://nakb.org/basics/nucleotides.html`
- NAKB valence geometry, `https://nakb.org/basics/valencegeometry.html`
- Watson & Crick 1953, NHGRI scan of Nature 171:737
- Wang 1979, PubMed 284332 abstract; docksci reprint of PNAS 76:200
- Peck & Wang 1983, PubMed abstract, DOI 10.1073/pnas.80.20.6206
- Drew et al. 1981, PMC319307
- Olson et al. 1998, PMC21613
- Svozil et al. 2008, PMC2441783
- Archambault et al. 2026, PMC13365949
- Černý et al. 2026 valence geometry, PMC12791123
- Altona & Sundaralingam 1972 PDF
- Gelbin et al. 1996 PDF
- Olson/Bansal/Dickerson Tsukuba 2000 PDF, NAKB
- Srinivasan et al. 2009, PMC3016052
- Bansal 2003, IISc eprint `dna.pdf`
- Vanderbilt reprint of Saenger torsion Table 2.5
- crates.io API and GitHub READMEs for the seven crates named in §7
