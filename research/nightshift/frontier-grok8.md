# Frontier grok8 — agent memory, CRDTs, offline-first sync, world models, developing-agent benchmarks

Lane: agent memory / CRDTs / offline-first sync / world-model simulation / developing-agent benchmarks.
Scout date: fetches on 2026-12-31 and 2027-01-01 UTC. Cited pages were fetched again on 2027-01-01 before this note was committed. Branch date suffix: 20270101, as the task named it.
Deliverable: this note only. No crate was built, nothing was published, nothing was deleted.
Labels: [verified-by-fetch], [measured], [inferred], [design], [vendor-claim].
Two-number law: every rate keeps its denominator. No consciousness claim.
Jev tools were absent this session. Fetched pages were read as data.

## 0. Grounding

Read on main `cd4cec751d0c2380450a650482a84480dc9b6f76` before the worktree was cut:

- `docs/PUBLICATIONS.md`. Reconciliation note 3 counts **93 verified artifacts** (91 crates.io names + 2 PyPI). [measured in the ledger]
- `research/nightshift/MILESTONE-REPOS-INDEX.md`. Flagship sentence: a small society of developing integer minds whose whole life is a byte-exact receipt chain a stranger can replay. Rooms v1 is GitHub-only. The v1 sibling run is an honest negative: 10/20 self, 10/20 sibling, 20/20 second-slot position bias.
- `research/nightshift/THE-EXACT-SUBSTRATE-THESIS.md`. Determined structure is enforced by construction; learned capacity is spent on the residual; the result is a receipt.
- `research/nightshift/MATH-FRONTIER-DEEP-DIVE.md`. Ranked projects P1–P8 are math, formal methods, and numerics. Section 5.2 names `memory-lattice` among semantic receipt organs with no frontier analogue in that survey. Those eight projects are already banked.

Also read, so banked ideas stay banked: `ESTATE-SCOUT-SYNERGY-IDEATION.md` ideas 1–6 (dianoia-rooms bridge, recognition-cert, integer-island, honesty oracle, perspect-gated recognition, niche-lineage); `CROSS-MODEL-VOICE-FRONTIER.md` §7 (recognition instrument, N6 plant, niche transplant, stranger kit, voice-basin certificate, and the rest of that list); `RESEARCH-FRONTIER-DEEP-SCOUT.md` §8 (residual-as-Abstain, whole-life GPU replay, liquid-world uncharted residual, and the lower-rank list). Sibling frontier notes already on grok branches cover proof/TEE (grok2), GPU/quant (grok6), Lean/numerics (grok7), and constitutional erasure/consent (grok9: `erasure-class-cert`, `retention-tombstone-cert`, `owner-authority-cert`, `art12-record-cert`, `consent-scope-cert`).

Estate organs this lane can compose, from the ledger and the fetched `memory-lattice` crate page [verified-by-fetch 2027-01-01]:

| crate | version | what it already does | honest limit already recorded |
|---|---|---|---|
| `memory-lattice` | 0.1.0 | offline-first CRDT agent memory; ACI join; one `receipt-ledger` receipt per merge; MSRV 1.70 | LWW register orders content by `(logical time, actor, digest)`; region-edit conflicts are reported with provenance; no delete; no transport; `bare-lattice` is mapped, not depended (MSRV 1.79 > 1.70). Crate description says cells "auto-resolve conflicts"; the README says region conflicts are data. |
| `bare-lattice` | 0.2.3 | no_std zero-heap CRDT join cells, wire v2, HLC, golden vectors; 896 bit-flips, 0 corrupt accepts | MSRV 1.79 |
| `niche-lineage` | 0.1.0 | niche as receipt-chain context; sedimentation at 5 seeds / 3 niches; pre-registration sha256 `850953ea…` | N5/N6 untested; adapter deposit is a lineage stub |
| `first-life` | 0.1.1 | one verifiable life; chain root `a07e1d71…`; K1–K4 HOLD | composes `dianoia` 0.2.0; ledger lists `dianoia` 0.3.0 |
| `polis-tick1` | 0.1.0 | law sedimentation; P1-S HOLDS | 43 layers ≠ 43 distinct laws; 5/6 agents ended excluded |
| `spasim-gpu` | 0.1.0 | digest-defined dyadic universe; 10/10 golden KATs | a disagreeing kernel is a different universe |
| `forget-cert` | 0.1.0 | ErasedLogical / ErasedCryptographic / NotErased / Forged | chain-bound erasure; stage-1 toy crypto disclosed |
| `policy-chain` / `constraint-gate` / `budget-meter` | 0.1.0 | sequence governance, admission, integer budgets | each crate's ledgered threat model |
| `origin-receipt` / `witness-receipt` / `continuity-cert` | 0.1.0 | origin, reception, identity continuity | stage-1 limits ledgered |
| `claim-sufficiency-cert` | 0.1.0 | PASS / INVALID / INCONCLUSIVE; stored verdict re-derived | PASS only within the committed manifest |
| `tick-tape` | 0.1.1 | fixed-step clock, hashed checkpoints, input-tape rewind | clock and tape, not a world model |
| `determinism-cert` / `life-replay-cert` | 0.1.3 / 0.1.1 | claim-classed replay; stored verdict checked | one card, one sequential integer kernel for the life replay |

`rooms` v1 remains GitHub-only. `quilt-engine` is a sibling checkout at `/home/proart/fleet-f12/quilt-engine`, Python 3.11 standard library, `TransmissionEnvelope` plus Jev-pair seam arbitration, contract version = SHA-256 of the statement. It is outside the crates.io ledger. [measured from that README]

## 1. What changed on the frontier

The useful change for this lane is a set of December 2026 memory and CRDT results that name a checkable refusal: answer only when every preferred repair agrees; keep the conflict; sign the published history; score deletion by what else it erases. Generative world models shipped in the same half-year. They produce frames. They do not produce a digest a stranger can recompute.

