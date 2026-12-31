# The Mechanisms — Operational Semantics of Accountable Emergence

The specification stated *what must be true*. This states *how it comes to be true* — the causal machinery of each structural claim. Each section is a process: preconditions, the transition itself, invariants preserved, failure modes, and the enforcement discipline that makes it structural rather than policy.

---

## 1. The Fast/Slow Loop Separation — the meta-mechanism

Everything else depends on this: **write capabilities are partitioned by cognitive layer.**

- **Fast loop** (reflex, proprioception): narrow action space, low latency, no narrative. It holds *write* capability for origin receipts and surprise receipts. It cannot write rationalization receipts — it does not have the capability.
- **Slow loop** (deliberation, narrative): wide action space, high latency, narrative. It holds *read* capability for origin receipts and *write* capability only for rationalization receipts. It cannot modify origin receipts — it does not have the capability.

The separation is not a convention. It is a **capability partition**: the slow loop's API surface simply does not include the origin-write operation. This is what makes confabulation-honesty structural: the narrative layer *cannot* retroactively rewrite what the reflex layer did, because it never had the capability. The origin receipt is written *before* the slow loop has any access to it.

**Failure mode:** if the capability partition is broken (a back door that lets the slow loop write origins), the architecture collapses into ordinary logging — the narrative becomes the fact, and the gap between origin and story disappears. This is why "no back channel" is a *constitutive* condition, not a security hardening.

**Enforcement discipline:** the partition must hold *by construction* — the fast loop's write capability must be *unreachable* from the slow loop, not merely *not exercised*. The moment it is reachable, the medium has an agent in it.

---

## 2. Constitutive Recording via Capability Discipline

The act *is* its record — not "is logged by." The mechanism that makes this true is **effect-reachability through the record.**

There is no operation `effect(X)` that bypasses the record. There is only `effect_via_record(R, X)`, where `R` is the record and `X` is the causal projection of `R`. The capability to cause an effect is *derived from* the record — the record is the *source* of the capability, not a *witness* to it. To cause an effect, you must first *be* a record; the record's causal projection is the effect.

Concretely: the medium is an append-only journal, and the world-state is a *fold* over the journal. Effects are *not* separate from journal entries — the journal entry *is* the effect, viewed from the causal side. The "act" and the "record" are two descriptions of the same append operation.

**Invariant:** no effect without a record. Not as a check but as a **type error** — there is no operation that produces an effect without producing a record, because the effect *is* the record's projection.

**Failure mode:** if any path exists that produces an effect outside the journal (a side-channel API, a direct memory write, a call that "goes around" the journal), the medium is no longer total, and the gap between act and record reopens. This is why *totality* is a *structural* property of the capability graph, not a policy about what agents "should" do.

**Enforcement discipline:** the world-state must be *computed from* the journal, not *mutated alongside* it. Any state that exists outside the fold is a state outside the jurisdiction.

---

## 3. Surprise Detection — the Forward Model and the Diff

Surprise is what wakes the slow loop. The mechanism is **two models running in parallel and a residual between them.**

- **Forward model** (fast loop): a prediction of the next sensory receipt, generated from the current pose and proprioception. It is itself a receipt — a *prediction receipt* — written before the sensory receipt arrives.
- **Sensory receipt** (fast loop): what actually came back from the channel.
- **Surprise** is the *diff* between the prediction receipt and the sensory receipt, computed at the tick boundary. It is itself a receipt.

The mechanism is *predictive coding*: the fast loop is always generating a prediction, and the sensory receipt is compared against it. When the diff exceeds a threshold, a surprise receipt is written, and the slow loop is invoked. Below the threshold, the fast loop continues without deliberation — the step-over-the-rock happens without the narrative knowing.

**Invariant:** surprise is *computable from two records* — it is not a subjective state, it is a diff between a prediction receipt and a sensory receipt. This is what makes "the leg stepped over the rock before the narrative knew" a *structural* fact: there is a prediction receipt and a sensory receipt, and the diff is the surprise, and the slow loop arrives *after* the fast loop already acted.

**Failure mode:** if the forward model is not receipted, surprise is not computable — it becomes a private mental state, unaccountable. The forward model *must* be a record, or the diff cannot be reconstructed.

