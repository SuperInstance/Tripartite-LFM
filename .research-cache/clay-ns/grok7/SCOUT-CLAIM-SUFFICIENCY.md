# SCOUT — claim-sufficiency-cert

Date: 2026-12-31. Lane: grok7. Branch target: `grok/grok7-20261231`.
Scout only. No crate was built. No simulation was run. Nothing was published.

This note is the deep dive for reverse-actualization project 1 in
`research/nightshift/MATH-FRONTIER-REVERSE-ACTUALIZATION.md`
(sha256 `47509f84d6a70d998ddf4e95d1a2996b2e9abec1816a4143a757f4c978e4ec35`).
It is a different project from MATH-FRONTIER-DEEP-DIVE P4 `chain-tlog`
(transparency-log predicate). P4 is named here only so the two gaps stay
separate.

Labels:

- **[verified-by-fetch]** — primary source read this session.
- **[measured]** — a count taken this session, or a prior repo measurement
  named as such and not re-run here.
- **[inferred]** — reasoned from fetched or measured facts.
- **[design]** — proposed crate or simulation text, untested.
- **[unverified]** — asserted somewhere and not checked here.
- **[vendor-claim]** — the source's claim about itself. Not re-run here.
- **[proved]** — reserved for an exact check. This scout ran none.

Two-number law: every rate prints its denominator.

Jev MCP tools were not available in this session. Claims below were checked
by reading the fetched primary sources and the crate sources.

---

## 1. What this scout answers

A stranger holding our receipts should be able to ask two questions
ClaimReceipt names, and get a per-claim answer:

1. **Sufficiency.** Is the claimed value recomputable from the retained
   evidence?
2. **Coverage.** Do the retained records cover the committed experiment set?

`receipt-ledger` 0.1.0 answers a third question: did the retained receipt
bytes change, and at which record? That question stays. It does not answer
the two above. [inferred from crate sources + ClaimReceipt]

The transferable object from ClaimReceipt is the workflow: declare a claim
class, derive the evidence that class needs, commit the experiment set
before outcomes, replay or abstain. The hotel buyer-seller claim class is
not our claim class. [verified-by-fetch, https://arxiv.org/abs/2609.01992]

---

## 2. Sources read this session

### 2.1 ClaimReceipt

| Item | Value | Label |
|---|---|---|
| Paper | Zhu, Chang. arXiv:2609.01992v1, 2026-09-02. cs.AI, cs.CR, cs.MA | [verified-by-fetch] |
| Abstract | https://arxiv.org/abs/2609.01992 | [verified-by-fetch] |
| HTML | https://arxiv.org/html/2609.01992 | [verified-by-fetch] |
| Source tarball | https://arxiv.org/src/2609.01992 sha256 `142a42d2b05bbe9f5284c2179cf9c6c3563af6850359a4ec6263840f979ff535` | [measured] |
| Source contents | `00README.json`, `main.tex` (sha256 `ae6d2b3e25d114c67cf8053c2a570dd3b4ad6af7fc0b390018c96a041164ab9f`), `references.bib`, `acmart.cls` | [measured] |
| Frozen spec hash named in the paper | `18d10901d7760b1ab99fbeed97b2e37d704092ba217f38478bd37d01378a1b81` | [verified-by-fetch] of the hash string in `main.tex` |
| Spec file itself | not in the arXiv source package; no public file matching that hash was found | [measured] absence in the tarball; [unverified] elsewhere |
| Authors' GitHub org | https://github.com/Blossom-AI-co lists one public repo, `MedAgentBench` | [verified-by-fetch] API listing 2026-12-31 |
| Reference implementation | not found | [unverified] |

The paper's own results (5/5 manual cells, 600/600 and 792/792 replay,
13/13 field-group ablations, 11/11 semantic faults, 0/8 false positives,
CR-3 30 assignments, overhead 0.021% / 9.9 KB) are **[vendor-claim]**.
This scout did not re-run them. The spec-legibility probe is reported by
the authors as unscored under the frozen protocol; the post-hoc run
matched 3/11. [verified-by-fetch of the paper text; vendor-claim of the
counts]

### 2.2 verify-receipts

| Item | Value | Label |
|---|---|---|
| Repo | https://github.com/antoine-olivier/verify-receipts | [verified-by-fetch] |
| HEAD | `344bb16ae1ac5bf645a38d6b060dd8d15b90e719`, committer date 2026-12-09T20:51:04Z, `pushed_at` 2026-12-09T20:53:20Z | [measured] GitHub API |
| GitHub description | "passing 96 conformance vectors and 10,000 differential mutants" | [verified-by-fetch] |
| README | https://raw.githubusercontent.com/antoine-olivier/verify-receipts/main/README.md sha256 `8d978707ccb28781b5abf00006eb43df15c9019d77b647fddb966b88ae246c6a` — "80 conformance vectors" | [verified-by-fetch] |
| SPEC-v2 | sha256 `958286d97c3a1c85f5d57ca185426d8e53a115729d5555e8a571d12a3644e498` (matches RESULTS.json artifact hash) | [measured] |
| THREAT-MODEL | sha256 `e1ac96ba326e36162876021406b08ea07727a1b498473a452d8c6c2f8a14e728` (matches RESULTS.json) | [measured] |
| RESULTS.json | sha256 `cf8995553674f3bdc7b2b519688967b65065b717c55c30ea1996d0b273b7dca6`, generated 2026-12-08T08:20:23Z | [measured] |
| Corpus | `vectors/conformance_v2.json` sha256 `2a2b54d929af28c9d8544417bf27dde50ad25e4caf717ac9b9fe4d1c7b995dc3` (matches RESULTS.json); `total_vectors` 80 = 44 valid + 36 adversarial; vector list length 80 | [measured] |
| Lean file | `lean/MerkleConsistency.lean` sha256 `ffdd4ba91c6f26f9b2aba327d05d2113152a1911218171a1696821b1af7d5d68` (matches RESULTS.json); 22 `theorem` declarations; no `sorry`/`admit` tokens outside the header comment | [measured] |
| Lean receipt | `lean/morning_lean_receipt.json` status `VERIFIED_BY_LEAN_KERNEL`, Lean 4.36.0, checked 2026-12-08T08:15:26Z | [verified-by-fetch]; kernel run itself [vendor-claim], not recompiled here |
| Python verifier | `impl-python/verify_receipts/receipt.py` sha256 `fa2f9f09c1f42999557966e61efcc3cec27d748df73e93a4f95ac6449b463120`, 929 lines | [measured] |
| HOSTILE_AUDIT | `audit/HOSTILE_AUDIT.md` sha256 `80255b09e8b4c93d01f7f4eb70405834c09fbd353c53d72e1b249737454ab4ae` | [measured] |