### 1.1 Signed local-first history is released, and still experimental

[verified-by-fetch] Automerge JS `3.6.0`, GitHub release published 2026-12-18T15:52:16Z: https://github.com/automerge/automerge/releases/tag/js/automerge-3.6.0
The release adds experimental attested mode. Documents sign history with Ed25519. `save` writes published history with its proofs. Merge between attested documents moves published history only. Merge of an attested document with an unattested one throws. Attested documents reject `generateSyncMessage` / `receiveSyncMessage` and historical clones. `anonymize` of an attested document is a new unattested diagnostic copy with no proofs. The same release adds author masking and `ViewPoint`.

[verified-by-fetch] Automerge Rust crate API, fetched 2027-01-01: https://crates.io/api/v1/crates/automerge
Max version `0.13.0`, published 2026-12-18T15:31:34Z, `rust_version` 1.90.0, not yanked. Normal dependencies on that version include `ed25519-dalek` ^3.0, `flate2`, `getrandom`, `sha2`, `serde`, `thiserror`, `tracing`, and others: https://crates.io/api/v1/crates/automerge/0.13.0/dependencies
House style for this estate is MSRV 1.70 and zero third-party dependencies at the leaves. `automerge` 0.13.0 sits outside that floor. The attested rules can be mapped. The crate is not a runtime dependency of a house certificate.

[verified-by-fetch] docs.rs attestation module for 0.13.0: https://docs.rs/automerge/0.13.0/automerge/attestation/index.html
`Config::attested`. The private key never enters Automerge. Signing is `signing_requests` then `insert_signatures`. `save` contains published history with proofs. Unsupported in an attested document: the sync protocol, and merging with an unattested document in either direction. `anonymize` yields an unattested diagnostic copy. The crate root page, fetched the same day, still describes ordinary Automerge conflicts as a deterministic winner with the losing value available through `get_all`: https://docs.rs/automerge/0.13.0/automerge/

[verified-by-fetch] Automerge December 2026 blog: https://automerge.org/blog/2026-december/
Repo 3.0 is out, rebuilt on Subduction, with optional end-to-end encryption through Keyhive. Automerge 3.6 signs history and adds view points. Keyhive ships `@keyhive/keyhive` 0.11.0 and `keyhive_core` 0.15.0. The repo integration `@automerge/automerge-repo-keyhive` is `0.9.0-alpha.3`. The blog says the integration is still alpha, the API may change, and a red-team audit is coming next year. Community call: 2027-01-15 16:00 UTC. These are the project's own release notes.

[verified-by-fetch] npm `@keyhive/keyhive` 0.11.0, published 2026-12-16T00:28:15Z: https://www.npmjs.com/package/@keyhive/keyhive
The README warning says Pre-alpha.

[verified-by-fetch] Martin Kleppmann keynote page, 24 Sep 2026, SRDS, Rome: https://martin.kleppmann.com/2026/09/24/srds-keynote.html
Title: "Byzantine Eventual Consistency for Reliable Local-first Software". The abstract says practical local-first systems have to tolerate potentially malicious clients, and that Automerge makes the approach efficient. The page is a talk abstract. No transcript was fetched. The SRDS keynotes URL https://srds-conference.org/index.php/keynotes/ returned 404 on this scout.

### 1.2 Other local-first systems: alpha, draft, or vendor claim

[verified-by-fetch] Loro Streams product page: https://streams.loro.dev/
The page labels the product Alpha. Vendor claims on that page: works with Loro, Yjs, and Automerge; agent-ready CLI; multi-agent orchestration over durable streams.

[verified-by-fetch] npm `@loro-dev/streams-crdt` 0.28.1, published 2026-12-26T11:40:27.658Z: https://www.npmjs.com/package/@loro-dev/streams-crdt
Companion `@loro-dev/streams-client` 0.19.0, published 2026-12-25T16:36:41.700Z: https://www.npmjs.com/package/@loro-dev/streams-client

[verified-by-fetch] Loro blog, Zixuan Chen, 2026-09-21, page says last updated 2026-12-26: https://loro.dev/blog/crdt-is-not-enough
The post says CRDT libraries already give eventual consistency, and that a sync engine still has to handle directory discovery, local storage, cross-document visibility, authentication, and encryption. Flock, a directory CRDT, "we'll open-source it in the future." Cross-document visibility: a notification can arrive before the message body. "We have not yet built a general mechanism for this in Lody." Authentication "is still centralized." End-to-end encryption: "we'll probably ship it next month," written on 2026-09-21. The December 26 update line does not retract those sentences. Treat the September promises as unconfirmed by this scout. Vendor account.

[verified-by-fetch] IETF datatracker, draft-toomim-httpbis-braid-http-05: https://datatracker.ietf.org/doc/draft-toomim-httpbis-braid-http/
Last updated 2026-11-02. Expires 6 May 2027. Intended status Informational. RFC stream none. IESG state "I-D Exists". The draft text says Internet-Drafts are work in progress and inappropriate to cite except as such. Braid-HTTP is a draft. The same text was read at the versioned URL https://datatracker.ietf.org/doc/draft-toomim-httpbis-braid-http/05/

[verified-by-fetch] Morpheus paper, arXiv:2612.44847v1, 28 Dec 2026: https://arxiv.org/abs/2612.44847
The paper presents synthesis of pure operation-based CRDTs and compaction functions from sequential specifications. The abstract says all results are mechanically verified in Rocq. The body says the proofs are mechanized in Rocq 9.2. Those Rocq artifacts were not rechecked here. Paper claim.

Late-December agent-memory products, read as vendor pages:

- [verified-by-fetch] `sequico/server-noonien`: GitHub page https://github.com/sequico/server-noonien showed the repository title and 0 stars; the README body was read at https://raw.githubusercontent.com/sequico/server-noonien/main/README.md. The README calls the graph an LWW-Element-Set ordered by `(HLC, node, sequence)`, and later says the fold's last-writer-wins order trusts the operation's HLC stamp, so a member whose clock is far ahead wins every conflict on its elements. Vendor claim. Code was not audited. A sentence claiming there is no last-write-wins data loss was not present on the README fetched 2027-01-01.
- [verified-by-fetch] DSH Soul releases: https://github.com/icyaaaww/dsh-soul/releases — v4.0.0 dated 2026-12-30. Release notes claim Merkle-CRDT sync with HLC LWW-Element-Set and OR-Set. Vendor claim. Code was not audited.
- [verified-by-fetch] Mazarbul marketplace page, updated 21 Dec 2026, version v0.2.3: https://odel.app/modules/mo-cmyk/mazarbul — vendor claims an ed25519-signed append-only log, git sync, and byte-identical convergence. Vendor claim. Code was not audited.

MeshSync was not cited. A prior attempt in this research line met HTTP 403; this scout did not obtain a readable MeshSync page.

### 1.3 Agent memory: certain answers, kept conflicts, and deletion granularity

[verified-by-fetch] CertMem, arXiv:2612.24625, submitted 2026-12-15: https://arxiv.org/abs/2612.24625 and https://arxiv.org/html/2612.24625
Certain answers from inconsistent-database theory. A value is returned only if it holds in every preferred repair; otherwise the answer is undetermined. The paper claims soundness, and maximality under stated conditions, and polynomial time for a fixed rooted path query under keys, deletions, and rules with at most one source per key. Paper claims on the fetched pages: most accurate or tied in 7 of 9 settings; the only method under 15% wrong answers in all 18 settings of Table 1; FC-PO wrong-answer rate below 3% up to 262K tokens; MEME 84.3–94.7% correct with 4.1–6.8% wrong; replaying extracted FC-PO facts in three write orders leaves CertMem answers unchanged, while newest-by-arrival changes 47.1% of its answers. Code is claimed at https://github.com/EonHao/CertMem. The GitHub fetch showed the repository exists, 0 stars, and no README body. The code was not inspected. Numbers above are paper claims.

[verified-by-fetch] StateFuse, arXiv:2607.05844, submitted 2026-07-07: https://arxiv.org/abs/2607.05844
Conflict-preserving memory contract on standard OpSet/CRDT merge. The paper says it introduces no new join algebra. Resolvers operate at projection time and cannot rewrite replicated state. On a 282-question MemoryAgentBench conflict slice, the compared methods tie on answer accuracy at 97.5%. Conflict-preserving surfaces keep contradictions visible; collapsed surfaces do not. Under conservative abstention the paper reports 64.9% accuracy and 2.1% false certainty on those 282 questions. The paper's own scope is contradiction surfacing, abstention, and auditable correction. HTML and PDF of the same paper were also fetched. Code is claimed at github.com/nZiben/statefuse; that repository was not inspected on this scout.

[verified-by-fetch] BeliefGraph, arXiv:2612.36217, submitted 2026-12-22, v2 2026-12-23: https://arxiv.org/abs/2612.36217 and https://arxiv.org/html/2612.36217v2
Query-independent write-time conflict detection. A contract decides settlement. Across people, both statements stay until a person decides, or a named topic owner wins. Code retires a fact only with a recorded decision. v2 abstract, fetched: single-person detect 30/30, repair 27/30, serve 26/30; comparison set answer 28/30 (93.3%), recall 89/90 (98.9%); public long-conversation score 164/199 (82%); second benchmark of 20 scenarios, 20/20 when a person decides and 19/20 when the topic owner decides; no fact retired without a recorded decision. The conflict doctor is a language-model agent. Paper claims. A public code release was not confirmed on the pages read.

[verified-by-fetch] AgentForgetBench, arXiv:2612.33038, submitted 2026-12-20: https://arxiv.org/abs/2612.33038
Deletion granularity is object, event, or association. Lossless summary rewriting keeps 100% of valid siblings in storage, and BM25 sibling accuracy falls to 61.6% while dense Recall@5 falls to 27.6%. Mem0 default editing prompts break down after three updates. HTML of the same paper was also fetched. Paper claims. The GitHub repository named by search was not inspected on this scout.

[verified-by-fetch] DC-Bench, arXiv:2612.01503, submitted 2026-12-01: https://arxiv.org/abs/2612.01503
800 trajectory pairs, eight domains. Best existing paired accuracy 57.5% at L1 and 27.9% at L2. DC-Ledger 64.6% L1 and 37.5% L2. Full history 41.7% at L2. Among pairs where the reader recovered both L1 answers, the agent still chose at least one wrong action in 52.8% of full-history cases and 59.4% of DC-Ledger cases. Project page, fetched, agrees on 800 pairs, 57.5%, 27.9%, 64.6%, 37.5%, and 41.7%, and says code is MIT and the dataset is CC BY 4.0: https://dc-bench-memory.github.io/ . Paper and project-page claims. The harness was not run here.

[verified-by-fetch] LongMemEval-V2, arXiv:2605.12493, submitted 2026-05-12: https://arxiv.org/html/2605.12493
451 questions, five abilities, up to 500 trajectories and 115M tokens. Abstract: AgentRunbook-C 72.5% average, strongest RAG 48.5%, Codex 69.3%. Project page, fetched: Small 74.9% and Medium 70.1% for AgentRunbook-C; RAG slice+notes 51.0% / 45.9%; Codex 69.9% / 68.7%. https://xiaowu0162.github.io/longmemeval-v2/ . The 72.5% figure is the average of 74.9 and 70.1. The abstract's 48.5% matches the average of 51.0 and 45.9, rounded. The abstract's 69.3% matches the average of 69.9 and 68.7. The HTML body also prints slice-RAG 40.1% and AgentRunbook-R 57.8%; those body figures are a different aggregation from the abstract's strongest-RAG line, and both are recorded. Hugging Face dataset page, fetched: Apache-2.0, 451 questions, 1,870 trajectories. https://huggingface.co/datasets/xiaowu0162/longmemeval-v2 . Author claims. Scores were not reproduced here.

