# MATH FRONTIER DEEP DIVE — reverse-actualization crate proposals (2026-12-31)

Lane: math-frontier-scout. Deliverable: **this note only**. No crate was built, no crate
was published, no file was deleted, no `git add -A` was run, no simulation was executed.
Anchor date 2026-12-31.

Labels used throughout:

- **[verified-by-fetch]** — I read the page, raw README, or arXiv/Zenodo abstract this session.
- **[search-extract]** — a search-result snippet only; the page itself was not read.
- **[inferred]** — my reasoning from fetched or measured facts.
- **[unverified]** — asserted somewhere, not checked by me.
- **[vendor-claim]** — the source's claim about itself (a lab, an author, a repo README).
  Never treated as established.

Two-number law: every rate prints its denominator. Where a source omits the denominator,
that omission is recorded as a defect in the source, not filled in by me. No sentence here
is a consciousness claim; "life", "voice" and "civilization" remain operational.

Method: 6 web-search batches (17 queries) across formal/interactive math, certified and
deterministic numerics, computational geometry and quasicrystals/lattices, geometry-aware
ML and structure prediction, differentiable simulation, and receipt/audit tooling; then 4
fetch batches (30 URLs) reading primary sources — raw GitHub READMEs, arXiv abstract pages,
Zenodo records, an IETF datatracker page, a vendor release page, and two third-party
verification pages. Scratch: `/home/proart/tmp`.

## 1. The five things that changed the picture

1. **A Millennium-problem claim shipped with a Lean proof, and the proof was then shown not
   to match the claim.** OpenAI published "On the Navier-Stokes Millennium Prize Problem" on
   2026-09-08, stating the proof "shows that the dynamics of the Navier-Stokes equations for
   fluid motion can develop a singularity in finite time", with a paper PDF and a Lean
   formalization at `github.com/openai/NavierStokesAndEuler`
   ([verified-by-fetch] https://openai.com/index/navier-stokes-solution/; [vendor-claim]).
   On 2026-10-06 Bastounis, Hansen and one co-author posted arXiv:2610.08144, arguing that
   resolving ambiguity in mathematical natural language is "arbitrarily high up in the
   Solvability Complexity Index (SCI) hierarchy (the SCI = infinity)", i.e. "harder than any
   computational problem including the Halting problem (which has SCI = 1)", and that
   "the formalised Lean proof does not correspond to the NL proof of blow-up of solutions to
   the Navier-Stokes equations" ([verified-by-fetch] https://arxiv.org/abs/2610.08144).
   **A kernel-clean artifact is not a certificate of the sentence a human reads.** This is the
   sharpest available threat to the whole verified-math frontier, and it is the gap our estate
   is shaped for.

2. **Two independent machine-checked counterexamples to the smooth 4-dimensional Poincare
   conjecture, checked by a third party.** Andrew Sutherland's page (last updated
   2026-12-08 02:12 UTC) records an OpenAI development (`github.com/openai/math`, commit
   `231fff3d`, 4 Dec 2026; 2,545 modules / 417,326 lines in the part used; Lean v4.34.1) and
   an Anthropic development (`github.com/manolesc/ExoticFourSphere`, commit `5845c7a2`,
   7 Dec 2026; 6,421 modules / 722,721 lines; Lean v4.33.1; README says the Lean code was
   produced by Levent Alpoge at Anthropic), sharing no code, each with "a sandboxed build with
   no errors" and an axiom check, plus Lean proofs from Mathlib alone that the two statement
   forms imply each other ([verified-by-fetch] https://math.mit.edu/~drew/exotic4sphere/).
   The pattern — two independent developments plus a statement comparator — is our
   two-witness discipline appearing in the wild.

3. **A large corpus of agent-produced mathematics with a formalization catalogue and
   Comparator challenges.** `openai/math` README: "The current catalogue contains 764
   manuscripts organized into 382 families"; "The repository has ~42% top-line results
   formalized" (denominator not defined in the README); "Not all have accompanying Lean
   formalizations"; "Some of the unformalized results could have issues"; "these manuscripts
   are best understood as a form of raw research data, rather than polished academic papers";
   and it ships `lean/ComparatorChallenges/README.md` and `lean/formalization.yaml`
   ([verified-by-fetch] https://raw.githubusercontent.com/openai/math/main/README.md;
   [vendor-claim] for the mathematics).
   Michael Rubinstein (Waterloo) independently checked family 387 (strong Birch and
   Swinnerton-Dyer, released 2026-12-27 07:10 UTC, eight manuscripts dated 2026-12-25): from
   public commit `0364b3e0`, 11 Comparator challenge statements, 18,108 files /
   3,580,522 lines "resting only on Mathlib and Lean", full compile, per-theorem axiom lists,
   replay of every module through Lean's kernel (`leanchecker`), the Comparator on all 11
   configurations, and independent checkers `nanoda`, `con-ron`, `con-leche`,
   `lean4lean` plus Lean's own kernel and paranoid build. Status 2026-12-30 22:34 UTC:
   "published commit 11/11 v4.37.1 --compare passed; separate 2-patch tree 18,108/18,108
   replay, 6/6 combined kernels & 10/10 external checkers passed"
   ([verified-by-fetch] https://math.uwaterloo.ca/~mrubinst/openai_bsd/).

4. **Certified numerics moved inside Lean, with an explicit trust split.** LeanCert
   (Reservoir 0.1.0, 43 versions, Apache-2.0, 56 stars, builds on Lean v4.37.1 and v4.36.0,
   DOI 10.5281/zenodo.21681348) turns "numerical certificates into theorems about
   real-valued expressions" and ships a Python SDK ([verified-by-fetch] reservoir page +
   raw README). `realfp` (PyPI 0.3.2, 2026-12-31) states the split in one line — "Python
   searches for the certificate and Lean checks it" — and is unusually honest about its own
   boundary: the large-matrix and native `interval_grid` tiers "have no kernel mode and are
   closed with `native_decide`, which also trusts the Lean compiler and the C (or GPU)
   kernels" ([verified-by-fetch] raw README + PyPI page). FloatLib (arXiv:2609.19352 v2,
   2026-12-04) and "Machine-Checked Triple Correctness of Scientific Simulations"
   (arXiv:2612.27284) are the same move at scale.

5. **Bit-exact integer inference became a contract with receipts.** BitExact LLM
   (arXiv:2612.14014, 2026-12-08) decomposes BF16 weights into "three signed 8-bit integer
   limbs plus a sparse residual", samples with "a deterministic integer Gumbel-max rule", and
   emits "compact (~2.5-3.7 KB) float-free bitexact.receipt.v1 attestations" with an optional
   Ed25519 signature over an RFC 6962 Merkle root of per-token int64 logit digests, plus
   `bitexact.trace.v1` layer commitments with "O(log L) interactive bisection depth"
   ([verified-by-fetch] abstract). `tritify` (arXiv:2611.13730, 2026-11-10) claims
   bit-identical output across CPU instruction sets and CPU/GPU for real models, including a
   106,852,251,264-parameter MoE split across three machines ([verified-by-fetch] abstract;
   [vendor-claim]). BitExact-Math (BEM) v0.10.0 claims "0 ULP deviation at the to_bits()
   level across languages ... compilers, optimisation levels, and CPU architectures"
   ([verified-by-fetch] raw README; [vendor-claim]).

## 2. Candidate table

Areas: **F** formal/interactive math and proof-carrying computation; **N** verified and
deterministic numerics; **G** computational geometry, lattices, quasicrystals; **M**
geometry-aware / equivariant ML and structure; **D** differentiable simulation; **R**
verifiable receipt-chain and audit tooling. **E** = our own estate (listed so it is not
mistaken for frontier).