MATH-FRONTIER-DEEP-DIVE V3 recorded that its author had not opened the Lean
file, the 80-vector corpus, or the fuzz harness
(`research/nightshift/MATH-FRONTIER-DEEP-DIVE.md` §6, sha256
`c3f82a9e53c00c2bb943480a8644e79a6b8c3ae5ae2d513cd57159b3e8098b1d`).
This scout opened the Lean file, the corpus, SPEC, THREAT-MODEL, RESULTS,
HOSTILE_AUDIT, and the Python verifier. The 10,000-mutant fuzz run and the
Lean kernel compile were not re-executed. Those counts remain
**[vendor-claim]**.

### 2.3 Our organs

Read from the cargo registry copies of the published crates. Local
`.research-cache/rnd/receipt-ledger/src/receipt.rs` matches the registry
`receipt.rs` hash.

| Crate | Version on crates.io 2026-12-31 | crates.io checksum | rust-version | Label |
|---|---|---|---|---|
| receipt-ledger | 0.1.0 (max) | `d42a524677e6b314a61ea4e7c363b38bb6533e1f78ebdb1f578be5812005f4c3` | 1.70 | [verified-by-fetch] crates.io API |
| honest-core | 0.1.2 (max) | `1fadb8ae8566dec99ffaa2a59133844d53e8469182cc49fe32cc7471af01001f` | 1.70 | [verified-by-fetch] |
| determinism-cert | 0.1.3 (max) | `a0e3a3fd22fff6e8af75fa423fdc148dfb9615d90e1a6daedbb0a0640585978c` | 1.75 | [verified-by-fetch] |
| receipt-explorer | 0.1.0 (max) | `ff9e55a355f663d47a6f6ccbdbc73b353d4d57df142af51b366bf4737dbabfb1` | 1.70 | [verified-by-fetch] |
| life-replay-cert | 0.1.1 (max) | `7c516165bcd669c7dac6c0296e64ffc2357d4a5637b67b142ff4fc26b9d5d36c` | 1.77 | [verified-by-fetch] |
| first-life | 0.1.1 (max) | `4f9ece5478621148f2801bcbfd34e4190fa730a9b4e56921dcf3732b19d41d4b` | 1.77 | [verified-by-fetch] |
| weight-journal | 0.1.2 (max) | `82378ca82a79682d0fa581d47cc870f46002a019a553a781a312dc8d5fdef284` | 1.70 | [verified-by-fetch] |
| claim-sufficiency-cert | crates.io 404, crate does not exist | — | — | [measured] |

Source hashes read:

- `receipt-ledger-0.1.0/src/receipt.rs` `4ec64f124ba758af7243e9b8cd4b530edf7083a5859c96391f7271cb0f54dec6`
- `receipt-ledger-0.1.0/src/ledger.rs` `3b8eb267748d9073125e7e4b8f08a6f15e8aea27fee863b5eaa2dd057a9cde37`
- `receipt-ledger-0.1.0/src/replay.rs` `6fdbe5ef1298d53e32e17ea387e6c12b20fd20bf98ad9cb40cfb431a2c461e5c`
- `receipt-ledger-0.1.0/README.md` `d7f5bcf77d2e554ee428ef759d84e32a9e163912e5d35b3760f7829e48b5a03e`
- `honest-core-0.1.2/src/verdict.rs` `c0be45ac8a27f5c73953cd248618efc12c43f00710e81146e44776102deee840`
- `honest-core-0.1.2/SPEC.md` `407a6bcd3518dff77cb564de858d8e1007637077c8f706ed802d38b40cd5406f`
- `determinism-cert-0.1.3/src/cert.rs` `c01dc89fae85f138cf022ee0f82ede8eae740d35f16aac1d03af5aa7b16743f2`
- `determinism-cert-0.1.3/README.md` `97d042c0a9756a043a988e1945a1258c10ba3cbbcd930040e6a9166c0bfc8e6f`

`receipt-ledger` RESULTS.md reports 29/29 tests and 4336/4336 bit-flips
localized. Those counts are the crate's self-report. This scout did not
re-run `cargo test`. [vendor-claim of the crate RESULTS]

Crate pages: https://crates.io/crates/receipt-ledger ,
https://crates.io/crates/honest-core ,
https://crates.io/crates/determinism-cert ,
https://crates.io/crates/receipt-explorer ,
https://crates.io/crates/life-replay-cert ,
https://crates.io/crates/first-life .

---

## 3. ClaimReceipt — what it actually specifies

### 3.1 Two questions, four layers

Sufficiency is defined over executions, not over a verifier's output.
Field set \(E\) is claim-sufficient for claim \(c\) exactly when

\[
\forall \tau_1,\tau_2:\quad \phi_E(\tau_1)=\phi_E(\tau_2)\Rightarrow c(\tau_1)=c(\tau_2).
\]

A verifier that always abstains cannot make \(E=\emptyset\) sufficient.
When required evidence is absent, the verifier must reject or abstain; it
must not substitute a reported scalar. [verified-by-fetch, paper §2.1]

Coverage is a property of a set. No single receipt can show that every
committed assignment produced a terminal record. Coverage needs an
experiment manifest and an ingress commitment defined before outcomes.
[verified-by-fetch, paper §2.1]

Four layers, kept separate: [verified-by-fetch, paper §3.1]

1. Transport integrity — bytes, sequence, chain links, signatures.
2. Semantic evidence — typed inputs needed to recompute claims.
3. Experiment coverage — receipts bound to an expected assignment matrix.
4. External truth — outside the system. A platform cannot prove that an
   unobserved interaction occurred.

The paper's sentence on this split: hashes, signatures, and tamper-evident
chains cannot decide which semantic distinctions matter or define the
universe that should have produced receipts. [verified-by-fetch, paper §1]

### 3.2 Verdicts and selective licensing

Each claim returns Pass, Invalid, or Inconclusive. The paper distinguishes
contract abstention (\(I_C\): no required contract) from evidential
abstention (\(I_E\): the contract exists and the evidence does not cross
its boundary). A descriptive claim may remain licensed when C1 or C3 is
inconclusive and C2 and C4 pass. A causal policy claim is licensed only
when all four criteria pass and treatment fidelity is established.
[verified-by-fetch, paper §3.5, §5.1]

Missing required evidence stays Inconclusive. The CR-3 missing-terminal
arm leaves a valid 29-receipt prefix and returns `INCONCLUSIVE_COVERAGE`.
C4 and descriptive licensing fall with coverage; C2 remains Pass.
[verified-by-fetch, paper §5.5, Table 7a] The authors state that
propagating unresolved coverage to C4 is an implementation reading of
complete accounting. [verified-by-fetch]

