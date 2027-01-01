# Frontier grok9 — constitutional AI, governance, and accountability certificates

Lane: Constitutional AI / AI governance / machine rights / accountability standards.
Scout date: fetches on 2026-12-31 (session clock). Branch date suffix: 20270101, as the task named it.
Deliverable: this note only. No crate was built, nothing was published, nothing was deleted.
Labels: [verified-by-fetch], [measured], [inferred], [design], [vendor-claim], [search-extract].
Two-number law: every rate keeps its denominator. No consciousness claim. No legal advice.
This note does not certify conformity with any statute or standard.

## 0. Grounding

Read on main `cd4cec751d0c2380450a650482a84480dc9b6f76` before the worktree was cut:

- `docs/PUBLICATIONS.md`. The file's own 2026-12-31 count is **93 verified artifacts** (90 summary-table crate names + stray `packaging-hygiene-lint` + 2 PyPI packages). [measured in the ledger; crates.io was not re-queried this scout]
- `research/nightshift/MILESTONE-REPOS-INDEX.md`. Flagship organs include `witness-receipt` 0.1.0, `origin-receipt` 0.1.0, `relay-receipt` 0.1.1, `policy-chain` 0.1.0, `budget-meter` 0.1.0.
- `research/nightshift/THE-EXACT-SUBSTRATE-THESIS.md`. Exact substrate, determined-versus-residual. Used here only as the house rule that a certificate names what is determined and refuses the rest.
- `research/nightshift/MATH-FRONTIER-DEEP-DIVE.md`. P4 `chain-tlog` already proposes wrapping `receipt-ledger` and the semantic organs, including `forget-cert`, `continuity-cert`, `policy-chain`, and `budget-meter`, as a transparency-log predicate. Section 5.2 calls those semantic organs unmatched by the frontier sources that survey fetched. Table rows 52–58 already list verify-receipts, draft-stone-aivs, agentledger, Traceseal, Agent Receipts, and agent-witness. Those are not re-proposed here.

Constitutional stack already live, from the ledger [measured in PUBLICATIONS.md]:

| crate | version | what a regulator-facing certificate can already say | honest limit already ledgered |
|---|---|---|---|
| `forget-cert` | 0.1.0 | ErasedLogical / ErasedCryptographic / NotErased / Forged; modes never cross-verify | chain-bound state the store owns; not disk, backup, or replica erasure; stage-1 crypto is toy XOR |
| `continuity-cert` | 0.1.0 | Continues / Drifts / Severed; consent never launders forgery | stage-1 consent and witness are presence, not signatures |
| `policy-chain` | 0.1.0 | Clear / Open / Breach over action sequences; Open is refuse-closed | sequence rules, not a statute |
| `constraint-gate` | 0.1.0 | Admit / Refuse / Abstain; Abstain never accepts | single-action admission |
| `budget-meter` | 0.1.0 | Admitted / Degraded / Refused; integer conservation | spend authority, not legal liability |
| `origin-receipt` | 0.1.0 | Honest / Confabulated / NoOrigin; justification must be later and marked post-hoc | backdating is named, not prevented |
| `witness-receipt` | 0.1.0 | Witnessed / Unwitnessed / ForgedWitness | keyed commitment, not identity or perception |
| `relay-receipt` | 0.1.1 | Relayed / ViewFromNowhere / BrokenChain | provenance of a statement, not its truth |
| `receipt-ledger` | 0.1.0 | hash chain, first-bad-record localization | no transparency-log consistency proof |
| `honest-core` | 0.1.2 | closed refusal vocabulary | shared studs |

Ledger stage-2 notes, already named, not re-proposed: `forget-cert` stage 2 is real AEAD+KMS, replica propagation, and receipt-ledger integration. `continuity-cert` stage 2 is real signatures, transitive multi-hop lineage, and retirement wired to `forget-cert`.

## 1. What changed on the frontier

The useful frontier for this lane is a set of requirements and drafts that name a checkable record. Several of those texts are still drafts, paywalled, or individual submissions. A certificate can speak the requirement that is already in force or already published as operative text. A certificate cannot claim a draft standard it has not read.

### 1.1 EU AI Act dates and logging text

[verified-by-fetch] AI Act Service Desk timeline, fetched 2026-12-31: https://ai-act-service-desk.ec.europa.eu/en/ai-act/timeline/timeline-implementation-eu-ai-act
The page says the timeline takes account of the Digital Omnibus on AI. Annex III high-risk rules apply from 2 December 2027. Annex I embedded high-risk rules apply from 2 August 2028. Article 50 transparency applied from 2 August 2026. A further 2 December 2026 line covers new prohibitions and the Article 50(2) transition.

