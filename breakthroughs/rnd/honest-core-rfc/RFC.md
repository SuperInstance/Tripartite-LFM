# honest-core 0.2.0 design RFC

Runner: `honest-core-02-rfc`. Date: 2026-12-30. Scope: **design only** — one
demonstration branch, no publishing, no pushes, nothing released.

Working directory: `breakthroughs/rnd/honest-core-rfc/`

- `honest-core/` — clone of `SuperInstance/honest-core`, demo branch
  `rfc/0.2.0-additive-demo` off tag `v0.1.1` (`27bf87c`, verified
  byte-identical to the published registry source), one commit `f5c1a4e`.
- `consumer-check/` — byte-identical copies of the four honest-core consumers,
  used for the recompile gates (§4). `pose-band-cert/` there carries the
  original `Cargo.lock` restored; `Cargo.lock.patched-0.1.2` records the
  patched resolution.
- `RFC.md` — this file.

Evidence labels, the house convention (motion-replay-cert `RESULTS-L3.md`
header, cert-telemetry `SPIKE-RESULTS.md`): **[proved]** read in a cited file
· **[measured]** observed by a command this session · **[design]** our choice
· **[inferred]** reasoned, not executed.

---

## 0. Summary

Four consumer lanes recorded eleven distinct strains against honest-core 0.1.1
(plus one confirmed fit and one transport-layer strain). Decisions:

| # | Strain (source) | Severity | Decision |
|---|---|---|---|
| S1 | `&'static str` kind/unit force a closed unit table (pose §6.1; clipspan §8 inherited) | M | **(c) reject-with-doc** |
| S2 | `Value` i64/u64 vs i128 arithmetic (pose §6.2; clipspan §8 inherited) | L | **(c) reject-with-doc** |
| S3 | No motion kinds in the refusal vocabulary (pose §6.3; clipspan §8 inherited; replay §5) | H | **(b) 0.2.0** — append `OutOfBand`, `NoBand` |
| S4 | `Cert` cannot say where a bound was measured (pose §6.4, §9.4; clipspan §8.2 place) | H | **(a) additive — demonstrated** (§4): `WhereMeasured` + `CertRow` |
| S5 | `Rule` fixes `output_unit`; one rule per unit (pose §6.5, §8 amendment 1) | M | **(c) reject-with-doc** |
| S6 | `Provenance` fits (pose §6.6) | — | confirmed fit, no action |
| S7 | `Verdict::Accept` cannot carry evidence (clipspan §8.1) | H | **(b) 0.2.0** — `Verified` variant or non_exhaustive Verdict |
| S8 | Per-frame boxes have no certificate carrier (clipspan §8.2) | M | **(c) reject-with-doc** — consumer-side carrier; digest-bind via chain rows |
| S9 | Exact-mode `readings: 0` needs the mode field (clipspan §8.3) | L | **(c) reject-with-doc** — consumer report schema |
| S10 | Band unit is the file's unlabelled unit (clipspan §8.4; pose §9.3) | L | **(c) reject-with-doc** — upstream format gap |
| S11 | No canonical cert-row encoding; 32-byte wire cap (cert-telemetry) | M | **(a) additive** for a chain-row encoding (demonstrated); **(c)** for the transport cap |

Headline facts, all [measured] this session unless marked [proved]:

1. The fleet's pin shape is uniformly caret: all **8** published honest-core
   consumers require `^0.1.1`; **zero exact pins** exist anywhere. A 0.2.0
   release forces no migration; the cost is vocabulary fragmentation and
   opt-in source fixes (§5).
2. `Refusal` is already `#[non_exhaustive]` [proved: registry
   `src/verdict.rs`]; no shipped consumer matches it directly, so new refusal
   kinds are mechanically source-compatible — but the crate's own SPEC §3 and
   `verdict.rs` module doc declare new kinds a minor version, so they ship in
   0.2.0 anyway.
3. `Verdict` is **not** `#[non_exhaustive]` [proved], and exactly two fleet
   sites match it exhaustively (pose-band-cert `campaign.rs:177-226`,
   cert-telemetry `cert.rs:35-38`) [proved]. Those two sites are the entire
   breaking surface of any new `Verdict` variant (§3).
4. The additive candidate works end-to-end: honest-core 0.1.2 demo branch is
   green on its own suite (28 tests incl. MSRV 1.70, clippy 1.101.0, fmt), and
   pose-band-cert — byte-identical copy, lock moved aside — compiles and passes
   **35/35 tests incl. the SHA-256-pinned goldens** against it (§4).

---

## 1. Strain register