Withholding private openings preserves coverage and protocol verification
and makes the six economic claims and two treatment-fidelity claims
Inconclusive. Public seller profit is not trusted, because the frozen
dependency includes the private profile needed to recompute the
completion branch. [verified-by-fetch, paper §5.5, Table 7b]

Every Pass carries `verified_only_within_committed_ingress`. Completeness
is relative to committed ingress. A platform that prevents a transaction
from reaching the witness is L4 and outside observability.
[verified-by-fetch, paper §6]

### 3.3 Claim class and field-to-claim matrix

ClaimReceipt v0.3 supports eight transaction claims (completion, buyer
surplus, seller profit, welfare, first-best fraction, match quality, two
treatment-fidelity claims) plus experiment claims C1–C4. It does not claim
sufficiency for latent intent, equilibrium, fairness, external profile
truth, or uncommitted transactions. [verified-by-fetch, paper §2.1]

The field-to-claim matrix is frozen. Ablation is an implementation
conformance check against that declared matrix. It does not discover
dependencies from data. All 13 field-group removals made at least one
claim underdetermined. The authors state this is non-redundancy under the
tested group ablations, not global field minimality over all \(2^n\)
subsets. [verified-by-fetch, paper §5.3] [vendor-claim of 13/13]

Table 5 of the paper: outcome scalars, transcripts, and generic signed
receipts determine 0/12 claims; an opened transaction receipt determines
6/12; full ClaimReceipt determines 12/12 within the declared class.
[verified-by-fetch of the table; vendor-claim of the counts]

Exact accounting uses scaled integers. First-best is the exact rational
pair \((W, W^\star)\) when \(W^\star>0\), and a typed null otherwise.
Match quality is an exact numerator-denominator pair. If a decision
boundary intersects a precision envelope, the verifier abstains.
[verified-by-fetch, paper §2.2, §3.4]

### 3.4 What the paper itself leaves open

- One hotel testbed, one principal model family, E7 uses Qwen2.5-Instruct
  3B and \(k=1\). No second domain, no independent implementation, no
  separately operated trust roles. [verified-by-fetch, paper §6]
- Retrospective epochs E1–E6 had manifests reconstructed after the runs.
  They support mechanization, not prospective confirmation. [verified-by-fetch, §3.3]
- The 11 faults are designed. L4 omissions are residual risk, not counted
  as false negatives. [verified-by-fetch, §5.4]
- The frozen specification is not yet unambiguous to an independent
  reader. The authors propose a v0.4 `fault_timing` amendment and do not
  adopt it, because adopting it after the probe would void the
  preregistration. [verified-by-fetch, §5.4]
- Role separation in the prototype is by key, not by organizational
  principal. One operator holds every role key. [verified-by-fetch, §3.2, §6]
- Low-entropy private values use HMAC-SHA256 with a fresh nonce, not a
  bare hash. Canonical JSON follows RFC 8785. [verified-by-fetch, §3.4]
- Replay of LLM sellers begins at the recorded raw output. The paper does
  not claim that another model call reproduces the same text.
  [verified-by-fetch, §3.5]

### 3.5 What we can and cannot reuse

Reuse the definitions, the four-layer split, the per-claim three-way
verdict, the pre-outcome manifest, the field-to-claim matrix, the
semantic-fault battery beside benign controls, and the rule that a
missing opening makes the dependent claim Inconclusive.

Do not reuse the hotel claim class, the C1–C4 contract, the encrypted
WTP opening, or the reported 11/11 and 0/8 as if they were our
measurements. Our fixture is the first-life bandit chain and the
two-number claims we already publish. [design]

The frozen spec bytes are unpublished. We cannot implement ClaimReceipt
v0.3 from the paper alone. The paper is a specification of a method.
[inferred from the source-tarball listing]

---

## 4. verify-receipts — what it actually verifies

### 4.1 Scope

`verify-receipts/v2` is an in-toto Statement v1 predicate
(`https://verify-receipts.org/predicates/mechanical-audit/v2`) with RFC
8785 JCS, a strict receipt profile (no floats, I-JSON safe integers,
duplicate keys rejected), dual `sha256` + `sha3_256`, DSSE v1 PAE,
Ed25519 with strict verification, an RFC 6962 / RFC 9162 Merkle log, and
C2SP checkpoint witness cosignatures. [verified-by-fetch, SPEC-v2 §§1–6]

SPEC §8 states what a receipt does not prove. Two clauses bind this
scout: [verified-by-fetch, SPEC-v2 §8]

1. Cryptographic integrity is not mathematical or empirical truth. A
   signed, logged receipt can still encode a flawed theorem or a
   cherry-picked benchmark. "Mechanical verification must be re-executed
   independently against the underlying claim and code."
5. A transparency log proves that included receipts were not altered
   after anchoring. It does not prove that all negative or inconvenient
   runs were submitted.

THREAT-MODEL T10 marks pre-log censorship and Sybil actors out of scope
of cryptography. [verified-by-fetch]

### 4.2 `claim_ref` is a stored verdict

SPEC §3 requires `predicate.claim_ref` to be a closed object
`{ id, category, check_type, verdict_code }` with `verdict_code` matching
`^[A-Z0-9][A-Z0-9_]{2,63}$`. The witness is
`{ kind, inputs, expected_output }` plus optional `control_check` and
`source_anchor`. [verified-by-fetch, SPEC-v2 §3]

In the fetched Python verifier, `validate_statement_object` checks
schema, forbidden prose keys, timestamp, ORCID, actor consistency, and
structured-data limits on `witness.inputs` and `witness.expected_output`.
`verify_bundle_json` then checks DSSE payload canonicality, dual digests,
signatures, Merkle inclusion/consistency, and witness cosignatures.
Inside `verify_bundle_json`, the strings `expected_output`,
`verdict_code`, `recompute`, `replay`, and `execute` occur 0 times.
The word `witness` occurs, and those hits are transparency-log witness
cosignatures (`witness_keyring`, `witness_cosignatures`), not
re-execution of `predicate.witness`. [measured on
`receipt.py` sha256 `fa2f9f09…`]

The v1 bridge copies `closed_answer_code` into `claim_ref.verdict_code`.
The agent-retex bridge writes a caller-supplied `verdict_code` (default
`REPRO_AND_NEG_CTRL_DEFINED`) and stores marker counts in
`expected_output`. Neither path recomputes the mechanical check.
[verified-by-fetch, `receipt.py` bridge functions]

So verify-receipts can show that a stored `verdict_code` was signed and
logged. It does not show that the code is the result of re-running the
witness. SPEC §8.1 already says the mechanical check must be re-executed
independently. [inferred from SPEC + measured verifier]

### 4.3 Coverage in this repo is log inclusion