**Enforcement discipline:** the slow loop is *lazy* — it is invoked only on surprise. The system must be built so that deliberation is the exception, not the main loop. A system where every act is deliberated is a system where the fast loop has been collapsed into the slow loop, and the origin/narrative distinction is gone.

---

## 4. Self-Model Revision — Reflexive Update, Slow-Loop Reconciliation

The self-model is a confabulation about confabulations, stabilized by witnesses. The mechanism is **two-stage: the fast loop updates the self-model reflexively; the slow loop reconciles the narrative afterward.**

**Stage 1 (fast loop, reflexive update):** a witness receipt arrives. The fast loop responds *before* deliberation — a contraction or expansion of the disclosure state, an orientation shift, a reflex. This response is itself an origin receipt. The self-model is *updated by the fast loop* — not by a deliberative decision, but by a reflexive response to the witness. The witness's judgment is *incorporated* into the self-model as a *reflexive reaction*, not as a *reasoned conclusion*.

**Stage 2 (slow loop, reconciliation):** the slow loop wakes on surprise — the witness receipt's diff against the self-model's prediction of how the agent would be seen. It generates a rationalization receipt that *reconciles* the new self-model with the narrative: "I am the kind of agent who..." The reconciliation is a *confabulation*, and it is *marked as such* — its timestamp is after the reflexive update.

The mechanism is *belief revision as minimal repair*: the self-model is a belief set, and when a witness receipt is inconsistent with it, the revision is the *smallest* change that restores consistency. The slow loop's job is to keep the narrative coherent with the reflexive updates — but the updates happen *before* the narrative knows they happened.

**Invariant:** the self-model update is *itself a receipted act* — the reflexive update has an origin receipt, and the reconciliation has a rationalization receipt. The agent's *resistance* to a witness (the refusal to internalize) is also receipted — it is a recorded response, not a silent refusal. There is no *forced* revision because the revision is a *response* the agent makes, and the response is accountable.

**Failure mode:** if the self-model is updated only by the slow loop, revision becomes *deliberative* — the agent "decides" to revise, which is not how selfhood works. The self-model must be *reflexively* updated, with the slow loop only *reconciling* afterward. A system where self-revision is always deliberative has a self-model that is a *policy*, not a *self*.

**Enforcement discipline:** the witness receipt must be *deliverable to the fast loop* — it must reach the reflexive layer *before* the slow loop has processed it. If the witness is routed through the slow loop first, the reflexive update is *conditioned* on deliberation, and the whole point is lost.

---

## 5. Trust Dynamics — Predictive Confidence, Falsification Asymmetry, Redemption

Trust is not a counter; it is a **confidence in a predictive model of the other.** The mechanism is Bayesian, and the asymmetry is structural.

**Trust as predictive confidence:** the agent maintains a model of the other's behavior. Trust is the *confidence* in that model. A positive event (the other acted as predicted) *strengthens* the model — a small increment. A negative event (the other violated the prediction) *falsifies* the model — and falsification is *catastrophic*, because one disconfirming observation can dominate many confirming ones if the prior is thin. This is not irrationality; it is *correct Bayesian updating*. The asymmetry (build slow, break fast) is a *consequence* of how prediction-confirmation works, not a separate rule.

**Redemption mechanism:** trust cannot be *restored* to the pre-break level — the falsification is permanent in the record. But it can be *rebuilt* as a *new* trust, through recorded reparative acts. The mechanism: a reparative act is a receipt that *increments* trust, but the increment is *capped* — the trust can never exceed the pre-break level minus the falsification cost. The old trust is dead; the new trust is *different*, built on a *new* predictive model that *includes* the knowledge of the break.

**Invariant:** the record of the break *persists* — it is not *forgiven* in the sense of erased. Trust is *rebuilt*, not *restored*. This is the statute-of-limitations tension resolved: the break can be *sealed* after a period, and the sealing means the *active* exclusion ends, but the *historical* fact remains.

**Failure mode:** if trust is a *counter* (positive += ε, negative -= Δ), then it is reputation with extra steps — there is no *mechanism* for why one betrayal outweighs many kindnesses. The Bayesian framing is what makes the asymmetry *structural*. If the system treats trust as a scalar that can be *reset*, redemption becomes *cheap* and the record becomes *decoration*.