[verified-by-fetch] Article 12, consolidated text as at 27 July 2026: https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-12
High-risk systems shall technically allow automatic recording of events over the lifetime of the system. Logs must enable recording of events relevant to risk situations, post-market monitoring, and deployer monitoring. For Annex III point 1(a) systems, the minimum fields are: period of each use; the reference database; the input data that led to a match; and the identification of the natural persons involved in verification of the results under Article 14(5). The Service Desk summary is marked not legally binding; the article text is the cited source. The page states it is based on the EUR-Lex consolidated version.

[verified-by-fetch] Article 19: https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-19
Providers keep Article 12(1) logs under their control for a period appropriate to the intended purpose, of at least six months, unless applicable Union or national law, in particular Union data-protection law, provides otherwise.

[verified-by-fetch] Article 26(6): https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-26
Deployers keep automatically generated logs under their control for at least six months, with the same "unless provided otherwise ... in particular in Union law on the protection of personal data" clause. Article 26(2) requires human oversight assigned to natural persons with competence, training, and authority.

[verified-by-fetch] Article 3: https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-3
A provider is a natural or legal person, public authority, agency, or other body. A deployer is a natural or legal person, public authority, agency, or other body using an AI system under its authority. The fetched definitions place the duty on those actors.

Cross-check on the date move: [verified-by-fetch] IAPP, published 9 December 2026, Michael Cooper, founder of AGLedger: https://iapp.org/news/a/the-eu-ai-act-deadline-moved-the-record-keeping-obligation-did-not
The article says Annex III obligations apply from 2 December 2027 and Annex I from 2 August 2028, and that Article 12 was not softened. The author has a vendor interest in audit ledgers. The dates match the Service Desk timeline. The claim that reconstructed records fail the word "automatic" is the author's reading; Article 12(1) itself says "automatic recording".

AI Act Article 17 is the quality-management-system obligation. GDPR Article 17 is the right to erasure. The two articles are different instruments.

### 1.2 Harmonised standards: one cited, logging still draft

[verified-by-fetch] Commission page, published 19 October 2026, last update 21 October 2026: https://digital-strategy.ec.europa.eu/en/library/first-harmonised-standard-supporting-ai-act-published-official-journal
EN 18286:2026 is described as the first harmonised standard supporting the AI Act. The Commission page says providers implementing it benefit from a presumption of conformity with the Article 17 requirements covered by the standard, and that it is mapped to Article 17 and designed to layer on ISO/IEC 42001, ISO 9001, or a sectoral QMS.

[verified-by-fetch] Commission Implementing Decision (EU) 2026/2274 of 12 October 2026, OJ 14 October 2026: https://eur-lex.europa.eu/eli/dec_impl/2026/2274/oj/eng
The annex cites EN 18286:2026, "Artificial intelligence – Quality management system for EU AI Act regulatory purposes". Recital 1 states the Article 40 presumption for requirements covered by a cited harmonised standard. The decision text fetched here does not reproduce the standard's clauses.

The standard text itself was not read. A conformity certificate for EN 18286 is out of scope for that reason. A QMS is an organisational system. The constitutional stack issues receipts about records and refusals.

[verified-by-fetch] CEN-CENELEC JTC 21 working-groups page, fetched 2026-12-31: https://jtc21.eu/working-groups/
Current numbering on that page: prEN 18229-1 is "Quality and governance of data sets in AI", status 30 Committee review. prEN 18229-3 is "Part 3: Logging", status 50 Approval, linked on the page to AI Act Article 12 as a requested harmonised standard. prEN 18229-5 Human oversight is status 50 Approval, linked to Article 14. FprEN ISO/IEC 24970 is status 50 Approval. EN 18286:2026 is status 60 Publication and marked cited in the OJEU. JTC 21 status 50 is Approval. Approval is a stage, not an OJ citation.

[verified-by-fetch] ISO catalogue, fetched 2026-12-31: https://www.iso.org/standard/88723.html
ISO/IEC 24970, "Artificial intelligence — AI system logging", stage 60.00, International Standard under publication, dated 2026-10-24. Stage 60.60, published, has no date on the page. The public abstract says the document describes capabilities, requirements, and an information model for logging of events in AI systems, and is designed to be used with a risk management system. The standard text is not on the public page.

Numbering conflict, reported rather than collapsed:

- JTC 21, fetched today, calls logging prEN 18229-3 and calls prEN 18229-1 dataset quality.
- [verified-by-fetch] https://aiactguide.net/standards/ records prEN 18229-3 as formerly prEN 18229-1, draft, stage 50, enquiry closed 20 August 2026, and says every prEN is a draft with no presumption of conformity. Secondary tracker, not the OJ.
- [verified-by-fetch] https://stepinto.dev/ai-law/article-12-of-the-eu-ai-act-wants-logs-and-lists-almost-no-fields/ dated 18 December 2026 says the July 2026 logging draft was numbered prEN 18229-1 and that the project is now prEN 18229-3. The author states the standards were not read.
- [verified-by-fetch] draft-sharif-agent-audit-trail-12, last updated 2026-12-11, still cites "prEN 18229-1 logging" and, in section 11.5, "prEN 18229-1 (AI trustworthiness framework -- Part 1: Logging)". That citation matches the older numbering.

