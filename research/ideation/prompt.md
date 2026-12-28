# Tripartite-LFM — what would make this genuinely new?

You are helping design a system that does not exist yet. Be concrete, be willing to be wrong, and
prioritize what would be genuinely new over what is merely plausible. Prefer three deep ideas to ten
shallow ones.

## The idea

A single native neural model that contains three "minds" inside one forward pass:

1. **HARDWARE-CENTRIC** — grows knowledge of the instance it resides on (a Jetson AGX Thor, a cloud
   server, an edge device, a workstation partition) and learns which hardware routes produce what is
   wanted most effectively and efficiently.
2. **APPLICATION-CENTRIC** — the reason for its loop: the application's purpose and goal. The code's
   logic gets more effective at doing its job.
3. **USER-CENTRIC** — who it is presenting to: a human or another agent. Output becomes custom-fit.
   If the consumer is an agent, emit exactly what it needs. If a human with a preferred manner of
   speaking, the first attempt gets better.

These are mnemonics for hardware / application / user. They are not three separate models and not
three prompts: they are three branches inside one model with a shared synthesizer, compiled from an
external orchestration harness that today runs as three LLM agents plus a weighted-consensus engine
(weights 0.25 / 0.45 / 0.30, threshold 0.85, hard veto).

## What is already measured (treat as established)

- Backbone: LFM3-style tri-hybrid, 24 layers = 13 gated short convolutions (k=7) + 5 sliding-window
  attention (window 256) + 6 global GQA anchors. Global attention share ~25%, because recall — not
  perplexity — determines the optimal mix.
- Router: entropic optimal transport whose column marginals are pinned to the doctrine weights, per
  domain. No auxiliary load-balance loss.
- Synthesizer: sheaf diffusion X' = sigma((I - tL) X W) over four stalks.
- Trust head: 60 exact directions plus "none" in 6 bits (Pythagorean triples, exact integer
  arithmetic); closure verified externally by a four-counter tracker.
- Exit gate: failure prediction AND a certified numeric error bound — never a calibrated confidence
  alone.
- Hardware: Jetson AGX Thor, sm_110a, 128 GB LPDDR5X at 273 GB/s, NVFP4 dense 1035 TFLOPS.
  **Precision is not a lever:** 0 of 27 within-size pairs showed an accuracy change, and 4-bit ran
  1.3-1.5x SLOWER than 16-bit for small models because the decision path is not matmul-bound.
  Decode is bandwidth-bound: ~60 tok/s with 8B resident.
- **Experts are substitutable, not specialized:** quantization changes 0.53 of 8 selected experts
  per token, yet replaying exactly those routes at full precision reproduces only 2.7% of the
  quality loss.
- The training corpus is tiny: ~70,000 interaction records and 61,168 knowledge tiles. The router
  must be trained unsupervised; the expert bodies must stay frozen or LoRA-only.
- Veto is a hard boolean in every existing implementation, and "consensus not reached" still ships
  the strongest branch's output.

## What we want from you

1. **What would make this genuinely new** — not a better mixture-of-experts, not a better agent
   framework, but something that could not exist before these three minds share one forward pass?
   Name the capability, and say what it lets someone do that they cannot do today.
2. **What does each mind actually LEARN**, concretely? What is the training signal, what state does
   it accumulate, and how does it improve over time? If the answer is "nothing measurable", say so.
3. **What real-world situations break this?** Consider: the instance changes under it (thermal
   throttling, a partition resized, a network dropping); the purpose changes mid-loop; the audience
   turns out to be a different agent than assumed; an adversarial user; a long-running deployment
   that must not regress.
4. **What must stay outside the weights, and why?**
5. **The strongest objection to the whole idea.** Do not soften it.

Where you propose a mechanism, give its shape: what is the input, what is the output, what is the
loss or the invariant. Be specific enough that an engineer could build it.