| # | area | candidate | URL | date | evidence | why it matters to us |
|---|---|---|---|---|---|---|
| 1 | F | LeanCert — certified numerics for Lean 4 | https://github.com/alerad/leancert | Reservoir 0.1.0, updated 2026-12-25 | [verified-by-fetch] | our `interval-core` enclosures could be checked by a kernel we do not own |
| 2 | F | realfp — Lean 4 interval library, Python search / Lean check | https://github.com/schlafly1/realfp | PyPI 0.3.2, 2026-12-31 | [verified-by-fetch] | states the kernel-vs-native trust split explicitly; a template for our own claim classes |
| 3 | F | FloatLib — verified FP arithmetic and numerics in Lean | https://arxiv.org/abs/2609.19352 | v1 2026-09-16, v2 2026-12-04 | [verified-by-fetch] | IEEE/posit/P3109/low-precision formats; `float_decide`, `interval`, `roundoff` tactics |
| 4 | F | Machine-Checked Triple Correctness of Scientific Simulations | https://arxiv.org/abs/2612.27284 | v1 2026-10-28 ("Preliminary work") | [verified-by-fetch] | "verify the checker, not the solver"; 659/836 claims machine-proved, 303 to executed code |
| 5 | F | A Lean 4 Framework for the Radii Polynomial Method | https://arxiv.org/pdf/2610.02335v1 | 2026-10 | [search-extract] | computer-assisted proofs in dynamics resting on interval libraries |
| 6 | F | openai/math — 764 manuscripts / 382 families, formalization catalogue | https://github.com/openai/math | README read 2026-12-31; 23 commits [search-extract] | [verified-by-fetch] (README) / [search-extract] (repo metadata) | Comparator challenges = statement-level receipts; ~42% formalized (denominator undefined) |
| 7 | F | openai/NavierStokesAndEuler — Lean formalization of the NS claim | https://github.com/openai/NavierStokesAndEuler | 2026-09-08 | [search-extract] | the artifact at the centre of the faithfulness dispute |
| 8 | F | Bastounis-Hansen critique of Lean-verified autoformalization | https://arxiv.org/abs/2610.08144 | v1 2026-10-06, 25 pp | [verified-by-fetch] | SCI = infinity for faithful NL translation; names the exact gap |
| 9 | F | Gamburd, "The Siren Call of Silicon Leviathan" | https://arxiv.org/abs/2609.28591 | v4 2026-12-27, 61 pp, math.HO | [verified-by-fetch] | "166 pages, 616,000 lines of Lean, produced in 88 hours by some 10,000 software agents, and read in full ... by no human being" |
| 10 | F | Two Lean proofs that the smooth 4D Poincare conjecture fails | https://math.mit.edu/~drew/exotic4sphere/ | page updated 2026-12-08 | [verified-by-fetch] | third-party check of two independent developments + statement comparator |
| 11 | F | Rubinstein's independent check of OpenAI family 387 (strong BSD) | https://math.uwaterloo.ca/~mrubinst/openai_bsd/ | status 2026-12-30 22:34 UTC | [verified-by-fetch] | 11/11 comparator, 18,108/18,108 replay, 6/6 kernels, 10/10 external checkers |
| 12 | F | DeepMind `formal-quantum-computation` (Lean 4, quantum Hoare logic) | https://github.com/google-deepmind/formal-quantum-computation | arXiv:2611.09822, 2026-11-09 | [verified-by-fetch] | `QuantumComputationSpecs` = benchmark challenges for AI-assisted discovery |
| 13 | F | DeepMind blog: agents + formal verification for quantum algorithms | https://deepmind.google/blog/finding-faster-quantum-algorithms-with-agents-and-formal-verification/ | 2026-11-23 | [verified-by-fetch] (partial) | "Our agent teams proved each result using Lean"; speed-up figures not read by me |
| 14 | F | mathlib4 | https://reservoir.lean-lang.org/@leanprover-community/mathlib | commit 7a07c73 on v4.38.0-rc2, updated 2026-12-30 | [search-extract] | the substrate every item above builds on; 128 versions |
| 15 | F | Lean 4 releases | https://lean-lang.org/doc/reference/latest/releases/ | v4.36.0 stable 2026-11-16; v4.37.0-rc 2026-11-18 | [search-extract] | our Lean lane must track a moving toolchain |
| 16 | F | michielkosters/lean — zero-sorry formalizations (54k LOC, 391 thms) | https://github.com/michielkosters/lean | 2026 | [search-extract] | independent formalization corpus; quality unverified |
| 17 | F | formal-mathfin — verified mathematical finance in Lean 4 | https://arxiv.org/html/2606.01356 | v4 2026-11-07 | [search-extract] | a domain library; shows the pattern generalizes beyond analysis |
| 18 | F | Lean-PEP — performance-estimation certificates to verified bounds | https://arxiv.org/abs/2611.17618 | 2026-11-13 | [search-extract] | certificates about algorithms, not just numbers |
| 19 | F | MAP — Mathematics Autoformalization Project | https://terrytao.wordpress.com/2026/10/09/what-mathematicians-should-know-about-the-lean-theorem-proverquestions-of-reliability-and-ai/ | announced 2026-09-08 | [search-extract] | "translate all known math into formal code"; announced, not verified by me |
| 20 | F | Proof-Carrying Certificates for LLM Pipelines | https://arxiv.org/pdf/2605.16407v1 | 2026-05-19 | [search-extract] | verifies the deterministic computation around a model, not the model |
| 21 | N | BitExact LLM — bit-identical BF16 inference + execution receipts | https://arxiv.org/abs/2612.14014 | 2026-12-08, 9 pp | [verified-by-fetch] | closest frontier work to our integer island + receipt chain |
| 22 | N | tritify — exact-integer inference, cross-ISA and CPU/GPU | https://arxiv.org/abs/2611.13730 | 2026-11-10 | [verified-by-fetch] | states its own non-claims; location independence |
| 23 | N | BitExact-Math (BEM) — 0-ULP deterministic FP kernel | https://github.com/anilozdev/bem | v0.10.0, PyPI 2026-12-31 | [verified-by-fetch] | explicit FMA contract + fixed reduction topology + self-contained transcendentals |
| 24 | N | EigenAI — deterministic inference, verifiable results | https://arxiv.org/html/2602.00182 | 2026-01-30 | [search-extract] | "no floating-point atomics"; vendor framing |
| 25 | N | hyperreal — exact rationals and computable reals | https://lib.rs/crates/hyperreal | 0.12.0, 2026-05-18 | [search-extract] | an existing exact-scalar layer in Rust |
| 26 | N | g_math — zero-float fixed point with Lie groups, manifolds, ODEs | https://crates.io/crates/g_math/0.6.8 | 0.6.8 | [search-extract] | overlaps our fixed-point lane; claims unverified |
| 27 | N | precise-numpy — interval arrays via Rust SIMD | https://pypi.org/project/precise-numpy/0.2.1/ | 0.2.1 2026-08-17, 1.0.1 newer | [search-extract] | rigorous enclosure at array scale |
| 28 | N | certified-binary-intervals (CBI) | https://github.com/villagraciaa/CBI | 1.0.0, 2026-12-27 | [search-extract] | ball arithmetic; self-published |
| 29 | N | IntervalArithmetic.jl | https://juliapackages.com/p/intervalarithmetic | 1.0.16, 2026-12-21 | [search-extract] | the mature reference implementation our `interval-core` should be compared against |
| 30 | N | VILIB++ — auto-vectorizing interval arithmetic | https://dl.acm.org/doi/10.1145/3832810.3832828 | ICPP 2026 | [search-extract] | relaxes accuracy for SIMD; the opposite trade to ours |
| 31 | N | On the Foundations of Trustworthy AI (platform-determinism necessity) | https://arxiv.org/abs/2603.24904 | 2026-03-26 | [search-extract] | a theorem-shaped claim about determinism; unverified |
| 32 | G | CGAL 6.2 | https://www.cgal.org/2026/06/11/cgal62/ | 2026-06-11 | [verified-by-fetch] (page) / [search-extract] (changelog) | exact-predicate geometry at production scale; arrangements robustness work |
| 33 | G | Jaswal, "The sphere packing problem in dimension 4" (preprint) | https://zenodo.org/records/25255649 | v1 2026-12-15 | [verified-by-fetch] | D4 optimality with SDP certificates "checked in exact arithmetic" |
| 34 | G | Jaswal, programs + certificates + Lean files | https://zenodo.org/records/25319717 | v2 2026-12-17, 405.9 MB | [verified-by-fetch] | states its own trust boundary: the Lean package "assumes the statements that the programs check" |
| 35 | G | Zero-float sphere packing and kissing numbers, zero-sorry Lean 4 | https://zenodo.org/records/24965807 | 1.0.0, 2026-12-07 | [verified-by-fetch] (metadata) | E8 / Leech / Golay G24, K(2)=6, K(8)=240, K(24)=196560; self-published, unverified |
| 36 | G | E8 lattice key quantization for low-bit KV-cache | https://arxiv.org/abs/2610.15384 | 2026-10-11 | [verified-by-fetch] | a real deployment use for exactly our `root-lattices` organ |
| 37 | G | E8-QAT — 2-bit quantization with implicit lattice codebooks | https://arxiv.org/pdf/2610.27699 | 2026-10 | [search-extract] | second independent E8-quantization use |
| 38 | G | AccuSphGeom — accurate spherical geometry for regridding | https://gmd.copernicus.org/articles/19/6545/2026/ | 2026-07-21 | [search-extract] | exact expansion arithmetic in a geoscience pipeline |
| 39 | G | LEAP71 QuasiCrystals — Penrose 2D, quasicrystals 3D | https://github.com/leap71/LEAP71_QuasiCrystals | active, README read | [verified-by-fetch] | the engineering use for aperiodic tilings; vendor framing of its own promise |
| 40 | G | cedra — irrational rotation near the golden ratio and its quasicrystals | https://github.com/cedrati/cedra | notes revised Dec 2026 | [search-extract] | near-phi rotation; small, unverified |
| 41 | G | QuasiCrystal.jl — Fibonacci, Penrose, Ammann-Beenker | https://github.com/sotashimozono/QuasiCrystal.jl | 2026 | [search-extract] | a reference vertex-set generator we could check against |
| 42 | G | Quasiperiodic-Tiles — generalized dual method | https://github.com/AlanRodrigoMendozaSosa/Quasiperiodic-Tiles | arXiv:2111.08128 | [search-extract] | arbitrary symmetry, arbitrary centre |
| 43 | M | OpenFold3-preview | https://github.com/aqlaboratory/openfold-3 | Zenodo 0.5.1, 2026-10-28 | [verified-by-fetch] | "aiming to be a bitwise reproduction" — meaning unverified; Apache-2.0 |
| 44 | M | AlphaFold 3 inference pipeline | https://github.com/google-deepmind/alphafold3 | pushed 2026-11-19, 8,816 stars | [search-extract] (API JSON) | license now Apache-2.0 per repo metadata; weights terms not checked |
| 45 | M | tmol — GPU Rosetta energy function for ML | https://arxiv.org/abs/2611.21857 | 2026-11-16 | [verified-by-fetch] | batched differentiable scoring; "up to 362-fold" [vendor-claim] |
| 46 | M | Pose — pure-NumPy chirality-aware structural engine | https://www.biorxiv.org/content/10.64898/2026.10.19.760100v1.full | 2026-10-19 | [search-extract] | torsion round-trip error figures; a comparison target for our motion lane |
| 47 | M | Accelerating open-source biomolecular models with Claude | https://www.biorxiv.org/content/biorxiv/early/2026/12/20/2026.11.29.770035.source.xml | 2026-12-20 | [search-extract] | 30+ models / 36 implementations optimized; a compute-economy datum |
| 48 | D | DiffNeuSim — differentiable musculoskeletal simulator | https://github.com/neumovelab/diffneusim | arXiv:2611.41579, 2026-11-30 | [search-extract] | GPU differentiable physics for embodied AI |
| 49 | D | NablaEngine / NablaMimic | https://github.com/sailab-ai/NablaEngine | arXiv:2610.41654, 2026-10-30 | [search-extract] | differentiable humanoid control |
| 50 | D | BeamZ — CUDA differentiable FDTD for photonics | https://doi.org/10.5281/zenodo.23085101 | v0.7.0, 2026-12-11 | [search-extract] | inverse design loop |
| 51 | D | Newton physics engine | https://github.com/newton-physics/newton | 2025-2026 | [search-extract] | the GPU physics substrate several of the above build on |
| 52 | R | verify-receipts v2 — in-toto receipts + Lean-proved Merkle consistency | https://github.com/antoine-olivier/verify-receipts | v2, Lean 4.36.0 | [verified-by-fetch] | ahead of `receipt-ledger` on transparency logs, signatures, interop |
| 53 | R | Pramana — typed claim attestations for agent networks | https://arxiv.org/abs/2605.20312 | 2026-05, 23 pp | [verified-by-fetch] | four claim variants with deterministic vs oracle-conditional verify(); TLA+ model checked |
| 54 | R | IETF draft-stone-aivs-01 — Agentic Integrity Verification Standard | https://datatracker.ietf.org/doc/draft-stone-aivs/ | 2026-09-04, Informational | [search-extract] | a standards-track shape for our receipt organs |
| 55 | R | IETF draft-dembowski-agentledger-proof-of-behavior-00 | https://github.com/OWASP/AISVS/blob/main/1.0/research/chapters/C09-Orchestration-and-Agents/C09-04-Agent-Identity-and-Audit.md | 2026 | [search-extract] | signed chain receipts with chain_id / prev_hash / policy hashes |
| 56 | R | Traceseal execution receipt specification | https://github.com/traceseal/traceseal-verify/blob/main/RECEIPT-SPEC.md | v1.0 Draft, April 2026 | [search-extract] | offline verification without the operator's log or keys |
| 57 | R | Agent Receipts (open protocol) | https://github.com/agent-receipts | updated 2026-12-29 | [search-extract] | signed action receipts; Go/TS/Python SDKs |
| 58 | R | agent-witness — Merkle audit receipts + equivocation detection | https://github.com/devsoniclk/agent-witness | 2026 | [search-extract] | Byzantine equivocation evidence; small project |
| 59 | E | cyclotomic-exact 0.1.1, phi-lattice 0.6.4, interval-core, deterministic-transcendental, root-lattices 0.1.3, honest-core 0.1.2, receipt-ledger 0.1.0 | https://crates.io/crates/cyclotomic-exact | ledger 2026-12-30/31 | [verified-by-fetch] (our ledger) | **ours** — listed so search hits are not mistaken for frontier work |
| 60 | E | dyadic-exact 0.1.0 | https://crates.io/crates/dyadic-exact/0.1.0 | 2026-12-30 | [search-extract] | **ours** (SuperInstance/dyadic-exact, Casey Digennaro) — exact dyadic recomputation of FP16/BF16/FP8/NVFP4 math |