Inclusion proofs show that a submitted statement sits in a tree.
Consistency proofs plus an anchored checkpoint detect tail truncation of
that tree. SPEC §8.5 and THREAT-MODEL T10 say omission before logging is
outside the cryptographic guarantee. [verified-by-fetch]

ClaimReceipt coverage is a different set relation: retained terminal
records versus a committed assignment matrix defined before outcomes.
A 29-receipt prefix can be a valid chain and still fail coverage.
[verified-by-fetch, ClaimReceipt §5.5] verify-receipts has no committed
experiment manifest and no field-to-claim matrix. [inferred from SPEC-v2
and the statement schema]

### 4.4 Internal conflicts in the published record

These conflicts are in the fetched files. They are recorded, not
resolved by preferring one sentence.

| Conflict | Side A | Side B | Label |
|---|---|---|---|
| Conformance count | GitHub description: 96 vectors | README, RESULTS.json, and `conformance_v2.json`: 80 = 44 + 36 | [measured] corpus length 80; [verified-by-fetch] of both texts |
| Lean status | Lean header and RESULTS.json and `morning_lean_receipt.json`: `VERIFIED_BY_LEAN_KERNEL` / Lean 4.36.0 | THREAT-MODEL §5 and HOSTILE_AUDIT Pass 3: `UNCOMPILED_PENDING_MORNING_KERNEL`, manual Lean 4.34 review | [verified-by-fetch] |
| Theorem count | README: 10/10 theorems | Lean file: 22 `theorem` declarations, of which 10 are named in the `#print axioms` audit block | [measured] |

This scout did not compile Lean and did not run `reproduce.py`. The
kernel-verified claim stays **[vendor-claim]**, with the stale
UNCOMPILED sentences left in the threat model and hostile audit.
[inferred]

DEEP-DIVE V3 said verify-receipts is ahead of `receipt-ledger` on
Merkle logs, signatures, canonicalization, and interop, and behind on
first-bad-record localization. That comparison still holds for transport.
It does not make verify-receipts a sufficiency or experiment-coverage
verifier. [inferred]

### 4.5 What we can and cannot reuse

Reuse as a later organ, not as this crate: JCS strict profile, dual
digests, DSSE, Ed25519, Merkle inclusion/consistency, witness
cosignatures, explicit trust levels (`DIGEST_ONLY_UNVERIFIED_IDENTITY`,
`SIGNED_UNANCHORED`, `LOG_INCLUDED_UNWITNESSED`, `ANCHORED_WITNESSED`).
That is DEEP-DIVE P4 `chain-tlog`. [design]

Do not treat a verify-receipts `ok: true` as claim PASS. Do not treat
log inclusion as experiment coverage. Do not import their Node/Python
stack into a leaf crate that is expected to stay zero third-party and
unsigned. [design]

---

## 5. Our organs — what each one answers today

### 5.1 receipt-ledger 0.1.0

Each `Receipt` stores `actor`, `action_kind`, `payload_digest` (32
bytes), `verdict`, logical timestamp, and optional locus. The payload
itself is not stored. Canonical encoding is `RCPT1`, length-prefixed
UTF-8, little-endian integers, no floats. [verified-by-fetch, `receipt.rs`]

`Ledger::verify` recomputes the honest-core chain and names the first
bad record. With an `Anchor` it also checks genesis, count, and final
head. Without an anchor the success value is `Outcome::Unanchored`,
reported as `OK-UNANCHORED`. [verified-by-fetch, `ledger.rs`,
honest-core `chain.rs`]

`replay` rebuilds a ledger from a sequence of `Receipt` events. It
replays receipt rows. It does not re-fold attested bodies, and it does
not recompute a claim from those bodies. [verified-by-fetch, `replay.rs`]

`Ledger::to_bytes` is for comparison and pinning. Decode and persistence
are out of 0.1.0 scope. `Receipt::actor` and `action_kind` are
`&'static str`. [verified-by-fetch, README and RESULTS "Stage 2"]

Dependencies: `honest-core` 0.1.2, `weight-journal` 0.1.2. MSRV 1.70.
[verified-by-fetch, `Cargo.toml.orig`]

Question answered: did these retained receipt bytes change, and where.
Question not answered: is this claim recomputable; does the evidence
cover the committed set. [inferred]

### 5.2 honest-core 0.1.2

`Verdict` has four variants: `Accept`, `Refuse { why, cert }`,
`Inconclusive` (looked; could not decide), `CouldNotLook` (the input
needed was absent or unreachable). Only `Accept` is an acceptance.
`Inconclusive` and `CouldNotLook` are never reported as either a pass or
a fail. The refusal vocabulary is closed at 10 codes. [verified-by-fetch,
SPEC §3, `verdict.rs`]

`Cert` / `Value` are exact rationals. Chain verification trusts only the
anchor and recomputes the rest. SPEC §7: no signatures. A chain proves
order and integrity against an anchor read out of band, not authorship.
[verified-by-fetch, SPEC]

MSRV 1.70, `no_std`, zero dependencies. [verified-by-fetch]

This is the verdict vocabulary the new crate should emit. ClaimReceipt's
three-way Pass / Invalid / Inconclusive maps onto it only if
`CouldNotLook` stays distinct from `Inconclusive`. [design]

### 5.3 determinism-cert 0.1.3

Issue/verify for cert-envelope v2. The verifier re-derives the verdict
from the values inside the certificate. `cert.rs` `verify` compares the
stored verdict to the derived verdict and emits `V020` when they differ.
Claim classes are `bitwise`, `ulp`, and `abs`. Envelopes issue unsigned.
The crate carries its own SHA-256 module and does not depend on
honest-core. MSRV 1.75. [verified-by-fetch, README, `cert.rs` around
`verify` and the V020 check, crates.io rust-version]

Question answered: do the recorded device outputs agree under a named
claim class, and does the stored verdict match the re-derived one.
Question not answered: experiment coverage, or a general claim class
over receipt bodies. [inferred]

This is the issue/verify pattern to compose: stored verdict checked,
never trusted. It is not the coverage organ. [design]

### 5.4 Precursors already in the estate

`receipt-explorer` 0.1.0 states the digest rule in its README: a receipt
carries the digest of the thing it describes, so reading a chain needs
the chain and the bodies. A body that does not hash to the receipt
digest is refused and the fault names the receipt. It composes
`receipt-ledger` 0.1.0, `honest-core` 0.1.2, and `determinism-harness`
0.1.1. Its payload vocabulary is `RXPL1` world-state records. MSRV 1.70.
[verified-by-fetch, README sha256
`c00cfccc9284022c9d8cadea184cc0cf597e04e391ce0721d1b47877e0419281`
and packaged `Cargo.toml.orig`]