Neither logging draft is OJ-cited on the pages fetched. A receipt may record that a log exists. It may not say the log conforms to prEN 18229-3 or ISO/IEC 24970.

### 1.3 GDPR Article 17, and the 2026 erasure literature

[verified-by-fetch] GDPR text, EUR-Lex HTML: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32016R0679
Article 17, "Right to erasure (‘right to be forgotten’)": the data subject has the right to obtain erasure without undue delay, and the controller has the obligation to erase, where a listed ground applies. Article 17(2) requires reasonable steps to inform other controllers of a public-data erasure request. Article 17(3) lists exceptions, including 17(3)(b): processing necessary for compliance with a legal obligation which requires processing by Union or Member State law.

Cross-check: [verified-by-fetch] https://gdpr-info.eu/art-17-gdpr/ carries the same Article 17(1)–(3) wording. This is a secondary consolidation, used only as a wording check against the EUR-Lex extract. A second EUR-Lex view, https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679, was retrieved by search and shows the same Article 17 heading and paragraph 1 opening.

The retention tension is in the fetched texts themselves. AI Act Articles 19 and 26(6) set a six-month floor and then defer to other law, in particular data-protection law. GDPR Article 17(3)(b) withholds the erasure duty to the extent processing is necessary for a legal obligation. Which rule wins in a given case is a legal determination. A certificate can require the operator to name the basis. It cannot decide the case.

[verified-by-fetch] arXiv:2612.05616v1, 3 December 2026, Stephanie von Maltzan: https://arxiv.org/abs/2612.05616
The abstract argues that GDPR-compliant erasure in LLMs cannot be achieved merely by suppressing output, and requires verifiable elimination of a data point's influence on the model. The paper says erasure admits degrees of approximation, and that approximation is not permissiveness. The body distinguishes literal erasure from functional "forgetting" such as de-referencing. This is a single preprint and a legal-technical argument. It is not a court holding and it was not independently replicated here.

[verified-by-fetch] arXiv:2605.27569v3, 19 August 2026, RULER, Georgina Cosma and Axel Finke: https://arxiv.org/abs/2605.27569
The abstract says four approximate unlearning methods pass output-level evaluation, and that metric M2 detects significant residuals in 10 of 12 conditions (p<0.05). The paper's own limitation note says the metrics are technical verification tools rather than legal compliance tests under GDPR Article 17. The 10/12 figure is the authors' result. It was not re-measured here. Denominator: 12 method-fraction conditions, as the paper states.

`forget-cert` 0.1.0 already receipts chain-bound logical or cryptographic deletion. Its ledger limit says that receipt is not disk or backup erasure. Neither the crate nor the ledger claims model-influence elimination. The 2026 sources are about that missing class.

### 1.4 Agent audit drafts and consent records

[verified-by-fetch] IETF datatracker, draft-sharif-agent-audit-trail-12: https://datatracker.ietf.org/doc/draft-sharif-agent-audit-trail/
The datatracker says: "This document is an Internet-Draft (I-D). Anyone may submit an I-D to the IETF. This I-D is not endorsed by the IETF and has no formal standing in the IETF standards process." Type: Active Internet-Draft (individual). Last updated 2026-12-11. RFC stream: none. The draft header still says "Intended status: Standards Track". The datatracker state controls: individual draft, not endorsed.

Fetched draft rules that matter for a certificate [verified-by-fetch, draft text, not a standard]:

- Every record must name a principal. `authority_ref` is required and may be null only under the draft's own conditions. At trust level L2 and above, `authority_ref` must be non-null and must reference an authorization artifact verifiable independently of the agent. An agent cannot attest to its own authority at L2 and above.
- Section 9.3 tombstones: a GDPR Article 17 deletion replaces the record with a tombstone that keeps `record_id`, timestamp, `parent_record_id`, and `prev_hash`; destroys the original content; requires a new signature by the deleting authority; forbids copying the original signature; and stores `tombstone_hash` of the original record because the next record's `prev_hash` will no longer match. An agent key should not be authorised to tombstone records about its own actions.
- Section 12.2 says controllers must tombstone within 30 days. That deadline is the draft's own requirement.

[verified-by-fetch] vendor site https://aat-standard.org/ fetched 2026-12-31. The site says the draft is "currently at revision 06". The datatracker shows revision 12, last updated 2026-12-11. The site also says the draft is not an adopted IETF standard. Claims on that site — court-ready evidence, independent implementations, "the only agent-evidence standard" with a reproducibility section — are [vendor-claim]. They were not independently checked. The revision mismatch is a defect in the vendor page relative to the datatracker.

`chain-tlog` already covers the transparency-log and signature gap. A new project should not rebuild AAT, SCITT, or a Merkle wrap. The unused piece is the class distinction: a tombstone is a chain event, and a chain event is not model erasure.