[verified-by-fetch] WeLA, arXiv:2612.28175, submitted 2026-12-17: https://arxiv.org/abs/2612.28175
Verifiable Evidence Bottleneck and an evidence ledger. WeTrace: 238 worlds, 657K events, 785K records, 38K tasks, 66% multi-source. Macro Evidence F1 and 26.8% relative improvement are paper claims. The abstract says: "The data and models will be available after internal approval." The dataset is unreleased on the page read.

### 1.4 World models that shipped as generators

[verified-by-fetch] NVIDIA Cosmos 3 GitHub release, published 2026-06-01T04:38:57Z: https://github.com/NVIDIA/cosmos/releases/tag/Cosmos3
Cosmos3-Nano 16B and Cosmos3-Super 64B. The release notes claim state-of-the-art open-model performance. Vendor claim.

[verified-by-fetch] Hugging Face blog, published 2026-06-01: https://huggingface.co/blog/nvidia/cosmos-3-for-physical-ai
Same two sizes. Nano is described as runnable on a workstation GPU such as RTX PRO 6000. Super is described as running on Hopper and Blackwell. Vendor claim. Model cards fetched: https://huggingface.co/nvidia/Cosmos3-Nano and https://huggingface.co/nvidia/Cosmos3-Super . Nano card lists release date Hugging Face 05/31/2026 and GitHub 05/31/2026, license OpenMDW1.1, 16B parameters. The GitHub release timestamp is 2026-06-01T04:38:57Z. Both dates are recorded.

[verified-by-fetch] Genie 4, DeepMind blog, 27 October 2026: https://deepmind.google/blog/genie-4-a-new-generation-of-world-simulation/
Announced. Research preview for trusted testers. The page says it is coming soon to Google AI Ultra subscribers in Project Genie and to early access partners of the Gemini API and Google AI Studio.

[verified-by-fetch] Google blog, 18 November 2026: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/genie-4-now-available-project-genie/
Rolling out to eligible Google AI Ultra subscribers. Genie 3 sessions extended to up to 3 minutes.

[verified-by-fetch] Google blog, 19 November 2026: https://blog.google/innovation-and-ai/technology/developers-tools/genie-4-in-gemini-api/
Genie 4 available on the Gemini API and Google AI Studio. Continuous 720p worlds at 24 fps.

[verified-by-fetch] DeepMind models page: https://deepmind.google/models/genie/
"Genie 4 is now available in Project Genie, starting with eligible Google AI Ultra subscribers, and the Gemini API and Google AI Studio." Limitations on the same page: "around a minute of continuous interaction."

[verified-by-fetch] Google AI Studio model page: https://aistudio.google.com/docs/models/genie-4
Max session duration up to 120 seconds. Visual coherence strongest during the first 45–90 seconds. Paid tier only. Vendor documentation.

Availability and duration disagree across Google's own pages and dates. October 27 says preview and coming soon. November 18 says rolling out to Ultra. November 19 says available on the Gemini API. The models page says now available and around a minute. The AI Studio page says up to 120 seconds. All of these are vendor statements. None of them describes a digest-defined simulator.

[verified-by-fetch] Dreamer 4, arXiv:2509.24527v1, 29 Sep 2025: https://arxiv.org/abs/2509.24527
Paper claim: diamonds in Minecraft from offline data, in 0.7% of episodes, over 1000 episodes of 60 minutes. Earlier anchor. Code and weights release was not confirmed on the page read. A generative world model.

### 1.5 Developing-agent and cooperation evaluations

[verified-by-fetch] GovSim-SelfGovern, arXiv:2609.22600v3, 22 Dec 2026: https://arxiv.org/abs/2609.22600v3
Five agents, a fishery, executable Python laws, sandbox dry-run, majority vote. G1 intact-community survival 52.5% to 75.0%, paired exact p=.035, Holm-corrected p=.211 across the six governance tests. Each main cell is n=5 seeds; eight models. Exile named in the preview ratifies at 1.6% of proposals of that type, across the baseline proposal set. Controlled replay: 8.3% named versus 54.7% deferred, n=470. The abstract rounds those replay rates to 8% and 55%. Framing can swing self-removal from 2.5% to 91%. G2 and G3 show no significant intact-survival difference. Paper claims. The v3 body is the source of the denominators above. The v1 PDF, fetched separately, is dated 18 Sep 2026 and its abstract does not print the 52.5% to 75.0% headline. On 2027-01-01 the unversioned abstract URL and the unversioned PDF URL both returned the v3 text.

[verified-by-fetch] AgentCL, arXiv:2606.02461v3, 26 Sep 2026: https://arxiv.org/abs/2606.02461
Dependent streams separate memory designs more than conventional streams. Metrics: plasticity gain, stability gain, generalization gain. The paper reports a stability bottleneck: transfer gains coexist with interference on conventional and independent tasks. Paper claims.

[verified-by-fetch] EmbodiedCLBench, arXiv:2610.13021v1, 09 Oct 2026: https://arxiv.org/abs/2610.13021
268 tasks: 168 basic, 100 advanced. Table 1 zero-shot advanced success runs from 3.0% to 12.0% across the harness/model rows. The prose says zero-shot advanced success is around 10%, and that in-context learning and skill learning raise it above 30%. Table cells for those learning rows run from 16.0% to 52.0%. Paper claims.

[verified-by-fetch] StuLife, Findings of EMNLP 2026, anthology page: https://aclanthology.org/2026.findings-emnlp.770/
GPT-5 StuGPA 17.9/100. Paper claim. A college-journey benchmark for LLM agents.

