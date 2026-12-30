# Live weights: the tooling class, and our clean-room position

Dated 2026-12-30. Evidence labels: [proved] = read from the source named; [measured] = checked
via GitHub API on 2026-12-30; [design] = our thesis, not the tool's claim; [unverified] = hearsay
or vendor claim we have not tested.

## What shipped [measured]

[Aero-by-AI/live-weights](https://github.com/Aero-by-AI/live-weights) — Python, **AGPL-3.0**,
created 2026-12-21, 283 stars within nine days. Description: "Edit the weights of a running local
LLM (GGUF, llama.cpp or Gufo): live weight editor, debugger and interpretability tools. No
retraining, no reload."

Core mechanics as documented [proved, README]: the model stays loaded; edits write into the
running process's tensor memory; each write is stored in the tensor's own quantization format
(Q4_K/Q5_1/Q8_0...) with the fidelity gap displayed; "Export to the GGUF" writes only the edited
tensors; restore re-reads from the file on disk; a timeline records every write; a validation
stage (effect test, edit strength, held-out questions) gates whether an edit is kept; one README
section is titled "the model edited itself". It runs a 35B MoE (Qwen4-35B-A3B) on one AMD
machine. The server runs as root and writes another process's memory — their own WARNING.

Sibling repos from the same account [measured]: `demiurge` (C++ MCP: an agent opening another
AI), `qwen4-reversed` (full transparent reverse-engineering of the model, first token to last
logit), `pulse-core` (a small C-like language for synthetic circuits inside a model),
`gguf-diff` (tensor-by-tensor compare), `weight-edits` (ROME/MEMIT in numpy), `eval-mutation`
(tensors damaged one at a time as eval mutation testing), `model-debugger` (breakpoints at
layers), `partial-load`, `moe-scanner`, `weights-mcp`, `gufo` (their inference engine), `heretic`.

## Why this is a spreadsheet moment, not a toy [design]

A spreadsheet moment = the artifact becomes directly manipulable, dependency-aware, and
recalculated deterministically. Live weight editing supplies direct manipulation of model
state. What is missing from the current tooling is the rest of the spreadsheet:

1. **Merge semantics.** Two live edits to the same tensor region have no textual git merge and
   none offered. Order-independent convergence is exactly join-semilattice territory — our
   `bare-lattice` / `csfl-sync` machinery is the shape of a fix. [design]
2. **Provenance as first-class data.** A timeline of writes is not an audit: no verdicts, no
   coverage records, no claim surfaces. Our `verdict-log` / `claim-surface` schemas map directly.
   [design]
3. **Constraint checking before commit.** Edits are validated by re-asking questions (empirical)
   — nothing checks admissible-delta constraints structurally. That is `constraint-theory-core`
   territory, and the weight/constraint duality is the research seam. [design]
4. **Exactness certificates.** Quantization fidelity is displayed as a distance, not enclosed as
   an interval with a containment guarantee. `interval-core` (in build) +
   `deterministic-transcendental` give the certificate story. [design]

## Our position

- **Clean-room only.** AGPL-3.0 means we read to understand, we never copy into MIT/Apache
  crates. GGUF is a public format spec; re-implementing structural tooling over it is fine.
- **Authority through artifacts, not posts.** Working records: `.research-cache/weightloom/`
  (STRATEGY.md, RE-LIVE-WEIGHTS.md, CRATE-MAP.md as they land). Crate candidates are gated by
  the standing publish discipline: falsifiable MVP, zero-dep default, outside-builder loop.
- **Honest status.** We have not reproduced their live-editing mechanism (no root process
  attached to our own models yet); their performance and self-edit claims are vendor claims
  [unverified]. Nine days old, experimental badge in their own README.

## RE pass landed (2026-12-30, same day) [proved via cached sources]

Mechanism, verified from their `docs/internals.md` + `lwkit/engines.py`: attach **from outside** a
running engine process — locate the engine, read its GGUF header, match tensor regions against
`/proc/PID/maps` block starts, then write via `/proc/PID/mem` after decode -> edit -> re-encode in
the tensor's own quantization format. Undo = copy original bytes back (the GGUF file is the
source of truth; there is no replay route across engine versions).

What is genuinely theirs: the whole "debugger for a live model" UX + a quant-native write path +
an agent-facing MCP surface, shipped as 17 small composable repos in 9 days.

What is missing (our seams, all sourced in the working cache `weightloom/RE-LIVE-WEIGHTS.md` §4):
concurrent-edit merge semantics (undefined), formal write provenance (journal exists, verdicts
don't), constraint checks before commit (validation is post-hoc re-asking), quantization
*enclosure* certificates (display of a gap, not a bound), cross-engine deterministic replay.

Crate shortlist (10, clean-room): gguf-mmap (already live on crates.io — our beachhead),
**tensor-region-merge**, **weight-journal**, verdict-weight, admissible-delta, fidelity-cert,
align-safe-io, weight-lattice, determinism-harness, weights-explainer.

Caveats [design]: the corpus is one author (17 repos, sample of one); demand is unproven for most
candidates; their `live_weights.py` was not read, so some persistence/firewall claims rest on
docs alone.
