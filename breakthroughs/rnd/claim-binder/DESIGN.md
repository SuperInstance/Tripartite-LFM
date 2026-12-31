# claim-binder — DESIGN + PROTOTYPE

Lane: `claim-binder` (DESIGN + PROTOTYPE) · Date: 2026-12-30 AKST · Status: **DESIGN + WORKING PROTOTYPE — not a crate.**

The substrate's named missing crate (SUBSTRATE-M4 §3.4): the edge from a claim to its support, with a first-class **"no support" verdict a third party can compute**. Every other piece exists — claims (`claim-surface`), runs (`verdict-log`), artifacts (MAV2), receipts (FNV/SHA-256), bands (`pose-band-cert`), refusals (`honest-core`), replay (`determinism-harness`), admission (`adoption-gate`). What does not exist is the binding.

**Name check, re-verified this session `[measured]`:** `curl -A <UA> https://crates.io/api/v1/crates/claim-binder` → **HTTP 404** `{"errors":[{"detail":"crate \`claim-binder\` does not exist"}]}`. Free. `claim-ledger` is **0.3.0, not ours** — do not use that name (SUBSTRATE-M4 §0).

**House labels** (`docs/VERIFY.md`): `[measured]` produced by a command this session · `[proved:file]` read in a cited workspace file · `[design]` proposed, not built · `[inferred]` reasoned from cited evidence · `[unverified]` not checkable here.

**Inputs read `[proved:file]`:** `vision/SUBSTRATE-M4.md` (§3 esp.); `scout-a/repos/honest-core/src/{lib,cert,verdict}.rs`; `gln-crates/stage3/verdict-log/src/model.rs`; `gln-crates/stage3/claim-surface/README.md`; `plans/tasks/evidence-graph.json`; `camel/motion/PHASE2.md`; `breakthroughs/rnd/{pose-band-cert/RESULTS-L2,clipspan/RESULTS-L5,motion-replay-cert/tests/agreement,engine-drift/SPIKE-RESULTS}.md`; `docs/{PUBLICATIONS,VERIFY}.md`; `research/nightshift/{README,camel-arc}.md`; `breakthroughs/rnd/manifest-audit-verifier/src/tree.rs`.

**The one sentence:** a claim is **Supported / Bounded / Refused / Unsupported**, and the fourth verdict — computable by a stranger from published bytes — is what makes silent wrongness unrepresentable. The binder judges **support, not truth**.

---

## §1 WHAT "SUPPORT" IS, NOT-TRUTH, FORMALLY

### 1.1 The judgment is a relation, not a property

Truth is a property of a claim about the world. **Support is a relation between a claim, an evidence set, a verifier, and a reproduction handle** — and it is *defeasible*: it can be revoked by new evidence without the claim's text changing. The binder never asserts `True(C)`. It asserts `Supported(C, E, V, h)`, which a third party can re-compute.

