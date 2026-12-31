# GROK FINDINGS BANKED — metric-scaffolding, next-audit frontier, live versions (2026-12-31)

Root bank of three grok ideation/audit deliverables (grok2 + grok4), pulled from the
gitignored `.research-cache/` into the tracked record. Source files:
`.research-cache/clay-ns/grok2/METRIC-SCAFFOLDING-AUDIT.md`,
`.research-cache/vision/relprec-3d/vacuity/NEXT-ESTATE-AUDIT-FRONTIER.md`,
`.research-cache/clay-ns/grok2/ESTATE-AUDIT.md` (CONVERGE synthesis). One-lens grok evidence,
not a fleet verdict; crate RESULTS counts remain crate self-reports. Labels preserved.

---

## 1. Metric-scaffolding audit — phenomenon rate vs enforcement-loop rate

**The rule (generalizes the tick-0 lesson):** a published certificate metric measures the
**phenomenon** when numerator and denominator are events of the claimed object, with refused/
skipped/excluded trials printed beside it. It measures the **scaffolding** when the denominator
is the harness's own generated trials, the subset the checker chose to decide, or a clean
self-replay — and the published sentence treats that fraction as the certificate's reliability.
**Both numbers, or neither.**

Tick-0 anchor: published trust rate 845 build / 295 break = 0.349× vs 2× bar; the censoring
audit splits 169 build events / 64 break / 111 reparation builds (111/169 = 65.7% reparation
labour by excluded parties). Uncensored 64/169 = 0.379× still far below 2× — the falsification
survived; the lesson is that a rate whose numerator/denominator includes the checker's own
refusal/skip/repair/self-replay loop is not yet a rate about the phenomenon.

**Five estate cases (corrected metric beside the published one):**

1. **interval-core** — published "0 violations / 99,277 ops". RESULTS splits: ops 99,277,
   containment_checked 14,277, skipped_reference 5,352, violations 0. Corrected: containment
   violations / containment_checked = **0/14,277**, beside skipped_reference/ops = 5,352/99,277
   and skipped_ref_overflow/conformance = 21/2,634. The 370 matched typed errors are the suite
   confirming its own error paths (scaffolding), not containment. [measured re-read]
2. **determinism-harness** — published "30,000/30,000 localized, ≥99.9%". RESULTS: whole-log
   localized 2,779/6,000 = 0.463, decode-rejected 3,192, machine-refused 29 (sum 6,000).
   Corrected: undetected/whole-log = **0/6,000**, localized/reached-replay = **2,779/2,779**,
   beside decode-rejected 3,192/6,000 and machine-refused 29/6,000. Clean-replay 0 drifts over
   60,000×3 is harness self-agreement, labeled scaffolding. [measured re-read]
3. **inverse-pull** — REGIME-TABLE:804 "exact 139,361, mismatch 0, decided 139,361, refused 780,
   overflow 263,752". mismatch/decided = 0/139,361 is the decision loop. Corrected: exact/all =
   **139,361/403,893** (≈0.345), beside refused 780/403,893 and overflow 263,752/403,893 (≈0.653).
   [measured re-read]
4. **udg-verifier** — published "100,000/100,000 mutation rejection, 0 false accepts". The
   100,000/100,000 is mutations constructed to be rejected (the rejection loop). "0 false accepts"
   has no valid-case denominator on that row. Corrected: false-accepts/valid-cases (valid set
   named: G418 golden 2,072 unit pairs from 87,153; synthetic Moser 11/11, wheel 12/12, rhombus
   5/5), beside mutation-rejections/named-class = 100,000/100,000. [measured re-read]
5. **weight-journal** — published "18,413/18,413 single-byte tamper catch with exact-index
   localization". RESULTS: 18,413/18,413 catch (single-byte XOR 0x01, one 64-record fixture)
   has exact-index cell `—` (decode/verify rejection); exact-index localization is actually
   **64/64** (32-record probe) and **17/17** (16-record slab). The 1,000-record exhaustive sweep
   was NOT run (randomized 1,000/1,000 samples it). Corrected: catch/mutations per operator+fixture
   18,413/18,413 and 1,000/1,000, beside exact-index 64/64 and 17/17; unrun exhaustive sweep named
   excluded. Localization is NOT 18,413/18,413. [measured re-read]

**Action:** these are README/RESULTS overclaim defects in live crates — the published headline
attaches a phenomenon claim to a scaffolding denominator. Fix = print the corrected phenomenon
fraction with its exclusion companions (two-number law). Queue as a docs sweep (B-grade style).

---

## 2. Next estate-audit frontier — unaudited crates ranked by vacuity/overclaim risk

The vacuity census scored pose-band-cert, motion-replay-cert, engine-drift, fidelity-cert,
interval-core, weight-journal, deadband-link, cert-telemetry, inverse-pull, udg-verifier,
anytime-valid(-quantized), clipspan, band-journal. This frontier is the published certificate /
exact-check set the census never scored for vacuous ACCEPT or overclaim. Diseases D1–D5 from
constraint-vacuity-lint. Ranked shortlist:

1. **mpc-certified — D2 (+D1 on the flag).** README "receding-horizon control that certifies its
   own solve"; src/lib.rs:280 sets `certified: kkt < 1e-6 && violation <= 1e-12` INSIDE the
   solver; test:340 asserts the flag on its own fixture; no `fn verify`; RESULTS.md HTTP 404.
   The certificate is the solver's own residual against fixed thresholds = D2 (right derived
   from the same solve it certifies); no constructible uncertified campaign = D1 shape. **Rank 1.**
   (grok2 dispatched to audit this 2026-12-31.)
2. **info-geometry-cert — D2, headline outruns honest limit.** README "the residual that proves
   the theorem applied"; lib.rs:301-312 ProjectionCert.ok(tol) = constraint_residual<tol &&
   simplex_residual<tol, computed by the same projection. Limits sentence honest ("numeric
   residuals f64, not formal proofs"); the headline "proves the theorem applied" is the overclaim.
3. **pythagorean-hodograph — D4 on the default install line.** Headline "certified exactness…
   decides over ℚ, no tolerances"; default dependency line is the f32/f64 path, `features=["exact"]`
   commented out; Cargo default=["std"], exact opt-in. A reader following the first install line
   never enables the verifier the headline describes.
4. **cyclotomic-exact — D1 on the GitHub overflow sentence.** GitHub README "~1/3 of random
   small-coefficient division samples come back typed Overflow" with no sample count; RESULTS
   prints 5,343/16,500 (32.4%); the 0.1.1 tarball README has the count, GitHub text omits it.
   Keep Hadwiger–Nelson sevenths vs general-element division paths separate (udg-verifier never
   accepts IntervalOnly overflow).

**Action:** audit mpc-certified first (in progress), then info-geometry-cert, pythagorean-hodograph,
cyclotomic-exact. Each = bounded D1–D5 read + two-number companion; a real defect → minimal fix.

---

## 3. Live-version table (grok2 ESTATE-AUDIT CONVERGE, fetched 2026-12-31 ~06:38Z)

Method: gh api repos/SuperInstance/<name> default-branch manifest + crates.io API. [verified-by-fetch].
No clone/test/compile. HTTP 403 ≠ 404. Pulled into docs/ESTATE-AUDIT-2026-12-30.md.

| Repo | GitHub live | crates.io max | note |
|---|---|---|---|
| interval-core | 0.1.2 | 0.1.2 | enclosure kernel after integer scaling |
| honest-core | 0.1.2 | 0.1.2 | claim wrapper |
| exact-units | 0.1.2 | 0.1.2 | viscosity/pressure bookkeeping |
| continued-fractions | 0.1.1 | 0.1.1 | CFL / float audit |
| deterministic-transcendental | 0.1.2 | 0.1.2 | deterministic replay phases |
| e-process | 0.1.4 | 0.1.4 | peek-safe residual monitor |
| e-fixed | 0.1.1 | 0.1.1 | metal path (deps honest-core 0.1.1 vs live 0.1.2) |
| spectral-gap | 0.1.2 | 0.1.2 | mesh-graph diagnostic |
| spectral-gap-cert | 0.1.3 | 0.1.3 | small-graph expansion receipt |
| certified-spectral-gap | 0.1.1 | 0.1.1 | small dense receipt |
| mixing-certificates | 0.1.1 | 0.1.1 | mixing bound or refusal |
| root-lattices | 0.1.3 | 0.1.3 | quantization, not NS |
| pose-band-cert | 0.1.0 | 0.1.0 | certificate-stack sibling |
| clipspan | 0.1.1 | 0.1.1 | interval-trig sibling |
| fidelity-cert | 0.1.1 | 0.1.1 | enclosure pattern |
| fleet-cert | 0.1.0 | 0.1.0 | GGUF file CLI |
| determinism-cert | Rust 0.1.2 / Python 0.1.0 | 0.1.2 | CPU/GPU replay receipt |
| lean-trust-scan | 0.1.6 | 0.1.6 | Lean artifact triage |
| claim-surface | 0.1.6 | 0.1.6 | claim extractor |
| statement-fidelity | Python 0.2.0 | HTTP 404 | statement audit |
| verdict-log | 0.1.4 | 0.1.4 | audit ledger |
| no-exec-assert | 0.1.1 | HTTP 404 | Lean scan sibling |
| lexer-conformance-corpus | 0.1.0 | 0.1.0 | golden token-diff harness |
| lean-export-index | 0.1.5 | 0.1.6 | NDJSON index |
| lll-certified | 0.1.0 | 0.1.0 | exact i128 identity receipt |
| mpc-certified | 0.1.0 | 0.1.0 | f64 KKT flag (frontier #1) |
| info-geometry-cert | 0.1.0 | 0.1.0 | f64 residual receipt (frontier #2) |
| weight-audit-kit | 0.1.0 | 0.1.0 | weight audit |
| bvh-canon | 0.1.0 | 0.1.0 | BVH byte identity |
| motion-replay-cert | 0.1.0 | 0.1.0 | motion-program digest |
| deadband-link | 0.1.3 | 0.1.4 | telemetry deadband |
| weight-journal | 0.1.2 | 0.1.2 | weight-edit journal |
| verdict-weight | 0.1.1 | 0.1.1 | weight verdict |
| phi-lattice | 0.6.4 | 0.6.4 | A₄ / Penrose graph diagnostic |
| hodge-exact | 0.1.0 | 0.1.0 | exact rational split on a 2-complex |
| conservation-spectral-core | 0.2.1 | 0.2.1 | graph Laplacian diagnostic |

**Live splits remaining:** deadband-link GH 0.1.3 vs crates 0.1.4; lean-export-index GH 0.1.5 vs
crates 0.1.6; determinism-cert Python 0.1.0 vs Rust/crates 0.1.2. e-process and phi-lattice agree
GitHub↔crates (0.1.4 / 0.6.4). Earlier draft phi-lattice 0.6.3 is stale. No audited crate certifies
a continuum Navier–Stokes residual (the NS question is closed on opened bodies).

---

## 4. Missions delivered 2026-12-31 (grok2 + grok3, bounded)

### mpc-certified audit (grok2, MPCCERT-AUDIT.md, push 066270da) — VERDICT: D2 confirmed
**The `certified` flag is a self-graded threshold, not an independent certificate.** [measured]
`solve_warm` (src/lib.rs:250-281) recomputes the gradient-mapping residual `kkt` and box violation
on the returned `u`, then writes `certified: kkt < 1e-6 && violation <= 1e-12` (line 280) in the
SAME function. No `fn verify` exists (public surface: solve, solve_warm, step). `Certificate` fields
are public; the audit constructed `Certificate { kkt_residual: 1.0, max_violation: 1.0, certified:
true }` and the type accepts it — nothing rejects a disagreeing flag. README "certified is checkable"
overclaims; the README status line "not yet on crates.io" is stale (live 0.1.0, published
2026-12-27T23:30:06Z, tarball sha256 21702a30… matches registry, GitHub HEAD 98adc7aa byte-identical).
RESULTS.md HTTP 404. **Fix:** add an independent `verify` that recomputes the residual from the
problem + returned inputs OUTSIDE the solve and refuses a disagreeing flag; correct the README
overclaim + stale status; add a RESULTS companion. Queue as mpc-certified 0.1.1 (root publishes).

### G4 adjudication (grok3, G4-ADJUDICATION.md, push 7b65de3) — RESOLVED
The landed fidelity-cert MVP harness (tests/mvp_enclosure.rs, md5 422ce9f3…, byte-identical in
repofix2/sync/repos and the cargo registry copy) was re-run unmodified (--release --locked --offline,
rustc 1.99.1, seed 0x5EED_F1DE_0001_0001, 5 kinds × 20,000 = 100,000 blocks, 3.2M elements).
The code gate counts `over_step` at ratio **> 1.01** (line 213); RESULTS.md:68 labels it "exceeded
the format step" which is ratio **> 1.00**. Correct two-number pair from the re-run: [measured]
- **14,231 / 100,000** blocks have max_bound/scale **> 1.00** (the format step).
- **0 / 100,000** blocks have max_bound/scale **> 1.01** (the code gate).
All 14,231 above 1.00 sit in (1.00, 1.01]; the landed maximum 1.004464525 is inside that interval.
The second landed stdout (20,000 over the format step, block ratio max 127.061607361) was **NOT
reproduced** by the landed harness — it is from a different/unreproduced run. **Fix:** fidelity-cert
RESULTS must print 14,231/100,000 at >1.00 beside 0/100,000 at >1.01, correct the threshold label,
and mark the 127.06 stdout unreproduced. Queue as fidelity-cert 0.1.2 (root publishes).

## 5. Actionable fix queue (from §§1–4)

1. **mpc-certified 0.1.1** — independent `verify` + README overclaim/status fix + RESULTS (D2). [grok2]
2. **fidelity-cert 0.1.2** — G4 corrected pair + threshold label + unreproduced-stdout note. [grok3]
3. **Metric-scaffolding docs sweep** — interval-core, determinism-harness, inverse-pull, udg-verifier,
   weight-journal: print the corrected phenomenon fraction with exclusion companions (§1).
4. **Next-audit frontier** — info-geometry-cert (D2), pythagorean-hodograph (D4), cyclotomic-exact (D1)
   after mpc-certified (§2).
5. **rooms sibling follow-up** — larger model + counterbalanced candidate order; establish recognition
   before v2 N0/N1 (see ROOMS-SIBLING-VERDICT.md). [grok4]