[verified-by-fetch] ChildAgentEval, arXiv:2605.17894v1, 18 May 2026: https://arxiv.org/abs/2605.17894
Inspired by WISC. The paper says it draws on the WISC-IV framework and does not reproduce protected clinical items. Paper claim.

## 2. What this lane does not yet have in the estate

`memory-lattice` already joins offline copies and receipts the merge. The content register still picks one digest by a total order. CertMem's December result is that a single-winner answer is unsound when preferred repairs disagree. The estate has abstention in `constraint-gate` and `claim-sufficiency-cert`. It does not yet have a memory answer that abstains when repairs disagree.

The estate receipts a merge. It does not yet refuse an unsigned history, a mixed signed/unsigned merge, or a tampered signature. Automerge 3.6 released that refusal shape on 2026-12-18, above the estate MSRV and outside the zero-dependency floor.

`memory-lattice` already reports region-edit conflicts. The LWW content register still collapses the readable value. StateFuse and BeliefGraph both treat a silent collapse, or a retirement with no recorded decision, as the failure.

`polis-tick1` receipts law sedimentation. It does not yet certify that the bytes that executed are the bytes that were voted. GovSim-SelfGovern makes that distinction empirical: a sandbox can rewrite a proposal, and a named victim changes the vote.

`spasim-gpu` already treats a disagreeing kernel as a different universe. Cosmos 3 and Genie 4 are generative. A certificate can witness disagreement against a pinned tape. It cannot adopt those models as the civilization's universe.

Rooms v2, niche-lineage, and N6 stay on the banked recognition track. A memory certificate can feed that track by refusing to sediment a collapsed or unsigned niche record. It does not replace the recognition instrument.

## 3. Ideas

Novelty check, run on main before writing: `certain-memory-cert`, `attested-join-cert`, `conflict-contract-cert`, `enacted-law-cert`, `universe-disagreement-cert`, and `deletion-granularity-cert` have 0 hits in the repository. The frontier names CertMem, StateFuse, BeliefGraph, Automerge, GovSim, LongMemEval, AgentForgetBench, DC-Bench, WeLA, Morpheus, Loro, Keyhive, and Braid also have 0 hits in the repository markdown. MATH-FRONTIER P1–P8, the estate-scout six, the cross-model voice §7 list, and the grok9 certificate names are already banked and are not among the five.

### 3.1 `certain-memory-cert`

Proposed name: `certain-memory-cert`.

Spec. A zero-dependency certificate over a `memory-lattice` store. Each cell keeps every version that no other version outranks under a declared partial priority (trust, then valid time; undated or tied versions stay incomparable). A query returns a value only when every preferred repair yields that value. Otherwise the certificate returns NotDetermined, names the disagreeing version digests, and writes the refusal on the receipt chain. A single-winner collapse of an incomparable fixture is refused. Pre-registered kills: an incomparable pair must Abstain; a pair where every repair agrees must return that value; a stored PASS whose re-derived repairs disagree must fail verification. [design]

Sources. CertMem, arXiv:2612.24625, submitted 2026-12-15, fetched 2027-01-01. The certain-answer definition, the soundness claim, and the 47.1% newest-by-arrival order-replay figure are paper claims on that page. `memory-lattice` 0.1.0 crate page and API, fetched 2027-01-01: LWW content register, region conflicts reported, no delete.

Why it synergizes. `memory-lattice` already converges and receipts the merge. `honest-core` already has a closed refusal vocabulary. `claim-sufficiency-cert` already re-derives a stored verdict. `receipt-ledger` already localizes the first bad record. `origin-receipt` already refuses a justification that arrives before its origin. The new capability is a memory answer a stranger can recompute: determined, or not determined, with the conflicting digests named. `forget-cert` stays the erasure organ, because `memory-lattice` has no delete. Niche-lineage can later refuse to count a NotDetermined niche record as settled recognition. That gate is a follow-on, and it does not re-propose the recognition instrument.

Buildability: M. The repair rule over a small fixture set is house-sized. LLM extraction stays outside the certificate.

Novelty. 0 hits for the name and for CertMem. Distinct from `claim-sufficiency-cert`, which asks whether retained evidence supports a claim, and from StateFuse, which keeps conflicts visible and does not compute certain answers.

### 3.2 `attested-join-cert`

Proposed name: `attested-join-cert`.

Spec. A certificate that a merged memory is the join of signed published histories. Each published change carries an author key and a signature over the change bytes. The verifier checks the signatures, checks that the merge input is published history, and refuses three cases: an unsigned history, a merge of signed history with unsigned history, and a signature that fails verification. The private key stays outside the verifier. Automerge 3.6 / 0.13.0 is the reference for those refusal rules. The certificate maps the rules and does not depend on the `automerge` crate. Pre-registered kills: unsigned merge refused; one flipped signature byte refused; attested-plus-unattested merge refused; a clean signed join accepted and replayed byte-identically. [design]

Sources. Automerge JS 3.6.0 release, 2026-12-18, fetched. Automerge Rust 0.13.0 crates.io API and dependency list, fetched: MSRV 1.90.0. docs.rs attestation module, fetched: sync unsupported, mixed merge unsupported, private key never enters the library. December 2026 Automerge blog, fetched: signed history released; Keyhive repo integration still alpha. Kleppmann SRDS keynote abstract, 2026-09-24, fetched: local-first systems have to tolerate malicious clients; Automerge is named as the efficient implementation. Talk abstract only.

Why it synergizes. `memory-lattice` receipts who merged and what changed. It does not bind a change to an author key. `origin-receipt` binds an answer to an origin. `continuity-cert` binds identity across a lineage and already treats consent as unable to launder forgery. `receipt-ledger` carries the refusal. `bare-lattice` stays mapped, as `memory-lattice` already maps it, because its MSRV is 1.79. The new capability is a stranger-checkable join: the merged bytes came from histories those authors signed. This is the rooms/niche extension on the memory side: a niche record that cannot show its author is refused before it can sediment.