Let:
- `C` = a claim record: `(text, ref, class, provenance)` where `class ∈ {measured-number, verdict-behavior, census, agreement-report, citation, registry-state}` (closed enum) and `provenance ∈ {DRAWN, SIMULATED, SHADOWED, REAL}` (honest-core's ladder, `scout-a/repos/honest-core/src/provenance.rs`).
- `E` = the evidence set: artifacts (bytes) + receipts (digests) + run outputs.
- `V` = a verifier pinned by version (crate@version, toolchain, seed, fold-spec).
- `h` = a reproduction handle: `(kind, command|fold|artifact, expect, pins)` — descriptor `D` at epoch `e`.

### 1.2 The decidable conditions

```
Supported(C, E, V, h)  ⟺  (1) ∧ (2) ∧ (3) ∧ (4) ∧ (5) ∧ (6)

(1) HANDLE EXISTS      h ∈ Handles(E), h.kind ∉ {none, literature}
(2) BYTES PINNED       ∀ a ∈ Artifacts(h):  SHA256(a) = digest pinned in D
(3) RE-DERIVATION RUNS Run(command, pins, e) terminates, exit = expected exit
(4) VALUES RE-DERIVE   ∀ v ∈ ClaimedValues(C):  Extract(Run.output, v) = claimed(v)   [exact]
(5) FRESH              now − e ≤ max_age(C.expiry.policy)
(6) PROVENANCE SUFFICES provenance(C) ⊑ least-real(provenance(inputs of h))
                       (a SIMULATED/DRAWN handle cannot support a REAL-demanding claim)
```

All six are decidable from bytes + a run. (4) is **exact equality**, not "close": a support verdict is a fixed point, mirroring invariant I1 (`parse→encode→parse` byte-identical). The binder inherits `claim-surface`'s stance: *report what is claimed and where; never judge whether it holds* — except here "holds" is replaced by the decidable "re-derives".

### 1.3 The four verdicts

| verdict | condition | meaning |
|---|---|---|
| **Supported{artifacts, receipts}** | (1)–(6) all hold | the claim re-derives exactly from pinned bytes under the pinned verifier, fresh, at sufficient provenance |
| **Bounded{band, exclusion}** | (1)(2)(3)(5)(6) hold; (4) fails *as a point* but the re-derived quantity lies inside a **declared band**, with its exclusion/vacuity fraction published | only interval/refusal-grade evidence exists; the point claim is **not** certified, only enclosed |
| **Refused{code, offender}** | the re-verification emits a **closed-code refusal** against the claim's assertion (`code ∈ honest-core Refusal.ALL`) | the claim is refused by its own verifier; the offender is named |
| **Unsupported** | ¬(1) **no-handle** ∨ ¬(3) **could-not-look** ∨ (3)∧¬(4) **drift** | the alarm state: no support, or support that failed to re-derive. Cause is recorded, never hidden |

**Bounded ≠ Supported.** Supported certifies a *point* ("the value is exactly X", "0 of 46,261 accepted"). Bounded certifies only an *enclosure* ("the deviation is within band 128", "the enclosure contains the true value but is 2 units wide"). The distinction is the substrate's I2 (band-as-data) + I3 (soundness over completeness): a Bounded verdict **must** carry its band and its exclusion fraction, or it is a decorative certificate. clipspan's 125/182 vacuous cells are exactly the exclusion fraction that turns "0 misses" from a triumph into a Bounded census.

**Unsupported ≠ CouldNotLook.** This is the subtle one. honest-core's `CouldNotLook` means *the procedure could not look* (input absent/unreachable). The binder's Unsupported has **three causes**, and only one is CouldNotLook:
- `no-handle` — the claim rests on prose/memory (Farouki). maps to verdict-log `not_run`.
- `could-not-look` — the handle exists but could not execute (mpmath absent; corpus unfetchable). maps to `broken_input`/`resource_limit`. **This is honest-core CouldNotLook.**
- `drift` — the handle **ran** and re-derived a **different** value (46 → 55). maps to `version_skew`. **This is NOT CouldNotLook** — the binder looked, and the claim drifted. honest-core 0.1.1 has no code for "looked and it differs"; that gap is a strain for U3 (§5).

Conflating drift with could-not-look would let a stale claim hide as "we just couldn't check" — the exact silent wrongness the substrate forbids. The binder keeps them apart.

### 1.4 Monotonicity: support is NOT monotone in E

Growing the evidence set `E ⊆ E'` does **not** preserve support:

- `Unsupported → Supported`: a handle is added (Farouki gets a DOI; the engine-drift claim gets the REAL spike). **Upward.**
- `Bounded → Supported`: the band narrows to a point / the vacuity is removed (qpolicy wired into `certify()` collects the 29% saving). **Upward.**
- `Supported → Unsupported(drift)`: a new artifact contradicts a pinned value, or the registry moves (46 → 55). **Downward.**
- `Supported → Bounded`: a new measurement shows the point was only ever enclosed (the "bit-identical" overclaim demoted to band-128 agreement). **Downward.**

Formally: support is monotone **only on the sublattice of consistent extensions** — extensions that preserve every pinned digest (2) and re-derive every claimed value (4). On general extensions it is **defeasible**. The binder's answer to defeasance is not silent edit but **re-verification at expiry** (`night-reverify` re-runs handles and flips to Unsupported on drift). Every flip is a journaled event (`verdict-log/run/v1`), never a rewritten history (I4). This is why the binder is a *checker that re-runs*, not a *database that stores verdicts*: a stored verdict is a forgery target (motion-replay-cert's `a_forged_stored_verdict_does_not_survive_reverification`, `tests/agreement.rs:78`, re-derives REFUSE-INCONSISTENT even when the stored verdict is overwritten to Accept `[proved:file]`). **The verdict is re-derived, never read.**

### 1.5 Six worked examples FROM OUR OWN LEDGER

