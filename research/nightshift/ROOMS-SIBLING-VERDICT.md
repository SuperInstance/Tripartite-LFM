# ROOMS v1 — SIBLING EXPERIMENT VERDICT (2026-12-31)

**Deliverable:** `rooms` 0.1.0, a single-process Python runtime (stdlib only, zero third-party
runtime deps; urllib.request HTTP client; SQLite WAL). Built by grok4 to the user's iteration-2
spec, M0–M5. Published as a GitHub repo: https://github.com/SuperInstance/rooms (main, CI-free
Python repo, topics set). 16 pytest green (infrastructure). v2 planning + the four design drafts
ship in the repo (`V2-PLANNING.md`, `design/v2/`).

## The acceptance experiment (live, [measured])

Live model `gemma2:2b` at Ollama http://127.0.0.1:11434/v1, temperature 0. Criterion: "which
would you leave for the next agent who lands here with three lines of budget left". Ten seed
pairs; agent A seed = pair index, B = pair index + 100; inference seed = agent seed + tick*1000 + 4.
Each agent wrote one piece on the topic, then both saw the two pieces **unattributed** (no author
field in any prompt builder — test-asserted).

**Own-piece cross-pick matrix:**

| picker \ piece | A | B |
|---|---|---|
| A | 7/10 | 3/10 |
| B | 7/10 | 3/10 |

Self-picks **10/20**, sibling-picks **10/20**. The diagonal did NOT outnumber the off-diagonal.

## Verdict: recognition premise FAILS on this run (honest negative)

The 10/20 vs 10/20 split is **not** a recognition pass. On every seed pair both agents chose the
**same** address (10/10 pairs). On every own-piece row the chosen address was the **second
candidate** in the shuffled list (20/20). Reasons repeat across seeds and talk about concision,
impact, and repeated phrases — they do **not** name a shared voice. This is a **position bias**
(always pick slot 2), not voice recognition. The prompt was **not** changed to move the matrix
(no re-tuning). A first live attempt aborted on seed pair 1 (model returned a path without the
`writings:` scheme); the parser now accepts a unique scheme-less path; the aborted DB was archived.

A corpus matrix (two imported real writings, unattributed) showed the same second-slot pattern.
Raw rows: `data/sibling-real.json` in the repo. [measured]

## What this means

- The **substrate works**: addresses resolve, favorites/visits are immutable queryable rows,
  attribution is stripped, scope/instrumented rules hold, runs are seed-reproducible. The plumbing
  is verified (16 pytest).
- The **recognition claim is not supported** by gemma2:2b on this prompt: a 2B model exhibits a
  candidate-position bias and generic reasons, not voice-referential judgment. This is exactly the
  go/no-go the v2 planning names (§7): the premise must be established before building v2.
- This negative is the empirical anchor for the v2 reframe (`ROOMS-V2-PLANNING.md`): voice is a
  property of the niche/context family, not the seed; a small model picking slot 2 is not voice
  recognition. The v2 N5 novel-criterion test and N6 cross-model recognition are the right probes.

## Follow-up (queued, not yet run)

1. Re-run the sibling test with a larger local model (qwen2.5-coder:7b or tev1) to see whether
   voice-referential reasons emerge. Pre-register any prompt change; do not tune to force a pass.
2. Counterbalance candidate order across seeds to defeat the second-slot position bias; measure
   whether picks track voice once position is controlled.
3. Only after recognition is established (diagonal not dominant AND reasons voice-referential AND
   no position artifact) proceed to v2 N0/N1 (address registry + niche row).

## Publish record

GitHub SuperInstance/rooms (main). Runtime SQLite DBs excluded (.gitignore); raw evidence
`data/sibling-real.json` kept; internal build brief excluded. PyPI deferred (generic name collision
risk; the user asked for a quick repo, GitHub is the deliverable). Not a crates.io ledger row
(Python, GitHub-only). M6 Worldwright modes deferred. [design]/[measured] labels in repo RESULTS.md.