## 3. The verified leading candidates

Read from primary sources this session. Vendor and self-published claims are marked and are
not upgraded by my reading.

### V1 — LeanCert (alerad/leancert) [verified-by-fetch]

Reservoir lists **LeanCert 0.1.0**, Apache-2.0, **56 stars**, **43 versions**, last updated
2026-12-25, building on Lean **v4.37.1**, v4.36.0, v4.35.0, v4.34.1, v4.34.0, v4.33.1,
v4.33.0, v4.32.2, v4.32.1, v4.32.0 and 16 more; DOI 10.5281/zenodo.21681348. The README:
"LeanCert turns numerical certificates into theorems about real-valued expressions. Its
`leancert` tactic handles point inequalities, quantified bounds on boxes and natural-number
tails, root existence and uniqueness, global bounds, finite sums, and definite integrals."
Five example theorems (log 2 < 7/10; exp x * cos x <= 3 on [0,1]; existence and uniqueness of
a root of x^2 - 2 on [1,2]; an exact polynomial integral; a certified cutoff for an infinite
tail) are "ordinary Lean theorems, not tests against sampled floating-point values. The exact
snippets above are compiled in CI." A Python SDK (`pip install leancert`) bundles a bridge so
"checking a claim does not require a local Lean installation". The repo carries a
**Soundness Guard** CI badge alongside Core CI.
Not verified by me: the contents of that soundness guard, the Lean-side proof of any specific
enclosure, and whether its interval evaluation is outward-rounded at arbitrary precision.
Relevance: it is an **external kernel** that could check certificates our `interval-core`
and `deterministic-transcendental` produce. Today our only witnesses are our own harnesses.

### V2 — realfp (schlafly1/realfp) [verified-by-fetch]

PyPI **0.3.2** (2026-12-31): "Python front end for realfp: untrusted certificate search in
Python, proved checking in Lean 4." The README states the architecture and then states its
own limits precisely: tactics are "checked by the Lean kernel and depend only on Lean's
standard axioms (`propext`, `Classical.choice`, `Quot.sound`)", small-matrix linear
algebra and small Core Grid trees "also have kernel modes", while large-matrix
`Interval64.Lin` (singular values, least squares, nonsymmetric eigenvalues, matrix
exponential, sparse systems, GPU variants) and the native `interval_grid` / `xgrid` tiers
"have **no kernel mode** and are closed with `native_decide`, which also trusts the Lean
compiler and the C (or GPU) kernels". It uses "hardware directed rounding (IEEE 754
binary64)", and `(precision := 128)` switches to 128-bit dyadic arithmetic "still
kernel-checked". Core package `realfp_core` has **no Mathlib dependency**.
Relevance: this is the honesty discipline our `honest-core` claim classes aim at, already
implemented, with a per-feature soundness table. It is also a candidate external checker.

### V3 — verify-receipts v2 (antoine-olivier/verify-receipts) [verified-by-fetch]

