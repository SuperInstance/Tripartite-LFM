# ROADMAP-ROUNDS — long-running orchestration plan (2026-12-30, root = qwen4-max)

Companion to ORCHESTRATION.md (state) and MODEL-POLICY.md (routing). This file is the
forward plan: rounds of subagent spawns, the model for each, dependencies, pre-registered
kills, and acceptance. Read after ORCHESTRATION.md on any compaction. Everything here is
grounded in MEASURED behavior from this session's dispatches, not guesses.

## 0. Model inventory (config.yaml, read 2026-12-30) + measured routing

MiniMax subscription (provider/minimax), effort overrides SUPPORTED:
| model | ctx / out | effort options | measured role |
|---|---|---|---|
| MiniMax-M4 | 400k / 128k | low..max | big-think/vision/falsification. AUDIT-M4, SUBSTRATE-M4, blind lenses. Quota can die (10:26) and return (12:30). |
| MiniMax-M3.1-Flash | 512k / 128k | default..max | workhorse gates/batteries/large-corpus reads. LARGEST context. 9-item honest-core battery flawless; 4-crate README batch flawless. |
| DeepSeek-Flash (MiniMax-hosted) | 400k / 128k | default..max | UNTESTED this session. Third workhorse candidate; distinct from banned custom_provider:deepseek. Probe before relying. |

Alibaba (custom_provider:alibaba-cloud AND alibaba-cloud-2; default = alibaba-cloud-2/qwen4-max). effort overrides REJECTED — omit effort:
| model | measured role |
|---|---|
| qwen4-max | deep adversarial review/design. te-workspace REVIEW caught wire-contract misdescription; claim-binder caught VERIFY.md defect + 6 real re-derivations. Strongest "read everything, find the defect, minimal honest fix". |
| qwen4-35b-a3b | builder. P0.1/2/3, band-journal, ramsey stage1, q32 K3 all strong. THREE failure modes: identity overreach (clipspan f64), output_limit_exhausted on wide scope (camel-3d), mid-run truncation (q32 completion). |
| glm-5.4 / glm-5.3 | UNTESTED. ZHIPU family — candidate THIRD blind-pair seat (different family = different blind spots). Probe. |
| kimi-k3 / kimi-k2.7-code | UNTESTED. k2.7-code is code-specialized — candidate builder alternative. Probe. |
| deepseek-v4.1-flash-1017/1214 | flash fallback when MiniMax limited (policy). Via alibaba billing, NOT the banned prepaid pool. |
| deepseek-v4-pro / qwen3.8-max / qwen3.8-2.4t-a95b | reserve reasoners; user earlier rated deepseek-pro lower bang/buck. |
| qwen3-coder-flash | code-specialized flash — candidate for mechanical edits. Untested. |