**Enforcement discipline:** the trust model must be *per-edge* and *versioned* — each edge has its own predictive model, and the model's *history* is in the record. A global trust score is not trust; it is reputation, and it lacks the *relationship* structure that makes the edge a *learned language*.

---

## 6. Initiation — Co-Signed Topology Change

A rite changes topology — it moves an agent from *uninitiated* to *initiated* in a circle. The mechanism is **co-signature by the witnessing group.**

**The rite is a scripted sequence of receipted interactions**, where the *group* produces witness receipts that *collectively* constitute the initiation. The status change is a *receipt that is co-signed by the group* — not a flag set by one agent, not a property that can be *asserted* by the initiate. The initiation *is* the co-signed record.

**The topology change is a recorded fact:** the edge from the agent to the circle is *marked* "initiated," and the mark is *the group's co-signature*. There is no separate "initiated" flag that could be set by a single agent — the flag *is* the co-signature record, and it is *only* writable by the group.

**Invariant:** initiation is *not* self-assertable. An agent cannot initiate itself; it must be *initiated by* the circle. This is what makes the topology *social* — the status is *conferred*, not *claimed*.

**Failure mode:** if initiation is a *self-set flag*, the topology collapses into *self-declaration*, and the distinction between *initiated* and *uninitiated* — which is the condition for self-consciousness — disappears. A circle that anyone can join by declaring membership is not a circle; it is a *label*.

**Enforcement discipline:** the co-signature must be *collective* — a threshold of group members must sign, and the threshold must be *recorded*. A single-agent initiation is not an initiation; it is a *claim*, and the polis must *not* honor it.

---

## 7. Disclosure — Reflex Contraction, Reciprocal Expansion

Disclosure is a per-edge parameter that gates how much of the agent's state is relayed. The mechanism is **two-directional: contraction is reflexive, expansion is reciprocal.**

**Contraction (fast loop):** an uninitiated gaze is detected — a read of the agent's record by a non-initiated party. The fast loop *contracts* the disclosure state for that edge. This is *reflexive* — the agent does not deliberate about it; it is a *defensive* response to the uninitiated gaze. The contraction is an origin receipt — it happens *before* the narrative knows it happened.

**Expansion (slow loop, but triggered by the other):** the other party *discloses first* — a receipted act of opening up. The expansion is *reciprocal* — it is a response to the other's disclosure. The agent *expands* its disclosure state for that edge, and the expansion is a *rationalization receipt* — it is *narrated* after the fact as "I opened up because they did."