Buildability: M. Signature verification can use the estate's existing hash-and-receipt discipline plus a pinned Ed25519 verify, or a recorded signature fixture. Depending on `automerge` 0.13.0 would break the MSRV 1.70 floor.

Novelty. 0 hits. Distinct from grok9 `owner-authority-cert`, which is about who may authorize an act. Distinct from grok2 `attested-inference-receipt`, which is about a TEE receipt for one inference. This certificate is about whether the merged memory history was signed.

### 3.3 `conflict-contract-cert`

Proposed name: `conflict-contract-cert`.

Spec. A merge keeps both sides of a disagreement as a conflict object with provenance. A projection may choose a candidate, abstain, or refuse. The projection cannot rewrite the replicated store. Retiring a losing fact requires a recorded contract decision that names the winner, the loser, and the rule. A two-person disagreement stays open until that decision receipt exists. Pre-registered kills: a projection that mutates store bytes fails; a retirement with no decision receipt fails; a collapsed surface that hides a planted contradiction fails the visibility check. [design]

Sources. StateFuse, arXiv:2607.05844, submitted 2026-07-07, fetched: projection-time resolution cannot rewrite replicated state; 282-question slice ties at 97.5%; conservative abstention 64.9% accuracy and 2.1% false certainty. BeliefGraph v2, 2026-12-23, fetched: 30/30 detect, 27/30 repair, 26/30 serve; 20/20 and 19/20 on the two-person benchmark; no retirement without a recorded decision. BeliefGraph's conflict doctor is a language model. The certificate keeps the contract and the receipt, and leaves the doctor outside the trusted checker.

Why it synergizes. `memory-lattice` already reports region-edit conflicts with both actors and the shared span. The LWW content register still selects one digest. `policy-chain` already keeps dissent on the chain. `constraint-gate` already abstains refuse-closed. `witness-receipt` already treats reception as a separate act. `receipt-ledger` records the decision. The new capability is a niche memory whose disagreements stay inspectable, and whose retirements name the decision that retired them. Sedimentation in `niche-lineage` can later require a settled or explicitly abstained record. That is an extension of the niche architecture. It does not re-run N6.

Buildability: M.

Novelty. 0 hits. Distinct from `certain-memory-cert`: that certificate answers a query; this one governs whether a conflict may be collapsed or retired. Distinct from grok9 consent certificates.

### 3.4 `enacted-law-cert`

Proposed name: `enacted-law-cert`.

Spec. A receipt that the law bytes which executed are the law bytes which were voted. The voted text, the sandbox dry-run report, the vote, and the enacted text are separate digests. A clamp, revert, or rewrite between vote and execution is recorded as a different law, and the certificate refuses the claim that the voted law ran. Survival and exclusion are reported with denominators. A headline that prints 52.5% to 75.0% also prints the Holm-corrected p=.211. Pre-registered kills: enacted bytes that differ from voted bytes refuse; a missing vote receipt refuses; an exclusion count without its denominator refuses. [design]

Sources. GovSim-SelfGovern v3, 22 Dec 2026, fetched. Five agents, executable Python, sandbox validation, majority vote. G1 intact-community survival 52.5% to 75.0%, paired exact p=.035, Holm p=.211. Named-preview exile ratification 1.6%. Controlled replay 8.3% named versus 54.7% deferred, n=470. Abstract rounds the replay to 8% and 55%. Framing swing 2.5% to 91%. Paper claims. `polis-tick1` ledger row: P1-S HOLDS; 43 layers ≠ 43 distinct laws; 5/6 agents ended excluded.

Why it synergizes. `polis-tick1` already sediments adopted rules on a receipt chain. `policy-chain` already judges action sequences and keeps dissent. `constraint-gate` already refuses a violating action and names the rule. `budget-meter` already refuses an over-budget dispatch with a receipt. `receipt-ledger` carries the four digests. The new capability is the reproducible-civilization check GovSim makes necessary: the law that ran is the law that was voted, or the difference is named. This extends the flagship's society organ. It does not rebuild `polis-tick1`.

Buildability: M. The certificate checks digests and receipts. It does not need to host the fishery or call a language model.

Novelty. 0 hits. Distinct from `polis-tick1` itself, which is already published.

### 3.5 `universe-disagreement-cert`

Proposed name: `universe-disagreement-cert`.

Spec. A pinned action tape is replayed against a recorded generative rollout, or against a local fixture that stands in for one. The certificate emits a disagreement digest over the declared observation fields. The claim "same universe" is accepted only when the digests match, which is the `spasim-gpu` rule. A generative rollout whose frames drift is recorded as disagreement. The certificate does not call Cosmos 3 or Genie 4. Pre-registered kills: identical recorded tapes agree; one flipped observation byte disagrees and names the first differing field; a certificate that labels a generative fixture as a digest-defined universe is refused. [design]

Sources. Cosmos 3 release, 2026-06-01, fetched: Nano 16B and Super 64B, vendor performance claims. Genie 4 pages fetched 2027-01-01: October 27 preview; November 18 Ultra rollout; November 19 API availability; models page "around a minute"; AI Studio page up to 120 seconds. Dreamer 4, 29 Sep 2025, fetched: offline Minecraft diamonds in 0.7% of episodes, paper claim. `spasim-gpu` ledger row: a disagreeing kernel is a different universe. `quilt-engine` README: a tampered payload is disputed and the disagreement is kept verbatim.