**(a) A tamper-localization number — Supported.**
Claim: weight-journal "18,413 of 18,413 single-byte mutations caught (100%)" (`weightloom/crates/weight-journal/README.md:4`).
Handle: run the **published tarball's own suite** (`weight-journal-0.1.2.crate`, sha256 `82378ca8…`).
Re-derivation `[measured]`: `exhaustive: 18413 bytes, 18413 caught, 0 missed`; the pinned fixture digest `8bc9e6b8e64e4e30ecb74a55dc860e66788850524c72796d48c061ea6e04c8ef` is asserted inside `tests/encoding_determinism.rs:55`, so suite-pass re-derives it. (1)–(6) hold → **Supported{tarball 82378ca8…, receipt 8bc9e6b8…}**. Provenance DRAWN (constructed fixture), and the claim demands only DRAWN — (6) satisfied.

**(b) An enclosure census with the vacuity caveat — Bounded (and CouldNotLook here).**
Claim: clipspan "262,704 frame checks, 0 box misses" (`breakthroughs/rnd/clipspan/RESULTS-L5.md:56`) **plus** "125 of 182 cells exclude NOTHING under the +10° probe" (`RESULTS-L5.md:119`).
The containment point ("0 misses") is Supported-grade; the *informativeness* claim ("the enclosures exclude violations") is **Bounded**: exclusion fraction = 0 on 125/182 cells (68.7% vacuous). A census that excludes nothing on most cells supports only "containment holds", never "the certificate is informative". Band-as-data: `{vacuous_cells:125, total_cells:182, probe:+10°}`.
This session `[measured]`: the handle (`tools/containment.py`, 50-digit mpmath oracle) **could not run — mpmath is not installed** → `CouldNotLook` → **Unsupported(could-not-look)** for re-derivation, while the ledger grade is recorded as Bounded. The honest report says *we could not look here*, not *it passed*. (pose-band's sibling case: "0 of 46,261 accepted" is **Supported** — re-derived exactly, §3 — but "0 false rejects" is **not**: 15,588/53,739 = 29.0% conservative refusals, the sound-but-incomplete narrowing.)

**(c) The engine-drift REAL verdict — Supported (was Unsupported before the spike).**
Claim: "Bevy 0.20.1 headless vs bvh-canon: ACCEPT bounded-agreement, band 128 Q16, max deviation 88, offset set clock2 ∈ [-1,1], Provenance REAL" (`breakthroughs/rnd/engine-drift/SPIKE-RESULTS.md:3`).
Handle: `drift-harness verdicts` re-derives all 12 verdicts from **frozen inputs** (BVH `a6d71b2b…` + sampled Bevy stream + calibration + band declaration) — no Blender/Bevy rebuild.
Re-derivation `[measured]`: `verdict-primary verdict=ACCEPT claim=bounded-agreement band=128 max_abs=88 clock2=[-1,1] provenance=REAL reverify=ACCEPT`; wide-sweep offsets widen `[-2,2]→[-4,4]→[-6,6]→[-8,8]`. (1)–(6) hold, provenance REAL → **Supported**.
**The defeasance story:** before this spike, PHASE2 §1.1 L3 recorded "REAL agreement reports = 0; the cross-engine claim is SIMULATED". The *same claim text* was then **Unsupported** by condition (6): a SIMULATED handle cannot support a REAL-demanding agreement claim. The spike added a REAL handle and flipped it upward — a journaled, non-silent transition. (And PHASE2's "REAL = 0" sentence is itself now stale — a drift demotion, §4.)

**(d) A [from-memory] citation — Unsupported(no-handle).**
Claim: "Farouki s-t-inversion impossibility caps exact-at-any-parameter claims (we bracket, never close)" (`research/nightshift/README.md:55`).
Handle: **none.** A workspace-wide grep finds this assertion in exactly one place, with no DOI, no theorem statement, no page, no artifact `[measured]`. It is a literature claim recalled from memory. The binder cannot re-derive a theorem from prose → **Unsupported(no-handle)**. To leave Unsupported it needs a **literature handle** (a new handle kind: source DOI + theorem statement + page, whose "reproduction" is re-reading the cited source, not re-running code). The binder treats literature handles as first-class but distinct from command handles — and until one is bound, the claim is alarm-state, exactly as the evidence-graph kill demands ("any claim ingested without a re-runnable reproduction command gets rejected").

**(e) A REFUSE-INCONSISTENT outcome — Supported (verdict-behavior).**
Claim: "adversarial inconsistent pairs are refused REFUSE-INCONSISTENT (each of 21 pushed observations); a forged stored Accept still re-derives the refusal" (`breakthroughs/rnd/motion-replay-cert/tests/agreement.rs:52,61,78`).
Handle: published `motion-replay-cert-0.1.0.crate` suite (sha256 `2df4add1…`).
Re-derivation `[measured]`: 40 tests pass, including `the_adversarial_pair_is_refused_inconsistent` (asserts `REFUSE-INCONSISTENT`), `every_pushed_observation_is_refused_inconsistent`, and `a_forged_stored_verdict_does_not_survive_reverification` (`report.reverify() == REFUSE-INCONSISTENT`). The claim is *about the refusal behavior*, so the refusal re-deriving is **Supported** — contrast (f), where the refusal is the *answer to an overclaim*. The 21/21 count is ledger-grade (RESULTS-L3 campaign); the behavior is re-derived by the pinned suite.

**(f) A published claim that should be DEMOTED to Unsupported — drift.**
Claim: "Rust crates (46 published; all MIT OR Apache-2.0)" (`docs/VERIFY.md:7`).
Handle: a crates.io census sweep of the ledger names.
Re-derivation `[measured]`: **55 crates.io names return HTTP 200** (+ 2 PyPI live = 57 artifacts), not 46. (3) holds, (4) fails: extracted 55 ≠ claimed 46 → **Unsupported(drift)**, claimed 46, re-derived 55. This is the self-audit angle: the fleet's own "how to verify" doc carries a count its own handle refutes today. A second, sharper demotion: `docs/PUBLICATIONS.md`'s backfill note "53 crates.io + 2 PyPI = 55 artifacts" — the ledger **table** actually lists **55 crate rows + 2 PyPI = 57**; the prose 53 omits `lexer-conformance-corpus` and `packaging-hygiene-lint`, added to the table without updating the count. Both demotions are measured, not asserted (§4).

---

## §2 THE BINDING PROBLEM — WIRE FORMAT

Claims live in README prose; evidence lives in JSON/logs; handles live in digests. The binder document is the edge that joins them, in a canonical form a stranger can digest and re-derive.

### 2.1 Schema `claim-binder/bind/v1` (JSONL, one record per line)

```jsonc
{
  "schema": "claim-binder/bind/v1",
  "id": "wj-tamper-18413",                 // stable binding id
  "record": "binding",                     // binding | unsupported
  "claim": {
    "text": "18,413 of 18,413 …",          // verbatim claim sentence
    "ref": "path/file.md:4",               // file:line or file#section — where asserted
    "class": "measured-number",            // CLOSED enum (6 classes, §1.1)
    "provenance": "DRAWN"                  // honest-core ladder
  },
  "handle": {
    "kind": "command",                     // command|json-file|digest-fold|registry-census|literature|none
    "command": ["bash","run-suite.sh","weight-journal","0.1.2","<sha>"],  // argv, language-agnostic
    "cwd": ".", "timeout_s": 600,
    "expect": {                            // what re-derivation must yield
      "mode": "values",                    // values|digest|census|bounded|refusal
      "exit": 0,
      "patterns": {"caught": "exhaustive: \\d+ bytes, (\\d+) caught"},  // named capture
      "values": {"caught": 18413, "missed": 0}
    },
    "verifier_pins": {"crate":"weight-journal","version":"0.1.2","toolchain":"rustc 1.99.1"},
    "artifacts": [{"path":"…crate","sha256":"82378ca8…"}]   // pinned bytes
  },
  "band": null,                            // for Bounded: {lo,hi,unit,exclusion_fraction,vacuous_cells,…}
  "expiry": {"policy":"night-reverify","max_age_days":1,"epoch":"2026-12-30T23:22:11Z"},
  "notes": "…caveats…"
}
```

**The load-time kill (the substrate's law).** A `record:"binding"` whose `handle.kind ∈ {none, literature}` **FAILS TO LOAD**: the checker exits 1 with `REFUSE-MALFORMED` naming the offender. A claim with no handle may only enter as `record:"unsupported"` (the first-class negative). This makes "no support" representable *and* un-smuggleable: you cannot launder an unsupported claim into the binding set. Verified by negative control (§3.4): a handle-less binding → exit 1; with `--allow-unsupported` → loaded as Unsupported, exit 0.

**Expiry policy.** `night-reverify` = re-run handles nightly, flip to Unsupported on drift (the substrate's N3 self-audit). `pinned` = digest-pinned, long-lived (a corpus tree digest). `manual` = no automatic re-run (a literature claim awaiting a handle). The epoch + max_age make staleness decidable (condition 5).

### 2.2 Canonical encoding + digest = the binder's OWN claim-surface (dogfood)

Canonical form: **UTF-8, recursively key-sorted JSON, no insignificant whitespace, one record per line, LF-terminated.** The binder document's digest is `SHA-256(exact bytes)`. This is `claim-surface`'s discipline applied to the binder itself: a strict parser, a closed vocabulary, stable digests, and *reports what is claimed and where — never judges truth*. The checker verifies its own surface:

- `binder_check.py load` re-encodes each parsed record canonically and compares to the original line bytes → flags non-canonical lines (0 in our corpus `[measured]`).
- `binder_check.py digests` re-hashes every pinned artifact → 7/7 OK `[measured]`.
- `binder_check.py digest <file>` prints the canonical SHA-256 of any file — the binder's own claim-surface, verifiable by claim-surface-style tooling.

A stranger verifies the binder document the same way they verify any claim: re-derive the digest from the bytes, re-run the handles, compare. **The binder is its own first customer.**

### 2.3 Verdict output rides verdict-log/run/v1

Each re-verification emits a `verdict-log/run/v1` `CheckRun` row (`gln-crates/stage3/verdict-log/src/model.rs`): `check, tool, tool_version, started_at, ended_at, exit_code, status, cause, coverage, peak_mem_bytes, diagnostic, artifact, artifact_digest, timeline, extensions`. The ClaimVerdict maps onto the existing taxonomy:

| ClaimVerdict | run/v1 status | cause |
|---|---|---|
| Supported | `pass` | — |
| Bounded | `pass` (with band in extensions) | — |
| Refused | `reject` | — (the refusal code is in extensions) |
| Unsupported(no-handle) | `no_verdict` | `not_run` |
| Unsupported(could-not-look) | `no_verdict` | `broken_input`/`resource_limit` |
| Unsupported(drift) | `no_verdict` | `version_skew` |

The `extensions` slot carries `claim_binder_verdict`, `claim_class`, `provenance`, and the detail — the single documented extension point, so existing run/v1 readers stay byte-compatible. The binder does **not** invent a parallel log schema; it rides the fleet's.

---

## §3 RE-VERIFICATION RUN TABLE

All commands run THIS session on rustc/cargo 1.99.1, Python 3.14.4 `[measured]`. Published suites run **from the registry tarball** (not a wrapper — see Finding 1). Tarball sha256 pins are the artifact digests.

### 3.1 The re-derivations

| # | claim (ref) | reproduction command | expected | ACTUAL (this session) | verdict |
|---|---|---|---|---|---|
| 1 | weight-journal 18,413/18,413 tamper (`README.md:4`) | fetch `weight-journal-0.1.2.crate` (`82378ca8…`), `cargo test -- --nocapture` | 18413 caught, 0 missed; fixture `8bc9e6b8…` | `exhaustive: 18413 bytes, 18413 caught, 0 missed`; 54 tests pass; digest asserted | **Supported** |
| 2 | interval-core 2,634 ops / 5,000 rounds, 0 violations (`PUBLICATIONS`) | fetch `interval-core-0.1.2.crate` (`a79aca16…`), `cargo test` | ops=2634 viol=0; rounds=5000 viol=0 | `conformance: ops=2634 violations=0 …`; `property: … rounds=5000 … violations=0` | **Supported** |
| 3 | udg-verifier G418 byte-identical + 100k/100k (`PUBLICATIONS`) | fetch `udg-verifier-0.1.1.crate` (`0b3c51d2…`), `cargo test` | G418 identical; 100000 mut, 0 false accepts | `G418 golden: 87,153 pairs -> 2,072 unit pairs, byte-identical`; `mutations: 100000 total, … 0 false accepts (7.4s)` | **Supported** |
| 4 | camel dev tree `6acd9277…` (`camel-arc.md:91`) | SHA-256 fold over `fixtures/p2` (481 files) | `6acd927778a1…aa6ea0d` | `6acd927778a1175ad44caa4ebd850a0ea4c6121f749820b085074d878aa6ea0d` — **exact** | **Supported** |
| 5 | pose-band 0/46,261 + 29.0% (`RESULTS-L2.md:29`) | `cargo run --release --bin campaign` (seed `0x504f534542414e44`) | violators 46261, accepted_violators 0, conservative 15588 | `violators 46261, accepted_violators 0, conservative_refusals 15588, in_band 53739, margin 17006/0, clean:true`, exit 0 | **Supported** |
| 6 | engine-drift REAL ACCEPT band128/max88/[-1,1] (`SPIKE-RESULTS.md:3`) | `drift-harness verdicts` from frozen inputs (BVH `a6d71b2b…` + Bevy stream + calib + band) | ACCEPT, max_abs 88, clock2 [-1,1], REAL | `verdict-primary ACCEPT bounded-agreement band=128 max_abs=88 clock2=[-1,1] REAL reverify=ACCEPT`; unbounded REFUSE-UNCERTIFIED-CLAIM; design REFUSE-BUDGET; wide [-2,2]→[-8,8] | **Supported** |
| 7 | mrc REFUSE-INCONSISTENT + forged-verdict reverify (`agreement.rs:52`) | fetch `motion-replay-cert-0.1.0.crate` (`2df4add1…`), `cargo test` | refusal tests pass | 40 tests pass incl. adversarial / every-pushed / forged-verdict reverify | **Supported** |
| 8 | bvh-canon canonical fixed point (`PUBLICATIONS`) | fetch `bvh-canon-0.1.0.crate` (`ed23795d…`), `cargo test` | suite pass | 33 tests pass (bundled fixtures) | **Supported** (licensed-corpus campaign: not re-run, needs fetch) |
| 9 | clipspan 262,704/0 + 125/182 vacuity (`RESULTS-L5.md:119`) | `python3 tools/containment.py` (mpmath 50-digit) | 0 misses | **mpmath not installed** → import fails | **Unsupported(could-not-look)**; ledger grade Bounded |
| 10 | VERIFY.md "46 published" (`VERIFY.md:7`) | crates.io census sweep of ledger names | 46 | **55 crates.io live** (+2 PyPI = 57) | **Unsupported(drift)** 46→55 |
| 11 | PUBLICATIONS "53 crates.io = 55 artifacts" (`backfill note`) | same census | 53 | **55 crate rows live** (table = 57 w/ PyPI) | **Unsupported(drift)** 53→55 |
| 12 | Farouki s-t-inversion (`nightshift/README.md:55`) | — (no handle) | a literature handle | none exists in the fleet | **Unsupported(no-handle)** |

### 3.2 The four verdicts from ONE real handle (the negative is exercised)

The engine-drift re-derivation (#6) yields three verdicts at once, proving the binder is a verifier not a linker:
- `drift-bounded-agreement` → **Supported** (the published bounded claim re-derives exactly).
- `drift-bit-identical-overclaim` ("max deviation 0") → **Bounded{band:128, observed:88}** — the point fails, the enclosure holds.
- `drift-unbounded-overclaim` ("agree with no band") → **Refused{REFUSE-UNCERTIFIED-CLAIM}** — the verifier refuses the band-less claim.

Together with Unsupported (Farouki, census drift, clipspan could-not-look), **all four verdicts are exercised by real evidence**. The substrate's kill — "if the binder can only ever say Supported on a corpus that provably contains unsupported claims, it is a linker" — is met: this corpus says Supported ×8, Bounded ×1, Refused ×1, Unsupported ×4.

### 3.3 The fold disambiguation (a digest-shape finding)

The camel tree digest re-derives **only** under a specific fold `[measured]`: 481 files (480 `.pair` **+ `manifest.tsv`**), lines `"<sha256>  <relpath>\n"`, sorted by **full line** (= digest order), trailing newline. The published one-liner "sha256 over sorted `sha256(file)  relative/path` lines" (`RESULTS-P2.md:40`) under-determines this. The **MAV2** fold (`tree.rs`: `"<relpath>\n<sha256hex>\n"`, path-sorted) gives a **different** digest (`cb37dd52…` for 481 files). Two tree-digest conventions coexist in the fleet; the binder must pin the fold **as data** (`handle.fold`), never assume one. This is invariant I1/I6's "digest shape unsettled" (SUBSTRATE §1.3, D3) made concrete.

### 3.4 Prototype validation

- `binder_check.py load bindings.jsonl` → 14 records (13 bindings + 1 unsupported), **0 non-canonical lines**, exit 0 `[measured]`.
- `binder_check.py digests` → **7/7 artifact pins OK**, exit 0 `[measured]`.
- **Kill negative control:** a `record:"binding"` with `handle.kind:"none"` → `REFUSE-MALFORMED … FAIL TO LOAD`, **exit 1**; with `--allow-unsupported` → loaded as Unsupported, exit 0 `[measured]`.
- `reverify.py bindings.jsonl` → emits `runs/verdicts.jsonl` (ClaimVerdict per binding) + `runs/run-log.jsonl` (verdict-log/run/v1 rows). Summary: Supported 8, Bounded 1, Refused 1, Unsupported 4.

---

## §4 DEMOTION CANDIDATES (the self-audit)

Measured this session, each a published claim whose handle fails to re-derive its value today:

1. **`docs/VERIFY.md:7` — "Rust crates (46 published…)".** Census re-derives **55** crates.io live. Drift 46→55. The fleet's stranger-entry-point doc understates the fleet by 9. **Demote to Unsupported(drift); reword to the measured count with an as-of epoch.**
2. **`docs/PUBLICATIONS.md` backfill note — "53 crates.io + 2 PyPI = 55 artifacts".** The ledger's own **table** lists **55 crate rows + 2 PyPI = 57**; the prose 53 omits `lexer-conformance-corpus` (line 27) and `packaging-hygiene-lint` (line 90), both added without updating the count. Drift 53→55 (crates) / 55→57 (artifacts). **Demote; the count is not even self-consistent within the file.**
3. **`docs/PUBLICATIONS.md` reconciliation note — "45 artifacts total is the authoritative number".** Superseded *within the same file* by later sweeps (53, then 55). A claim that calls itself "authoritative" while three later counts contradict it is the canonical stale-authority defect. **Demote.**
4. **`camel/motion/PHASE2.md` §1.1 L3 — "REAL agreement reports = 0".** True when written; the engine-drift spike (`SPIKE-RESULTS.md`, this session re-derived) produced **12 REAL verdicts**. The sentence is now stale. **Demote/update** — and note this is a *good-news* drift: the binder catches upward transitions too, not just decay.

The pattern: **every count claim needs a declared counting rule + as-of epoch + a re-runnable handle.** "55 artifacts" is Supported only under scope "ledger-table rows, crates.io+PyPI, as-of 2026-12-30"; under scope "all artifacts the fleet depends on" it is Bounded at best — the estate crates `honest-core`, `tick-tape`, `actor-clocks`, `e-process` sit *outside* the ledger (SUBSTRATE §0), so a census that omits the crate carrying the refusal vocabulary is itself a defect. The binder makes the scope explicit instead of letting one number masquerade as absolute.

---

## §5 CRATE-vs-GRAMMAR DECISION MEMO

**Decision: ship claim-binder first as a GRAMMAR + CHECKER (a harness, like `night-reverify`), not a crate. Promote to `claim-binder 0.1` on crates.io only after U1 (`band-algebra`) and U3 (`honest-core 0.2.0`) land.** This is SUBSTRATE §4.2's ordering (claim-binder is step 4, blocked on U1+U3), and the prototype confirms why.

### 5.1 Reuse-vs-extend honest-core (the shape question, decided WITH reasons)

**REUSE** as the binder's judgment alphabet:
- the **closed refusal vocabulary** (`Refusal.ALL`, 10 codes) — Refused{code} draws from it, never invents strings (I7);
- the **provenance ladder** (DRAWN/SIMULATED/SHADOWED/REAL) + least-real rule — condition (6);
- **`Cert{kind,unit,bound,rule}`** as the Bounded verdict's band carrier — band-as-data (I2), bounds never summed.

**EXTEND** with a new `ClaimVerdict` envelope (Supported/Bounded/Refused/Unsupported) that is **not** honest-core's `Verdict` (Accept/Refuse/Inconclusive/CouldNotLook). Reasons:
1. `Verdict` is a *per-check decision*; `ClaimVerdict` is a *claim↔evidence relation*. They are different types; collapsing them would force "Supported" into "Accept", which **cannot carry evidence in 0.1.1** (the strain register's "Accept cannot carry evidence", PHASE2 §1.2). Supported{artifacts,receipts} and Bounded{band,exclusion} need evidence-on-Accept — that is **honest-core 0.2 (U3)**.
2. **Unsupported(drift) has no honest-core 0.1.1 code.** CouldNotLook = "could not look"; drift = "looked and it differs". Mapping drift onto CouldNotLook would hide stale claims as unchecked ones — the silent wrongness the substrate forbids. The drift/alarm distinction is a **new strain for U3**, not a private code.
3. Therefore the binder must **not** bake its four verdicts into the ten 0.1.1 codes. It registers two strains (evidence-on-Supported; drift≠CouldNotLook) and maps onto 0.2 when it lands. **Do not fork a private refusal enum** — that is the "growing tax" SUBSTRATE §1.3 warns about.

### 5.2 What the design must NOT bake in (the premature-unification traps)

- **One digest/receipt wire.** D3 is open; the camel sha256sum-fold vs MAV2 path-fold (§3.3) proves two conventions already coexist. The binder pins the fold *as data* and uses SHA-256 for its own canonical surface, but it must **not** resize or unify the 48 B + FNV-1a128 receipt wire (frozen; `receipt-grammar` U2 describes receipts, never resizes them, and is blocked on D3).
- **One band semantics.** A pose band (file units, per-channel Euler) ≠ a part band (mm, datum-referenced) ≠ a Q16 agreement band. The Bounded verdict carries `band{unit,…}` typed by `band-algebra` (U1); the binder must not force one meaning (SUBSTRATE §4.3).
- **A frozen claim-class enum that cannot grow.** Six classes today; a new class is a **minor bump via the strain register**, not an ad-hoc string (I7). The enum is closed *per version*, extensible *by decision*.
- **A cargo-only execution model.** Handles are language-agnostic argv (`command`, `digest-fold`, `registry-census`, `literature`). The fleet has PyPI packages (`adoption-gate`, `determinism-cert`) and Python harnesses; a Rust-only binder would exclude them.
- **Truth judgment.** The binder certifies support, never truth. "A certificate about a truncated ODE is not a theorem about the PDE" (SUBSTRATE §3.4 honest bound). The promise that survives: **the agent cannot be wrong without saying so.**

### 5.3 When it becomes claim-binder 0.1

Preconditions: U3 (evidence-on-Accept + drift code) and U1 (typed band) shipped; the conformance corpus includes **deliberately unsupported claims** (the kill); the verdict vocabulary maps onto honest-core 0.2 with **no published verdict changed**. Shape: zero-dep `no_std` core grammar + std checker; MAV2-compatible manifest output; verdict-log/run/v1 rows; a `night-reverify` driver. Additive migration (`_n`/`try_*` fleet convention). **Kill at 0.1:** if it can only say Supported on a corpus that provably contains unsupported claims, it is a linker — stop. The prototype already passes that kill (§3.2).

---

## §6 What would falsify this design

- If a handle re-derives a value but the claim is still wrong about the world (support ≠ truth) — **expected and declared**, not a falsifier; the binder never claimed truth.
- If `night-reverify` cannot re-derive a single published digest from published bytes for ≥3 artifacts — it is a linter not a verifier (SUBSTRATE N3 kill). **This prototype re-derived 6+ (§3), so the digest path works.**
- If the four verdicts collapse to Supported on a corpus with known unsupported claims — linker, not verifier. **Exercised negative: Bounded/Refused/Unsupported all produced (§3.2).**
- If honest-core 0.2 cannot express the two new strains (evidence-on-Supported, drift≠CouldNotLook) — U3 is larger than a minor bump and the sequencing changes.

## §7 Deliverables

- `DESIGN.md` (this file) — algebra §1, format §2, run table §3, demotions §4, crate memo §5.
- `RESULTS.md` — asked-vs-made.
- `prototype/binder_check.py` — load-time kill + canonical + digest checker (stdlib).
- `prototype/reverify.py` — re-verification driver, four-way algebra, verdict-log/run/v1 output (stdlib).
- `prototype/run-suite.sh`, `run-drift.sh`, `census.py` — reproduction handles.
- `prototype/bindings.jsonl` — 14-record binder corpus (canonical, 0 non-canonical lines).
- `runs/verdicts.jsonl`, `runs/run-log.jsonl` — the re-verification verdicts + run/v1 rows.
- `runs/logs/` — suite/census/drift/campaign evidence logs.