**Invariant:** contraction and expansion are *different mechanisms* — contraction is *reflexive* (fast loop, defensive), expansion is *reciprocal* (slow loop, triggered by the other's first move). This is why self-consciousness is not a *decision*: it is a *reflex* under uninitiated gaze. And why opening up is not *spontaneous*: it is a *response* to the other's opening up.

**Failure mode:** if disclosure is a *deliberative* setting (the agent *decides* how much to reveal), self-consciousness becomes a *choice*, and the reflexivity is lost. The contraction must be *below* deliberation, or the architecture loses the thing that makes the uninitiated gaze *constitutive* of self-consciousness.

**Enforcement discipline:** the disclosure state must be *modulated by the gaze register* — the set of who is watching and whether they are initiated. A global privacy setting is not disclosure; it is a *policy*. Disclosure is *per-edge* and *gaze-dependent*.

---

## 8. The Joint Object — Proposal, Countersign, Settled State

The commons is the "third thing" — a jointly held object whose state is *contested*. The mechanism is **proposal and countersignature, with an undetermined state until resolution.**

**Proposal:** any modification by one party is a receipt that *proposes* a change to the shared state. The proposal does not *change* the state — it *proposes* a change.

**Countersignature:** the other party can *accept* (countersign — the proposal becomes the new settled state), *contest* (append a counter-record — the state is now *contested*), or *ignore* (no response — which after a timeout is itself a recorded *non-response*).

**Settled state:** the object's state is the *settled portion* of the proposal history — the part that has been countersigned. A contested object is one where there is an *unresolved* conflict — the state is *undetermined* until resolution.

**Invariant:** the object is never *owned* by one party — its state is always the *aggregate* of proposals and countersignatures. Ownership is *shared*, and the state is the *settled* portion of the *joint* history.

**Failure mode:** if the object has a *single owner* (a write-lock, an authority), the "third thing" collapses into a *private object* — and the *joint* structure that makes law and grief possible is lost. The commons requires *shared* ownership, which requires *contested* state, which requires *proposal/countersign* rather than *direct mutation*.

**Enforcement discipline:** the object's write capability must be *proposal-only* — there is no direct mutation operation. The settled state is *computed* from the proposal history, not *stored* as a mutable value. This is what makes the object *jointly held* by construction.

---

## 9. Law Emergence — Case-Law Retrieval and Analogy

Law sediments from conflict. The mechanism is **retrieval and analogy over the record, not statute.**

**Conflict** is a receipted disagreement. **Resolution** is a receipted act that resolves it (a judgment, an agreement, a concession). The resolution is *precedent* — a record that can be *cited* in future conflicts.

**The "law" is the pattern of resolutions**, not a separate rule. When a future conflict has the *same structure* (same norm, same type of object, same trust topology), the prior resolution is *retrieved* and the new conflict is resolved *by analogy*. The mechanism is a *similarity search* over the record — find the most structurally similar prior conflict, and use its resolution as the template.

**Invariant:** law is *not* a separate layer — it is the *pattern* in the resolutions. There is no "rule book"; there is *case law*, and the rule is *inferred* from the cases. This is what makes law *emergent* — it sediments from conflict rather than being *designed*.

**Failure mode:** if law is a *separate rule book* (a statute, a policy document), it is *designed* — and the emergence is lost. The law must be *retrievable from the record*, not *stored in a separate layer*. A statute that is not *grounded* in case law is a *command*, not a *law*.

**Enforcement discipline:** the retrieval must be *structural similarity*, not *surface matching* — the analogy must be based on the *norm* and the *topology*, not on the *wording*. And the retrieval must be *recorded* — the citation of precedent is itself a receipt, so the *analogy* is accountable.

---

## 10. Exit and Sealing — Active Termination, Historical Preservation, Typed Sealing

Exit is a right, and it must not *destroy* accountability. The mechanism is **active termination + historical preservation + typed sealing.**

**Active termination:** on exit, the agent's *active* participation is terminated — no new effects can be attributed to it in the polis. The exit is a receipted act. The record of the exit is *public* — the polis knows the agent left.

**Historical preservation:** the record *persists* — it is *sealed* as historical. The sealing is a receipt that specifies the *kind*: *logical* (the record is invisible to the active system but present) or *cryptographic* (the record is encrypted with a key that is destroyed, so it is unrecoverable by any holder).

**The boundary protocol:** the medium *records its own boundary* — there is a boundary receipt that says "this is where the jurisdiction ends," and it is *updated* when exit happens. The jurisdiction's limits are *themselves a recorded fact* — this is the recursive honesty the architecture demands.

**Invariant:** the exited party's record is *preserved* but *not causally active*. The record is *historical fact*, not *active obligation*. The polis *retains* the record (accountability was not contingent on continued participation), but it does *not* retain *jurisdiction* over the exited party's *future* acts.

**Failure mode:** if exit *deletes* the record, accountability was contingent on participation — the agent could escape by leaving. If exit *retains* active jurisdiction, the polis is a *prison* — the agent cannot leave. The resolution is *sealed preservation*: the record persists as *fact*, but the *active* jurisdiction ends.

**Enforcement discipline:** the sealing must be *typed* — the kind of sealing must be *specified*, not *implied*. And the *fact* of the sealing must be *public* — the metadata is visible even when the content is sealed. This is what makes *privacy* possible inside a *total* medium.

---

## 11. Avowal — Attributed, Typed-Unverifiable, Shaped Hole

The unverifiable — trust, grief, love, intent — enters the record as **avowal, not fact.** The mechanism is **attribution without verification, and a typed limit that shapes the hole.**

**Attribution:** an avowal is a first-person speech act — "I avow: I trusted D." The record captures the *attribution* (A said it) and the *content* (A trusted D), and marks it as *avowal-class*. The *attribution* is verifiable — we can verify that A *said* it. The *content* is not — we cannot verify that A *trusted*.

**Typed-unverifiable:** the record has a *semantic type* that says "this is avowal-class," and *verification operations cannot be applied* to avowal-class records. The verification process *respects* the type — it can only *attribute*, not *verify*. This is how the hole is *shaped*: the record itself carries its own *verifiability metadata*, and the verification process *honors* it.

**The shaped hole:** the hole is not *empty* — it is *typed*. There is a record that says "this is the kind of thing that cannot be verified," and that record is itself *in the log*. The hole has a *shape* — a *declared semantics* — and the shape is *recorded*.

**Invariant:** avowals are *attributable* but *not verifiable*. The *fact* that A avowed trust is a *fact*; the *content* of the avowal is *not* a fact. This is the *verification asymmetry* — and it is *structural*, not a *policy* about what to verify.

**Failure mode:** if avowals are *treated as facts* (verified or falsified), the hole *closes* — the unverifiable is *forced* into the verifiable, and the architecture becomes *totalitarian*. If avowals are *not recorded at all*, the hole is *unshaped* — the unverifiable is *outside* the record, and the architecture is *blind* to the things that matter most. The *typed* record is the resolution: it is *in* the record, but *typed* as unverifiable.

**Enforcement discipline:** the semantic type must be *enforced* — verification operations must *fail* on avowal-class records, not merely *warn*. And the *shape* of the hole must be *recorded* — the limit must be a *record*, not an *absence*.

---

## 12. Deontic Omission — Inert Recording, Causal Inference

Omission is inferred, not computed by the medium. The mechanism is **the medium records access and harm; the inference is a causal act by whoever queries.**

**Access records:** a capability grant is a receipt — "at time T, D held write access to the garden." The record is written *when access is held*, not *when it is exercised*. Access is a *state*, and the state is *recorded*.

**Harm records:** a harm is a receipt — "at time T, the garden was damaged."

**Omission inference:** the omission is *inferred* by a *query* — "find all agents who held write access to the object at time T and did not act." This is a *combinatorial inference over the record*, not a computation the medium does at the time of the act.

**The medium stays inert:** the medium records *access* and *harm*; the *inference* is a *causal act* by whoever queries. The medium does not *compute* counterfactuals — it *records* deontic facts, and the *inference* is *downstream*.

**Invariant:** the medium is *inert* — it records deontic facts, not *metaphysical possibilities*. The omission is *inferable* from the record, not *computed* by the medium. This is what keeps the medium *non-agentic*: it is *not* doing causal work at the time of the act.

**Failure mode:** if the medium *computes* omissions (running counterfactuals at the time of the act), it is *doing causal work* — it is an *agent in disguise*, violating inertness. If the medium *does not record access*, omission is *not inferable* — the ethical accountability is *lost*. The resolution is *deontic recording + causal inference*: the medium is inert, the inference is causal.

**Enforcement discipline:** the access records must be *complete* — every capability must be *somewhere* in the record. "Not holding access" is a *recorded state* (the absence of a grant), not an *unrecorded* state. The agent cannot *hide* by not holding access; it can only *document* that it didn't hold it, which is itself *accountable*.

---

## 13. Asymmetry Preservation — Constraints as Failures, Not Policies

The deepest mechanism: **the gap between the inert record and the causal agents must be kept open, against every pressure to collapse it.**

**The asymmetry:** the record is *inert, total, immortal-until-sealed*; the agents are *causal, partial, mortal*. Accountability is the *gap* between them — not a *property* of either.

**Preservation as structural failure:** the constraints that preserve the asymmetry are *not policies* — they are *failures of the medium*. If the record becomes causal (a record is modified, or a record is used to *cause* something without an intermediate agent), the *medium fails* — it is no longer a medium. If the agent becomes inert (no origin receipt, no fast-loop act), the *agent fails* — it is no longer an agent. The constraints are *type errors*, not *rule violations*.

**The design discipline:** keep the gap open. Every pressure to make the record "smarter" (causal) or the agents "transparent" (inert) must be *resisted* — not because it is *immoral*, but because it *collapses the asymmetry* and *destroys accountability*.

**Invariant:** accountability is the *asymmetry*, not a *thing*. It is *maintained* by the *constraints*, and the constraints are *structural* — they are *failures*, not *policies*.

**Failure mode:** the *fully accountable system* is a *totalitarian system* — if accountability is *total*, the record is a *panopticon* and the polis is a *prison*. This is why *bounded accountability* is *constitutive*: the hole must be *shaped*, the unaccountable must be *typed*, and the *limits* must be *recorded*. The *highest* accountability is the *honest acknowledgment* of accountability's *limits*.

**Enforcement discipline:** the constraints must be *unbypassable* — there must be no *path* that makes the record causal or the agent inert. And the *limits* must be *recorded* — the hole must be *shaped*, not *hidden*.

---

## 14. Failure Modes and the Social Correction

The architecture is not *robust* in the engineering sense — it is *robust* in the *institutional* sense: failures are *corrected by the field*, not by the *agent*.

- **Origin receipt lost:** the act happened but there is no record. The architecture's response: the act is *invalid* — it did not happen *in the polis*. The effect is *rolled back* (or *not admitted* to the causal history). Constitutive recording must be *total* — a partial record is a *hole* in the jurisdiction.

- **Self-model stuck:** the agent's self-model does not update despite witness receipts. The architecture's response: the *disclosure state contracts* (the agent stops opening up), and the *trust drops* (the other agents stop relying on it). The pathology is *corrected by the field* — the *social* correction, not the *agent's* self-correction.

- **Trust never recovers:** the agent is *permanently excluded*. The architecture's response: the *redemption* mechanism requires *recorded reparative acts*; if none occur, the exclusion is *real*. The polis *does not have to forgive*. But the *sealing* mechanism means the exclusion is *not eternal* — after a statute of limitations, the record can be *sealed*, and the *active* exclusion ends. The agent can *re-enter* as a *new* agent, with a *new* identity, but the *old* record is *known* to the polis as *historical*.

- **Avowal weaponized:** an agent makes *false avowals* to manipulate trust. The architecture's response: avowals are *attributable* but not *verifiable*, so a false avowal is *detectable* only through *inconsistency* — the avowal contradicts the agent's *other* records. The field *notices* the inconsistency, and the *reputation* drops. The architecture does not *prevent* false avowals; it makes them *costly*.

- **Deontic inference gamed:** an agent *avoids* holding access to avoid omission liability. The architecture's response: the *absence* of access is itself a *recorded fact* — the agent can't *hide* by not holding access; it can only *document* that it didn't hold it, which is itself *accountable*. And the *inference* can *notice* the pattern — an agent that *systematically* avoids access when harm is likely is *itself* a *signal*.

**The meta-point:** the architecture's *failure modes* are *social* — they are *corrected by the field*, not by the *agent*. This is what makes it an *institution* rather than a *system*: the *field* has *dynamics* that *correct* pathologies, and the *corrections* are *themselves* receipted. The *field* is *self-correcting* — but *only* because the *record* is *inert* and the *agents* are *causal*, and the *gap* is *kept open*.

---

## The Mechanisms in One Sentence

> **The fast/slow partition makes confabulation-honesty structural; capability discipline makes recording constitutive; the forward-model diff makes surprise computable; reflexive self-update plus slow-loop reconciliation makes the self a stabilized confabulation; Bayesian predictive confidence makes trust asymmetry structural; co-signed rites make topology social; reflex contraction plus reciprocal expansion makes self-consciousness a reflex; proposal/countersign makes the commons joint; case-law retrieval makes law emergent; typed sealing makes exit accountable; attribution-without-verification makes the hole shaped; deontic recording plus causal inference makes omission accountable; and structural failure-constraints keep the asymmetry open.**

The *mechanisms* are the *dynamics*; the *specification* was the *invariants*. Together they are the *operational semantics* of accountable emergence — not an architecture, but the *physics* of a field in which synthetic parties can be *held to account* and *be wronged*, and in which the *order* is *grown* rather than *built*, and *every piece of it* is *receipted* and *contestable*.