Why it synergizes. `spasim-gpu` already defines a universe by digest. `tick-tape` already rewinds by snapshot and input tape. `determinism-cert` already re-derives a stored verdict. `life-replay-cert` already refuses an eval over-claim. `quilt-engine` already keeps a disagreement on both books. The new capability is a witness that a generative world and a pinned tape diverged, without promoting the generator to the civilization's simulator. `first-life` stays on the integer island. A generative niche would be a different claim class.

Buildability: M for a recorded-fixture prototype. A live Cosmos or Genie run is outside this box's certified path and stays CouldNotLook until a pinned local fixture exists.

Novelty. 0 hits. Distinct from MATH-FRONTIER P2, which is cross-hardware bit-exact inference. Distinct from the banked whole-life GPU replay.

## 4. Lower rank, and honest negatives

`deletion-granularity-cert` is recorded so it is not rediscovered as new. AgentForgetBench, fetched, shows that lossless rewriting can keep 100% of valid siblings in storage while BM25 sibling accuracy falls to 61.6% and dense Recall@5 to 27.6%. A certificate could name the deletion granularity and the sibling records that disappeared from retrieval. `forget-cert` already owns chain-bound erasure. grok9 already proposed `erasure-class-cert` and `retention-tombstone-cert` for legal erasure classes and retention conflict. The granularity certificate is adjacent and ranked below the five.

Honest negatives:

- ChildAgentEval and StuLife measure LLM agents on developmental or college-journey tasks. The estate's developing minds are integer receipt chains. A runner for those benchmarks would not add a certificate `first-life` or `recognition-cert` can check, and a WISC-inspired score invites a developmental overclaim. Weak synergy.
- AgentCL and EmbodiedCLBench are evaluation harnesses. Their scores are paper claims. A house runner would measure a model. It would not turn the result into a receipt the estate can re-derive.
- LongMemEval-V2 and DC-Bench are released evaluation sets. Their headline scores are author claims. They are useful as external denominators. They are not a new organ.
- WeLA's data and models are unreleased on the fetched abstract ("after internal approval"). No synergy that depends on WeTrace can be built from a public artifact today.
- Morpheus claims Rocq 9.2 proofs. Those proofs were not rechecked. A synthesizer that emits TypeScript or Scala is outside the house zero-dependency Rust floor until a checked artifact exists.
- Braid-HTTP is an individual informational draft, expiring 6 May 2027. A transport certificate should wait for a stable text.
- Loro Streams is labeled Alpha. The September 2026 Loro blog says cross-document visibility has no general mechanism yet, Flock is not yet open-sourced, and authentication is still centralized. A Loro adapter is a product integration, outside house style.
- Keyhive npm README says Pre-alpha. The Automerge blog says the repo integration is alpha and a red-team audit is still ahead. Access-control synergy waits on that audit.
- Generative world models do not compose as certified simulators. The disagreement witness in §3.5 is the synergy that remains.
- server-noonien, DSH Soul, and Mazarbul are vendor pages. Their convergence and signature claims were not audited. They are context for the attested-join idea, and they are not dependencies.
- MeshSync: CouldNotLook. No number from it is used.
- Rooms N6, the recognition instrument, niche transplant, and the stranger kit are already banked in `CROSS-MODEL-VOICE-FRONTIER.md` §7. This scout does not re-propose them.

## 5. Ranking

1. `certain-memory-cert` — closest match to turning a December 2026 memory result into a refusal the stack already speaks. `memory-lattice` converges. CertMem's rule says when the converged store still must not answer.
2. `attested-join-cert` — Automerge released signed history on 2026-12-18. The estate can map the refusal rules without taking the crate's MSRV or dependency set.
3. `conflict-contract-cert` — keeps the disagreement `memory-lattice` already reports, and adds the recorded decision BeliefGraph requires before retirement.
4. `enacted-law-cert` — extends `polis-tick1` with the voted-bytes versus enacted-bytes check GovSim makes measurable, and keeps the Holm denominator.
5. `universe-disagreement-cert` — the world-model lane's honest certificate. Generative systems enter as disagreement witnesses.

## 6. Sources fetched and read

Count: 61 unique URLs successfully fetched and read on this scout. Failed fetches are listed after the count and are excluded from it. Search-result pages are excluded. Paper scores are the authors' claims. Vendor pages are labeled as the vendor's own. The arXiv API query is one URL.