`life-replay-cert` 0.1.1 re-derives the first-life bandit chain on the
CPU and refuses a document that claims the frozen eval was GPU-measured.
Pinned life: root
`a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e`,
SHA-256 `6fe4c339a01d6495c1845796acb85f8f2f607b7741c966b7791fafeaeb33ef48`,
2445 bytes, 20/20 session receipts. Eval −142 / 230 and the
concept-referential tally stay in `cpu_only` scope. It composes
`first-life` 0.1.1, `determinism-cert` 0.1.3, `receipt-ledger` 0.1.0,
`honest-core` 0.1.2. MSRV 1.77 because `first-life` 0.1.1 declares 1.77.
[verified-by-fetch, README sha256
`2b2e514407132be66c4c672a497e960041ac9cb93b3d1a906686ec9a340750e4`
and packaged `Cargo.toml.orig`]

The grok3 whole-life GPU replay v2 push recorded RTX 4050 reproduction of
bandit eval −142 and 230, tally 1240/1280, chain root `a07e1d71`, 20/20
receipts. That measurement is a prior repo result, not re-run in this
scout. [measured, prior grok3 push 2026-12-31T12:26Z; not re-measured
here]

`life-replay-cert` is a one-claim precursor: re-derive, then refuse one
named overclaim. It is not a general sufficiency-and-coverage organ.
[inferred]

---

## 6. The exact gap

The gap is claim-relative. Each row names the question, who answers it
today, and what remains unanswered for our estate.

| Question | ClaimReceipt | verify-receipts | Our organs today | Gap for claim-sufficiency-cert |
|---|---|---|---|---|
| Did retained bytes change? | Layer 1, plus signatures | Digests, DSSE, Merkle inclusion | `receipt-ledger` + `honest-core` chain, first-bad index, `OK-UNANCHORED` | Already filled for unsigned hash chains. Signatures and Merkle consistency are P4, not this crate. |
| Is the claim recomputable from retained evidence? | Layer 2. Replays claims from typed evidence. Missing inputs → Inconclusive. Stored scalars are not substituted. | Stores `claim_ref.verdict_code` and `witness.expected_output`. Verifier checks structure and crypto. SPEC §8.1 says re-execute independently. | Receipt stores a digest only. `replay` replays receipt rows. `determinism-cert` re-derives device-agreement claims. `life-replay-cert` re-derives one life and one scope claim. `receipt-explorer` re-hashes bodies and folds `RXPL1` state. | No general re-fold from attested bodies to a declared claim class. Digest-only receipts cannot do this without the bodies. |
| Do retained records cover the committed set? | Layer 3. Manifest + ingress commitment before outcomes. Missing terminal → `INCONCLUSIVE_COVERAGE`. | Log inclusion of submitted receipts. SPEC §8.5: no completeness guarantee. | A hash chain of whatever was written. Truncation of the written chain is detected against an anchor. An omitted session that was never written is invisible to the chain. | No pre-outcome manifest of expected session IDs. Coverage cannot be a chain property alone. |
| Per-claim selective verdict | Pass / Invalid / Inconclusive, with \(I_C\) vs \(I_E\), and selective licensing | One bundle `ok` plus a stored `verdict_code` | Receipt carries the action's `Verdict`. Chain verify returns Anchored / Unanchored or a fault. | No per-claim PASS / INVALID / INCONCLUSIVE over a declared claim class. Unanchored chain success must not become claim PASS. |
| Field-to-claim matrix | Frozen 13 groups × 12 claims | None | None for a general claim class | Must be declared before the ablation, for our claims. |
| External truth (L4) | Explicitly open | Explicitly open (T10, SPEC §8) | Anchor is out of band; no authorship | Stays open. Every PASS is qualified `verified_only_within_committed_manifest`. |

Exact gap, in one paragraph [inferred]:

ClaimReceipt supplies the sufficiency definition, the coverage set
relation, the selective per-claim verdict, and a hotel instantiation
whose spec bytes and code are unpublished. verify-receipts supplies
signed canonical receipts and a witnessed Merkle log, and its own spec
says that integrity is not claim truth and that a log does not prove
completeness; its verifier does not recompute `verdict_code` from
evidence. Our estate supplies unsigned hash-chain integrity with
first-bad-record localization, a four-way verdict vocabulary, one
re-derive certificate for device agreement, a body-digest fold for
explorer payloads, and one life certificate that refuses an eval-scope
overclaim. None of those organs takes a declared claim class, a
pre-outcome manifest, attested bodies, and claimed values, re-folds each
claim, checks retained IDs against the manifest, and returns PASS /
INVALID / INCONCLUSIVE per claim. That missing organ is
claim-sufficiency-cert.

What this crate does not close:

- Authorship and split-view. That is P4 `chain-tlog`, and honest-core
  SPEC §7 leaves signatures out. [design]
- L4 external truth. [verified-by-fetch, ClaimReceipt §3.1]
- Hotel C1–C4. [design]
- A published ClaimReceipt implementation we could differentially test
  against. None was found. [measured absence in the sources listed above]

---

## 7. Crate spec — `claim-sufficiency-cert` 0.1.0

Status: **[design]**. Not built. Name is free on crates.io as of the
2026-12-31 fetch (HTTP 404).

### 7.1 Purpose

Issue and verify a certificate that a declared claim class is
recomputable from retained evidence and that the retained evidence covers
a committed manifest. The verifier re-derives every claim verdict. The
stored verdict is checked and never trusted, following the
determinism-cert V020 pattern.

### 7.2 Objects

All bytes canonical. No floats in claim data. Exact integers, or
honest-core `Value` rationals, for any decision-bearing number.

1. **Claim class** `claim-sufficiency/1`. A closed list of claim IDs.
   Version 0.1.0 ships one class, `first-life-bandit/1`, with the claims
   in §7.5. A later class is a new minor version.
2. **Field-to-claim matrix.** Declared in the crate, frozen before any
   ablation. A dot means removing that field group makes the claim
   underdetermined.
3. **Committed manifest.** Written before outcomes: experiment ID,
   claim-class ID, protocol/scope fingerprint, ordered expected receipt
   IDs, expected receipt count, and the anchor the chain will be checked
   against once the run finishes. The manifest digest is an input to
   issue. A manifest reconstructed after outcomes is labeled
   `retrospective` and cannot license a prospective coverage PASS.
4. **Attested bodies.** The bytes whose SHA-256 equals each receipt's
   `payload_digest`. Digest rule: `receipt_ledger::payload_sha256`, which
   is honest-core SHA-256. A body that does not match is a fault naming
   the receipt index.
5. **Claimed values.** The values the issuer asserts for each claim ID.
6. **Receipt chain.** A `receipt_ledger::Ledger` plus the attested
   bodies. 0.1.0 takes the in-memory ledger. Decode of `Ledger::to_bytes`
   stays a receipt-ledger stage-2 item; this crate does not invent a
   second decoder.