BANNED / caveats: custom_provider:deepseek/* (prepaid 402, never dispatch). Alibaba input
moderation 400-false-positives on live-weights corpus content -> route those to MiniMax/grok.
Local ollama (thor/proart) = tiny models, not for this work. Multimodal (qwen-image/wan video/
audio) on alibaba = future creative lanes only, not math.

ROUTING MATRIX (default assignment per spawn type):
- vision / roadmap / novel-understanding / falsification -> M4 effort max (co-seat qwen4-max for blind pairs)
- deep adversarial review / design / audit -> qwen4-max (no effort)
- mechanical gates / batteries / republish / large-corpus reads -> M3.1-Flash effort high
- crate build / spike -> qwen4-35b-a3b (no effort), ONE stage per child, root diff review + Flash gate after
- wide research sweep / literature / external frontier -> grok desk (Ultra) + mandated subagent fan-out; one-shot for bounded sweeps
- long toolchain / CUDA ops -> qwen4-35b-a3b (P0.3 found nvcc 13.1.115, succeeded); Flash for pure-mechanical install steps
- high-stakes design -> BLIND PAIR across providers (M4 x qwen4-max); triangulate with glm-5.4/kimi-k3 once probed
- creative writing -> M4 or qwen4-max

## 1. Dispatch-shape law (each rule earned by a measured failure today)

1. ONE focused deliverable + gates per builder child. camel-3d died output_limit_exhausted
   because it asked for 4 distributions x 1e6 preds + baseline + tests + docs in one child.
   Split wide spikes into stages; stage N+1 dispatches only after stage N lands.
2. Root reviews identity-level diffs BEFORE publish. clipspan builder introduced an f64
   payload that would have amended the crate's no-floats identity; root reversed it to u64
   counts. Pre-state house identity constraints in every build prompt; diff-review after.
3. Every build child is followed by a Flash gate battery + root publish. Never publish a
   builder's tree directly (q32 completion truncated mid-run; root finished it from disk).
4. On child truncation/failure: verify disk state first, then finish the remainder yourself
   or re-dispatch a NARROWER child. Do not assume the reply == the work.
5. Omit effort for all custom_provider (alibaba) models; M4/Flash take effort.
6. Quota fallback chain: MiniMax 402/2056 -> alibaba qwen4-35b (builder) / deepseek-v4.1-flash-1017
   (flash). Alibaba moderation 400 -> MiniMax/grok. Never custom_provider:deepseek.
7. grok desks pause at per-command approvals: read each pending command (tmux capture-pane),
   approve per-instance with '2'+Enter, NEVER always-approve. Fan-out is mandated in the prompt.
8. git: NEVER `git add -A` in this shared repo (swept sibling worktrees + a 464MB dump; remote
   100MB limit rejected). Explicit paths; .gitignore refs/, audit-output/, .scratch/, corpus/clones/.
9. publish: publish_helper.sh (anchored excludes), move Cargo.toml.orig aside, repo snapshot
   from the PUBLISHED tarball, staged test COUNT == working COUNT, voice gate, MSRV 1.70 lock-aside.
10. Kills pre-registered, NEVER re-tuned after results; negatives are deliverables; blind lenses
    forbidden from reading each other; root synthesizes and quotes corrections, never averages.

## 2. ROUND A — in flight now + immediate re-dispatches

Running (2/4): ramsey-cert publish-gate battery (Flash), night-reverify float-accumulate class
scan (qwen4-35b). camel-3d FAILED (output_limit) -> re-dispatch narrowed stage 1.
Free slots (2): camel-3d stage1 (qwen4-35b), ns-rerun stage1 (qwen4-35b, bounded toolchain).
Grok desks mid-fan-out: RECHECK-MECHANISM (6 identities), ESTATE-AUDIT (per-family),
RERUN-ECOSYSTEM (shoal/bigospeedrun/KARP/Baez/MathAtlas/nsdev), band-algebra DESIGN-GROK.
Root now: this roadmap + MODEL-POLICY refresh; approve desk prompts; on returns -> Round B.

## 3. ROUND B — on returns (trigger -> spawn -> model -> acceptance)

- ramsey gate returns -> ROOT publishes ramsey-cert 0.1.0 (helper flow) -> spawn ramsey-cert
  STAGE 2 (qwen4-35b): distributed search-tree journal replay/merge across 2 nodes, different
  merge orders, bit-identical frontier (the FAMILIES ACI kill). Accept: 0 divergence or KILL.
- night-reverify returns -> triage UNSOUND-LIKELY hits -> per-crate FIX lanes (root patch like
  root-lattices + Flash gate) OR publish the loud-zero SCAN as a VERIFY addendum. Model: root
  patches, Flash gates. Accept: every hit classified SOUND/UNSOUND/BORDERLINE with repro.
- camel-3d stage1 returns -> if agreement+overflow census clean, spawn stage2 BENCH (qwen4-35b):
  1e6 preds x 4 distributions, ns/op, kill eval vs declared baseline. CGAL real leg: probe
  `pip install cgal` (no sudo) — if absent keep [design-baseline] disclosure, CGAL rerun OPEN.
- ns-rerun stage1 returns -> NSRERUN.md evidence. If build OK -> spawn Comparator run (qwen4-35b);
  if build FAILS -> the failure report IS the artifact (most newsworthy). Either way -> spawn
  ns-claim-schema design (qwen4-max): forced-vs-unforced HARD field + verdict-log/MAV2 schema.
- grok RECHECK-MECHANISM lands -> root integrates divergences into ns-rerun priority; a recomputed
  divergence is the highest-value outcome (do not smooth).
- grok ESTATE-AUDIT lands -> root queues remediation for the 3 most overstated sibling claims
  (coordination notes to sibling lanes, not our publishes).
- grok RERUN-ECOSYSTEM lands -> root answers the hard question (has ANY independent group
  machine-checked a load-bearing lemma? yes/no + evidence) into SYNTHESIS-CLAY update.
- grok DESIGN-GROK (band-algebra) lands -> spawn M4 BLIND LENS on band-algebra (effort max,
  forbidden from reading DESIGN-GROK) -> root fuses -> band-algebra crate build (Round C).

## 4. ROUND C — unification builds (the substrate program)

Order matters (dependencies from SUBSTRATE-M4 + claim-binder DESIGN):
1. honest-core 0.2.0 motion-refusal bundle (HELD): M4 design review of refusal vocabulary across
   motion crates (effort max) -> qwen4-35b implementation -> Flash gate -> ROOT publish. This
   UNBLOCKS claim-binder U3 and the vacuity-remediation stamps (one vocabulary, not three).
2. band-algebra crate (after DESIGN-GROK + M4 blind lens fused): qwen4-35b build (partial order,
   homomorphisms between the 4 band domains, minimum law set) -> Flash gate -> publish. Kill:
   would-have-caught root-lattices-class defect test must pass.
3. claim-binder crate promotion (gated on band-algebra U1 + honest-core 0.2 U3): qwen4-max design
   refinement -> qwen4-35b build -> Flash gate -> publish. The claim->support edge with first-class
   Unsupported; six re-derivations already proven in the prototype.
4. udg-verifier 0.1.2 (G439/G440 + 2081/2086-edge reductions): qwen4-35b build with PRIMARY-fetch
   discipline (the 2,099-vs-2,106 lesson: re-fetch de Neve/Wicoff primaries before any number) ->
   Flash gate -> publish. Accept: byte-exact reproduction of the CURRENT record, MAV2 receipts.
5. engine-drift stage 2 (15/22 joint bridge, Godot leg): qwen4-35b (Bevy experience from stage1).

## 5. ROUND D — frontier expansion (after C lands)

- ns-cert-export schema (after ns-rerun evidence): qwen4-max design; first-mover artifact for the
  blowup-certificate genre Buckmaster/November claimants do NOT ship.
- covering-budget / snap-survival paper (FUSE rank4): M4 x qwen4-max BLIND PAIR -> empirical-first;
  demote to numerical curve if no closed form (pre-registered).
- PN/PH restricted surface kernel (FUSE rank3): qwen4-max design (literature-heavy, Krasauskas-
  Peternell) -> qwen4-35b build. Kill: any of 5 non-PN controls accepted, or >30% of 20 real parts
  outside PN/PH-sweep/quadric vocabulary.
- Collatz / sheaf-TDA lanes (FAMILIES order 4,5): M4 vision ideation ONLY after math-family order
  respected; no artifact yet, do not dress up.
- public-surface / distribution: composition demos (weight-audit-kit pattern) — Flash scripts;
  the ~800-crate/zero-download finding says discovery is the bottleneck, not more leaf names.
- meta-compounding crates (evidence-graph, kill-library, transfer-engine): after claim-binder +
  band-algebra land; kill-library already has entries (fleet-evidence zero-absorption, root-lattices
  float-sum, lens-statistic-true-but-regime-wrong).
- MODEL PROBES (cheap, parallel, one-shot): glm-5.4, kimi-k3, MiniMax DeepSeek-Flash on a small
  bounded task each -> measure quality/latency/failure -> promote into blind-pair triangulation or
  builder rotation if they earn it. Record in MODEL-POLICY evidence section.

## 6. Long-running orchestration law

- 4-slot child cap; queue via plan_runner; dispatch on return; never idle a slot when queue non-empty.
- Each turn: (1) read ORCHESTRATION + this file if compacted, (2) task_query running, (3) sweep grok
  panes + approve per-instance, (4) read returned deliverables from DISK (not just replies), (5) root
  synthesis/decisions, (6) dispatch free slots per Round order, (7) commit+push state.
- Compaction resilience: ORCHESTRATION.md (state) + ROADMAP-ROUNDS.md (plan) + per-program SYNTHESIS
  files + docs/PUBLICATIONS.md (ledger) + git log = full restore. Re-verify transient state with tools.
- Publish gate is ROOT-ONLY and independent of the builder: helper staging, metadata, voice, MSRV,
  tarball test-count, repo-from-tarball, CI green. Builder never publishes.
- Evidence labels everywhere; kills never re-tuned; negatives shipped same font; blind lenses never
  read each other; root quotes corrections, never averages.
- Quota watch each dispatch; fallback chain in §1.6. Grok babysitting each turn.
- Thor-agent owns Tripartite-LFM-repo + UNO Q/M33 board lanes (HANDOFF-THOR.md); this session =
  mathematics + tools. M33 silicon leg stays [unverified] until thor returns RESULTS-EXPECTED.

## 7. Spawn-card template (use for every future dispatch)

{ program, stage, model+effort, ONE deliverable, inputs-to-read (paths), house-identity constraints,
  pre-registered kill (verbatim, never re-tune), acceptance gates, dependencies (what must land first),
  output dir (under .research-cache or breakthroughs/rnd), publish=false, root-review-after }