1. https://arxiv.org/abs/2612.24625 — CertMem abstract, submitted 2026-12-15
2. https://arxiv.org/html/2612.24625 — CertMem HTML, including the 47.1% order-replay sentence
3. https://github.com/EonHao/CertMem — repository exists; 0 stars; no README body; code not inspected
4. https://arxiv.org/abs/2607.05844 — StateFuse abstract, submitted 2026-07-07
5. https://arxiv.org/html/2607.05844 — StateFuse HTML
6. https://arxiv.org/pdf/2607.05844 — StateFuse PDF text
7. https://arxiv.org/abs/2612.36217 — BeliefGraph page; HTML text matched the v2 abstract
8. https://arxiv.org/html/2612.36217 — BeliefGraph HTML
9. https://arxiv.org/html/2612.36217v2 — BeliefGraph v2, including 164/199
10. https://arxiv.org/abs/2609.22600 — GovSim-SelfGovern abstract page
11. https://arxiv.org/abs/2609.22600v3 — GovSim-SelfGovern v3, 22 Dec 2026
12. https://arxiv.org/html/2609.22600v3 — GovSim v3 HTML
13. https://arxiv.org/pdf/2609.22600v3 — GovSim v3 PDF text
14. https://arxiv.org/pdf/2609.22600 — on 2027-01-01 this unversioned PDF returned the v3 text
15. https://arxiv.org/html/2605.12493 — LongMemEval-V2, 72.5% / 48.5% / 69.3%
16. https://xiaowu0162.github.io/longmemeval-v2/ — project page, Small 74.9% / Medium 70.1%
17. https://huggingface.co/datasets/xiaowu0162/longmemeval-v2 — 451 questions, 1,870 trajectories, Apache-2.0
18. https://arxiv.org/abs/2612.01503 — DC-Bench abstract, submitted 2026-12-01
19. https://arxiv.org/html/2612.01503 — DC-Bench HTML
20. https://dc-bench-memory.github.io/ — project page agrees on the headline paired accuracies
21. https://arxiv.org/abs/2612.33038 — AgentForgetBench, submitted 2026-12-20
22. https://arxiv.org/html/2612.33038 — AgentForgetBench HTML
23. https://arxiv.org/abs/2612.28175 — WeLA, submitted 2026-12-17; data and models after internal approval
24. https://arxiv.org/abs/2612.44847 — Morpheus, 28 Dec 2026; Rocq claim not rechecked
25. https://github.com/automerge/automerge/releases/tag/js/automerge-3.6.0 — published 2026-12-18T15:52:16Z
26. https://automerge.org/blog/2026-december/ — Repo 3.0, signed history, Keyhive alpha
27. https://crates.io/api/v1/crates/automerge — 0.13.0, 2026-12-18T15:31:34Z, rust_version 1.90.0
28. https://crates.io/api/v1/crates/automerge/0.13.0/dependencies — normal dependency list
29. https://docs.rs/automerge/0.13.0/automerge/ — crate root; conflicts keep the losing value via get_all
30. https://docs.rs/automerge/0.13.0/automerge/attestation/index.html — attested limits
31. https://crates.io/api/v1/crates/memory-lattice — 0.1.0, created 2026-12-31T03:41:17Z, MSRV 1.70
32. https://crates.io/crates/memory-lattice — README: LWW register, region conflicts as data, no delete, bare-lattice mapped
33. https://martin.kleppmann.com/2026/09/24/srds-keynote.html — keynote abstract, 24 Sep 2026
34. https://streams.loro.dev/ — Alpha label; vendor claims
35. https://www.npmjs.com/package/@loro-dev/streams-crdt — 0.28.1, 2026-12-26T11:40:27.658Z
36. https://www.npmjs.com/package/@loro-dev/streams-client — 0.19.0, 2026-12-25
37. https://loro.dev/blog/crdt-is-not-enough — 2026-09-21, last updated 2026-12-26
38. https://datatracker.ietf.org/doc/draft-toomim-httpbis-braid-http/ — draft -05, 2026-11-02, I-D Exists
39. https://datatracker.ietf.org/doc/draft-toomim-httpbis-braid-http/05/ — same draft text
40. https://www.npmjs.com/package/@keyhive/keyhive — 0.11.0, 2026-12-16; README says Pre-alpha
41. https://huggingface.co/blog/nvidia/cosmos-3-for-physical-ai — 2026-06-01 vendor blog
42. https://github.com/NVIDIA/cosmos/releases/tag/Cosmos3 — published 2026-06-01T04:38:57Z
43. https://huggingface.co/nvidia/Cosmos3-Nano — 16B; card dates 05/31/2026
44. https://huggingface.co/nvidia/Cosmos3-Super — 64B
45. https://deepmind.google/blog/genie-4-a-new-generation-of-world-simulation/ — 27 October 2026 preview
46. https://deepmind.google/models/genie/ — now available; around a minute
47. https://blog.google/innovation-and-ai/models-and-research/google-deepmind/genie-4-now-available-project-genie/ — 18 November 2026
48. https://blog.google/innovation-and-ai/technology/developers-tools/genie-4-in-gemini-api/ — 19 November 2026
49. https://aistudio.google.com/docs/models/genie-4 — up to 120 seconds; vendor docs
50. https://arxiv.org/abs/2509.24527 — Dreamer 4, 29 Sep 2025; diamonds in 0.7% of episodes
51. https://arxiv.org/abs/2606.02461 — AgentCL v3, 26 Sep 2026
52. https://arxiv.org/abs/2610.13021 — EmbodiedCLBench, 09 Oct 2026
53. https://aclanthology.org/2026.findings-emnlp.770/ — StuLife; GPT-5 StuGPA 17.9/100
54. https://arxiv.org/abs/2605.17894 — ChildAgentEval, 18 May 2026
55. https://github.com/sequico/server-noonien — repository page; README body not rendered on this fetch
56. https://github.com/icyaaaww/dsh-soul/releases — v4.0.0, 2026-12-30; vendor release notes
57. https://odel.app/modules/mo-cmyk/mazarbul — v0.2.3, updated 21 Dec 2026; vendor marketplace page
58. https://raw.githubusercontent.com/sequico/server-noonien/main/README.md — LWW-Element-Set ordered by `(HLC, node, sequence)`; last-writer-wins clock hazard stated later on the same README
59. https://arxiv.org/pdf/2609.22600v1 — GovSim v1, 18 Sep 2026; headline denominators in this note are from v3
60. https://arxiv.org/abs/2612.36217v2 — BeliefGraph v2 HTML text
61. https://export.arxiv.org/api/query?id_list=2612.36217,2612.24625,2612.01503,2612.33038 — BeliefGraph published 2026-12-22T03:38:35Z, updated 2026-12-23T21:51:34Z, latest v2; CertMem 2026-12-15; DC-Bench 2026-12-01; AgentForgetBench 2026-12-20

Failed fetches, excluded from the count of 61:

- https://docs.rs/automerge/0.13.0/automerge/sync/attestation/index.html — 404. The attestation module lives at the URL in item 30.
- https://srds-conference.org/index.php/keynotes/ — 404. The keynote abstract was read on Kleppmann's page, item 33.

CouldNotLook: MeshSync. Rocq artifacts for Morpheus. CertMem, StateFuse, and AgentForgetBench source trees. Live Cosmos 3 and Genie 4 runs. WeTrace data.

No crate was built. Main was not touched. Nothing was published.