Every recorded strain, verbatim, with file:section. Sources read in full this
session [proved]. A grep of all `RESULTS*`/`SPIKE-RESULTS*` files under
`breakthroughs/rnd/` for `honest-core` found exactly these four files (plus
the packaged tarball copy of motion-replay-cert's RESULTS-L3): no other lane
recorded honest-core friction [measured: grep]. bvh-canon, cyclotomic-exact,
engine-drift, ns-lean-bridge and umpdelta-spike declare no honest-core
dependency [proved: their Cargo.tomls].

### From pose-band-cert `RESULTS-L2.md` §6 "Where `honest-core`'s vocabulary strains"

**S1** — §6.1: "**`Cert::unit` and `Cert::kind` are `&'static str`.** A band
declares its unit as data, so the unit has to come from a closed table that
also fixes the fixed-point width (`q16-unit` names both the unit and the
width). A manifest that names its own unit string cannot be certified without
an `honest-core` change."

**S2** — §6.2: "**`Value` is `i64 / u64`; this crate's arithmetic is `i128`.**
A bound that does not fit is refused as `REFUSE-INFEASIBLE` rather than
rounded into one."

**S3** — §6.3: "**The refusal vocabulary has no motion kind.** Out-of-band is
reported as `REFUSE-DELTA` ('a change that would breach a declared horizon'),
a missing band as `COULD-NOT-LOOK`, and an uncertifiable measurement as
`REFUSE-UNCERTIFIED-CLAIM`. `REFUSE-OUT-OF-BAND` and `REFUSE-NO-BAND` would be
an `honest-core` minor version, which this lane was told not to make."

**S4** — §6.4: "**`Cert` has nowhere to say where a bound was measured.** The
offending channel and frame live in `BandReport`, outside the certificate, so
a consumer that reads only certificates cannot locate the violation."
Related wish, §9.4: "**`BandReport` is not a chain row.** Every report is
digest-bound to the bytes it judged, but reports are not yet appended to a
`honest_core::Chain`. L5 and any fleet telemetry would want that."

**S5** — §6.5: "**A composed bound needs one `Rule` per unit.** `Rule` fixes
its `output_unit`, so an enclosure-width certificate composed from a source
width and an edit width would need nine rules for the nine units. The composed
certificate was dropped before implementation for that reason (§8, amendment
1); the three measured certificates ship instead."

**S6** — §6.6 (confirmed fit, recorded for completeness): "**`Provenance`
fits, and was used.** … The crate does not currently emit a provenance label
on the report — that is a small follow-up, not a strain."

### From clipspan `RESULTS-L5.md` §8 "honest-core friction — adding to L2's strains"

Inherited, verbatim: "L2's strains (RESULTS-L2.md §6) are inherited unchanged:
`&'static str` kinds/units force the closed unit table (clipspan uses
pose-band-cert's); `Value` is i64/u64 while the arithmetic is i128
(`value_in_unit` refuses `BoundNotRepresentable` → `REFUSE-INFEASIBLE` rather
than rounding); the refusal vocabulary has no motion kind (clipspan maps onto
`REFUSE-MALFORMED`/`REFUSE-INFEASIBLE`/`REFUSE-UNCERTIFIED-CLAIM`/
`COULD-NOT-LOOK` exactly as §8 declares); and `Cert` has nowhere to say where
a bound was measured."

**S7** — §8.1: "**`Verdict::Accept` cannot carry its evidence.** Accept here
means 'the boxes were computed and are sound by construction'; the independent
50-digit containment proof lives outside the certificate system, in
`target/campaign/` and this file. A consumer reading only the verdict cannot
distinguish *computed* from *independently verified*. An evidence attachment on
Accept (or a `Verified` verdict) would be an honest-core minor version, which
this lane was told not to make."

**S8** — §8.2: "**Per-frame boxes have no certificate carrier.** `Cert` bounds
one `Value`; the clipspan hull gets three axis-width certificates, but the
per-frame boxes — the actual C1 evidence, 7,200 of them per chain — live in a
JSON annex no certificate binds. This is L2's strain 4 in a new place: the
digest binds the inputs, not the per-frame output."

**S9** — §8.3: "**The enclosure-cost vocabulary assumes interval readings.**
In `ChainMode::Exact` the report shows `readings: 0, source_width_q: 0`, which
is true (there is no source enclosure on the exact path) but indistinguishable
from 'nothing was read' without the mode field. A consumer must read `mode` to
interpret `enclosure`."

**S10** — §8.4: "**The band's unit is the file's unlabelled unit.** L2 §9.3's
wish — a band in millimetres — is still open: clipspan certifies in file units
and says so; a physical tolerance would need a unit declaration the BVH format
does not carry."

### From motion-replay-cert `RESULTS-L3.md` §5 "Honest limitations"

**S3-cluster** — §5: "**The refusal vocabulary is borrowed, not extended.**
Motion-specific kinds (`UndeclaredFormat`, `PoseSpaceUncertified`) would be new
`honest-core` variants, which is a minor bump of a crate this lane does not
own. The mapping used instead is declared in the README: `REFUSE-INCONSISTENT`
for an infeasible offset model, `REFUSE-UNCERTIFIED-CLAIM` for a
bounded-agreement claim with no bound, `REFUSE-BUDGET` for a deviation over the
declared band, `REFUSE-MALFORMED` for a format violation, `REFUSE-INFEASIBLE`
for arithmetic that leaves the representable range. `REFUSE-BUDGET` is the
weakest fit and is flagged as such."

Also from §1 [proved]: the crate consumes `honest-core::Sha256`/`Digest`,
`Chain`/`Verifier`, `Verdict`/`Refusal` ("the closed refusal vocabulary"),
`Cert`/`Value` ("the declared band as an exact rational; the over-band
certificate") and `Provenance` — resolution was from crates.io at 0.1.1.

### From cert-telemetry `SPIKE-RESULTS.md`

**S11** — convention strain, three verbatim pieces:

- Verdict rationale: "**Build-as-crate**: the missing piece is the *convention*
  — shape the certificate to ≤ 32-byte payload, send it via `alarm()`, and
  verify at the receiver."
- Layout sketch: "Layout::MetaPlusDigest16 — 21 bytes: verdict byte (from
  `Refusal::ALL` order) + row index u32 LE + 16 bytes of chain head. Never >
  MAX_PAYLOAD."
- Findings §4: "**[proved + measured] The 32-byte record cap is the binding
  constraint on certificate shape**: the 37-byte full statement is refused
  (alarm) or silently truncated (offer); `MetaPlusDigest16` (21 B payload → 30
  B encoded) fits one full 80-byte frame alongside two row records with zero
  waste (`2+30+21+21+6 = 80`). Records are never split — full-statement
  atomicity is impossible on this link as published."
- "What was broken" §4 (a surface fact about honest-core): "**Unreachable
  wildcard arm** in `verdict_byte` (`Verdict` is exhaustive, not
  `non_exhaustive`) — a warning that would fail `clippy -D warnings`. Removed."
- Layering verdict: a cert feature inside deadband-link "would duplicate it and
  push honest-core verdict/digest semantics into a zero-dependency `no_std`
  transport crate (wrong layering)."

### Severity assignment [design]

| Strain | Severity | Why |
|---|---|---|
| S1 | M | Workaround shipped (closed unit table); blocks manifest-declared units only |
| S2 | L | Ceiling, not unsoundness: refusal-not-rounding is the declared honest behavior |
| S3 | H | Three lanes borrow or flag a weakest fit; audit readability of refusals suffers |
| S4 | H | A violation cannot be located from the certificate alone; two lanes + the chain-row wish |
| S5 | M | One design element dropped; consequence measured and documented |
| S7 | H | *Computed* vs *independently verified* indistinguishable — an honesty gap in the cert system itself |
| S8 | M | 7,200-per-chain evidence rows unbound by any digest |
| S9 | L | Consumer report schema; the mode field exists and is read |
| S10 | L | Gap is upstream of honest-core (the BVH format carries no unit) |
| S11 | M | No canonical row encoding in honest-core; the wire cap is real but belongs to the transport |

Affected consumers: S1 pose-band-cert, clipspan · S2 pose-band-cert, clipspan
· S3 pose-band-cert, clipspan, motion-replay-cert · S4 pose-band-cert,
clipspan (+ future fleet telemetry) · S5 pose-band-cert · S7 clipspan · S8
clipspan · S9 clipspan · S10 clipspan, pose-band-cert · S11 cert-telemetry
(+ any future cert-row carrier).

---

## 2. Per-strain decisions

What 0.1.x's surface already allows [proved, registry `src/`]:

- `Cert { kind, unit, bound, rule }` — all fields `pub`, struct **not**
  `#[non_exhaustive]` (`src/cert.rs`). Adding a field breaks downstream struct
  literals; every fleet consumer constructs via `Cert::new` only (no literals
  anywhere in the four consumers — grep [measured]), but crates.io is public
  and third-party literals are possible, so a field addition is breaking by
  strict semver.
- `Value { num: i64, den: u64 }` — private fields; constructors `ratio(i64,
  u64)`, `int(i64)`, `q16(i64)`. Widening changes every signature: breaking.
- `Refusal` — **`#[non_exhaustive]`**, 10 variants, `ALL: [Refusal; 10]`
  (`src/verdict.rs`). Downstream cannot match it exhaustively (wildcard
  required), can only construct variants or iterate `ALL`.
- `Verdict` — **not** `#[non_exhaustive]`, 4 variants (`src/verdict.rs`).
  Downstream may and does match it exhaustively.
- `Rule { id, inputs, output_kind, output_unit, combine }` — pub fields +
  fn-pointer (`src/cert.rs`). No additive change helps an existing `Rule`.
- `Row`/`Sink` traits (`src/chain.rs`) — open for new impls: the additive door
  honest-core 0.1.x already has.

The crate's own policy [proved, `SPEC.md` preamble]: "A change to anything in
§1–§6 is a new minor version (0.x) of this crate; codes in §3 and §4 never
change meaning once published." And §3: "`Refusal` (non-exhaustive; new kinds
only in a new minor version)". `verdict.rs` module doc: "Adding a kind is a
new minor version of this crate, never an ad-hoc string." **Mechanical
compatibility does not override declared policy**: even where an addition is
source-compatible, the family treats vocabulary changes as minor-version
events.

### S1 — `'static str` kind/unit → (c) reject-with-doc

The closed `'static` vocabulary *is* the design: SPEC §2 declares `kind` and
`unit` as `'static` strings with the `"<crate>/<quantity>"` convention, and the
preamble promises codes never change meaning. An owned-unit certificate would
dissolve the comparability that makes `Cert` useful (units that cannot be
compared by identity cannot be checked by a `Rule`). The shipped workaround —
a closed unit table that fixes width alongside the unit (pose-band-cert
`src/unit.rs`: "`honest_core::Cert::unit` is a `&'static str`, so a unit that a
band …" [proved]) — is exactly what the design intends. Doc action: SPEC §2
gains an explicit note that dynamically declared units must be interned to
`'static` at declaration time. 0.2.0 option [design]: if a manifest-declared
unit ever becomes a hard requirement, add a *separate* owned-unit cert type
(additive as a new type); do not change `Cert`.

### S2 — Value i64/u64 → (c) reject-with-doc

SPEC §2 declares the representation ("exact rational `num / den` (`num: i64`,
`den: u64 > 0`) kept in lowest terms"), and ordering already cross-multiplies
in `i128` internally [proved: `src/cert.rs` `Ord`]. The recorded behavior is
the honest one: clipspan refuses `BoundNotRepresentable` → `REFUSE-INFEASIBLE`
rather than rounding (RESULTS-L5 §8). Widening to i128/u128 is breaking
(signatures + field types) for a gain no recorded strain has actually hit —
both lanes met the ceiling by refusing, which is the declared behavior. 0.2.0
option [design]: widen only if a consumer ever needs a bound that genuinely
exceeds i64 in lowest terms; none recorded.

### S3 — refusal vocabulary, motion kinds → (b) 0.2.0

Decision: append two variants in 0.2.0 — `OutOfBand` (`REFUSE-OUT-OF-BAND`,
naming pose §6.3) and `NoBand` (`REFUSE-NO-BAND`, naming pose §6.3) — and
retire the borrowings:

- pose-band-cert: `REFUSE-DELTA` for out-of-band → `OutOfBand`.
- clipspan: its §8 mapping loses the weakest entries.
- motion-replay-cert: `REFUSE-BUDGET`-for-deviation ("the weakest fit", §5)
  → `OutOfBand`. Its other wish-list kinds already exist: `UndeclaredFormat`
  ≈ `Malformed`, `PoseSpaceUncertified` ≈ `NoBand`/`UncertifiedClaim`.

Why 0.2.0 and not 0.1.x despite mechanical compatibility: the crate's SPEC §3
and module doc declare new kinds a minor version; `Refusal::ALL: [Refusal;
10]` is a public const whose type would change; `tests/vocabulary.rs` pins the
exact 10-code list [proved] and must be updated in the same release; and the
wire vocabulary is the family's shared contract — a new code is a visible
change for every audit reader, which is precisely what "closed" is meant to
control. Append-at-end keeps `ALL` positions stable for cert-telemetry's
wire-byte convention (verdict byte derived from `ALL` order, SPIKE-RESULTS).

Enumeration of exhaustive matchers (the task's breaking question): **no
shipped consumer matches `Refusal` exhaustively** — it is `#[non_exhaustive]`,
so exhaustive matching from outside the crate is impossible [proved]. What
consumers do [proved, grep + tarball reads]:

- pose-band-cert `src/error.rs:107-110`: constructs `Refusal::Inconsistent /
  Infeasible / UncertifiedClaim / Malformed` from its own error enum, with a
  `_ =>` wildcard on its own type.
- clipspan `src/error.rs:66-75`: same construct-only pattern.
- motion-replay-cert `src/error.rs:69-70` and its tarball
  `target/package/motion-replay-cert-0.1.0/src/error.rs:69-70`: construct-only.
- cert-telemetry `src/cert.rs:22`: iterates `Refusal::ALL.iter().position(…)`
  — order-sensitive, hence append-at-end.

So the compile-time cost of S3 in 0.2.0 across the fleet is **zero**; the real
cost is the policy/wire-vocabulary one above, plus each consumer's deliberate
manifest bump and re-mapping (their `RESULTS` files show the mappings are
declared in their READMEs — those docs change with the codes).

### S4 — where a bound was measured → (a) additive, demonstrated

The full fix (a locus field inside `Cert`) is breaking-by-semver (pub-field
struct, no `#[non_exhaustive]`). The additive path is a sidecar plus a chain
carrier, and it is **demonstrated on the demo branch** (§4): new module
`locus` with `WhereMeasured { channel: Option<u32>, frame: Option<u64> }` and
`CertRow { cert, locus }` implementing `Row` with a version-tagged canonical
encoding (`HCERT1`, length-prefixed strings, little-endian integers — the
family's `Row` conventions [proved: `src/chain.rs` module doc]). Diff vs
v0.1.1: +312/−2, the only deletions being two version lines [measured:
git diffstat]. `Cert`, `Value`, `Refusal`, `Verdict`, `Rule` untouched.

What it buys: pose-band-cert and clipspan get one shared vocabulary for the
locus instead of private structs, and §9.4's ask ("BandReport is not a chain
row") gets a mechanism — a certificate and its locus ride one digest-bound
row. Honest limits [design]: the sidecar does not put the locus *inside* the
certificate; a consumer reading a bare `Cert` still cannot see it. Folding the
locus into `Cert` stays a 0.2.0 candidate (breaking for struct-literal
constructors; fleet impact would be zero since all consumers use `Cert::new`
— but third-party impact is possible, so it needs the 0.2.0 migration note).

### S5 — Rule per unit → (c) reject-with-doc

"Combining needs a named rule" is a core stud (README bounds row). `Rule`
fixing `output_unit` is what makes a composed certificate's unit checkable;
the nine-rule cost was measured, declared, and the composed certificate was
dropped in favor of three measured certificates with `rule: None` (pose §8
amendment 1) — the honest outcome, shipped. Adding fields to `Rule` is
breaking; a 0.2.0 `RuleSet`/unit-family combinator is additive as a new type
but helps nobody without migrating. Doc action: SPEC §2 notes the per-unit
rule cost as declared design, not oversight.

### S6 — Provenance fits → no action

Recorded as a fit (pose §6.6). The one follow-up named there (emit a
provenance label on the report) is pose-band-cert's own work.

### S7 — Accept cannot carry evidence → (b) 0.2.0

Two shapes, both breaking because `Verdict` is not `#[non_exhaustive]`
[proved]:

1. A `Verified { cert, evidence }` variant (clipspan §8.1's own suggestion).
   Breaks the two exhaustive matchers (§3) at compile time — a missing-arm
   error, which is the *safe* failure mode.
2. Marking `Verdict` `#[non_exhaustive]` (with or without a new variant).
   Breaks the same two matchers, and would additionally turn any future
   wildcard-carrying match into future-proof code. Note the asymmetry with
   cert-telemetry's broken-state note: today a wildcard arm is an *unreachable
   warning* there; after `non_exhaustive` it becomes required.

Wildcard-carrying consumers are unaffected: pose-band-cert `src/certify.rs`
and clipspan `src/report.rs` both match with `other =>` [proved]. Interim
additive path [design]: chain-bound evidence — clipspan's 50-digit oracle
proof can ride as `CertRow`/digest rows on the same domain chain, making
*independently verified* digest-detectable without touching `Verdict`. The
demo branch's mechanism is exactly that carrier.

### S8 — per-frame boxes have no carrier → (c) reject-with-doc (consumer-side)

`Cert` bounds one `Value` by design (SPEC §2; README: "Certificates are typed
… and have no `+`"). A 7,200-box-per-chain carrier is a report-level type and
belongs in clipspan, not in honest-core — putting a per-frame structure into
the shared stud would generalize one lane's shape over the family. The real
gap S8 names ("the digest binds the inputs, not the per-frame output") is
addressable with the demonstrated mechanism: append an annex-digest row (or
per-frame `CertRow`s) to a chain so the output is digest-bound too. Doc
action: clipspan README notes the annex-digest chain convention.

### S9 — exact-mode readings need the mode → (c) reject-with-doc

`ChainMode` is clipspan's own enum [proved: clipspan `src/`]; honest-core has
no "readings" concept at all. The friction is clipspan's report vocabulary:
the fix is consumer-side (label the field, or carry `mode` inside the
enclosure block). No honest-core change; recording it here because clipspan
filed it under honest-core friction.

### S10 — unlabelled file unit → (c) reject-with-doc

The gap is upstream: BVH carries no unit declaration (clipspan §8.4, pose
§9.3). honest-core already carries unit strings — a consumer with a declared
conversion can certify in `"mm"` today; what is missing is a corpus-level
unit declaration, which is a bvh-canon/corpus-manifest question, not a
honest-core one.

### S11 — cert-row conventions → split decision

- **(a) additive, demonstrated**: honest-core ships no canonical certificate
  row encoding, so cert-telemetry invented `MetaPlusDigest16`. The demo
  branch's `CertRow`/`HCERT1` is the family's canonical *chain* row shape for
  a certificate. Optional further additive candidate [design, not
  demonstrated]: `Refusal::byte() -> u8` derived from `ALL` order, giving
  cert-telemetry's convention a published home.
- **Honest limit** [measured from the SPIKE's numbers]: `HCERT1` is
  variable-length and does **not** fit deadband-link's 32-byte payload cap;
  `MetaPlusDigest16` remains the *transport* shape. The two solve different
  problems — wire transport under a byte cap vs audit-chain binding — and the
  RFC keeps them separate.
- **(c) reject-with-doc** for the 32-byte atomicity itself: it is
  deadband-link's design ("records are never split", SPIKE Findings §4), and
  folding transport semantics into honest-core is the wrong layering the SPIKE
  already ruled out.

---

## 3. Exhaustive-matcher enumeration (breaking-surface evidence)

The task asks which shipped consumers match exhaustively today. Method: grep
of all four consumers' `src/` plus motion-replay-cert's packaged tarball
(`target/package/motion-replay-cert-0.1.0/`), each match read in context
[proved].

**`Verdict` (not `#[non_exhaustive]` — exhaustive matches possible):**

| Site | Pattern | Exhaustive? | Breaks on a new variant? |
|---|---|---|---|
| pose-band-cert `src/campaign.rs:177-226` | 4 arms: `Accept`, `Refuse { .. }`, `Inconclusive`, `CouldNotLook`, no wildcard | **yes** | **yes** (missing-arm error) |
| cert-telemetry `src/cert.rs:35-38` (`verdict_byte`) | 4 arms, no wildcard; SPIKE-RESULTS "What was broken" §4 corroborates | **yes** | **yes** |
| pose-band-cert `src/certify.rs:339-352` | `Refuse { cert, .. }` + `other =>` | no | no |
| clipspan `src/report.rs:123-137` | `Refuse { cert, .. }` + `other =>` | no | no |
| motion-replay-cert `src/agreement.rs:279,287` (+ tarball) | constructs `Verdict::Accept`; no match | n/a | no |

**`Refusal` (`#[non_exhaustive]` — exhaustive matches impossible):**

| Site | Pattern |
|---|---|
| pose-band-cert `src/error.rs:107-110` | constructs variants; wildcard on its own error enum |
| clipspan `src/error.rs:66-75` | constructs variants; wildcard on its own error enum |
| motion-replay-cert `src/error.rs:69-70` (+ tarball) | constructs variants; wildcard on its own error enum |
| motion-replay-cert `src/agreement.rs:284,290` (+ tarball) | constructs `UncertifiedClaim`, `Budget` |
| cert-telemetry `src/cert.rs:22` | iterates `Refusal::ALL` (position-sensitive) |

**`Cert` construction:** every fleet site uses `Cert::new` (pose-band-cert
`src/certify.rs:139,256,261,266`; clipspan `src/report.rs:304,310`;
motion-replay-cert `src/agreement.rs:291`); no struct literals [measured:
grep]. A `Cert` field addition would break no fleet consumer at compile time,
only hypothetical third-party literal constructors.

Conclusion: the fleet's entire `Verdict`-breaking surface is **two sites**, one
in a published crate (pose-band-cert 0.1.0) and one in an unpublished spike
(cert-telemetry, `publish = false`). A 0.2.0 `Verdict` change is a two-line
migration (add a wildcard arm or a new arm at each site).

---

## 4. Migration-safety kill test — the demonstration branch

**Candidate:** S4's additive package — `WhereMeasured` sidecar + `CertRow`
chain carrier inside honest-core. Chosen because it is the highest-severity
strain that 0.1.x's surface can actually absorb (S3/S7 need policy-driven
minor bumps; S1/S2/S5 are rejections), and because it exercises the one
additive door the crate already has open: new types + new `Row` impls.

**Branch:** `rfc/0.2.0-additive-demo`, off tag `v0.1.1` (`27bf87c`). The clone
was verified byte-identical to the published registry source before editing
(`diff -r` over `src/`, `tests/`, README, SPEC, CHANGELOG — all identical
[measured]). Commit `f5c1a4e`: `src/locus.rs` (+178), `tests/locus.rs`
(+113), `src/lib.rs` (+2: module decl + re-export), `Cargo.toml` version
line, `CHANGELOG.md` entry, `Cargo.lock` version line. Diffstat vs v0.1.1:
**6 files, +312/−2** — the two deletions are version lines [measured].
Nothing published, nothing pushed, branch is local [measured: git status].

**Gate results** (all [measured], this session):

| Gate | Result |
|---|---|
| `cargo test` (default) | **28 tests, 0 failed**: 7 ledger-contract + 4 new locus + 3 place + 3 sha256 + 7 vocabulary + 4 doctests (incl. the new `CertRow` module doctest) |
| `cargo test --all-features` | green |
| `cargo test --release` | green |
| `cargo +1.101.0 clippy --all-targets --all-features -- -D warnings` | clean |
| `cargo fmt --check` | clean (after one fmt pass on the test file) |
| MSRV `cargo +1.70 test` | green; `Cargo.lock` moved aside and restored byte-identically (sha256 `1d3dd087…` before and after, house convention) |
| **pose-band-cert recompile, unchanged** | byte-identical copy (only `target/` excluded, `diff -r` clean); `cargo build --all-targets` against honest-core **0.1.2** via `[patch.crates-io]`: **OK** |
| **pose-band-cert tests vs 0.1.2** | **35/35, 0 failed** (4 adversarial, 8 annex, 16 bands, 5 goldens, 2 docs — exactly the count RESULTS-L2 §7 records); `--all-features` also green; the SHA-256-pinned goldens pass, so pose-band-cert's outputs are byte-identical against 0.1.2 |
| Secondary consumers vs 0.1.2 | `cargo check --all-targets`: motion-replay-cert **OK**, clipspan **OK**, cert-telemetry **OK** (each on a byte-identical copy, lock moved aside) |
| Vendored copy audit | engine-drift's `.scratch/vendor/honest-core-0.1.1/src` is identical to the published registry source [measured: diff] |

**One honest failure, kept as evidence:** the first patched build *silently*
kept the registry honest-core 0.1.1 — cargo warned "patch `honest-core v0.1.2`
was not used in the crate graph" because the consumer's committed `Cargo.lock`
pinned 0.1.1. Only after moving the lock aside (house convention: `mv`, never
`rm`) did the build resolve 0.1.2 from the patch path. Migration-safety
reading: **a committed lockfile pins consumers to the old version even after an
additive release exists**; additive 0.1.x reaches consumers on fresh resolution
or `cargo update`, not on publish alone. This is recorded in §5's cost model.

**What the demo proves and what it does not.** It proves an additive change to
honest-core's public surface compiles, passes the crate's own gates, and leaves
a pinned published consumer byte-for-byte behaviorally identical (goldens). It
does not prove the 0.2.0 shapes (S3/S7) are safe — those are breaking by
policy and by exhaustive-match surface respectively, and §3 enumerates exactly
what a 0.2.0 migration would touch.

---

## 5. Release-shape memo: what a minor bump costs fleet-wide

### The fleet [measured]

- The estate ledger stands at **51 crates.io + 2 PyPI = 53 verified
  artifacts** (`docs/PUBLICATIONS.md:137`, `README.md:9`; full API sweep
  2026-12-30, 0 mismatches). The same ledger carries an earlier same-day
  reconciliation note reading "43 Rust crates live … 45 artifacts total" —
  the later sweep is authoritative; the discrepancy is the ledger's own
  record of stale verbal counts, reported here for honesty.
- crates.io reverse dependencies of honest-core, fetched this session
  (`crates.io/api/v1/crates/honest-core/reverse_dependencies`): **8 published
  versions depend on it**, each with requirement `^0.1.1`:

  | Crate | Version | Requirement |
  |---|---|---|
  | e-fixed | 0.1.1 | `^0.1.1` |
  | honest-silence | 0.1.1 | `^0.1.1` |
  | actor-clocks | 0.1.1 | `^0.1.1` |
  | tick-tape | 0.1.1 | `^0.1.1` |
  | strip-check | 0.1.1 | `^0.1.1` |
  | motion-replay-cert | 0.1.0 | `^0.1.1` |
  | pose-band-cert | 0.1.0 | `^0.1.1` |
  | clipspan | 0.1.0 | `^0.1.1` |

- Local manifests agree: the four in-repo consumers (pose-band-cert,
  clipspan, motion-replay-cert, cert-telemetry) all declare
  `honest-core = "0.1.1"` — caret; cert-telemetry is `publish = false`
  (spike). engine-drift vendors honest-core 0.1.1 under `.scratch/` for
  offline builds (transitive, verified identical) but declares no direct
  dependency [proved].
- **Exact-pin count: zero.** No `=0.1.1`, no `~0.1` anywhere in the published
  fleet or the local manifests [measured].

### Cost model [design, grounded in the measured pin shape]

1. **Dependency-resolution cost of publishing 0.2.0: zero forced migrations.**
   Caret `^0.1.1` means `>=0.1.1, <0.2.0`; cargo will never resolve a
   consumer onto 0.2.x unless its manifest is edited. Every one of the 8
   published consumers keeps building on 0.1.x indefinitely.
2. **Opt-in cost for a consumer that wants the new vocabulary:** manifest bump
   to `"0.2"`, lock refresh, and source fixes at the breaking sites — for a
   `Verdict` change, the two exhaustive matchers of §3 (one published crate,
   one spike); for a `Refusal` addition, zero compile sites (construct-only +
   `ALL` iteration), but the consumer's declared README mapping and its audit
   readers change.
3. **The real fleet cost is vocabulary fragmentation, not compile breaks.**
   If motion crates move to `^0.2` while e-fixed/honest-silence/actor-clocks/
   tick-tape/strip-check stay on `^0.1.1`, the "closed" vocabulary is no
   longer uniformly closed: 10 codes on one side, 12 on the other. honest-core
   degrades gracefully (`Refusal::from_code` returns `None` for unknown codes
   [proved: `src/verdict.rs`]), but audit tooling that parses codes must
   handle both sets. This is the cost a minor bump actually pays.
4. **Lockfile stickiness (measured in §4):** committed locks keep consumers on
   the old version even after an additive 0.1.2 exists. Release notes must say
   "run `cargo update`", not just "published".

### Recommendation [design]

1. **Ship the additive locus as 0.1.2** (the demo branch, gates green). Zero
   fleet cost; every caret consumer picks it up on its next resolution; the
   three motion lanes adopt `WhereMeasured`/`CertRow` when convenient.
2. **Hold 0.2.0 until the motion lanes converge on one bundle**, and ship it
   once: `Refusal += OutOfBand, NoBand` (append-at-end); one `Verdict`
   decision (either `#[non_exhaustive]` + `Verified`, or evidence via chain
   rows and keep 4 variants); optionally the `Cert` locus field if the sidecar
   proves insufficient in use. One breaking release, one migration note, two
   mechanical source fixes fleet-wide.
3. **Do not ship refusal-vocabulary additions as 0.1.x patches** even though
   §3 shows them mechanically compatible: the crate's own SPEC §3 and module
   doc declare new kinds a minor version, and wire-code stability is the
   family's contract. The demo branch proves the additive path works; the
   policy path is the minor bump.
4. **Do not mark `Verdict` `#[non_exhaustive]` without fixing the two
   exhaustive matchers in the same release** — it converts their
   compile-clean state into a hard error (missing arm), which is safe but must
   be announced.

---

## 6. README-voice check

Docs touched by this task, checked against the house voice (plain, declarative,
evidence-first; the label convention of RESULTS-L3/SPIKE-RESULTS; no marketing
language; code in docs must compile):

| Doc | Check | Result |
|---|---|---|
| honest-core demo branch `src/locus.rs` (module doc) | strain cited to its RESULTS sources; no promotional language; every public item documented (`missing_docs` is warn-level and clippy `-D warnings` passed, so no undocumented public item) | pass [measured] |
| demo branch `CHANGELOG.md` entry | factual, cites pose-band-cert RESULTS-L2 §6.4/§9.4, states what did *not* change | pass [design + measured: file read back] |
| demo branch doctest | the `CertRow` example compiles and runs (part of the 28-test suite) | pass [measured] |
| honest-core `README.md` | **not touched** — the README is compiled as doctests via `ReadmeDoctests` [proved: `src/lib.rs`], so touching it would require re-verifying its code blocks; the additive release needs no README change | pass (by avoidance) |
| this RFC | every factual claim carries a label or a file:section citation; verbatim strain quotes kept verbatim; decisions labeled [design] | pass (self-check) |

One voice note [design]: the estate's RESULTS files write strains in first
person plural ("this lane was told not to make"); this RFC keeps their
wording verbatim in §1 and speaks in its own neutral voice in §§2–5, so a
quotation is never mistaken for the RFC's opinion.

---

## 7. Findings

1. **The fleet's pin shape is uniformly caret** [measured]: all 8 published
   honest-core consumers (crates.io reverse-dep sweep) and all 4 local
   manifests use `^0.1.1`; zero exact pins exist. A 0.2.0 release therefore
   forces **no** migration anywhere — the cost of a minor bump is
   vocabulary fragmentation and opt-in source fixes, not compile breaks.
2. **`Verdict` is the breaking surface, `Refusal` is not** [proved]:
   `Refusal` is already `#[non_exhaustive]` and no shipped consumer matches it
   directly (all construct variants or iterate `ALL`), so new refusal kinds
   are mechanically compatible — but the crate's SPEC declares them a minor
   version, so they ride 0.2.0 by policy. `Verdict` is *not* non_exhaustive,
   and exactly two sites match it exhaustively (pose-band-cert
   `campaign.rs:177-226`, published; cert-telemetry `cert.rs:35-38`, spike).
   A new `Verdict` variant is a two-site, two-line migration.
3. **The additive locus works end-to-end** [measured]: `WhereMeasured` +
   `CertRow` on honest-core 0.1.2 (demo branch `f5c1a4e`, +312/−2, version
   lines only) passes honest-core's own suite (28 tests incl. MSRV 1.70, lock
   restored byte-identically; clippy 1.101.0 clean), and pose-band-cert —
   byte-identical copy — compiles unchanged and passes **35/35 incl. the
   SHA-256-pinned goldens** against it. Three further consumers recompile
   clean. The kill test passed on the first candidate tried.
4. **Committed lockfiles are sticky** [measured]: the first patched build
   silently kept registry honest-core 0.1.1 ("patch was not used in the crate
   graph") until the lock moved aside. Additive releases reach consumers only
   on fresh resolution or `cargo update`; release notes must say so.
5. **The three motion lanes converge on the same two missing kinds** [proved
   from their RESULTS files]: pose-band-cert wants `REFUSE-OUT-OF-BAND` /
   `REFUSE-NO-BAND`; motion-replay-cert's flagged-weakest `REFUSE-BUDGET`-for-
deviation mapping *is* `OutOfBand`; clipspan inherits both strains. One 0.2.0
   bundle (`OutOfBand` + `NoBand`, append-at-end to keep `ALL` positions
   stable) retires all three borrowings at once.
6. **cert-telemetry's 32-byte cap is a transport constraint, not a cert-shape
   constraint** [proved from SPIKE-RESULTS + measured demo]: honest-core can
   and should ship a canonical *chain-row* encoding (`HCERT1`, demonstrated),
   but the variable-length row does not fit the 32-byte wire cap —
   `MetaPlusDigest16` remains the transport shape, and folding transport
   semantics into honest-core is the wrong layering the SPIKE already ruled
   out. The RFC keeps audit-binding and wire-transport separate.

---

## 8. What this RFC did not do

- Nothing was published, nothing was pushed, no tag was created; the demo
  branch is local to the clone [measured: git status/log].
- honest-core's version on crates.io stays 0.1.1; the demo branch's 0.1.2 is
  a design artifact, labeled unreleased in its CHANGELOG.
- No consumer crate was modified: the copies under `consumer-check/` carry
  the original `Cargo.lock` restored (sha256 `a760f8b7…` matches the source
  lane's lock), and the patched-resolution lock is kept alongside as
  `Cargo.lock.patched-0.1.2` for inspection.
- The 0.2.0 shapes (S3 variants, S7 verdict change) are specified, not
  implemented — implementing them is the next worker's task once the parent
  program approves the bundle.

## Appendix: reproduce

```sh
RFC=breakthroughs/rnd/honest-core-rfc
# demo branch state
cd $RFC/honest-core && git log --oneline -2 && git diff --stat v0.1.1 HEAD
cargo test && cargo test --all-features && cargo test --release
cargo +1.101.0 clippy --all-targets --all-features -- -D warnings && cargo fmt --check
sha256sum Cargo.lock && mv Cargo.lock Cargo.lock.msrv-aside
cargo +1.70 test
mv Cargo.lock.msrv-aside Cargo.lock && sha256sum Cargo.lock   # must match

# consumer kill test (pose-band-cert unchanged against 0.1.2)
cd $RFC/consumer-check/pose-band-cert
mv Cargo.lock Cargo.lock.orig-aside
cargo build --all-targets --offline \
  --config "patch.crates-io.honest-core.path=\"$RFC/honest-core\""
cargo test --offline \
  --config "patch.crates-io.honest-core.path=\"$RFC/honest-core\""   # 35/35
mv Cargo.lock Cargo.lock.patched-0.1.2 && mv Cargo.lock.orig-aside Cargo.lock

# fleet pin sweep
cd /home/proart/projects/tripartite-lfm
grep -rn 'honest-core' --include=Cargo.toml breakthroughs/ | grep -vE 'target/|vendor/'
# crates.io reverse deps: https://crates.io/api/v1/crates/honest-core/reverse_dependencies
```