[verified-by-fetch] ISO/IEC DIS 27560: https://www.iso.org/standard/91775.html
Status: Draft International Standard, stage 40.00, DIS registered 2026-11-23. It will replace ISO/IEC TS 27560:2023. The abstract says it specifies a structure for recording PII principals' consent, including consent receipts and consent records, and lifecycle management of the recorded consent. The DIS text was not read. Stage 40.00 is enquiry registration. The ballot-open date is blank on the fetched page.

[verified-by-fetch] Kantara ANCR working group: https://kantarainitiative.github.io/ancr-wg/
Release 1 of the ANCR Extension for ISO/IEC TS 27560:2023 is described as a v1.0 Release Candidate, released 7 September 2026. The page says the extension is in Kantara public comment until 24 December 2026, 15:00 ET. Fetch date is after that close. The page still describes Release 1 as under review and says priority comments are not treated as resolved. ANCR's own description: a consent receipt records who processes the data, for what purpose, under what legal basis, and how to exercise rights. That description is the working group's.

[verified-by-fetch] W3C Verifiable Credentials Data Model v2.1, Working Draft 13 December 2026: https://www.w3.org/TR/vc-data-model-2.1/
The draft says verification establishes that a credential is an authentic and current statement of its issuer or presenter, and does not imply that the claims inside it are true. A Working Draft is not a Recommendation. This scout does not propose a VC stack. The sentence is the right limit for any consent certificate: a verified receipt is not a finding that the consent was freely given.

### 1.5 Accountability frameworks

[verified-by-fetch] CSA Agent 3SRM artifact page, released 12/14/2026: https://cloudsecurityalliance.org/artifacts/agent-shared-security-and-safety-responsibility-model-agent-3srm
CSA's text: the Agent Owner retains non-delegable accountability for authorizing deployment, defining permitted use, and ensuring oversight. "Accountability never rests on the agent." The same page says the designation does not determine legal duties or liability, and that the paper does not define a certification scheme. Those sentences are CSA's framework claims, not a statute.

[verified-by-fetch] IMDA Model AI Governance Framework for Agentic AI, Version 1.5, published 20 May 2026, updated 5 June 2026: https://www.imda.gov.sg/assets/63438074-73f6-4dcc-a281-030f42642cf4.pdf
The framework says humans must remain accountable. It names identity management, logging, and meaningful human accountability, including checkpoints for high-stakes or irreversible actions. It also says gaps remain in agent identity, including agents acting for multiple users and recursive sub-agent delegation. IMDA's "humans must remain accountable" is IMDA's governance framing. The IMDA factsheet HTML page returned no usable body on fetch and is not cited as read.

[verified-by-fetch] NIST news, 9 December 2026, updated 17 December 2026: https://www.nist.gov/news-events/news/2026/12/nist-drafts-updated-super-intelligence-risk-management-framework-seeks
NIST released a draft Super Intelligence Risk Management Framework 2.0, described as the successor to the AI RMF 1.0. The guidelines are voluntary. Comments are requested by 8 February 2027. The page says that, under the 29 September 2026 Executive Order, NIST communications use "super intelligence" in place of "artificial intelligence".

[verified-by-fetch] NIST engage page, updated 18 December 2026: https://www.nist.gov/itl/ai-risk-management-framework/ai-risk-management-framework-engage
Same release date, same comment deadline, and the draft "would update" the voluntary guidance.

[verified-by-fetch] NIST SP 2400-101 initial public draft, 9 December 2026: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.2400-101.ipd.pdf
The draft says Framework 2.0 is a voluntary and flexible resource. Comments are due 8 February 2027. GOVERN is the function for policies, roles, transparency, and accountability. The draft discusses agentic systems with scope constraints, traceable logging, and permission controls. A later WebFetch of the PDF timed out; the text cited here is the copy retrieved earlier the same day and read. The draft is open for comment. A conformity certificate to SI RMF 2.0 would be premature, and the framework is voluntary.

### 1.6 Machine rights

[verified-by-fetch] European Parliament resolution of 16 February 2017, TA-8-2017-0051: the search retrieval of https://www.europarl.europa.eu/doceo/document/TA-8-2017-0051_EN.html was read. A later direct fetch timed out. Point 56 says that at least at the present stage the responsibility must lie with a human and not a robot. The annex recommendation asks the Commission to consider, in the long run, a specific legal status so that the most sophisticated autonomous robots could be "electronic persons" responsible for damage. A Parliament resolution recommending that the Commission consider a status is a recommendation.

[verified-by-fetch] AI Act Article 3, cited above, defines provider and deployer as persons or bodies. The fetched definitions do not name an AI system as a legal person.

Honest negative for this sub-lane: the constitutional stack can refuse a receipt that attributes accountability to the agent alone. It cannot establish legal personhood, machine rights, or moral status. Those are legal and political determinations. No project below claims them. No sentence here is a consciousness claim.