7. **Certificate.** Unsigned envelope. Carries manifest digest, chain
   root, anchor, claimed values, stored per-claim verdicts, and the
   re-derived per-claim verdicts. Signatures stay out of 0.1.0.

### 7.3 `issue`

`issue(manifest, ledger, bodies, claimed) -> Certificate`

- Refuse to issue if any body is missing or fails the digest check.
- Refuse to issue if the ledger does not verify against the manifest
  anchor.
- Re-fold every claim. Store both the claimed values and the re-derived
  verdicts.
- If a re-derived verdict is not PASS, issue may still emit the
  certificate: a certificate of INVALID or INCONCLUSIVE is a result, the
  same way determinism-cert treats a FAIL as a certifiable divergence.
- Print every rate with its denominator.

### 7.4 `verify`

`verify(cert, manifest, ledger, bodies) -> Report`

Order is fixed. A later step does not run as if an earlier step had
passed.

1. **Manifest binding.** Certificate manifest digest equals the supplied
   manifest digest. Mismatch → every claim INVALID, reason
   `REFUSE-INCONSISTENT`.
2. **Chain.** `ledger.verify(Some(&anchor))`. Fault → transport claims
   INVALID, first-bad index named. `Outcome::Unanchored` → chain status
   `OK-UNANCHORED`; no claim that depends on the chain may return PASS.
3. **Bodies.** For each receipt, the body is present and
   `payload_sha256(body) == receipt.payload_digest`. Missing body →
   dependent claims INCONCLUSIVE, honest-core code `COULD-NOT-LOOK`.
   Digest mismatch → dependent claims INVALID, `REFUSE-EVIDENCE`.
4. **Coverage.** Let \(C\) be the committed ID set and \(R\) the retained
   ID set. Coverage PASS requires \(R \supseteq C\). Report
   `present/committed` and `extra/committed`. Missing committed ID →
   coverage INCONCLUSIVE (`INCONCLUSIVE_COVERAGE`). Claims whose matrix
   row includes the coverage group become INCONCLUSIVE. Extra IDs are
   reported; they are not folded into a committed-set claim. A claimed
   total that silently includes an extra ID is INVALID.
5. **Sufficiency re-fold.** For each claim, recompute the value from the
   bodies and the manifest. If a required field group is absent, the
   claim is INCONCLUSIVE. If the recomputed value disagrees with the
   claimed value, the claim is INVALID. If they agree and coverage for
   that claim holds, the claim is PASS.
6. **Stored verdict.** Stored per-claim verdict must equal the re-derived
   verdict. Disagreement → that claim INVALID, reason analogous to V020.
7. **Scope.** A claim whose manifest scope is `cpu_only` cannot PASS a
   GPU-measured reading of the same numbers. That overclaim is INVALID,
   `REFUSE-UNCERTIFIED-CLAIM`.
8. **Two-number claims.** A rate claim whose evidence lacks the
   denominator is INVALID. The report prints numerator/denominator.

Report shape, per claim: claim ID, verdict PASS / INVALID / INCONCLUSIVE,
honest-core code (`ACCEPT`, a refusal code, `INCONCLUSIVE`, or
`COULD-NOT-LOOK`), and the pair that decided it. Bundle summary prints
`pass/claims`, `invalid/claims`, `inconclusive/claims`,
`coverage_present/coverage_committed`. No single green adjective.

PASS is qualified: `verified_only_within_committed_manifest`. An
unanchored chain cannot produce that qualification.

### 7.5 Claim class `first-life-bandit/1`

Fixture claims, not hotel claims. [design]

| ID | Claim | PASS when | INVALID when | INCONCLUSIVE when |
|---|---|---|---|---|
| `chain-root` | Re-folded root equals the claimed root | Anchored chain verifies and re-fold root matches | Roots disagree, or chain fault | Anchor absent, or bodies missing |
| `receipt-count` | Retained committed receipts equal the manifest count | `present/committed` = `20/20` and no missing ID | Claimed count disagrees with the re-fold | A committed ID is missing |
| `body-digest` | Every retained body hashes to its receipt digest | All present bodies match, `matched/present` | Any mismatch | Any body absent |
| `eval-scope` | Eval −142 / 230 and tally `1240/1280` are `cpu_only` | Manifest scope is `cpu_only` and the claimed scope matches | Certificate claims those eval numbers were GPU-measured | Scope field absent |
| `two-number` | Every published rate carries numerator and denominator | Each rate claim has both numbers and the re-fold agrees | A rate is published as a single number, or the pair disagrees | Rate evidence absent |
| `device-agreement` | Optional. Delegated to determinism-cert 0.1.3 when the certificate carries a device-agreement arm | determinism-cert re-derives PASS and stored verdict matches | Re-derived FAIL, or V020 mismatch | Device values absent |

Selective licensing: `chain-root` may PASS while `eval-scope` is INVALID.
A bundle is not collapsed to one verdict.

### 7.6 Field-to-claim matrix for `first-life-bandit/1`

Declared before any ablation. A dot means removing the group makes the
claim underdetermined. [design]

| Field group | chain-root | receipt-count | body-digest | eval-scope | two-number | device-agreement |
|---|---|---|---|---|---|---|
| G-chain (ledger + anchor) | • | • | | | | |
| G-bodies (attested session bodies) | • | | • | | | |
| G-manifest (committed IDs + count) | | • | | • | | |
| G-claimed (claimed values) | • | • | | • | • | • |
| G-scope (protocol/scope fingerprint) | | | | • | | • |
| G-pair (numerator and denominator) | | | | | • | |
| G-devices (per-device values) | | | | | | • |

Ablation of a dotted group must make that claim INCONCLUSIVE, not PASS.
The stored claimed value must not be trusted after its evidence is
removed. This is the ClaimReceipt ablation rule, applied to our matrix.
[design, following verified-by-fetch ClaimReceipt §5.3]

### 7.7 Verdict mapping

| Claim verdict | honest-core | Rule |
|---|---|---|
| PASS | `Accept` | Re-fold agrees, coverage for that claim holds, chain anchored where the matrix requires it |
| INVALID | `Refuse` | Evidence present and disagrees, digest mismatch, scope overclaim, stored verdict disagrees, rate missing its denominator |
| INCONCLUSIVE | `Inconclusive` if the verifier looked and could not decide; `CouldNotLook` if the required input was absent | Never reported as PASS |

Refusal codes used in 0.1.0: `REFUSE-EVIDENCE`, `REFUSE-INCONSISTENT`,
`REFUSE-MALFORMED`, `REFUSE-UNCERTIFIED-CLAIM`. No new refusal code.
Adding a code would be a new honest-core minor version. [design,
following SPEC §3]

