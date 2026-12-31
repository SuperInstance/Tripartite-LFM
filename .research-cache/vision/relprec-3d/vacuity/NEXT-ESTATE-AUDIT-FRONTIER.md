# NEXT-ESTATE-AUDIT-FRONTIER — unaudited crates most likely to harbor vacuous constraints or overclaims

Access date: 2026-12-30 local / 2026-12-31 UTC. Lane: grok4. Ideation write: 2026-12-31T07:43Z. One-lens evidence, not a fleet verdict and not a Clay verdict.

This note ranks the next vacuity audit. It does not re-run a crate, start a contents walk, or rewrite `VACUITY-CENSUS.md`. Numbers and sentences below were re-read from landed files for this write. `[measured]` means that re-read. Crate RESULTS counts remain crate self-reports. No vacuous fraction is invented.

## What “unaudited” means here

`VACUITY-CENSUS.md` already scores pose-band-cert, motion-replay-cert, engine-drift, fidelity-cert, interval-core, weight-journal, deadband-link, cert-telemetry, inverse-pull, udg-verifier, anytime-valid, anytime-valid-quantized, clipspan, and band-journal. Those rows stay on the census. This frontier is the published certificate and exact-check set the census never scored for vacuous ACCEPT or overclaim.

Estate NS audits opened several of these crates and asked only whether a body certifies a continuum Navier–Stokes residual. That question is closed on the opened bodies. Vacuity and overclaim were not scored.

## Five diseases used for the ranking

From `constraint-vacuity-lint` RESULTS, the disease table `[measured]`:

| id | disease |
|---|---|
| D1 | a constraint naming no constructible failure mode |
| D2 | a right derived from its own subject matter |
| D3 | an undefined predicate under negation-as-failure |
| D4 | an inverted permission |
| D5 | a prohibition unreachable by construction |

A crate ranks high when a published “certified”, “exact”, “accepted”, or success sentence can be read as a right, and the landed source either derives that right from the same computation, omits the failure denominator, or lets the default path skip the exact check the headline names.

## Ranked shortlist

### 1. `mpc-certified` — D2, with D1 on the published flag

Landed README title: `mpc-certified — receding-horizon control that certifies its own solve`. Line 3 says `certified` is checkable. `[measured]`

Landed `src/lib.rs:280` writes the flag inside the solver: `certified: kkt < 1e-6 && violation <= 1e-12`. The crate test at `:340` asserts `sol.certificate.certified` on its own fixture. `[measured]` `CERTIFIED-EXTRA-AUDIT.md` records that `RESULTS.md` returned HTTP 404. `SPECTRAL-EXTRA-BODIES-AUDIT-CHECK.md` records that landed `mpc-certified` has no `fn verify`.

The certificate is the solver’s own residual against two fixed thresholds. That is D2: the right is derived from the same solve it certifies. The published flag also names no constructible uncertified campaign, which is the D1 shape. Rank 1 because the crate name, the README title, and the flag all say certified, and the landed body has no independent re-derivation and no RESULTS companion.

### 2. `info-geometry-cert` — D2, with an honest limit that the headline outruns

Landed README lines 5-6: each routine returns “the residual that proves the theorem applied”. Line 51: “Certificates are numeric residuals (f64), not formal proofs.” `[measured]`

Landed `src/lib.rs:301-312` is `ProjectionCert` with `ok(tol)` requiring `constraint_residual < tol && simplex_residual < tol`. `pythagorean_residual` is `:319-321`. `[measured]` `RESULTS.md` was HTTP 404 on the certified-extra pass.

The residual is computed by the same projection it certifies. That is D2. The limits sentence is honest. The headline “proves the theorem applied” is the overclaim to audit. Rank 2, just behind `mpc-certified`, because the README already names the numeric-residual limit.

### 3. `pythagorean-hodograph` — D4 on the default install line

Landed README lines 3-7: “certified exactness” and a PH verifier that “decides — over ℚ, no tolerances”. Lines 11-12 then show the default dependency as `pythagorean-hodograph = "0.2"` marked `# f32/f64`, with `features = ["exact"]` commented as the exact-rationals line. `[measured]`

Landed GitHub `Cargo.toml:18` is `default = ["std"]`. Line 27 is the optional `exact` feature. `[measured]` `docs/PUBLICATIONS.md:50` reprints “certified exactness”.

The headline grants an exact decision. The default feature set is the float path. That is the D4 shape: the published permission is the float crate, while the exact check is opt-in. Rank 3 because a reader who follows the first install line never enables the verifier the headline describes.

### 4. `cyclotomic-exact` — D1 on the GitHub overflow sentence

Landed GitHub README `:91-92` still says “~1/3 of random small-coefficient division samples come back typed `Overflow`”, with no sample count. `[measured]`

Landed RESULTS `:85` prints `5,343/16,500 samples typed Overflow`. RESULTS `:104` still restates “~1/3”. The 0.1.1 tarball README `:91-92` prints `5,343 of 16,500 sampled divisions with coefficients in [-8, 8] come back typed Overflow — 32.4%`. `[measured]`