## 2. What turns a requirement into a certificate this stack already speaks

| requirement, as fetched | certificate the stack can issue | what the certificate must refuse to say |
|---|---|---|
| GDPR Art 17 erasure of personal data | `forget-cert` class for chain-bound deletion, plus a separate class for any stronger claim | that ErasedLogical is model unlearning, disk wipe, or backup erasure |
| AI Act Art 12 automatic logs; Art 12(3) biometric minimum fields | a record-shape certificate over `receipt-ledger`, with `witness-receipt` for the named verifier | conformity to prEN 18229-3 or ISO/IEC 24970 |
| AI Act Art 19 and 26(6) six-month retention, unless data-protection law provides otherwise | a retention-versus-tombstone certificate that names the basis | a ruling on which law prevails |
| CSA / IMDA / AAT draft: a human or owner remains accountable; authority must be named | `policy-chain` + `constraint-gate` + `origin-receipt` authority receipt | legal liability, or SI RMF conformity |
| Consent purpose and withdrawal | scope check over `relay-receipt` provenance and `continuity-cert` identity | that a verified consent claim is true, or ISO 27560 conformity |
| NIST SI RMF 2.0 draft GOVERN documentation | optional mapping note only | compliance, while the text is a draft and the framework is voluntary |
| EN 18286 QMS | none, until the standard text is read | Article 17 presumption of conformity |

## 3. Ideas

Novelty check, run on main before writing: `erasure-class-cert`, `retention-tombstone-cert`, `owner-authority-cert`, `art12-record-cert`, and `consent-scope-cert` have 0 hits in `docs/PUBLICATIONS.md`, `research/nightshift/MATH-FRONTIER-DEEP-DIVE.md`, and the repository markdown grep. `chain-tlog` is already banked and is not among the five.

### 3.1 erasure-class-cert

**Spec.** A zero-dependency certificate that refuses to collapse three claims into one verdict: chain-bound deletion, output suppression, and elimination of a data point's influence on a model. Inputs are a `forget-cert` receipt, a declared erasure class, and, only when the caller claims influence elimination, a named external check. Verdicts: `ChainDeleted`, `OutputSuppressed`, `InfluenceUnchecked`, `InfluenceChecked`, `ClassForged`. `InfluenceChecked` is reachable only when the named check's own inputs and denominator are present. Otherwise the influence claim is `InfluenceUnchecked`, which is not an acceptance. Pre-registered kill: a `forget-cert` verdict of ErasedLogical or ErasedCryptographic, presented as model erasure or as GDPR-complete erasure of model influence, must verify `ClassForged`. Second kill: an output-suppression receipt with no influence check must not verify as `InfluenceChecked`. Honest denominator on any attached metric: checked conditions over declared conditions. The crate does not run RULER and does not decide Article 17.

**Sources.** arXiv:2612.05616, 3 December 2026, output suppression is not erasure of influence [verified-by-fetch, single preprint]. arXiv:2605.27569v3, 19 August 2026, output-level unlearning checks can pass while representation residuals remain; authors report M2 residuals in 10 of 12 conditions; authors say the metrics are not GDPR compliance tests [verified-by-fetch, not re-measured]. GDPR Article 17 text [verified-by-fetch].

**Synergy.** Extends `forget-cert` 0.1.0 without replacing its four verdicts. Uses `receipt-ledger` 0.1.0 for the class receipt, `honest-core` 0.1.2 for the refusal vocabulary, and `continuity-cert` 0.1.0 only to bind the identity whose record was deleted. `claim-sufficiency-cert` 0.1.0 is the precedent for "PASS only within the committed evidence". New capability: a regulator-facing receipt can say which erasure class was actually shown, and a stronger class without evidence is refused.

**Buildability.** M. The class checker and the two kills are house-style and small. Any real influence metric is a separate organ and stays CouldNotLook until a named check is supplied.

**Novelty.** `forget-cert` exists and already separates logical from cryptographic deletion. It does not class-separate chain deletion from output suppression or model-influence elimination. The name is absent from the ledger and the frontier survey. This is not `forget-cert` stage 2: stage 2 is AEAD, replicas, and ledger integration.

### 3.2 retention-tombstone-cert

**Spec.** A certificate for the conflict between keeping an automatic log and erasing personal data inside that log. The receipt records: the log's generation time, the six-month floor from AI Act Articles 19 and 26(6), whether the log is still inside that floor, and, if content was removed, a tombstone that keeps the chain checkable. Stage-1 verification is hash continuity: the tombstone stores the original record hash, the next record's previous-hash must equal that stored hash, and the tombstone must name a deleting authority distinct from the agent whose action was logged. A drop of a log still inside the six-month floor verifies only when the receipt names the overriding legal basis as a declared string. The certificate does not decide that the named basis is legally sufficient. Pre-registered kill: a tombstone whose next-record link matches neither the tombstone nor the stored original hash must fail. Second kill: deletion of a log inside the floor, with no named basis, must refuse. Third kill: a tombstone authorised only by the logged agent's own key must refuse. Signatures stay out of the leaf crate, following the `chain-tlog` note that signing is a separate organ.