README: "an open format and dual Node/Python verifier for tamper-evident cryptographic audit
receipts, backed by a sorry-free Lean 4 proof of its log consistency rules. It installs zero
third-party packages and runs locally on 80 conformance vectors and 10,000 fuzzed mutants."
The predicate is an **in-toto Statement v1** secured by RFC 8785 (JCS) canonicalization with
a strict profile (duplicate JSON keys rejected, lone surrogates rejected, UTF-16 code-unit
sorting, "zero floating-point ambiguity"), **dual digests** (`sha256` + `sha3_256`), DSSE
v1 PAE, RFC 8032 Ed25519 with strict verification (rejecting `S >= L` malleability and all
8 Edwards25519 torsion points) behind a post-quantum-agile verifier interface, and an
**RFC 6962 / RFC 9162 Merkle transparency log** with inclusion and append-only consistency
proofs plus C2SP `tlog-checkpoint` and witness cosignatures "to counter tail truncation and
split-view attacks". The Lean model `lean/MerkleConsistency.lean` is "kernel-verified on
**Lean 4.36.0** with zero `sorry`, zero Mathlib, and zero custom axioms (collision
resistance passed strictly as an explicit theorem hypothesis)". Reported results (its own
table): 10/10 theorems verified (9 with 0 axioms, 1 with `[propext]` only); 80/80
conformance on Node and 80/80 on Python (44 valid + 36 adversarial, 100.0% agreement);
10,000/10,000 differential-fuzz mutants (8,000 invalid + 2,000 valid, 0 wrongful accepts,
0 false rejects, seed 20261208); 5,210/5,210 binary64 doubles byte-identical between Node V8
Ryu and Python; 11/11 live `discoveria.math-receipt/1` receipts and 13/13
`agent-retex-v1` bundles anchored in a 24-leaf log with 2 Ed25519 witnesses.
Relevance: **ahead of `receipt-ledger` 0.1.0** on Merkle logs, consistency proofs,
signatures, canonicalization and external interop. Behind us on divergence localization
(our 4336/4336 bit-flip first-bad-record localization and `receipt-explorer`'s field-level
diff have no counterpart in its README).

### V4 — BitExact LLM (arXiv:2612.14014, Yu Mao, 9 pp) [verified-by-fetch; single-author preprint]

Abstract: BF16 weights are decomposed "bit-for-bit into three signed 8-bit integer limbs plus
a sparse residual"; projections and nonlinearities run in "overflow-checked fixed-point and
integer arithmetic"; tokens are sampled "via a deterministic integer Gumbel-max rule".
Receipts are "compact (~2.5-3.7 KB) float-free bitexact.receipt.v1 attestations (optional
Ed25519 signature over an RFC 6962 SHA-256 Merkle root of per-token int64 logit digests)",
paired with "bitexact.trace.v1 layer commitments (O(log L) interactive bisection depth;
O(1) single-layer dispute replay given a committed int64 witness)" and "a SHA-256
hash-chained SQLite WORM ledger". Reported across seven public BF16 checkpoints:
"0-bit logit and token divergence across H100 Triton, H100 cuBLAS, and x86_64 CPU
verification", and "137x to 5,015x closer in mean logit error to FP32 than standard BF16
(100.0% top-1 agreement)"; eager decode "2.57-7.14 tok/s on H100". Code:
`github.com/mynotwo/bitexact-llm` (not fetched).
Relevance: this is the frontier's version of our integer island plus receipt chain, with one
organ we do not have — **layer commitments enabling bisection to a single disputed layer**.

### V5 — tritify (arXiv:2611.13730, Sayed Amir Karim, Pelloran Inc.) [verified-by-fetch; vendor preprint]

Abstract: "an open-source runtime that executes the forward pass of real models — decoder-only
language models, Mixture-of-Experts decoders, and the Segment Anything 2.1 image/video stack —
with the entire run-time path in exact integer arithmetic; floating point is confined to
offline quantization and the float reference used for verification." Three separately
verified claims: cross-hardware reproducibility carried by a reproducing SHA-256; decision
fidelity against the float reference "with the numeric exceptions measured"; and location
independence — "GLM-4.5-Air (106,852,251,264 parameters, 427 GB of integer codes) generated
its answer across three machines, none of which can hold its integer codes in RAM,
bit-identically to a single-host reference." Its own non-claims: "We do not claim a per-device
speed-up, bit-equality of floating-valued intermediates, or confidentiality", and "a
guarantee against a dishonest server is future work."
Relevance: the closest published analogue to our cross-device replay claim, at a scale we have
not touched, with an explicit non-claim list we should imitate.

### V6 — Machine-Checked Triple Correctness (arXiv:2612.27284, Xinrun Wang & Chang Yang) [verified-by-fetch; "Preliminary work"]

"We introduce machine-checked triple correctness: mathematical and software correctness are
proved, with the proofs checked by machine; physical correctness, which no proof can
establish, is tested against observation under protocols and data frozen in advance, and the
comparison is recomputed by machine. The method, verify the checker, not the solver, comes
from certifying algorithms and proof checking: untrusted solvers emit certificates that Lean
programs, proved sound, re-check in exact arithmetic". Reported: "659 of 836 recorded claims
are machine-proved, 303 of them down to the executed code"; for silicon, a discretised
Kohn-Sham LDA band gap bounded over the whole Brillouin zone to [0.4146, 0.4856] eV,
"0.741-0.847 eV below experiment, so that the deviation contains no algebraic, rounding or
software error"; "ABINIT, Quantum ESPRESSO and DFTK at default or tutorial settings fell
outside the certified intervals in all 33 runs that gave numbers, 29 of them silently"; of 47
comparable binary CALPHAD files, "21 define a model that does not reproduce, beyond the printed
digits, at least one invariant reaction of the table printed in their own paper"; "in 21 of
63, pycalphad at its default settings returns an equilibrium proven not to be the global
equilibrium of the defined model."
Relevance: this is our thesis — separate the determined from the underdetermined, enforce the
determined, certify what remains — executed in simulation, with denominators printed. It also
names the failure mode our estate keeps meeting: **silent** disagreement (29 of 33).

### V7 — The faithfulness dispute (OpenAI release + Bastounis-Hansen critique) [verified-by-fetch; vendor-claim vs critique]

OpenAI, 2026-09-08, "On the Navier-Stokes Millennium Prize Problem": "We're sharing a solution
to the Navier-Stokes existence and smoothness problem, one of the Millennium Prize Problems.
This proof, produced by an internal OpenAI system, shows that the dynamics of the Navier-Stokes
equations for fluid motion can develop a singularity in finite time. We're sharing both a
writeup of the proof and a formalization in Lean." The page links a paper PDF and
`github.com/openai/NavierStokesAndEuler`, notes "Concurrent work", and says "we used an
internal model that is significantly more capable than GPT-6 Astra". I did not open the PDF, so I
do not state its length. Gamburd's survey records the scale of the release: "166 pages,
616,000 lines of Lean, produced in 88 hours by some 10,000 software
agents, and read in full — at the time of this Siren Call — by no human being"
(arXiv:2609.28591 v4). Bastounis, Hansen et al. (arXiv:2610.08144, 2026-10-06): faithful
translation of mathematical natural language is "arbitrarily high up in the SCI hierarchy
(the SCI = infinity)", and "we show that the formalised Lean proof does not correspond to the
NL proof of blow-up of solutions to the Navier-Stokes equations."
Neither side has been adjudicated by me and I did not read the Lean development. What is
verified is the shape of the failure: **kernel acceptance and claim faithfulness are different
properties, and the second is not mechanically checkable in general.**

### V8 — The comparator pattern (Sutherland; Rubinstein; openai/math) [verified-by-fetch]

