# FRONTIER GROK2 — verifiable inference, proof-carrying outputs, TEE receipts (2027-01-01)

Lane: verifiable AI / proof-carrying inference / zkML / trusted execution / attested model outputs.
Deliverable: this note only. No crate was built, no proof was re-verified, no GPU job was run, nothing was published, no file was deleted.
Anchor: fetched 2027-01-01 UTC. Desk: grok2. Branch: `grok/grok2-frontier-20270101`.

Labels:

- **[verified-by-fetch]** — this session read the page, raw file, arXiv abstract, or IETF draft.
- **[search-extract]** — a search snippet or a search-tool page dump that was not re-fetched as a primary read. Not upgraded.
- **[inferred]** — reasoning from fetched or ledger facts.
- **[vendor-claim]** — the publisher's claim about its own system. Not treated as established.
- **[design]** — a proposal, not a measurement.

Two-number law: every rate prints its denominator. A source that omits the denominator is recorded as a defect in the source. No sentence here is a consciousness claim.

Grounding read this session: `docs/PUBLICATIONS.md` (summary table **90/90** crate rows [measured]; the file's own later note counts **93** verified artifacts including the stray `packaging-hygiene-lint` row and two PyPI packages), `research/nightshift/MILESTONE-REPOS-INDEX.md`, `research/nightshift/THE-EXACT-SUBSTRATE-THESIS.md`, `research/nightshift/MATH-FRONTIER-DEEP-DIVE.md`. Also grepped `MATH-FRONTIER-REVERSE-ACTUALIZATION.md`.

Already banked, and not re-proposed: BitExact LLM receipts and layer bisection (`layer-commit`, P2), tritify, claim-sufficiency-cert itself, ClaimReceipt, the transparency-log predicate (P4), an external Lean kernel for interval enclosures (P5), LeanCert, realfp, FloatLib, verify-receipts v2, Pramana. Proof-Carrying Certificates for LLM Pipelines (arXiv:2605.16407) was already in the deep-dive table as [search-extract]; this session fetched the paper and still does not re-propose it. That paper verifies deterministic computation around a model, not the model [verified-by-fetch].

Novelty grep this session found no zkML, TEE, attested-inference, Inference Proofs, TorchLean, DeepProve, or quantization-witness rows in the ledger, the deep dive, or the reverse-actualization note [measured by rg]. The ledger prose mentions a sibling-wave `proof-carrying-*` trio; those names are not this line's receipt organs [verified-by-fetch of PUBLICATIONS.md].

## 1. What changed on this lane

1. **A public proof-of-inference board exists, and its own authors say nobody else has rerun it.** Lucid Computing launched Inference Proofs on 2026-11-25 [verified-by-fetch, Lucid blog]. The about page, fetched 2027-01-01, says "Nobody outside our team has rerun these benchmarks yet" [verified-by-fetch]. `docs/REPRODUCE.md` says the same, and says proof bytes are not yet public [verified-by-fetch]. A stranger can rebuild the board from stored records on a laptop. A stranger cannot yet re-verify the proofs from the public repository.

2. **Passing six tamper checks is not a soundness proof.** `STANDARD.md` §1.4 records that `systems/fake`, a keyed hash over the loaded weights, passes all six checks, and is kept off the ladder because it proves a different statement [verified-by-fetch]. The method page says the six checks do not distinguish a cryptographic proof from a plain signature [verified-by-fetch].

3. **FlashProve 2's usual pass is a score, and only score 0 is exact.** The publisher README, version 0.20.0, says the proofs show how near a reply lies to committed weights, that a good score over 30 or more replies is evidence rather than proof, and that only a score of 0 is exact [verified-by-fetch, raw README]. `guide/scores.md` says G = 0 means every token is the function's own choice, and that `check.py --exact` passes nothing less [verified-by-fetch]. Anthropic's 2026-12-17 progress post says the bf16 proof of concept fixes its own rounding rule rather than reproducing the GPU's arithmetic, and that the protocol remains a research prototype with no independent security audit [verified-by-fetch, vendor-claim]. The Inference Proofs FlashProve 2 claim card says the benchmark row checks with `--exact` [verified-by-fetch, `systems/flashprove/claim.yaml`]. The same card says the proved function is not the released model, and that no proof names which model was committed. The board still prints FlashProve 2 token match **96.8%** beside Passed, 6 of 6 [verified-by-fetch, runs page]. Those are different claims. A certificate that collapses them is the failure this estate is built to refuse.

4. **AIR v1 is Attester-signed Evidence, and it does not cover the GPU.** IETF `draft-tsyrulnikov-rats-attested-inference-receipt-02`, 5 July 2026, expires **6 January 2027** [verified-by-fetch, datatracker HTML and text]. The draft says an AIR receipt is Attester-signed Evidence, not an appraisal verdict. An AIR v1 receipt emitted on an accelerator platform MUST NOT be presented as evidence that the accelerator was in confidential-computing mode; the H100 example says those receipts cover only the CPU-side attestation (§1.2, §11.7) [verified-by-fetch]. Section 5.2.12 says `security_mode` is self-asserted and that a verifier MUST NOT treat `"production"` as evidence of a secure posture [verified-by-fetch]. A later individual draft, `draft-elekula-rats-ai-inference-binding-00`, 26 November 2026, says a statement that inference ran in a TEE is insufficient if the accelerator was outside that TEE and not independently checked, and that protecting the CPU-side receipt key does not make an external accelerator trustworthy. The same draft says a composite result must not imply that every component was measured if some were omitted, and that a missing check is not a successful check [verified-by-fetch]. Composite CPU+GPU appraisal is a separate object: Intel Trust Authority documents TDX plus NVIDIA GPU attestation, dated 2026-06-16; the opening table lists H100 and B200, and later sections also name the H100/H200 and B100/B200 series [verified-by-fetch, vendor documentation]; `draft-kykdxy-rats-tdx-cgpu-ear-profile-02`, 19 July 2026, expires 20 January 2027, defines an EAR profile for TDX plus confidential NVIDIA GPUs on Azure [verified-by-fetch]. NVIDIA's 2026-07-02 blog claims confidential computing on Blackwell, including RTX PRO 6000, HGX B200, and HGX B300, with NRAS checking GPU reports together with CPU TEE measurements [verified-by-fetch, vendor-claim]. The estate GPU named in the milestone index is an RTX 4050. That card is not on the Intel-listed confidential-GPU set [inferred from the Intel page and the milestone index].

5. **Publishing quantization scales is a confidentiality break, and a December preprint proposes committing them as witnesses.** IACR ePrint 2026/3228, received 2026-12-06, approved 2026-12-09, reports that published per-tensor scales and zero points raised transferred adversarial-example success from **48.5% to 70.2%** and LLM jailbreaks from **11.5% to 44.6%** [verified-by-fetch, authors' abstract; not re-measured here]. The same abstract proposes a proof that commits scales as witnesses, with proving-time increase **18.9%** on ResNet-50 and **13.0%** on a transformer versus public-parameter proofs [verified-by-fetch, authors' figures].

6. **December 2026 zkML papers prove different relations, and none of them is a house prover.** zk-Sable, arXiv:2612.01392v1, 2026-12-01, proves bit-exact integer transformer inference for open weights, hides other clients in a batch, and states that weights are public [verified-by-fetch, abstract]. arXiv:2612.06368v1, 2026-12-02, proves a canonical correctly rounded bf16 forward pass and states that this relation is not bit-identical to a native kernel [verified-by-fetch, abstract]. zkInf, arXiv:2612.11503v1, 2026-12-07, reports cycle-accurate simulation of a 199 mm² prover chip, not a shipped part [verified-by-fetch, abstract]. Verifiable CryptoNets, arXiv:2612.12546v1, 2026-12-08, proves CKKS encrypted inference on MNIST and CIFAR-10 batches [verified-by-fetch, abstract]. Building any of these provers is outside house style.

7. **Lean neural formalization is real, and a live check on this machine stays CouldNotLook until the pin is actually run.** TorchLean, arXiv:2602.22631v2, 2026-05-24, formalizes neural networks in Lean 4 and treats CUDA kernels as explicit FFI boundaries, not silently verified code [verified-by-fetch]. The repository README says TorchLean uses FloatLib for floating-point arithmetic [verified-by-fetch]. A competition write-up claiming a 117 µs champion was not fetched: two attempts timed out. Those timing figures stay [search-extract] and are not used as facts. Local Lean memory records this machine at 15 GiB RAM, with live checks on pin v4.36.0 previously CouldNotLook. That memory was not re-measured this session.

8. **The 2026 toolchain split is release versus research licence versus deprecation.** DeepProve's README, default branch `master`, describes an end-to-end LLM proof system and prints GPT-2 512-token prove time 7.6 min, verify 1.3 s, proof 10.7 MiB on a 24-core / 504 GB CPU server [verified-by-fetch, vendor-claim]. Lagrange's 2026-06-03 post says the stack was open-sourced that day [verified-by-fetch, vendor-claim]. The `main` README URL returned 404; the `master` README was read. Jolt Atlas's README says it is a research prototype, not audited, not zero-knowledge, and not open source; proofs are checkable by anyone holding the model [verified-by-fetch]. EZKL's README says the public version is deprecated in light of the Ethereum Foundation BN254 warning [verified-by-fetch]. The Ethereum Foundation post of 2026-12-06 says BN254 should now be treated as insecure, including against classical attackers, and that Ethereum L1 is not at risk [verified-by-fetch]. A Halo2/BN254 receipt that does not name the curve is no longer an honest confidentiality or soundness claim [inferred].

## 2. Board figures, labeled as the board's own

Fetched from https://www.inferenceproofs.ai/ and https://www.inferenceproofs.ai/p/flashprove/runs on 2027-01-01. The site prints "v1.0 data through 2026-12-20". These are Lucid's published figures. This session did not rerun them.

| row | what the board prints | denominator or condition printed beside it |
|---|---|---|
| FlashProve 2, Llama 4 Maverick | Passed, 6 of 6; proving 3.9× serving; verify 4.9 s; proof 23.0 MB; token match 96.8% | 120 replies per proof; sessions 120/120, 120/120, 118/120 accepted, pooled **358/360**; prove-a-reply 3.941×; generate-and-prove 76.01×; one-time setup 27,496 GPU-s; 8× H200 |
| FlashProve 1, same model | Passed, 6 of 6; 40.9×; replaced by FlashProve 2 | commit 9e2bdd8 |
| SASH, Llama 3.1 8B | Passed, 6 of 6; 24,145× | commit 4f41667 from an unmerged pull request authored by the benchmark owner; about page discloses the tie |
| zkvm-inference, GPT-2 | Passed, 6 of 6; 4,593× | commit cc176ff |
| DeepProve, GPT-2 | Passed, 6 of 6; 66,063× | commit f79de43; integrity and confidentiality graded Not stated |

The homepage also says 18 systems were not run. An earlier method-page snapshot in a search extract printed FlashProve at 1,317× and SASH at 62,160× for runs through 2026-11-16. The pages fetched on 2027-01-01 print the later figures above. The older multiples are not used.

`REPRODUCE.md` says a laptop rebuild checks that the board follows from stored records. It also says that rebuild does not prove the records are genuine, and that re-verifying proofs needs proof bytes that are not public [verified-by-fetch].

## 3. Honest negatives

- **A frontier LLM zk prover is not a house build.** FlashProve 2's own README says full size wants eight H100s, 2 TB RAM, and up to several TB of disk [verified-by-fetch]. The local machine recorded in estate notes is an RTX 4050 class card and 15 GiB RAM. Those local figures were not re-measured this session. The negative stands as a scope limit: this lane should certify claims, and should not pretend to ship a 400B prover.
- **This house cannot issue NVIDIA confidential-computing quotes.** Intel's fetched page lists H100 and B200. NVIDIA's blog names Blackwell parts including RTX PRO 6000, B200, and B300. The milestone GPU is an RTX 4050. A local NRAS or composite EAR result would be fabricated. The deliverable is a refusal certificate, not a quote.
- **AIR v1 cannot carry GPU confidentiality.** The draft says so in normative language. A project that wraps AIR and then prints "GPU attested" fails its own source.
- **Six tamper checks do not establish soundness or weight hiding.** Both the method page and `STANDARD.md` say this, and the fake keyed-hash system is the existence proof inside their own rules.
- **Proof bytes for the public board are not public.** A certificate that claims "we re-verified FlashProve" without those bytes is false. Recomputing the board from stored records is a different, weaker claim, and `REPRODUCE.md` already names that split.
- **zkInf is a simulation.** The abstract reports cycle-accurate simulation. No chip was fetched.
- **Jolt Atlas is not a confidentiality tool.** The README says proofs are not zero-knowledge and the licence is not open source.
- **EZKL's public Halo2 line is deprecated by its own README**, citing the BN254 warning. A new estate crate should not adopt that public line as a trust root.
- **opML-style optimistic disputes are not proposed.** Layer bisection is already P2. An optimistic challenge receipt would restate that banked project.
- **zkARc (arXiv:2611.10031, 2026-11-05) is adjacent and not proposed.** It proves policy-check stages. The introduction, not the abstract, says a receipt does not establish that a natural-language translation is faithful [verified-by-fetch]. The estate already has `policy-chain` and `constraint-gate`. A ZK policy receipt would be a new prover, which this lane should not start.
- **Proof-carrying certificates for the computation around a model are already surveyed.** arXiv:2605.16407 was fetched and left banked.
- **Competition timings for TorchLean kernels were not fetched.** No idea below depends on the 117 µs figure.

## 4. Ideas

Each idea turns a frontier artifact into a receipt a stranger re-derives. None of them builds a prover, issues a TEE quote, or claims a model is safe.

### 4.1 `proof-statement-cert`

**Spec.** A zero-dependency certificate whose claim class is the statement a published inference proof actually makes, not the adjective "verified". For one pinned system and one pinned benchmark row, the certificate retains the claim-card quotes, the check-policy flag (`--exact` or a score bar), the accepted-reply count, and the fidelity figure, and it re-derives a separate verdict for each of these claims: score-true; exact match to the committed function; match to the released model; weight hiding; model identity named by the proof; six tamper checks held; soundness tested by the benchmark. A PASS on one claim cannot promote another. Missing proof bytes yield INCONCLUSIVE on re-verification, never PASS. A stored board verdict is checked and never trusted. The first fixture is FlashProve 2 at commit `c0b9013`, because the publisher README, the scores guide, and the benchmark claim card already disagree in ways a stranger can quote. Pre-registered kill: the certificate returns PASS on "released-model exact match" when the retained fidelity figure is the board's 96.8% token match, or returns PASS on soundness because six checks held. Either result kills the crate. Honest denominator on the fixture: accepted replies **358/360**, printed beside any cost multiple copied from the board and labeled as Lucid's figure, not ours.

**Sources.** Inference Proofs home, method, about, and FlashProve 2 runs page, fetched 2027-01-01. Lucid launch post, 2026-11-25. `STANDARD.md` and `REPRODUCE.md`, fetched 2027-01-01. FlashProve README 0.20.0 and `guide/scores.md`, fetched 2027-01-01. Claim cards `systems/flashprove/claim.yaml` and `systems/flashprove-1/claim.yaml`, fetched 2027-01-01. The FlashProve 1 card states that the Lean theorem is not claimed for the C++ verifier the examples run.

**Synergy.** `claim-sufficiency-cert` 0.1.0 already separates sufficiency from coverage and refuses a stored PASS when evidence is missing. `determinism-cert` 0.1.3 already re-derives a claim-classed verdict. `receipt-ledger` 0.1.0 and `honest-core` 0.1.2 carry the digest chain and the closed refusal vocabulary. `manifest-audit-verifier` 0.1.1 pins the claim card, the standard text, and the retained quotes. The new capability is a statement split the current claim class `first-life-bandit/1` does not have: a proof can be valid for a named relation and still fail the sentence a reader thinks it proved.

**Buildability.** M. The first slice recomputes verdicts from retained quotes and published board fields. It does not need H200s. Re-verifying proof bytes stays CouldNotLook until those bytes are public.

**Novelty.** Grep of the ledger, the deep dive, and the reverse-actualization note found no Inference Proofs, FlashProve, or proof-statement crate. `claim-sufficiency-cert` is the organ, not this claim class. Not already ours.

### 4.2 `attested-inference-receipt`

**Spec.** A receipt that keeps four claims apart: AIR-local signature and claim shape; CPU TEE provenance after a RATS appraisal; GPU confidential-computing state; and binding of model hash, request hash, and response hash to one inference. The verifier re-derives each claim from retained evidence. An AIR v1 receipt with no device-side GPU evidence returns INCONCLUSIVE on the GPU claim, and INVALID if the document asserts GPU confidentiality from the CPU receipt. `security_mode=production` is recorded as self-asserted and cannot produce a positive trust verdict, matching AIR §5.2.12. A missing platform quote is CouldNotLook. The crate does not parse NVIDIA or Intel quotes in v0; it refuses to invent an appraisal it did not run. Pre-registered kill: a fixture AIR receipt from the draft's own H100 confidential-compute example, presented as GPU-attested, must be refused. A second kill: a receipt whose `model_hash` is present but whose loaded-representation digest is absent must not PASS "this model ran". The draft's model-identity section, headed 7 in the fetched HTML, is the reason: a digest of a source archive does not prove the loaded representation.

**Sources.** AIR draft-02, 5 July 2026, fetched 2027-01-01, including §1.2, §5.2.12, and §11.7. Datatracker landing page for the same draft, fetched 2027-01-01, expiry 6 January 2027. `draft-elekula-rats-ai-inference-binding-00`, 26 November 2026, fetched 2027-01-01. Intel Trust Authority GPU attestation page, 2026-06-16, fetched 2027-01-01. `draft-kykdxy-rats-tdx-cgpu-ear-profile-02`, 19 July 2026, fetched 2027-01-01. NVIDIA confidential-computing blog, 2026-07-02, fetched 2027-01-01, vendor-claim.

**Synergy.** `claim-sufficiency-cert` supplies per-claim PASS/INVALID/INCONCLUSIVE and the qualification `verified_only_within_committed_manifest`. `receipt-ledger` and `honest-core` record the refusal. `manifest-audit-verifier` pins the draft text and the fixture receipts. `determinism-cert` is the precedent for "stored verdict checked, never trusted". `integer-island-cert` and `life-replay-cert` already refuse eval over-claim on one GPU; this receipt refuses accelerator over-claim the same way. The new capability is a stranger-checkable split between "the CPU enclave signed this" and "the GPU was in confidential-computing mode".

**Buildability.** S for the refusal certificate over fixtures quoted from the drafts. M if a later slice parses a real TDX quote. GPU quote appraisal stays out of scope on this hardware.

**Novelty.** No attested-inference or TEE crate appears in the ledger or the frontier survey. AIR is not `receipt-ledger`. Not already ours.

### 4.3 `quant-witness-cert`

**Spec.** A certificate that records whether quantization scales, zero points, and fitted fixed-point settings were public inputs or committed witnesses. The claim is confidentiality-relevant metadata, not model accuracy. A proof artifact or claim card that publishes scales and also claims weight hiding returns INVALID on the hiding claim. A card that says the scales are witnesses, with no retained commitment opening, returns INCONCLUSIVE. `fidelity-cert` already treats GGUF scales as format parameters for enclosure; this certificate asks a different question: were those parameters disclosed to the verifier. Pre-registered kill: the FlashProve 2 `fastest` card, which says over 400,000 fitted numbers are visible and are enough to match a known checkpoint, must not PASS weight hiding. The IACR figures are retained as the authors' abstract, with their denominators absent from the abstract page; the certificate does not reprint 48.5% or 70.2% as a measured estate result.

**Sources.** IACR ePrint 2026/3228, fetched 2027-01-01. FlashProve 2 claim card and README, fetched 2027-01-01, both stating that `fastest` exposes fitted settings. FlashProve 1 claim card, fetched 2027-01-01, listing settings fitted to the weights among visible items. EZKL README, fetched 2027-01-01, noting that ONNX-to-circuit quantization can make outputs differ, which is a fidelity fact and not a hiding fact.

**Synergy.** `fidelity-cert` 0.1.2 and `dyadic-exact` 0.1.0 already name scales and low-precision formats. `honest-core` and `receipt-ledger` carry the refusal. `claim-sufficiency-cert` keeps the hiding claim from passing on a fidelity PASS. The new capability is a hiding verdict that fails when the witness was published.

**Buildability.** S. Fixtures are claim cards and a small public-versus-witness manifest. No prover.

**Novelty.** The ledger has `fidelity-cert` and `dyadic-exact`. Neither issues a confidentiality verdict about published scales. The frontier survey does not mention IACR 2026/3228. Not already ours.

### 4.4 `relation-gap-cert`

**Spec.** A certificate that names the arithmetic relation a proof covers and refuses to treat a second relation as proved. The closed classes are: committed integer function; canonical correctly rounded bf16, exact dot then one round; native kernel output; released floating-point model. A proof of the integer or canonical relation can PASS that class and must leave "native kernel" and "released model" INCONCLUSIVE unless a separate re-derivation is retained. `float-rounding-cert` already requires a named spec and a discriminating order-sensitive control. This certificate reuses that discipline for inference proofs. Pre-registered kill: a fixture that copies arXiv:2612.06368's sentence "not bit-identical to a native kernel" and still prints bit-identical GPU replay must be refused. A second kill: FlashProve 2's residual "the proved function isn't the released model" plus the board's 96.8% token match must not become a PASS on released-model identity.

**Sources.** arXiv:2612.06368v1, 2026-12-02, fetched 2027-01-01; the paper says the canonical pass "is not bit-identical to a native kernel". zk-Sable abstract, 2026-12-01, fetched 2027-01-01, which states the proved function loses accuracy against BF16: WikiText-2 perplexity **1.9 to 8.3%** above BF16, a range with no single denominator on the abstract page, recorded as the authors' range. Anthropic progress post, 2026-12-17, fetched 2027-01-01: bf16 FlashProve fixes its own rounding rule rather than the GPU's arithmetic [vendor-claim]. FlashProve 2 claim card residual, fetched 2027-01-01. Inference Proofs runs page token match 96.8%, fetched 2027-01-01. DeepProve README, fetched 2027-01-01, claims ≥99.6% cosine similarity to the floating-point baseline at 12-bit quantization on GPT-2 [vendor-claim].

**Synergy.** `float-rounding-cert` 0.1.0, `dyadic-exact` 0.1.0, `determinism-cert` 0.1.3, `integer-island-cert` 0.1.0, and `claim-sufficiency-cert` 0.1.0. `dyadic-exact` is the estate witness for exact low-precision recompute. The new capability is a proof-relation label: the receipt says which function was proved, and the float control stays a first-class failing or unproved class. This is not `layer-commit`. P2 localizes a divergence across layers of one function. This certificate refuses to identify two functions.

**Buildability.** M. The first slice is a claim-class checker over retained statements. A later slice can recompute one `dyadic-exact` dot and show it differs from a rounded native accumulation, with the denominator printed. That experiment was not run here.

**Novelty.** P2 and BitExact receipts are banked and assume one bit-exact function. This idea starts from the December papers' admission that the proved function is a different function. Not already ours.

### 4.5 `lean-verifier-receipt`

**Spec.** Extend `proof-verification-receipt` from the mock PVR-EXPORT1 corpus to one pinned statement: a named verifier, written in Lean, accepts only proofs of a named inference relation. The receipt records the toolchain pin, the source digest, the hazard scan, and whether a live kernel check ran. If Lean was not invoked, the live arm is CouldNotLook. A publisher's sentence "proved in Lean" is retained as a quote and does not become the verdict. The first fixture is the split already visible in the fetched cards: FlashProve 1 states soundness for the Lean verifier and not for `cp_verify`; FlashProve 2 states a Lean soundness bound and also states that the GPU prover's hiding is not proved, and that the Rust verifier's theorem depends on a trusted translation. Pre-registered kill: a receipt that prints Lean-verified because the README says so, with no kernel transcript, must be refused. A second kill: a receipt that treats "GPU prover hides weights" as proved when the retained quote says it is not proved.

**Sources.** TorchLean arXiv:2602.22631v2, 2026-05-24, fetched 2027-01-01. TorchLean README, fetched 2027-01-01. FlashProve README and both claim cards, fetched 2027-01-01. `proof-verification-receipt` 0.1.0 ledger row: live Lean CouldNotLook, export is mock. FloatLib remains the floating-point library named by the prior survey and by the TorchLean README.

**Synergy.** `proof-verification-receipt` 0.1.0, `lean-trust-scan` 0.1.6, `claim-surface` 0.1.6, `manifest-audit-verifier` 0.1.1, `receipt-ledger` 0.1.0, `honest-core` 0.1.2, and `float-rounding-cert` 0.1.0 for the named numeric spec. The new capability is a proof-receipt whose subject is an inference verifier, with the mock-versus-live split kept. P5 asks an external kernel to check our interval enclosures. This asks our receipt to refuse a Lean claim we did not check.

**Buildability.** M for the quote-and-refusal receipt. A live Lean check is L on this machine until the pinned toolchain and memory are actually available, and it stays CouldNotLook until then. The 117 µs competition result is not part of the spec.

**Novelty.** `proof-verification-receipt` exists and is explicitly mock. No ledger crate binds a neural-inference verifier statement. The deep dive's Lean rows are LeanCert, realfp, FloatLib, and formal-math papers, not TorchLean or FlashProve's Lean verifier. Not already ours.

## 5. What a stranger can re-derive

| object | stranger re-derives | stranger cannot yet re-derive from public bytes |
|---|---|---|
| Inference Proofs board | check states and derived figures from stored records, per `REPRODUCE.md` | proof acceptance, because proof bytes are not public |
| FlashProve 2 claim | which sentence the publisher wrote: score, exact, hiding, residual | that the GPU prover hides weights; the publisher says that is not proved |
| AIR v1 receipt | signature shape, claim presence, and the prohibition on GPU inference from a CPU receipt | TEE provenance, until a RATS Verifier appraises the quote |
| quantization card | whether scales were public or declared witnesses | the IACR attack rates, unless the experiment is rerun |
| relation-gap card | which function the retained statement names | bit-identity with a native kernel, unless that kernel is re-executed |
| Lean verifier card | whether a kernel transcript is present | soundness of the publisher's Lean development, until the pin is checked |

## 6. Sources fetched and read

Count: **32** primary URLs fetched and read. The first 31 were read while drafting; this delivery pass re-fetched those 31 and added the Anthropic progress post. Five further GitHub HTML pages were fetched earlier and returned no usable README; they are not in the 32. Four fetches failed and are listed after the table.

| # | URL | date on source or fetch | label |
|---|---|---|---|
| 1 | https://www.inferenceproofs.ai/ | data through 2026-12-20; fetched 2027-01-01 | [verified-by-fetch] |
| 2 | https://www.inferenceproofs.ai/method | fetched 2027-01-01 | [verified-by-fetch] |
| 3 | https://www.inferenceproofs.ai/about | fetched 2027-01-01; change log through 2026-12-18 | [verified-by-fetch] |
| 4 | https://www.inferenceproofs.ai/p/flashprove/runs | sessions dated 2026-12-20; fetched 2027-01-01 | [verified-by-fetch] |
| 5 | https://lucidcomputing.ai/blog/introducing-inference-proofs | 2026-11-25 | [verified-by-fetch] |
| 6 | https://raw.githubusercontent.com/OpenLabAIVerification/inference-proofs/main/STANDARD.md | fetched 2027-01-01 | [verified-by-fetch] |
| 7 | https://raw.githubusercontent.com/OpenLabAIVerification/inference-proofs/main/docs/REPRODUCE.md | fetched 2027-01-01 | [verified-by-fetch] |
| 8 | https://raw.githubusercontent.com/OpenLabAIVerification/inference-proofs/main/systems/flashprove/claim.yaml | FlashProve 2 card; fetched 2027-01-01 | [verified-by-fetch] |
| 9 | https://raw.githubusercontent.com/OpenLabAIVerification/inference-proofs/main/systems/flashprove-1/claim.yaml | FlashProve 1 card; fetched 2027-01-01 | [verified-by-fetch] |
| 10 | https://raw.githubusercontent.com/anthropics/FlashProve/main/README.md | version 0.20.0; fetched 2027-01-01 | [verified-by-fetch] |
| 11 | https://raw.githubusercontent.com/anthropics/FlashProve/main/guide/scores.md | fetched 2027-01-01 | [verified-by-fetch] |
| 12 | https://datatracker.ietf.org/doc/html/draft-tsyrulnikov-rats-attested-inference-receipt-02 | 5 July 2026; expires 6 January 2027 | [verified-by-fetch] |
| 13 | https://datatracker.ietf.org/doc/draft-tsyrulnikov-rats-attested-inference-receipt/ | last updated 2026-07-05; expires 6 January 2027 | [verified-by-fetch] |
| 14 | https://datatracker.ietf.org/doc/html/draft-elekula-rats-ai-inference-binding-00 | 26 November 2026 | [verified-by-fetch] |
| 15 | https://datatracker.ietf.org/doc/html/draft-kykdxy-rats-tdx-cgpu-ear-profile-02 | 19 July 2026; expires 20 January 2027 | [verified-by-fetch] |
| 16 | https://docs.trustauthority.intel.com/main/articles/articles/ita/concept-gpu-attestation.html | 2026-06-16 | [verified-by-fetch] |
| 17 | https://developer.nvidia.com/blog/hardware-rooted-ai-security-that-wont-slow-you-down/ | 2026-07-02 | [verified-by-fetch], [vendor-claim] |
| 18 | https://arxiv.org/abs/2612.01392 | v1 2026-12-01 | [verified-by-fetch] |
| 19 | https://arxiv.org/abs/2612.06368 | v1 2026-12-02 | [verified-by-fetch] |
| 20 | https://eprint.iacr.org/2026/3228 | received 2026-12-06; approved 2026-12-09 | [verified-by-fetch] |
| 21 | https://arxiv.org/abs/2612.11503 | v1 2026-12-07 | [verified-by-fetch] |
| 22 | https://arxiv.org/abs/2612.12546 | v1 2026-12-08 | [verified-by-fetch] |
| 23 | https://arxiv.org/abs/2602.22631 | v2 2026-05-24 | [verified-by-fetch] |
| 24 | https://raw.githubusercontent.com/lean-dojo/TorchLean/main/README.md | fetched 2027-01-01 | [verified-by-fetch] |
| 25 | https://arxiv.org/abs/2605.16407 | v1 2026-05-13; already banked | [verified-by-fetch] |
| 26 | https://arxiv.org/abs/2611.10031 | v1 2026-11-05 | [verified-by-fetch] |
| 27 | https://lagrange.dev/blog/deepprove-is-now-open-source | 2026-06-03 | [verified-by-fetch], [vendor-claim] |
| 28 | https://raw.githubusercontent.com/Lagrange-Labs/deep-prove/master/README.md | fetched 2027-01-01 | [verified-by-fetch], [vendor-claim] |
| 29 | https://raw.githubusercontent.com/zkonduit/ezkl/main/README.md | fetched 2027-01-01 | [verified-by-fetch] |
| 30 | https://raw.githubusercontent.com/ICME-Lab/jolt-atlas/main/README.md | fetched 2027-01-01 | [verified-by-fetch] |
| 31 | https://blog.ethereum.org/2026/12/06/bn254-security-warning | 2026-12-06 | [verified-by-fetch] |
| 32 | https://www.anthropic.com/research/progress-on-flashprove | 2026-12-17 | [verified-by-fetch], [vendor-claim] |

Fetched, no usable body: GitHub HTML for `Lagrange-Labs/deep-prove`, `zkonduit/ezkl`, `ICME-Lab/jolt-atlas`, `lean-dojo/TorchLean`, `anthropics/FlashProve`. The raw files above are the reads that count.

Failed fetches: `https://www.inferenceproofs.ai/methodology` (404); `https://raw.githubusercontent.com/Lagrange-Labs/deep-prove/main/README.md` (404; `master` succeeded); `https://conjectures.io/blog/torchlean-competition-results` (timeout, twice); `https://conjectures.io/competitions/torchlean` (timeout).

Not fetched, and not used as facts: the FlashProve paper PDF; EZKL release pages; HOGE Wire's August 2026 toolchain table; RISC Zero and SP1 release notes; SafeZoneNN and Rocq-NN-Roll pages from the earlier search batch. Those remain [search-extract] or unread.

Cross-checks done: Inference Proofs launch post against the live board and about page; AIR GPU exclusion against `draft-elekula` and the Intel composite-attestation page; FlashProve README against `guide/scores.md`, the benchmark claim card, and the 2026-12-17 Anthropic post; EZKL deprecation notice against the Ethereum Foundation BN254 post; DeepProve blog against the repository README. NVIDIA performance percentages were not cross-checked against a second measurement and stay [vendor-claim]. The earlier paraphrase that `draft-elekula` says silence MUST NOT be read as trust was not in the fetched text; the fetched sentences are the ones recorded in finding 4.

## 7. Rank

1. `proof-statement-cert` — the public board and the publisher already disagree in quotable sentences, and the estate already has the sufficiency organ.
2. `attested-inference-receipt` — the IETF drafts state the GPU refusal in normative language, and the house GPU cannot honestly emit the missing quote.
3. `quant-witness-cert` — small, and it stops a published scale from being sold as hiding.
4. `relation-gap-cert` — keeps integer, canonical bf16, and native kernels from sharing one verdict.
5. `lean-verifier-receipt` — the right extension of the mock proof receipt, blocked on a live Lean pin that this note does not claim to have run.

No crate, no publish, no consciousness claim.