**Sources.** AI Act Article 19 and Article 26(6) [verified-by-fetch]. GDPR Article 17(3)(b) [verified-by-fetch]. AAT draft-12 sections 9.3 and 12.2 [verified-by-fetch, individual draft, not endorsed by the IETF, last updated 2026-12-11]. The draft's 30-day tombstone deadline is the draft's rule, not a fetched GDPR article.

**Synergy.** Composes `forget-cert` 0.1.0 for the erasure event, `receipt-ledger` 0.1.0 for chain continuity, `policy-chain` 0.1.0 for the sequence "log, retain, then erase or tombstone", and `honest-core` 0.1.2. New capability: an erasure receipt and a retention receipt can sit on one chain without either one silently winning.

**Buildability.** M. Hash tombstones and the three kills are buildable with the current zero-dependency stack. Court-grade signatures are a later separate organ.

**Novelty.** Absent from the ledger and the frontier survey. Not `chain-tlog`: this certificate checks retention class and tombstone continuity. It does not add Merkle consistency proofs. Not `forget-cert` stage 2.

### 3.3 owner-authority-cert

**Spec.** A certificate that a consequential action names an accountable owner and an authority reference, and that accountability is not attributed to the agent alone. The receipt binds: owner identity, agent identity, action digest, authority reference, and the `policy-chain` verdict for the action sequence. Verdicts: `OwnerBound`, `AuthorityMissing`, `AgentSelfAccountable`, `DelegationOpen`. `DelegationOpen` is refuse-closed, matching `policy-chain` Open. Pre-registered kill: a consequential action with a null authority reference must not verify `OwnerBound`. Second kill: a receipt whose only accountable party is the agent must verify `AgentSelfAccountable` and refuse. Third kill: a sub-agent action whose authority chain does not reach a named owner must stay `DelegationOpen`. The certificate records CSA's and IMDA's accountability framing as declared policy inputs. It does not determine legal liability. CSA's own page says the framework does not determine liability and is not a certification scheme.

**Sources.** CSA Agent 3SRM, released 14 December 2026 [verified-by-fetch; CSA's own accountability language]. IMDA MGF for Agentic AI v1.5, 20 May 2026, updated 5 June 2026 [verified-by-fetch; IMDA's own framing]. AAT draft-12 principal and `authority_ref` rules [verified-by-fetch; individual draft]. NIST SI RMF 2.0 draft, 9 December 2026, GOVERN accountability and agentic permission controls [verified-by-fetch; voluntary draft, comments open until 8 February 2027]. The NIST draft is context. The certificate does not claim SI RMF conformity.

**Synergy.** Composes `policy-chain` 0.1.0, `constraint-gate` 0.1.0, `budget-meter` 0.1.0, `origin-receipt` 0.1.0, `relay-receipt` 0.1.1, and `continuity-cert` 0.1.0. `budget-meter` already receipts who may spend. `origin-receipt` already refuses a justification that precedes the act. `relay-receipt` already refuses a shared fact with no provenance. New capability: a spend or tool action can be refused when the authority chain stops at the agent.

**Buildability.** M. The three kills are fixture-sized. Real organisational identity proof is out of scope for stage 1; stage 1 checks declared owner, declared authority reference, and chain shape.

**Novelty.** Absent from the ledger and the frontier survey. `policy-chain` catches sequence breaches. It does not require a non-agent owner on every consequential action. `continuity-cert` checks identity continuity, not owner authority for a tool call.

### 3.4 art12-record-cert

**Spec.** A record-shape certificate for AI Act Article 12 automatic logs, scoped to fields the fetched article text actually names. For every high-risk log in the fixture corpus, the certificate checks that the record was appended as an automatic event on the chain, with a generation timestamp, rather than inserted later as a reconstruction. For Annex III point 1(a) fixtures, it also checks the four minimum fields: use period start and end, reference database, matching input, and identification of the natural person who verified the result. `witness-receipt` binds that verifier identification to the act's chain head. `origin-receipt` refuses a justification timestamped before the logged event. Pre-registered kill: a log marked reconstructed-after-the-fact must not verify as automatic. Second kill: an Annex III point 1(a) fixture missing any one of the four minimum fields must refuse and name the missing field. Honest limit printed on every receipt: this is an Article 12 field-and-automaticity check against the fetched consolidated text. It is not conformity to prEN 18229-3 or ISO/IEC 24970. Those texts were not read, and neither is OJ-cited on the pages fetched. Application dates stay on the receipt as dates, not as a claim that a deployment is in scope.