Sutherland's page: two independent developments, no shared code, each with a sandboxed build
with no errors and an axiom check, plus Lean proofs from Mathlib alone that the two statement
forms imply one another ("both developments prove both comparator statements, (O) and (A);
OpenAI's also proves (H)"), and a later Mathlib-only proof of the converse added 2026-12-08.
Rubinstein's page: family 387 checked from public commit `0364b3e0` with 11 Comparator
challenge statements, 18,108 files / 3,580,522 lines "resting only on Mathlib and Lean", all
modules replayed through Lean's kernel, and six kernels / ten external checkers, with a
timestamped status line. `openai/math` ships `lean/ComparatorChallenges/README.md` and
`lean/formalization.yaml`.
Relevance: the frontier's answer to V7 is not "trust the kernel" but "**ship a statement
challenge a stranger can compare against, and let a third party run it on their own
hardware**". That is exactly the shape of our `honest-core` certificate plus a
`receipt-explorer`-style re-derivation, and it is a pattern we can implement for our own
claims.

### V9 — Structure lane: OpenFold3-preview and tmol [verified-by-fetch; vendor-claims]

OpenFold3-preview README: "a biomolecular structure prediction model aiming to be a bitwise
reproduction of DeepMind's AlphaFold3, developed by the AlQuraishi Lab at Columbia University
and the OpenFold consortium"; Apache-2.0; default parameters for `>=0.5.0` are **OpenBind-0**
"trained using the forthcoming OpenFold3 architecture with a June 2025 training cutoff";
full training data including a reproduction of the MGnify-based 13M-sequence distillation
dataset; Zenodo 0.5.1 published 2026-10-28 [search-extract]. **I could not determine what
"bitwise reproduction" means** — architecture-level reproduction and bit-identical outputs are
very different claims, and the README does not say.
tmol (arXiv:2611.21857, 2026-11-16, Leaver-Fay, Didi, ... Kuhlman, Baker, DiMaio): "a
GPU-native PyTorch library implementing the state-of-the-art RosettaGenFF forcefield. tmol
supports efficient batched differentiable scoring and whole-structure refinement with up to
362-fold throughput increase (batched). Used as a reward in generative protein design, tmol
increases hydrogen bonds and water bridges at designed interfaces." The 362x figure and the
design effect are the authors' own.
Relevance: a differentiable, batched, physics-side scorer is the natural consumer for our
torsion-basin certificates (`dna-snap`), and the place where an exact snap would either pay
off or be falsified.

### V10 — BitExact-Math / BEM (anilozdev/bem) [verified-by-fetch; vendor-claim]

README: "A zero-dependency (`std`-only) deterministic floating-point kernel and verification
framework that guarantees **0 ULP** deviation at the `to_bits()` level across languages
(Rust <-> Python/NumPy/PyTorch), compilers, optimisation levels, and CPU architectures." It
names the four divergence causes it removes — implicit FMA contraction, reduction-order
differences, platform `libm` transcendentals, intermediate-precision/tie-breaking — and the
contracts that remove them: explicit FMA contract (`StrictSep` / `StrictFma`), fixed
reduction topology ("64-element leaf blocks, 4 fixed lanes, deterministic binary-tree
combine: invariant to SIMD width, thread count, and alignment"), and self-contained
transcendentals including `exp, exp2, expm1, ln, log2, log1p, sin, cos, tanh, erf, pow` and
the activations `sigmoid, log_sigmoid, softplus, silu, gelu` ("exact `erf` form, not the
tanh approximation"). Crates `bem-core`, `bem-elem` at 0.10.0; PyPI `BitExact-Math`
0.10.0 with wheels dated 2026-12-31.
Relevance: an independent, published, cross-language determinism contract that overlaps
`deterministic-transcendental` 0.1.2 (our Q64.64 pinned-rounding sin/cos/exp/ln/pow, which
is explicitly "NOT exact" for transcendentals). It is the natural **disjoint second
implementation** for a two-witness determinism claim, and a possible source of disagreement
worth measuring rather than avoiding.

## 4. Reverse-actualization projects, ranked

Reverse actualization, as used here: start from a use someone is already paying for, reverse-
derive the mathematics it needs, plan a simulation whose pre-registered kill can fire, and only
then spec the crate — composing organs we have already published rather than inventing new math.

Ranking criteria, in order: (a) the use is real and already paid for by someone else; (b) the
mathematics is the part our estate already owns; (c) the kill is constructible and cheap;
(d) the crate composes published organs. Every kill below is **proposed, not executed**.

### P1 (rank 1) — statement-surface differ: a refusal organ for claim faithfulness

**Real use.** The Navier-Stokes dispute (V7). A laboratory ships a kernel-clean Lean proof and a
natural-language claim; an auditor must decide whether the formal statement *is* the claim.
There is no artifact for that decision today, and Bastounis et al. argue it cannot be closed in
general (SCI = infinity).

**Math needed.** (i) a canonical statement surface — declarations, their types, and the axioms
they depend on; (ii) a statement-comparison relation in the Comparator-challenge shape (export a
challenge statement, compare a solution's statement against it); (iii) drift measured over named
fields (binder order, quantifier domain, hypothesis set, conclusion, axiom footprint); (iv) an
honest decidability boundary — the organ must be able to return Inconclusive, and must not
contain a "faithful" verdict at all.

**Simulation to validate (pre-registered kill).** Fixture set: the NL claim sentence and the Lean
statement for at least one documented mistranslation named in arXiv:2610.08144, plus at least 3
control pairs where NL and Lean agree (our `ramsey-cert` 861/861 Lean cross-check; Comparator
challenges from `openai/math`). One receipt per pair, naming every differing field. **Kill fires
if** the differ reports zero field differences on a documented mistranslation (the organ is
vacuous — D1 in `constraint-vacuity-lint` terms); **or** if it ever emits a faithfulness verdict;
**or** if it reports two statement forms as identical when a Mathlib-only implication proof relates
them (it must say "related, not identical").

**Crate spec — `statement-surface`.** Extracts a statement surface from Lean export data via
`lean-export-index` 0.1.6 and `lean-export-shard` 0.1.3, with the `lexer-conformance-corpus`
0.1.0 token model; hazards via `lean-trust-scan` 0.1.6; declaration and clause surface via
`claim-surface` 0.1.6; verdicts in `honest-core` 0.1.2's closed vocabulary with an explicit
Inconclusive class; self-vacuity check via `constraint-vacuity-lint` 0.1.0; one receipt per
comparison on `receipt-ledger` 0.1.0; inspection via `receipt-explorer` 0.1.0. Zero runtime
dependencies at the leaf. The README must state the SCI result as the reason the faithful verdict
does not exist.

### P2 (rank 2) — cross-hardware bit-exact inference receipt with layer bisection

**Real use.** V4 and V5. Serving and auditing a model whose output must be identical across
hardware, and disputing one layer's contribution without re-running everything. BitExact LLM
already sells the receipt; tritify already sells location independence. We have the device
certificate and the divergence localizer; we do not have the layer commitment.

**Math needed.** (i) integer-only inference with an explicit overflow contract; (ii) per-layer
commitments — a digest per layer output plus an int64 witness sufficient for O(1) single-layer
dispute replay; (iii) bisection over a committed layer sequence, O(log L) interactive; (iv) a
claim-class taxonomy in which bit-identical and bounded-agreement are different classes and the
float control is a first-class failing event.

**Simulation to validate (pre-registered kill).** Plant a divergence at layer L in a small integer
model (`ternary-engine-q32` 0.2.0 or the `dianoia` 0.2.0 forward path), commit per-layer digests,
and require localization to L exactly. **Kill fires if** localization lands at L-1 or L+1; **or**
the O(1) single-layer replay cannot reproduce the disputed layer's output from its witness; **or**
the disjoint second mechanism (`determinism-harness` 0.1.1's fold, which "can only say step k")
disagrees with the bisection verdict. Pre-registered alongside: the float control must be recorded
as failing, never omitted.

**Crate spec — `layer-commit`.** Composes `determinism-harness` 0.1.1 (WDTH/v1 logs,
first-divergence Drift reports), `honest-core` 0.1.2 (Digest, closed verdicts), `receipt-ledger`
0.1.0, `determinism-cert` (PyPI 0.1.0) claim classes, `polyglot-conformance` 0.1.1
(cross-substrate canonical encoding), `ternary-engine-q32` 0.2.0 and `dyadic-exact` 0.1.0
(integer arithmetic), `fidelity-cert` 0.1.2 (per-element interval certificates as the float-control
measurement), `integer-island-cert` 0.1.0 (device anchor). Honest limit to print in the README:
our island is measured on one card, so cross-hardware is a per-device claim, not a theorem.

### P3 (rank 3) — exact-integer lattice quantizer with deviation certificates

**Real use.** E8 vector quantization for KV-cache keys (arXiv:2610.15384): "~6x KV compression,
roughly 20% smaller than scalar k3v2 ... E8 improves over scalar k3v2 in 80% of model-dataset-
context settings" — the 80% carries no denominator in the abstract, which is recorded as a defect
in the source, not filled in. A second independent use exists (E8-QAT). Both need a nearest-point
operator and a quality-per-byte claim.

**Math needed.** (i) exact nearest point in E8 (and A_n, D_n) over integers — no f64 tolerance in
the decision path; (ii) a deviation certificate per quantized vector, the CVP certificate our
`root-lattices` README gestures at; (iii) SQNR as an exact-rational or interval-bounded quantity so
the quality claim is checkable; (iv) tie-breaking as an explicit recorded rule.

**Simulation to validate (pre-registered kill).** Quantize a pinned tensor set (the GGUF block
corpus `fidelity-cert` already uses) at equal payload rate against scalar k3v2. **Kill fires if**
the exact-integer CVP disagrees with the f64 path on any non-tie vector (that is a bug in one of
them, and a deliverable either way); **or** SQNR at equal payload is below the scalar baseline;
**or** a mutated codebook is not refused. Pre-register the payload accounting in bits per vector
including the codebook index, so the comparison cannot be moved.

**Crate spec — `lattice-quant-cert`.** Composes `root-lattices` 0.1.3 (today "honest f64
tolerance, additive exact membership" — the exact CVP is precisely the gap), `eisenstein` 0.4.3
(A2), `cyclotomic-exact` 0.1.1 (exact fields where the lattice is a module), `interval-core`
0.1.3, `exact-units` 0.1.2 (payload accounting in exact rationals), `fidelity-cert` 0.1.2
(block-level certificates), `honest-core` 0.1.2, `weight-journal` 0.1.2 and `weight-lattice`
0.1.1 (recorded decisions), `verdict-log` 0.1.4.

### P4 (rank 4) — our receipt chain as a transparency-log predicate, with a checked consistency statement

**Real use.** V3 plus the receipt rows. An auditor who does not trust the operator needs
append-only consistency, tail-truncation and split-view resistance, signatures, and in-toto
interop. verify-receipts has all four and a sorry-free Lean model; our chain has exact divergence
localization and a closed verdict vocabulary. Neither has both.

**Math needed.** (i) an RFC 6962/9162 Merkle log with domain separation (0x00 leaf, 0x01 internal),
inclusion proofs and consistency proofs; (ii) a float-free canonical encoding (our RCPT1
discipline; their RFC 8785 JCS profile); (iii) a machine-checkable statement of our
first-bad-record property, in Comparator-challenge shape; (iv) the trust boundary — collision
resistance as an explicit hypothesis, never silently assumed.

**Simulation to validate (pre-registered kill).** Emit an existing chain as an in-toto predicate
anchored in a log (`first-life` 0.1.1: root a07e1d71..., 20 receipts, 2445 bytes, sha 6fe4c339...),
then attack it: truncate the tail, fork a split view, flip one payload bit. **Kill fires if** a
truncated tail or a split view verifies; **or** our first-bad-record index disagrees with an
independent verifier (verify-receipts' vectors, or our own second mechanism); **or** the canonical
encoding admits a float or a duplicate key.

**Crate spec — `chain-tlog`.** Composes `receipt-ledger` 0.1.0, `honest-core` 0.1.2,
`polyglot-conformance` 0.1.1 (canonical encoding plus conformance-corpus discipline),
`manifest-audit-verifier`, and the semantic organs unchanged (`forget-cert` 0.1.0,
`continuity-cert` 0.1.0, `origin-receipt` 0.1.0, `witness-receipt` 0.1.0, `relay-receipt`
0.1.1), with `policy-chain` 0.1.0 and `budget-meter` 0.1.0 for governance receipts and
`receipt-explorer` 0.1.0 for inspection. Signing stays out of the leaf crate unless it remains
zero-dependency; if added, it is a separate versioned organ with its own kill.

### P5 (rank 5) — verify our checker with a kernel we do not own

**Real use.** V1, V2, V6. Formal-in-Silico's method is "verify the checker, not the solver". Our
enclosures are currently witnessed only by our own harnesses (`interval-core` conformance against
an exact-rational reference; `deterministic-transcendental` "12,000 oracle checks 0 violations").
An external kernel is the missing second witness.

**Math needed.** (i) translating an interval enclosure into a statement an external prover accepts
(a bound on a real expression over a box); (ii) outward rounding as a theorem rather than a
convention; (iii) a certificate that carries the expression, the box and the bound — never just a
verdict — so the split between what our crate asserts and what the kernel proves stays visible.

**Simulation to validate (pre-registered kill).** Export certificates from `interval-core` and
`deterministic-transcendental` for a fixed expression set (including the pinned sin/cos path
`dna-snap`'s helix uses) and submit them to an external checker (LeanCert or realfp). **Kill fires
if** an external kernel rejects an enclosure our crate asserts, **or** accepts one our crate
refuses — either direction is a published disagreement and the project stops until it is explained.
Second kill: if the certificate format cannot express the enclosure without losing the
outward-rounding claim, the bridge is refused rather than approximated.

**Crate spec — `enclosure-export`.** Composes `interval-core` 0.1.3,
`deterministic-transcendental` 0.1.2, `exact-units` 0.1.2, `cyclotomic-exact` 0.1.1 (exact
cases), the Lean side via `claim-surface` 0.1.6, `lean-trust-scan` 0.1.6 and
`lexer-conformance-corpus` 0.1.0, with `ramsey-cert` 0.1.0 as precedent (861/861 Lean
cross-check), plus `honest-core` 0.1.2, `receipt-ledger` 0.1.0 and `verdict-log` 0.1.4. No
runtime dependency on the external prover: the crate emits certificates, and the kernel is the
stranger's.

### P6 (rank 6) — lattice and kissing-number certificate re-verifier with a trust-boundary receipt

**Real use.** Jaswal's dimension-4 result is computer-assisted: "certificates from semidefinite
programming that are checked in exact arithmetic", with a Lean package that "assumes the statements
that the programs check and two known values of the Tammes problem", 405.9 MB of data, "about an
hour and a half with eight processes". Stapleton's record claims zero-float E8 and Leech kissing
numbers with a zero-sorry Lean 4 formalization (self-published; not verified by me). Both need a
stranger to re-check certificates and to be told exactly what is assumed.

**Math needed.** (i) exact certificate checking (SDP and rational certificates, lattice
enumeration); (ii) lattice geometry in exact arithmetic (E8, D4, Leech; A2 via Eisenstein
integers); (iii) the trust-boundary algebra — program-checked, Lean-assumed, literature-assumed —
as a typed partition rather than a paragraph.

**Simulation to validate (pre-registered kill).** Re-verify one small published certificate end to
end; E8's 240 minimal vectors and K(8) = 240 are the first target, D4's 24 the second. **Kill fires
if** the re-verifier cannot reproduce the published count exactly; **or** accepts a mutated
certificate; **or** cannot print the assumption partition (then the receipt is decoration — D1/D5
vacuity).

**Crate spec — `lattice-cert-check`.** Composes `root-lattices` 0.1.3, `eisenstein` 0.4.3,
`cyclotomic-exact` 0.1.1, `ramsey-cert` 0.1.0 (branch-and-bound, full tree journal, FNV-1a128
fingerprint, Lean cross-check), `udg-verifier` 0.1.1 (100,000/100,000 mutation rejection with
exact difference certificates — the mutation discipline), `exact-units` 0.1.2, `honest-core`
0.1.2, `verdict-log` 0.1.4.

### P7 (rank 7) — exact cut-and-project quasicrystal with acceptance-window certificates

**Real use.** LEAP71 publishes aperiodic tilings for engineering — "we applied a multi-layered
Penrose Pattern to an airframe panel for hypersonic flight", and "a pattern with no translational
symmetry and non-repeating units should be more resilient to a wide range of frequencies" — while
saying plainly that quasicrystals "are impossible to construct manually and have not seen much
practical application despite their promise". Our estate already has `phi-lattice` 0.6.4 (A4
quasicrystal Z[phi] cut-and-project tensor algebra) and a `penrose-lattice` binary crate (0.1.1,
21 tests).

**Math needed.** (i) cut-and-project from Z[phi] and Q(zeta_n) with an acceptance window; (ii)
window membership decided in exact arithmetic, with boundary points named rather than rounded;
(iii) inflation and deflation as exact maps; (iv) a certificate per accepted vertex (window,
projection, index).

**Simulation to validate (pre-registered kill).** Generate a patch by exact window membership and
by the f64 path, and compare both against an independent reference generator (QuasiCrystal.jl, or
the generalized dual method in Quasiperiodic-Tiles). **Kill fires if** exact and f64 membership
disagree on any non-boundary candidate (a real bug in one path, published either way); **or** the
generated vertex set does not match the reference generator's set for the same window; **or** a
perturbed window is not refused.

**Crate spec — `cut-project-cert`.** Composes `phi-lattice` 0.6.4, `cyclotomic-exact` 0.1.1
(Q(zeta_n) arithmetic, Mobius-built Phi_n), `eisenstein` 0.4.3, `root-lattices` 0.1.3,
`interval-core` 0.1.3 (the window as an interval), `exact-units` 0.1.2,
`deterministic-transcendental` 0.1.2 (only where a pinned rotation is unavoidable, and then
labelled approximate exactly as `dna-snap` does), `honest-core` 0.1.2.

### P8 (rank 8) — torsion-basin snap for structure prediction (the understanding-per-compute bet)

**Real use.** V9 plus `dna-snap` 0.1.0. Structure predictors emit continuous torsions and a
physics-side scorer (tmol) then scores them. The bet is that snapping to discrete basins with a
deviation certificate lets capacity go to the residual. Ranked last because our own thesis already
narrowed it: AF2's supplementary states "torsion angles are the only degrees of freedom inside
this construction, and all bond angles and bond lengths are fully rigid" (our
`ALPHAFOLD-COMPUTE-GEOMETRY.md`), so the win lives only in the basins and the soft links — and
real biomolecular geometry is not ideal.

**Math needed.** (i) basin membership with a deviation bound — already measured in `dna-snap`: the
three basins cover 1231/10000 = 12.31% of the torsion circle at 10 degree half-width, snap
catchment AI 425/1000, BI 282/1000, BII 293/1000, ties 0/1000; (ii) composition of basin snaps
along a chain (`clipspan` 0.1.1 interval propagation); (iii) the pinned-approximate rotation with
a documented enclosure — 36 degrees is not an exact rational rotation, since cos 36 = (1+sqrt 5)/4;
(iv) a non-vacuous clash constraint.

**Simulation to validate (pre-registered kill).** At equal compute, compare continuous torsion plus
soft violation loss against basin snap plus a hard non-vacuous clash constraint, on real structures
with non-ideal geometry. **Kill fires if** the exact snap degrades accuracy on real non-ideal
geometry (the thesis's own steelman); **or** the interval must be widened until it admits everything
(vacuous — D1); **or** the freed capacity does not move the metric that matters. The fraction of
compute freed is to be measured, never asserted: no FLOP share is reported in the AF2 or AF3
papers, so any "X% of inference" would be invented.

**Crate spec — `torsion-basin-cert`.** Composes `dna-snap` 0.1.0, `interval-core` 0.1.3,
`deterministic-transcendental` 0.1.2, `root-lattices` 0.1.3 (the CVP deviation template),
`rational-rotations` 0.1.2, `pythagorean-hodograph` 0.2.2, `clipspan` 0.1.1,
`pose-band-cert` 0.1.0, `constraint-vacuity-lint` 0.1.0 (the clash constraint must forbid
something), `honest-core` 0.1.2.

## 5. Gaps, synergies, conflicts

### 5.1 What the frontier has that we do not

- **An external kernel for numeric enclosures.** LeanCert and realfp can check a bound we assert.
  Our enclosures are self-witnessed.
- **Transparency logs with consistency proofs, signatures and interop.** RFC 6962/9162 Merkle logs,
  Ed25519 with strict verification, DSSE, in-toto predicates, RFC 8785 canonicalization — all in
  verify-receipts, with a sorry-free Lean model of the log rules.
- **Statement-level Comparator challenges shipped with proofs.** `openai/math` ships
  `lean/ComparatorChallenges/`; Rubinstein ran 11 of them.
- **Independent proof checkers and kernel replay.** `leanchecker`, `nanoda`, `con-ron`,
  `con-leche`, `lean4lean`, Lean's own kernel and its paranoid build — "6/6 combined kernels &
  10/10 external checkers passed" in one report.
- **Third-party verification pages as a genre.** Sutherland and Rubinstein both publish a
  timestamped check on their own hardware. We publish receipts; we do not yet publish a
  stranger's page about them.
- **Exact-arithmetic certificate checking for SDP and lattice claims** (Jaswal), with the trust
  boundary stated in the artifact description.
- **GPU-native differentiable forcefields at batch scale** (tmol).
- **Layer commitments enabling O(log L) bisection and O(1) single-layer dispute replay**
  (BitExact LLM).
- **Scale.** 764 manuscripts / 382 families; 18,108 modules / 3,580,522 lines; a 106,852,251,264
  parameter model split across three machines.

### 5.2 What we have that the frontier does not

- **A closed refusal vocabulary and a vacuity lint.** `honest-core` verdict classes plus
  `constraint-vacuity-lint` D1-D5. The frontier's artifacts are mostly a bare claim plus kernel
  acceptance.
- **Pre-registered kills that are never re-tuned, and negatives published as deliverables**
  (`polis-tick0`'s P2 failure at 0.349x against a 2x bar; the perspect probe's 10/10 slot-2
  negative).
- **The two-number law as a standing rule**, which is stricter than most of the sources scouted
  here (see 5.4).
- **Byte-exact replayable lives and device-anchored integer certificates** — `first-life` 0.1.1,
  `integer-island-cert` 0.1.0, `determinism-harness` 0.1.1 (180,000 replays 0 drift;
  30,000/30,000 payload mutations localized at the exact step).
- **Cross-substrate byte-exact identity with a mutation kill** — `polyglot-conformance` 0.1.1
  (1075 leaf + 5208 byte mutants, 0 survivors).
- **Exact-integer geometry organs that are zero-dependency and no_std at the leaves** —
  `interval-core`, `deterministic-transcendental`, `cyclotomic-exact`, `eisenstein`,
  `exact-units`.
- **Forensic inspection as a first-class organ** — `receipt-explorer` 0.1.0: the first differing
  receipt, 14 named fields, confirmed by a disjoint second mechanism.
- **Semantic receipt organs with no frontier analogue** — `origin-receipt`, `witness-receipt`,
  `relay-receipt`, `forget-cert`, `continuity-cert`, `policy-chain`, `budget-meter`,
  `memory-lattice`.

### 5.3 Synergies (concrete compositions)

| frontier artifact | our organ | what the composition yields |
|---|---|---|
| verify-receipts' Lean-proved Merkle consistency | `receipt-ledger` first-bad-record localization | a log that is both append-only-provable and divergence-exact (P4) |
| realfp / LeanCert "search untrusted, check proved" | `interval-core`, `deterministic-transcendental` | our enclosures checked by a kernel we do not own (P5) |
| `openai/math` Comparator challenges | `claim-surface`, `lean-trust-scan` | statement-level receipts with a refusal class (P1) |
| BitExact LLM layer commitments | `determinism-harness` Drift reports | layer- and token-localized divergence (P2) |
| Jaswal's "Lean assumes what the programs check" | `honest-core` claim classes | a typed trust-boundary receipt instead of a paragraph (P6) |
| tmol's differentiable Rosetta scoring | `dna-snap` basin certificates | the snap tested where it would actually be used (P8) |
| BEM's 0-ULP cross-language contract | `deterministic-transcendental`'s pinned-approximate path | a disjoint second implementation; disagreement is a measurement |
| Sutherland / Rubinstein verification pages | `receipt-explorer` | our own stranger-verification page, generated from receipts rather than prose |
| E8 KV-cache quantization | `root-lattices`, `fidelity-cert` | a real serving use for our lattice organ, with a measurable quality claim (P3) |

### 5.4 Conflicts, risks, and our own defects

1. **Our publications ledger violates the two-number law.** Measured this session on
   `docs/PUBLICATIONS.md`: the Summary table (lines 12-81) holds **70** crate rows, all distinct
   names; the file has **73** lines beginning with a table row (those 70, plus one stray
   `packaging-hygiene-lint` row at line 106 inside the notes, plus the two PyPI rows at lines
   122-123). The document's own counts disagree with each other and with the table: "43 Rust crates
   live, 2 Python packages live ... 45 artifacts total is the authoritative number" (Reconciliation
   note) versus "51 crates.io + 2 PyPI = 53" versus "Fleet now 53 crates.io + 2 PyPI = 55
   artifacts". The brief's "76 crates" matches none of them. At least seven published crates are
   named in the document but absent from the Summary table: `packaging-hygiene-lint` 0.1.3,
   `dianoia` 0.2.0, `dna-snap` 0.1.0, `first-life` 0.1.0/0.1.1, `integer-island-cert` 0.1.0,
   `mpc-certified` 0.1.1 — plus `dyadic-exact` 0.1.0 (crates.io, 2026-12-30, [search-extract]).
   Version drift inside the same file: the table prints `interval-core` 0.1.2, `fidelity-cert`
   0.1.1 and `polyglot-conformance` 0.1.0 while the changelog records 0.1.3, 0.1.2 and 0.1.1 as
   measured 2026-12-31. I did not query the crates.io API this session, so I assert only that the
   ledger cannot currently state its own denominator — not which number is true.
2. **Faithfulness is not ours to claim.** Any organ built under P1 must be a refusal organ, and the
   SCI result belongs in its README as the reason.
3. **Most of the frontier's headline numbers are vendor or self-published claims.** OpenAI's
   Navier-Stokes solution; OpenFold3's "bitwise reproduction"; tmol's 362-fold; BitExact LLM's
   137x-5,015x; tritify's 106-billion-parameter location independence; BEM's 0 ULP; DeepMind's
   speed-ups (not read by me). Several are single-author preprints or Zenodo deposits with no peer
   review. None is independently verified here.
4. **The frontier omits denominators too.** "~42% top-line results formalized"
   (`openai/math`, denominator undefined in the README); "80% of model-dataset-context settings"
   (E8 KV-cache, no denominator in the abstract). Our two-number law is stricter than the sources
   we are scouting.
5. **Our thesis was already narrowed once.** AF2 rigidifies bond lengths and angles, so the
   opportunity is torsion basins and soft links. P8 is ranked last for exactly that reason.
6. **Scale mismatch, stated with denominators.** Our measured anchors: one life (20 receipts,
   2445 bytes), one card (RTX 4050), one witness graph (K42, 428+433 edges). The frontier's:
   18,108 modules, 3,580,522 lines, 106,852,251,264 parameters. Counts across those denominators
   should not be compared.
7. **Toolchain churn.** Lean moved v4.36.0 (2026-11-16) to v4.37.x to v4.38.0-rc2 within weeks, and
   LeanCert tracks more than 25 toolchains. Any Lean-side crate we ship pins a toolchain and will
   drift; `lean-export-index` and `claim-surface` already carry version churn in our ledger.
8. **A negative is still the likely outcome for P8 and a real possibility for P3 and P7.** Each kill
   is written so that firing it produces a publishable artifact rather than a redesign.

## 6. What I could not verify

- `openai/NavierStokesAndEuler` and the 166-page PDF; whether the Lean statement matches the
  natural-language claim. I read the dispute, not the artifact.
- DeepMind's speed-up figures. "11.8x" and "290x" appeared only in search extracts; the blog slice I
  fetched contained the open-sourcing statement and "Our agent teams proved each result using
  Lean", not the numbers.
- LeanCert's soundness guard and any specific proof; `docs.leancert.io` was not fetched. realfp's
  per-feature soundness table beyond the README summary.
- verify-receipts' `lean/MerkleConsistency.lean`, its 80-vector corpus and its fuzz harness. The
  numbers in V3 are its own README's.
- BitExact LLM's code and measurements; tritify's code; BEM's benchmarks and its 0-ULP claim.
- What OpenFold3's "bitwise reproduction" means. AlphaFold 3's current weights terms (repo metadata
  reports Apache-2.0 for the repository).
- Jaswal's certificate format and the Lean package's assumption list beyond the Zenodo description;
  Stapleton's Zenodo record beyond its metadata (title, author, keywords, opening abstract) — I
  checked no proof in it.
- CGAL 6.2's changelog specifics (page fetched; changelog text came from a search extract); the
  content of IETF draft-stone-aivs-01 (datatracker page fetched, only navigation extracted);
  Traceseal's receipt spec; Agent Receipts; agent-witness.
- MAP's launch beyond search extracts. My fetch of the Tao post returned sidebar links rather than
  the body.
- Star counts, versions and dates for anything I did not read directly.
- **Our own crates against crates.io.** No registry query was made this session; estate numbers are
  quoted from `docs/PUBLICATIONS.md` (dated 2026-12-30/31) plus my own line and row counts.
- **No simulation was run.** Every kill in section 4 is proposed and unexecuted; no crate was
  built, published, or deleted.

## 7. Sources

Formal and interactive math, proof-carrying computation

- LeanCert — https://github.com/alerad/leancert · https://reservoir.lean-lang.org/@alerad/LeanCert ·
  https://raw.githubusercontent.com/alerad/leancert/main/README.md
- realfp — https://github.com/schlafly1/realfp ·
  https://raw.githubusercontent.com/schlafly1/realfp/main/README.md ·
  https://pypi.org/project/realfp/0.3.2/
- FloatLib — https://arxiv.org/abs/2609.19352
- Machine-Checked Triple Correctness of Scientific Simulations — https://arxiv.org/abs/2612.27284
- A Lean 4 Framework for the Radii Polynomial Method — https://arxiv.org/pdf/2610.02335v1
- openai/math — https://github.com/openai/math ·
  https://raw.githubusercontent.com/openai/math/main/README.md
- OpenAI, On the Navier-Stokes Millennium Prize Problem — https://openai.com/index/navier-stokes-solution/
- Bastounis, Hansen et al., Navier-Stokes lost in translation — https://arxiv.org/abs/2610.08144
- Gamburd, The Siren Call of Silicon Leviathan — https://arxiv.org/abs/2609.28591
- Sutherland, verification files for two Lean proofs (smooth 4D Poincare) —
  https://math.mit.edu/~drew/exotic4sphere/
- Rubinstein, OpenAI's proof of the strong BSD conjecture — https://math.uwaterloo.ca/~mrubinst/openai_bsd/
- DeepMind formal-quantum-computation —
  https://github.com/google-deepmind/formal-quantum-computation ·
  https://raw.githubusercontent.com/google-deepmind/formal-quantum-computation/main/README.md ·
  https://deepmind.google/blog/finding-faster-quantum-algorithms-with-agents-and-formal-verification/
- mathlib on Reservoir — https://reservoir.lean-lang.org/@leanprover-community/mathlib
- Lean 4 releases — https://lean-lang.org/doc/reference/latest/releases/
- michielkosters/lean — https://github.com/michielkosters/lean
- formal-mathfin — https://arxiv.org/html/2606.01356
- Lean-PEP — https://arxiv.org/abs/2611.17618
- Proof-Carrying Certificates for LLM Pipelines — https://arxiv.org/pdf/2605.16407v1
- Tao, What mathematicians should know about the Lean theorem prover (MAP announcement) —
  https://terrytao.wordpress.com/2026/10/09/what-mathematicians-should-know-about-the-lean-theorem-proverquestions-of-reliability-and-ai/

Verified and deterministic numerics

- BitExact LLM — https://arxiv.org/abs/2612.14014
- tritify — https://arxiv.org/abs/2611.13730
- BitExact-Math (BEM) — https://github.com/anilozdev/bem ·
  https://raw.githubusercontent.com/anilozdev/bem/main/README.md · https://crates.io/crates/bem-core
- EigenAI — https://arxiv.org/html/2602.00182
- hyperreal — https://lib.rs/crates/hyperreal
- g_math — https://crates.io/crates/g_math/0.6.8
- precise-numpy — https://pypi.org/project/precise-numpy/0.2.1/
- certified-binary-intervals — https://github.com/villagraciaa/CBI
- IntervalArithmetic.jl — https://juliapackages.com/p/intervalarithmetic
- VILIB++ — https://dl.acm.org/doi/10.1145/3832810.3832828
- On the Foundations of Trustworthy AI — https://arxiv.org/abs/2603.24904

Computational geometry, lattices, quasicrystals

- CGAL 6.2 — https://www.cgal.org/2026/06/11/cgal62/
- Jaswal, The sphere packing problem in dimension 4 — https://zenodo.org/records/25255649
- Jaswal, programs and data — https://zenodo.org/records/25319717
- Stapleton, Exact Zero-Float Sphere Packing and Kissing Numbers —
  https://zenodo.org/records/24965807
- E8 lattice key quantization for low-bit KV-cache — https://arxiv.org/abs/2610.15384
- E8-QAT — https://arxiv.org/pdf/2610.27699
- AccuSphGeom / regridding on the sphere — https://gmd.copernicus.org/articles/19/6545/2026/
- LEAP71 QuasiCrystals — https://github.com/leap71/LEAP71_QuasiCrystals ·
  https://raw.githubusercontent.com/leap71/LEAP71_QuasiCrystals/main/README.md
- cedra — https://github.com/cedrati/cedra
- QuasiCrystal.jl — https://github.com/sotashimozono/QuasiCrystal.jl
- Quasiperiodic-Tiles — https://github.com/AlanRodrigoMendozaSosa/Quasiperiodic-Tiles

Geometry-aware ML, structure, differentiable simulation

- OpenFold3-preview — https://github.com/aqlaboratory/openfold-3 ·
  https://raw.githubusercontent.com/aqlaboratory/openfold-3/main/README.md ·
  https://doi.org/10.5281/zenodo.17485509
- AlphaFold 3 — https://github.com/google-deepmind/alphafold3
- tmol — https://arxiv.org/abs/2611.21857
- Pose — https://www.biorxiv.org/content/10.64898/2026.10.19.760100v1.full
- Accelerating open-source biomolecular models — https://www.biorxiv.org/content/biorxiv/early/2026/12/20/2026.11.29.770035.source.xml
- DiffNeuSim — https://github.com/neumovelab/diffneusim · https://arxiv.org/html/2611.41579
- NablaEngine / NablaMimic — https://github.com/sailab-ai/NablaEngine ·
  https://arxiv.org/html/2610.41654v1
- BeamZ — https://doi.org/10.5281/zenodo.23085101
- Newton — https://github.com/newton-physics/newton

Receipt-chain and audit tooling

- verify-receipts v2 — https://github.com/antoine-olivier/verify-receipts ·
  https://raw.githubusercontent.com/antoine-olivier/verify-receipts/main/README.md
- Pramana — https://arxiv.org/abs/2605.20312
- IETF draft-stone-aivs-01 — https://datatracker.ietf.org/doc/draft-stone-aivs/
- OWASP AISVS C9.4 (agentledger draft reference) —
  https://github.com/OWASP/AISVS/blob/main/1.0/research/chapters/C09-Orchestration-and-Agents/C09-04-Agent-Identity-and-Audit.md
- Traceseal receipt spec — https://github.com/traceseal/traceseal-verify/blob/main/RECEIPT-SPEC.md
- Agent Receipts — https://github.com/agent-receipts
- agent-witness — https://github.com/devsoniclk/agent-witness

Our estate (read this session)

- `docs/PUBLICATIONS.md` — crate ledger, 2026-12-30/31
- `research/nightshift/THE-EXACT-SUBSTRATE-THESIS.md`
- `research/nightshift/FLAGSHIP-REPRODUCIBLE-CIVILIZATION.md`
- `research/nightshift/MILESTONE-REPOS-INDEX.md`
- `research/nightshift/ESTATE-SCOUT-SYNERGY-IDEATION.md`
- `research/nightshift/RESEARCH-FRONTIER-DEEP-SCOUT.md`
- `research/nightshift/PENROSE-LATTICE-CLIPPY-FIX.md`
- `research/nightshift/ALPHAFOLD-COMPUTE-GEOMETRY.md` (cited via the thesis for the AF2 rigidity quote)