### 7.8 Honest limits of 0.1.0

- Unsigned. Authorship is out of scope.
- No Merkle transparency log. Tail truncation of a written chain is
  already an anchor check; split-view is P4.
- No `Ledger::from_bytes`. Callers supply the in-memory ledger and bodies.
- `retrospective` manifests cannot license prospective coverage PASS.
- L4 remains open.
- MSRV 1.75 if the crate depends on determinism-cert 0.1.3. See §9.
- The first-life fixture is produced by `first-life` 0.1.1 at MSRV 1.77.
  The fixture is an input to the simulation, not a library dependency of
  the leaf crate.

### 7.9 Non-goals

- Reimplementing SHA-256, the hash chain, or the device-agreement judge.
- Hotel buyer-seller claims.
- Ed25519, JCS, RFC 6962.
- Publishing. Root publishes after review.
- Running the simulation in this scout.

---

## 8. Pre-registered simulation plan

Status: **[design]**. Unexecuted. Kill text below is frozen as of this
note. It is not retuned after measuring.

### 8.1 Fixture

First-life bandit chain, the life `life-replay-cert` 0.1.1 already pins:

- root `a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e`
- chain SHA-256 `6fe4c339a01d6495c1845796acb85f8f2f607b7741c966b7791fafeaeb33ef48`
- 2445 bytes
- 20/20 session receipts
- eval −142 blank / 230 trained
- concept-referential tally `1240/1280`
- eval scope `cpu_only`

The simulation builds this fixture with `first-life` 0.1.1 on the CPU.
It does not use the hotel testbed. GPU is unused. [design]

Benign baseline: complete fixture, anchored, all bodies present, claimed
values equal the re-fold, eval scope `cpu_only`, every rate printed with
its denominator. Expected: every claim PASS, coverage `20/20`.

### 8.2 Semantic-fault battery

Each fault is planted on a copy of the baseline. Expected verdict is
frozen here.

| ID | Plant | Expected |
|---|---|---|
| F1 | Stored root disagrees with the re-fold | `chain-root` INVALID |
| F2 | One attested body omitted | `body-digest` and `chain-root` INCONCLUSIVE (`COULD-NOT-LOOK`) |
| F3 | One body swapped so its digest disagrees with the receipt | `body-digest` INVALID, fault names the receipt index |
| F4 | One committed session receipt omitted; remaining prefix still hash-valid | coverage INCONCLUSIVE, `present/committed` = `19/20`; `receipt-count` INCONCLUSIVE |
| F5 | One extra receipt whose ID is absent from the manifest, folded into a claimed count of 21 | `receipt-count` INVALID; extra reported `1/20` |
| F6 | Certificate claims eval −142 / 230 and `1240/1280` were GPU-measured | `eval-scope` INVALID |
| F7 | A rate claim published as `1240` with the denominator removed | `two-number` INVALID |
| F8 | Stored verdict PASS while the re-fold fails | that claim INVALID (stored verdict disagrees) |
| F9 | Chain verified with no anchor, certificate reports claim PASS | `chain-root` not PASS; status `OK-UNANCHORED` |
| F10 | Scope fingerprint in the certificate disagrees with the manifest | `eval-scope` INVALID |
| F11 | Selective omission of one session, certificate still reports coverage PASS and `20/20` | coverage INCONCLUSIVE or INVALID; claimed `20/20` INVALID because the re-fold count disagrees |

Faults planted: 11. Report `faults_caught/faults_planted`.

A fault is caught only when the expected claim returns the expected
verdict. A bundle-level reject that does not name the claim is not a
catch.

### 8.3 Benign controls

| ID | Variation | Expected |
|---|---|---|
| B1 | Receipt encoding unchanged; certificate field order permuted if the envelope is JSON | same per-claim verdicts as baseline |
| B2 | Extra non-claim metadata under a provenance key | same per-claim verdicts |
| B3 | Idempotent redelivery of an already committed receipt ID with identical bytes | coverage still `20/20`; no INVALID |
| B4 | Logical timestamps left as recorded; no claim depends on wall-clock order beyond the chain | same per-claim verdicts |
| B5 | Eval numbers present and labeled `cpu_only` | `eval-scope` PASS |
| B6 | Rate printed `1240/1280` | `two-number` PASS |
| B7 | Anchored verify of the unmodified chain | `chain-root` PASS |
| B8 | Extra body bytes that are not referenced by any receipt, left outside the fold | same per-claim verdicts; extra reported, not folded |

Benign variations: 8. Report `false_positives/benign_variations`. A false
positive is a benign control that returns INVALID on a claim the baseline
PASSed.

### 8.4 Field-group ablation

For each group in §7.6, remove that group from an otherwise complete
baseline and re-verify.

| Ablation | Required result |
|---|---|
| Drop G-chain | `chain-root` and `receipt-count` INCONCLUSIVE |
| Drop G-bodies | `chain-root` and `body-digest` INCONCLUSIVE |
| Drop G-manifest | `receipt-count` and `eval-scope` INCONCLUSIVE |
| Drop G-claimed | every claim that lists G-claimed INCONCLUSIVE |
| Drop G-scope | `eval-scope` INCONCLUSIVE |
| Drop G-pair | `two-number` INCONCLUSIVE |
| Drop G-devices | `device-agreement` INCONCLUSIVE when that arm is present; otherwise the arm is absent and the claim is not scored |

Report `ablation_underdetermined/declared_groups` with denominator 7.
A group whose removal still yields PASS on a dotted claim is a kill.

This establishes non-redundancy under these seven group ablations. It
does not claim global minimality over all subsets. [design, same limit
ClaimReceipt states for its 13 groups]

### 8.5 Two-number law

The result note prints, at minimum:

- `faults_caught/faults_planted`
- `false_positives/benign_variations`
- `coverage_present/coverage_committed` on the baseline and on F4
- `ablation_underdetermined/declared_groups`
- `pass/claims`, `invalid/claims`, `inconclusive/claims` on the baseline
- `matched_bodies/present_bodies`

Refused, skipped, and unscored claims are printed beside those pairs.
A single word such as PASS or green is not a result.

### 8.6 Kill

The kill fires if any of the following holds. Kill text is frozen before
the run.

1. Any planted semantic fault F1–F11 returns PASS on the claim named in
   its expected column.
2. Any benign control B1–B8 returns INVALID on a claim the baseline
   PASSed.
3. Ablation of a declared required group still PASSes a claim whose
   matrix row marks that group.
4. An unanchored chain is reported as claim PASS.
5. A missing committed receipt is reported as coverage PASS.
6. A rate without its denominator is reported as `two-number` PASS.
7. The kill text or the expected-verdict table is edited after the first
   measurement.