The exact arithmetic claim is real on the rational-divisor fast path. The GitHub overflow sentence names a failure class and omits the constructible sample count. That is D1 on the published GitHub text. Downstream, landed `udg-verifier` `src/verify.rs:7-9` never accepts an `IntervalOnly` overflow; it reports undecided and rejects. The frontier audit has to keep those two paths separate: Hadwiger–Nelson sevenths versus general-element division.

### 5. `continuity-cert` — D2 on “legitimate continuation”

Landed README line 3: “Provable identity continuity across instantiations”. Lines 20-21: `Continues` means predecessor evidence present, evolution consent present, chain linkage valid, and “A legitimate continuation.” `[measured]`

Landed `src/lib.rs:95-100` says the crate does not verify consent or witness signatures yet: presence of attestation digests is checked, and `Continues` says chain linkage and consent hold. RESULTS `:101` lists real signature verification as stage 2. `[measured]`

The continuation right is derived from the successor chain plus presence of the same attestations the record carries. That is D2. The source discloses the signature gap. The README headline “provable” and “legitimate continuation” is the overclaim to audit.

### 6. `csfl-sync` — D1 on the published success rate

Landed crates.io 0.1.3 README `:88-89`: the uniform policy “succeeds within a budget of exactly K droplets 29.5 % of the time instead of 0 %”. The sentence names K = 64. It names no trial count. `[measured]` `DOC-SWEEP.md` already flagged this sentence as high-severity missing-denominator.

A success rate with no constructible trial denominator is the D1 shape on a published measurement. This crate is a sync policy, and the vacuity census never scored it. Rank 6 because the defect is a missing companion on a rate, and the later loss-table sentences in the same README do carry trial counts.

### 7. `lean-export-index` — D4 on the teaser, companion present later

Landed README `:61` is the comment `# Reproduce con-ron's 69.0% accepted boundary as a calibrated arena-capacity prediction`. Lines 200-202 state that con-ron accepted `1,598,150 of 2,314,919 declarations = 69.037%`, that the cutoff is bracketed, and that `69.0% is the accepted lower bound, not an exact boundary`. `[measured]`

Calling a coverage lower bound an “accepted boundary” is the D4 shape on the teaser line. The same README later prints the denominator and the bracket, so this ranks below the crates whose companion is absent from the published text. `DOC-SWEEP.md` already recorded the teaser-versus-table split.

## Lower-priority names, with the reason they wait

- `lll-certified` landed `src/lib.rs:16-18` already splits exact `i128` lattice identity from the `f64` reducedness check. `verify` `:142-156` uses tolerance `1e-6`. The honesty split is printed. Audit after the seven above, and score the float Lovász check as its own row.
- `spectral-gap-cert` landed README `:66` states exact conductance `n ≤ 24`, refused beyond. `src/lib.rs:89` is `MAX_EXACT_N: usize = 24`. The bound is printed. The remaining question is whether an issued λ₂ enclosure can be vacuous, which needs a width census this note does not invent.
- `mixing-certificates` landed `src/lib.rs:313-317` returns `Result<MixingCertificate, CannotCertify>`. Line 31 says the refusal is the product. The README title says certify or refuse. Overclaim risk is lower if the refusal count ships beside the bound count. That companion is still unpublished here.

Already-censused GAP rows stay on `VACUITY-CENSUS.md`. This frontier does not reopen G1–G12.

## Audit method

One crate at a time. Bounded read of the published README, the default Cargo features, the function that emits certified / exact / Continues / ACCEPT, and RESULTS if the file exists. No estate-wide contents walk. No hours-long build.

For each shortlisted crate, write five rows:

1. D1. Name the constructible failure the published constraint claims to catch, and the campaign count that tried it. If the README states a rate or an overflow share with no denominator, the row stays GAP until the count is on the same line.
2. D2. If the certificate is a threshold on a residual the same routine just computed, record that. Require an independent re-derivation, or a planted violation that flips the flag. A self-assert inside the solver is scaffolding.
3. D3. If a refusal, overflow, or undecided path is treated as success under a missing predicate, name the predicate.
4. D4. If the default feature, default policy, or teaser sentence grants a stronger permission than the body check, record both lines.
5. D5. If the published prohibition cannot fire on the default path, or fires only past a bound the README omits, record the bound.

Two-number law on every scored crate: certified / ACCEPT / success count beside refused, overflow, undecided, or threshold-fail, in the same unit. Both numbers or neither. A missing companion stays GAP. No vacuous fraction is filled in from a nearby crate.

Kill for leaving the shortlist: the published sentence names the limit, and a landed RESULTS row or an independent `verify` prints the companion in the same unit. `cyclotomic-exact` tarball README `:91-92` already meets that kill for the overflow pair; the GitHub README sentence does not. `lean-export-index` README `:200-202` meets it for the coverage pair; the `:61` teaser does not.

Order of work: `mpc-certified`, `info-geometry-cert`, `pythagorean-hodograph`, `cyclotomic-exact`, `continuity-cert`, `csfl-sync`, `lean-export-index`. Then the three lower-priority names.

## Limits

- No crate test was re-run. Every count above is a landed self-report or a landed publications line.
- No new HTTP fetch was made for this note.
- `VACUITY-CENSUS.md` was not edited.
- Fleet band-vacuity percentage remains not computable.
- This ranking is one-lens ideation. A later audit can move a crate once the D1–D5 rows are filled from a fresh read.