**Sources.** Article 12 [verified-by-fetch, consolidated text as at 27 July 2026]. Article 26(2) human oversight by natural persons [verified-by-fetch]. Timeline: Annex III from 2 December 2027, Annex I from 2 August 2028 [verified-by-fetch]. JTC 21: prEN 18229-3 logging at Approval [verified-by-fetch]. ISO/IEC 24970 at stage 60.00 [verified-by-fetch]. IAPP 9 December 2026 for the "automatic" reading [verified-by-fetch; author has a vendor interest; dates cross-checked to the Service Desk].

**Synergy.** Composes `receipt-ledger` 0.1.0, `witness-receipt` 0.1.0, `origin-receipt` 0.1.0, and `honest-core` 0.1.2. `receipt-explorer` 0.1.0 is the inspection precedent for naming the first bad field. New capability: a high-risk log receipt can fail closed on a missing Article 12(3) field or on a reconstructed log, without pretending a logging standard has been cited.

**Buildability.** S for the field-and-automaticity checker. M if Annex III fixture provenance and the witness binding are both in the first gate.

**Novelty.** Absent from the ledger and the frontier survey. `receipt-ledger` stores receipts. It does not know Article 12(3)'s four fields. `witness-receipt` records reception. It does not know that Article 12(3)(d) asks for the verifier's identification.

### 3.5 consent-scope-cert

**Spec.** A certificate that a later agent action stays inside a recorded consent purpose, and that a withdrawal ends that scope. The consent record names principal, controller, purpose, legal-basis label, and status `Granted` or `Withdrawn`. The action names the purpose it relies on. `relay-receipt` must verify the consent statement as `Relayed`; `ViewFromNowhere` consent refuses. `continuity-cert` must not be `Severed` for the principal; the existing rule that consent never launders forgery stays in force. `constraint-gate` refuses an action whose purpose is outside the granted scope. `policy-chain` treats grant, action, withdrawal, action as a sequence: an action after withdrawal is `Breach`. Pre-registered kill: an action after a recorded withdrawal must not verify in-scope. Second kill: consent with no provenance must verify `ViewFromNowhere` and refuse. Third kill: a purpose string that does not match the granted purpose must refuse. Honest limit: ISO/IEC DIS 27560 is at stage 40.00 and its text was not read. Kantara ANCR Release 1 is a release candidate whose public comment closed 24 December 2026; approval was not confirmed on the fetched page. W3C VC 2.1 is a Working Draft, and verification does not make the consent claim true. The certificate checks declared scope and provenance. It does not certify ISO conformity or free consent.

**Sources.** ISO/IEC DIS 27560 catalogue page [verified-by-fetch; draft, text unread]. Kantara ANCR page [verified-by-fetch; Release Candidate, comment closed 24 December 2026]. W3C VC Data Model 2.1, Working Draft 13 December 2026 [verified-by-fetch]. GDPR Article 17(1)(b) ties one erasure ground to withdrawal of consent [verified-by-fetch]. IMDA v1.5 on agent identity gaps [verified-by-fetch].

**Synergy.** Composes `continuity-cert` 0.1.0, `relay-receipt` 0.1.1, `constraint-gate` 0.1.0, `policy-chain` 0.1.0, and `origin-receipt` 0.1.0. New capability: consent becomes a scoped, withdrawable receipt that a later action must match. This is purpose scope and withdrawal. It is not `continuity-cert` stage 2 signatures or multi-hop lineage.

**Buildability.** M. Declared-scope fixtures and the three kills are house-style. Mapping every ISO 27560 field is out of scope until the DIS text is lawfully readable.

**Novelty.** Absent from the ledger and the frontier survey. `continuity-cert` already says consent never launders forgery. It does not check processing purpose or withdrawal against a later action.

## 4. Honest negatives

- **Machine personhood and machine rights.** No fetched operative text grants an AI system legal personality. The 2017 Parliament text recommends that the Commission consider a long-run status, and says responsibility must lie with a human at that stage. The stack can refuse agent-only accountability. It cannot certify rights or personhood. No project is proposed for that sub-lane.
- **EN 18286 conformity.** The OJ citation is real. The standard text was not read. A QMS presumption is not a receipt this stack can issue from the decision text alone.
- **Logging-standard conformity.** prEN 18229-3 is at Approval. ISO/IEC 24970 is under publication at stage 60.00. Neither text was read. Neither is a basis for a conformity claim today.
- **NIST SI RMF 2.0 conformity.** The document is a voluntary draft. Comments run until 8 February 2027. GOVERN language is useful context for `owner-authority-cert`. It is not a certificate target yet.
- **AAT as a standard.** draft-12 is an individual Internet-Draft with no formal standing. Tombstone and `authority_ref` rules are design inputs. The vendor site's revision-06 line is stale against the datatracker, and its court-evidence claims are vendor claims.
- **Legal adjudication.** Article 19's "unless data-protection law provides otherwise" and GDPR Article 17(3)(b) can point in different directions. The proposed certificates name the basis. They do not decide the case.
- **Already banked.** `chain-tlog` remains the transparency-log project. `continuity-cert` stage 2 remains the signature and multi-hop project. `forget-cert` stage 2 remains the AEAD and replica project. None of those is re-proposed.

