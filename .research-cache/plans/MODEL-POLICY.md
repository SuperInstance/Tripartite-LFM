# MODEL POLICY — subagent model selection

## CURRENT (2026-12-30 evening, user directive — supersedes earlier sections)

**MiniMax tokens are the subagent pool again** ("use minimax tokens with subagents until we
usage limit again"). Alibaba free quota = fallback when MiniMax returns 402/2056 limits.

- **Workhorse (builder/verifier lanes):** `minimax/MiniMax-M3.1-Flash`, `effort: "high"`.
- **Big-think / novel-understanding:** `minimax/MiniMax-M4`, `effort: "high"`.
- **On MiniMax limit error (2056/402 immediate child failure):** fall back to
  `custom_provider:alibaba-cloud/qwen4-35b-a3b` (no effort param) or
  `custom_provider:alibaba-cloud/deepseek-v4.1-flash-1017/-1214` for flash lanes.
- **Alibaba caveat (measured 2026-12-30):** alibaba input moderation 400-false-positives on the
  live-weights corpus reads (wlt-02, wlt-02b killed). For weightloom-content tasks use MiniMax.
- **`custom_provider:deepseek/*`: do NOT dispatch** — prepaid exhausted (402).
- Inherited session model = last resort.

## How to call

`task({ description, prompt, agent_name, model: "minimax/MiniMax-M3.1-Flash", effort: "high" })`


## How to call

`task({ description, prompt, agent_name, model: "custom_provider:alibaba-cloud/qwen4-35b-a3b" })`

Flash variant: `model: "custom_provider:alibaba-cloud/deepseek-v4.1-flash-1017"`

Do not pass `effort` for custom_provider models (only MiniMax overrides require it).

## Evidence

- config.yaml `defaultModel: custom_provider:alibaba-cloud/qwen3.8-2.4t-a95b`;
  provider `alibaba-cloud` -> dashscope-intl.aliyuncs.com compatible-mode; model
  list confirmed to contain qwen4-35b-a3b, deepseek-v4.1-flash-1017,
  deepseek-v4.1-flash-1214, qwen4-max, glm-5.4 (last two not yet user-blessed).
- Failed dispatches 2026-12-29: "BYOK provider custom_provider:deepseek upstream
  error: 402 Insufficient Balance" (bg_c8f24c3a cam-03, bg_d68be68e bl-04,
  bg_7276ac9a ofix-r4).

## History (set 2026-12-30T05:25Z by user; now limited by quota)

User decisions:
- **MiniMax-M3.1-Flash** = workhorse for subagents; **effort: high**.
- **MiniMax-M4** = big-think / novel-understanding problems; **effort: high**; use more for big thinking
  after the current rounds (user: DeepSeek-pro is less bang for the buck).
- **DeepSeek-pro** — use less; keep for cheap API callers/planners when needed.
- inherited session model — fallback "found working well".

`task({ description, prompt, agent_name, model: "minimax/MiniMax-M3.1-Flash", effort: "high" })`
`task({ ..., model: "minimax/MiniMax-M4", effort: "high" })`

The task tool REQUIRES an explicit `effort` for a MiniMax model override
(default|low|medium|high|xhigh|max). Both were set to **high** via the 2026-12-30
questionnaire (`ask_fcf0510aff288e06a2d5b3da`).

## When to use which
- Routine build / reproduce / triage / fix lanes → alibaba qwen4-35b-a3b (formerly M3.1-Flash).
- Planning / synoptic ideation / novel-understanding tasks → alibaba qwen4-35b-a3b first;
  escalate to MiniMax-M4 only after quota reset and only if quality insufficient.
- DeepSeek-v4-pro via `llm_direct.py --provider deepseek`: BLOCKED (prepaid exhausted).
- Always keep the existing default/inherited model as fallback when a call errors.

## Quota event 2026-12-30 ~19:26 UTC: MiniMax Token Plan limit reached mid-flight (4 lanes killed: wlt-12, L5, pub-tca, PF-L; all resumed on alibaba or completed at root). Standing routing until reset notice: all dispatches -> custom_provider:alibaba-cloud (qwen4-max for heavy ideation/math, qwen4-35b-a3b for routine builds); grok tmux desks (grok/grok2) unaffected and carry the wide-ideation load meanwhile. PF-L M4 lane results were lost in-flight; PLAN.md survived.

## Quota note 2026-12-30 ~10:26: MiniMax Token Plan limit hit (4 lanes killed mid-flight, all recovered via alibaba/grok/root). When M4 quota returns: M4 takes the CLAY-NS second-deep-thinker seat alongside qwen4-max per user standing order.

## ROOT REFRESH (2026-12-30 16:3x AKST, qwen4-max seat) — supersedes routing above; full plan in research/nightshift/ROADMAP-ROUNDS.md

User set root model to qwen4-max (defaultModel now custom_provider:alibaba-cloud-2/qwen4-max) for
big/wide thinking + roadmap authorship. Two alibaba provider entries exist (alibaba-cloud, alibaba-cloud-2);
both expose qwen4-max / qwen4-35b-a3b / glm-5.4 / kimi-k3 / deepseek-v4.1-flash-1017,1214.

MEASURED routing (this session's dispatches, not guesses):
- M4 effort max = vision/falsification (AUDIT-M4, SUBSTRATE-M4, blind lenses). Quota can die/return.
- M3.1-Flash effort high = gates/batteries/large-corpus (512k ctx, LARGEST; 9-item battery + 4-crate README batch flawless).
- qwen4-max (NO effort) = deep adversarial review/design (te-review caught wire misdescription; claim-binder caught VERIFY.md defect).
- qwen4-35b-a3b (NO effort) = builder, ONE stage per child. Failure modes measured: identity overreach (clipspan f64 -> root reversed), output_limit_exhausted on wide scope (camel-3d), mid-run truncation (q32 completion -> root finished from disk).
- grok Ultra desks = wide research sweeps, mandated subagent fan-out, per-instance approval babysitting.

DISPATCH-SHAPE LAW: one focused deliverable+gates per builder child; root diff-reviews identity before publish; Flash gate after every build; on truncation verify disk then finish/re-dispatch narrower; omit effort for alibaba; never git add -A; publish_helper + Cargo.toml.orig aside + repo-from-tarball.

FALLBACK: MiniMax 402/2056 -> alibaba qwen4-35b (builder) / deepseek-v4.1-flash-1017 (flash). Alibaba moderation 400 on live-weights -> MiniMax/grok. NEVER custom_provider:deepseek (prepaid 402).

MODEL PROBES (queued, cheap one-shots, measure before promoting): glm-5.4 (ZHIPU family, third blind-pair seat), kimi-k3 / kimi-k2.7-code (code-specialized builder alt), MiniMax-hosted DeepSeek-Flash (third workhorse, distinct from banned prepaid pool), qwen3-coder-flash (mechanical edits). Each on a small bounded task -> quality/latency/failure -> promote into triangulation/rotation only if earned.
