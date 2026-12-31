# quilt-full-stack-demo

> The **canonical hello-world** for the SuperInstance stack.

One file — `examples/full-stack.py` — runs the whole fleet end-to-end:

```
FLUX VM     (cell + engine + compartments + witness chain)
   +
Conservation policy  (double-entry bookkeeping)
   +
LLM substrate  (Z.AI glm-5.3-flash as a callable tile)
   +
PLATO tile   (validate + score through 6 gates + 7 signals)
   +
Polyformality  (FNV-1a 64 canary against the fleet target)
```

## Run

```bash
export ZAI_TOKEN=...
python3 examples/full-stack.py
```

That prints a numbered trace (canary → FLUX VM → conservation → LLM →
PLATO → read-back → balance) and writes the full event log to
`/workspace/research/full-stack-trace.json`.

You should see something like:

```
══════════════════════════════════════════════════════════════════
  SuperInstance FULL-STACK HELLO WORLD
══════════════════════════════════════════════════════════════════
…
▶ STAGE 01  00-canary: fnv1a-64('café Δ 日本語')
  our_canary        : 0x24a555471370b18d
  fleet_target      : 0x24a555471370b18d
  matches           : True
…
▶ STAGE 05  04-flow: Energy flow ran through the FLUX VM
  response : A cell is the basic structural and functional unit of all living organisms.
…
▶ STAGE 09  07-balance: Conservation balance
  src_total : 2.0
  dst_total : 2.0
  conserved : True
```

## What the demo proves

This single file proves the **whole stack composes**:

| Piece | Module | Source repo |
|-------|--------|--------------|
| FLUX VM | `cell.Cell` | `SuperInstance/quilt-cell-harness` |
| Conservation | `ConservationPolicy` (in this file) | first-principles |
| LLM substrate | `zai_substrate` (in this file) | wraps `api.z.ai` |
| PLATO tile | `pipeline.validate_tile`, `score_tile` | `SuperInstance/mavis-tile-pipeline` |
| Polyformality | `fnv1a_64` | 7-port polyformalism fleet |

If `examples/full-stack.py` runs to completion and the conservation
balance is `True`, the whole stack is alive.

## Why this exists

The fleet has 100+ repos. Each one is correct in isolation. None of
them demonstrate the *whole* stack in one runnable file.

Before this file, "what does SuperInstance do?" required 30 minutes
of reading READMEs. After this file, it requires 30 seconds — and
a single `python3` command.

This is the canonical demonstration. If you read one file in
SuperInstance, read this one.

## Files

- `examples/full-stack.py` — the one-file demo
- `README.md` — this file

## Gotchas

- Requires `ZAI_TOKEN` in env (else falls back to stub).
- Writes to `/workspace/research/full-stack-trace.json`.
- Imports modules from across the fleet (5 different repos).
- The host paths (`/workspace/repos/quilt-cell-harness`, etc.) are
  configurable — change them if your layout differs.