## 5. Rank

1. **erasure-class-cert** — closest match to "what turns a regulatory requirement into a certificate the stack already speaks". `forget-cert` already speaks chain deletion. The 2026 sources say that sentence is the wrong sentence for model influence.
2. **retention-tombstone-cert** — the fetched Article 19 / Article 26(6) / Article 17 texts create a conflict the current crates do not record.
3. **owner-authority-cert** — December 2026 CSA text and the AAT draft both say authority must not rest on the agent. Buildable as a refusal receipt. Does not create liability.
4. **art12-record-cert** — Article 12 text is fetchable and field-poor enough to check. The logging standards are not ready to cite.
5. **consent-scope-cert** — real consent-record work is still draft or candidate. Worth building as a scope checker with a narrow claim.

## 6. Sources fetched and read

Count: **28** URLs whose retrieved content was read for this note. Search snippets that were not opened are not in the count. Failed empty fetches are not in the count.

1. https://digital-strategy.ec.europa.eu/en/library/first-harmonised-standard-supporting-ai-act-published-official-journal — fetched 2026-12-31; page published 19 October 2026, updated 21 October 2026.
2. https://eur-lex.europa.eu/eli/dec_impl/2026/2274/oj/eng — Decision of 12 October 2026, OJ 14 October 2026.
3. https://jtc21.eu/working-groups/ — fetched 2026-12-31.
4. https://www.iso.org/standard/88723.html — fetched 2026-12-31; stage 60.00 dated 2026-10-24.
5. https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-12 — consolidated text as at 27 July 2026.
6. https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-19 — same consolidation note.
7. https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-26 — same consolidation note.
8. https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-3 — definitions.
9. https://ai-act-service-desk.ec.europa.eu/en/ai-act/timeline/timeline-implementation-eu-ai-act — Digital Omnibus dates.
10. https://www.nist.gov/news-events/news/2026/12/nist-drafts-updated-super-intelligence-risk-management-framework-seeks — 9 December 2026, updated 17 December 2026.
11. https://www.nist.gov/itl/ai-risk-management-framework/ai-risk-management-framework-engage — updated 18 December 2026.
12. https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.2400-101.ipd.pdf — draft dated 9 December 2026. Retrieved and read; a later direct fetch timed out.
13. https://datatracker.ietf.org/doc/draft-sharif-agent-audit-trail/ — draft-12, last updated 2026-12-11.
14. https://arxiv.org/abs/2612.05616 — v1, 3 December 2026.
15. https://arxiv.org/abs/2605.27569 — v3, 19 August 2026.
16. https://cloudsecurityalliance.org/artifacts/agent-shared-security-and-safety-responsibility-model-agent-3srm — released 12/14/2026.
17. https://www.imda.gov.sg/assets/63438074-73f6-4dcc-a281-030f42642cf4.pdf — v1.5, 20 May 2026, updated 5 June 2026.
18. https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32016R0679 — GDPR, Article 17 read.
19. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679 — second EUR-Lex view, Article 17 heading and paragraph 1 confirmed.
20. https://gdpr-info.eu/art-17-gdpr/ — secondary wording check.
21. https://www.iso.org/standard/91775.html — ISO/IEC DIS 27560, stage 40.00, DIS registered 2026-11-23.
22. https://kantarainitiative.github.io/ancr-wg/ — Release 1 dated 7 September 2026; comment close stated as 24 December 2026.
23. https://aat-standard.org/ — vendor page, fetched 2026-12-31.
24. https://iapp.org/news/a/the-eu-ai-act-deadline-moved-the-record-keeping-obligation-did-not — 9 December 2026.
25. https://www.w3.org/TR/vc-data-model-2.1/ — Working Draft 13 December 2026.
26. https://aiactguide.net/standards/ — secondary standards table.
27. https://stepinto.dev/ai-law/article-12-of-the-eu-ai-act-wants-logs-and-lists-almost-no-fields/ — 18 December 2026; author states the logging standards were not read.
28. https://www.europarl.europa.eu/doceo/document/TA-8-2017-0051_EN.html — resolution of 16 February 2017. Retrieved and read; a later direct fetch timed out.

Not counted: the IMDA factsheet HTML page, which returned no usable body. Not read: EN 18286, prEN 18229-3, ISO/IEC 24970, and ISO/IEC DIS 27560 standard texts.

## 7. Method limits

No crate was compiled. No unlearning metric was re-run. The RULER 10/12 figure and the von Maltzan legal argument stay author claims. Vendor pages are labelled as vendor pages. Dates above are the dates printed on the fetched pages, plus the fetch day 2026-12-31. This note is ideation. Root decides whether any idea is built.