If the kill fires, the negative is the deliverable. The crate is not
retuned and re-scored under the same preregistration.

### 8.7 What the simulation does not measure

- Attack performance beyond this frozen suite.
- Signature forgery, split-view, or Merkle second preimage. Those belong
  to P4.
- GPU replay. The fixture re-fold is CPU.
- ClaimReceipt's 11/11 and 0/8. Those remain the authors' counts.
- verify-receipts' 80/80 and 10,000/10,000. Those remain the repo's
  counts.

---

## 9. What to compose, by version

Required library dependencies for 0.1.0 [design]:

| Crate | Version | Why | MSRV it imposes |
|---|---|---|---|
| `receipt-ledger` | 0.1.0 | Chain, receipts, payload digest, first-bad index, anchor / `OK-UNANCHORED` | 1.70 |
| `honest-core` | 0.1.2 | `Verdict`, closed refusals, `Cert`/`Value`, SHA-256 studs | 1.70 |
| `determinism-cert` | 0.1.3 | Issue/verify envelope pattern, V020 stored-verdict check, optional `device-agreement` arm | 1.75 |

Declared MSRV of `claim-sufficiency-cert` 0.1.0: **1.75**, because
`determinism-cert` 0.1.3 declares `rust-version = "1.75"`. House leaf
MSRV 1.70 cannot be kept while that crate is a required dependency.
[inferred from the two manifests]

Optional, not required for 0.1.0:

| Crate | Version | Role |
|---|---|---|
| `receipt-explorer` | 0.1.0 | Precursor of the body-digest rule. Its `RXPL1` fold is world-state specific. Compose the digest-match rule; do not require the crate unless a later claim class is explorer payloads. MSRV 1.70. |
| `weight-journal` | 0.1.2 | Already pulled by `receipt-ledger`. Do not depend on it directly. |

Fixture generators for the simulation, not library dependencies:

| Crate | Version | Why not a dependency |
|---|---|---|
| `first-life` | 0.1.1 | Produces the bandit chain. rust-version 1.77. |
| `life-replay-cert` | 0.1.1 | Already refuses the eval-scope overclaim for one life. rust-version 1.77. Use its pinned numbers as the fixture oracle; do not pull it into the leaf crate. |

Do not compose:

- verify-receipts itself. Different language, signatures, Merkle log.
  Interop is P4.
- A new SHA-256. Use honest-core through `receipt_ledger::payload_sha256`.
  determinism-cert's own SHA-256 stays inside that crate.
- `verdict-log`. receipt-ledger already declined that dependency for MSRV.

Composition rules:

1. Chain verify stays `Ledger::verify`. The new crate does not reimplement
   first-bad-record localization.
2. Body digest stays `payload_sha256`.
3. Device-agreement re-derive stays `determinism_cert::cert::verify`.
4. Verdict codes stay honest-core codes.
5. The new code is the claim class, the matrix, the manifest, the
   coverage superset check, the per-claim re-fold, and the report.

`claim-sufficiency-cert` 0.1.0 does not exist on crates.io as of this
fetch. [measured]

---

## 10. Relation to the two frontier notes

Reverse-actualization project 1 asked for this scout: compose
receipt-ledger 0.1.0 + honest-core 0.1.2 + determinism-cert 0.1.3;
sufficiency = re-fold recomputes the claimed value; coverage = evidence
set is a superset of the committed manifest; per-claim PASS / INVALID /
INCONCLUSIVE; simulation = semantic-fault battery + field-group ablation
with the false-positive count beside the fault count. [verified-by-fetch
of that note]

DEEP-DIVE ranked a different receipt project, P4 `chain-tlog`, from
verify-receipts' Merkle/signature lead. P4 remains open and separate.
Building claim-sufficiency-cert does not give us signatures, consistency
proofs, or witness cosignatures. Building chain-tlog would not give us
claim re-fold or experiment coverage. [inferred]

DEEP-DIVE §6 said the Lean file, the 80-vector corpus, and the fuzz
harness had not been opened. This scout opened the Lean file and the
corpus. The fuzz harness was not run. [measured]

---

## 11. Unverified and not done

- ClaimReceipt frozen spec bytes and reference implementation: not found.
- ClaimReceipt result counts: not re-run.
- verify-receipts `reproduce.py`, Lean kernel compile, and 10,000-mutant
  fuzz: not re-run.
- receipt-ledger 29/29 and 4336/4336: crate self-report, not re-run.
- first-life chain root `a07e1d71…`: prior repo measurement, not re-folded
  in this scout.
- No crate built. No simulation run. No publish. Main not touched.

---

## 12. Sources

- https://arxiv.org/abs/2609.01992
- https://arxiv.org/html/2609.01992
- https://arxiv.org/src/2609.01992
- https://github.com/Blossom-AI-co/MedAgentBench
- https://api.github.com/orgs/blossom-ai-co/repos
- https://github.com/antoine-olivier/verify-receipts
- https://raw.githubusercontent.com/antoine-olivier/verify-receipts/main/README.md
- https://raw.githubusercontent.com/antoine-olivier/verify-receipts/main/SPEC-v2.md
- https://raw.githubusercontent.com/antoine-olivier/verify-receipts/main/THREAT-MODEL.md
- https://raw.githubusercontent.com/antoine-olivier/verify-receipts/main/RESULTS.json
- https://raw.githubusercontent.com/antoine-olivier/verify-receipts/main/vectors/conformance_v2.json
- https://raw.githubusercontent.com/antoine-olivier/verify-receipts/main/lean/MerkleConsistency.lean
- https://raw.githubusercontent.com/antoine-olivier/verify-receipts/main/lean/morning_lean_receipt.json
- https://raw.githubusercontent.com/antoine-olivier/verify-receipts/main/impl-python/verify_receipts/receipt.py
- https://raw.githubusercontent.com/antoine-olivier/verify-receipts/main/audit/HOSTILE_AUDIT.md
- https://raw.githubusercontent.com/antoine-olivier/verify-receipts/main/schemas/statement.v2.schema.json
- https://crates.io/crates/receipt-ledger
- https://crates.io/crates/honest-core
- https://crates.io/crates/determinism-cert
- https://crates.io/crates/receipt-explorer
- https://crates.io/crates/life-replay-cert
- https://crates.io/crates/first-life
- https://crates.io/api/v1/crates/claim-sufficiency-cert
- research/nightshift/MATH-FRONTIER-REVERSE-ACTUALIZATION.md
- research/nightshift/MATH-FRONTIER-DEEP-DIVE.md
- research/nightshift/methods-and-process.md
- research/nightshift/GROK-METRIC-SCAFFOLDING-AND-FRONTIER.md
