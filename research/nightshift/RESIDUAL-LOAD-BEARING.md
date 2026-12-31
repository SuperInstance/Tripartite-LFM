# Residual load-bearing — balance and doubt versus the raw decision

**Date:** 2026-12-31. **Lane:** residual-balance. **Status:** frozen
battery, run once. A negative is a deliverable.

Labels: `[measured]` a count or hash from this desk; `[design]` frozen
before the run; `[inferred]` reasoned from those counts. Two-number
law: every rate prints its denominator, and every exclusion prints
beside the scheduled count. No sentence here is a consciousness claim.
"Life" is one integer training run of a published dianoia world.

## 0. Verdict

**The residual is not load-bearing on this battery.** `[measured]`

The two-number object can change the outcome versus the raw decision.
On the best life, sequence seed 3, it does so on **25/2560** scored
steps. The frozen bar for a non-trivial fraction is **1/20**.
**25/2560 < 1/20**. K-L3 fires. No life in the battery of 16 reaches
the bar.

The split the previous bandit life lacked is real on some lives.
Grid-tie differs from raw-tie on **25/2560** steps of sequence seed 3,
and on **0/1280** steps of every bandit seed from 1 through 8. Abstain
on a split step refuses a unique raw winner. That refusal is measured.
It is below the bar that was frozen before the run.

The mind's action was not changed. The outcome that changed is the
decision receipt: raw scores name a winner, and the residual Abstains.

## 1. What was thin

RESIDUAL-BALANCE-DOUBT replayed the first-life bandit, seed 1. Residual
chain 56320 bytes, sha256
`bc9dea201bb9ace99bf3bf95b46748320bf86c5ac8acb58c17a66da9475bd8b1`.
Abstain **2/1280**. Grid-tie equalled raw-tie on **1280/1280**. K-R3 as
frozen could not fire, because within-cell slack leaves every grid
point unchanged. Unknown **1/1280**, contested **1/1280**.
`[measured]` that note.

This battery keeps the same residual object and asks whether that
object changes the raw decision.

## 2. The regime

The residual is unchanged. `[design]`

- `balance`: grid margin of the unique leader, in units of 16. Zero
  when the grid leader is not unique.
- `doubt`: other legal actions sharing the best grid score. Zero when
  the grid leader is unique.
- `Attract` when balance exceeds doubt and the grid leader is unique.
- `Abstain` when doubt is at least balance and at least two legal
  actions exist.

Raw decision: the unique maximum raw score. A raw tie is raw-open.
Residual decision: the unique grid leader on Attract, and open on
Abstain. The outcome changes when those two decisions differ.

A raw tie implies a grid tie, because `quantize` is a function of the
score. The outcome-change steps are the steps where the grid ties and
the raw scores do not. On those steps the raw decision names a winner
and the residual Abstains. Within-cell completion can raise the lower
rival to the top of that shared cell and tie or pass the raw winner.
That completion still cannot move a grid point. `[inferred]` from
`SCORE_QUANTUM` 16 and `div_euclid`.

The published policy still chooses by grid argmax and SplitMix64. The
sidecar does not withhold the action and does not change the training
trajectory.

Battery, frozen before the run: bandit seeds 1–8, sequence seeds 1–4,
grid seeds 1–4. Mind seed equals world seed. 20 sessions. Scheduled
lives **16**. Chess excluded: this build does not enable the chess
feature. Excluded **1** world beside the scheduled worlds. `[design]`

## 3. Pre-registration

- First freeze sha256
  `5bd760ccdcc41d1cf97c90ec55d7ea2b2b4675a958919a943437935a0d8fe21f`,
  hashed at 2026-12-31T12:20:14Z.
- Amended freeze sha256
  `c2ef0460bc56f658348f3367c32f0d121b6e177f3127abcd1fccbf9afc1eba3f`,
  hashed at 2026-12-31T12:21:03Z. The amendment replaced a K-L5 arm
  that could not score the outcome-change label. It landed before any
  life run.
- The first life process started at 2026-12-31T12:21:18Z.
- The kill text was not edited after the run.

Non-trivial means at least **1/20** of scored steps. A fraction above
0 and below 1/20 is thin. Thin is not load-bearing. `[design]`

## 4. Measured fractions

Each life replayed in two processes. Chain mismatches **0/16**.
`[measured]`

| life | change / scored | split / scored | Abstain | Attract | Ground | chain bytes | chain sha256 |
|---|---|---|---|---|---|---|---|
| bandit 1 | 0/1280 | 0/1280 | 2/1280 | 1278/1280 | 0/1280 | 61440 | `3b3c05a98ff0f8a4a0424fe792c820c68c83f4c00c8689b378716558ad911664` |
| bandit 2 | 0/1280 | 0/1280 | 4/1280 | 1276/1280 | 0/1280 | 61440 | `371a17700b2391a7718c949159bd30c528febdafa3ffd24824343d6ecbf95fed` |
| bandit 3 | 0/1280 | 0/1280 | 2/1280 | 1278/1280 | 0/1280 | 61440 | `7d2283c65db13df38a26745d9aa441c8cf084385e018ff0f6cf18d83d92cf44c` |
| bandit 4 | 0/1280 | 0/1280 | 9/1280 | 1271/1280 | 0/1280 | 61440 | `e73e0af4f106ffbc81e91697ddda80fef2993b0cb662d6515e6e07f4bfdc3760` |
| bandit 5 | 0/1280 | 0/1280 | 6/1280 | 1274/1280 | 0/1280 | 61440 | `a76f8a5d6f80dc73dcab5efc256e672065a0ac06dc238e182beb50fd5f08afe4` |
| bandit 6 | 0/1280 | 0/1280 | 5/1280 | 1275/1280 | 0/1280 | 61440 | `2ededd94a142fc1af207daebaa0e262265ca1c3643473d0768b9c7da306bac1b` |
| bandit 7 | 0/1280 | 0/1280 | 6/1280 | 1274/1280 | 0/1280 | 61440 | `eb982f565ac53a4f04c56c75f62290907273388fb95ed4e5426dde63c28e811e` |
| bandit 8 | 0/1280 | 0/1280 | 1/1280 | 1279/1280 | 0/1280 | 61440 | `180180b855983030c990ce9bbd1eb0a0dca969376ce13c3d00ca79f96e42b63d` |
| sequence 1 | 20/2560 | 20/2560 | 64/2560 | 2496/2560 | 0/2560 | 122880 | `8af1085cfac0579e3cd9c1ed8fc51335f5d545d4d50952b6b3ab32bf241184ff` |
| sequence 2 | 21/2560 | 21/2560 | 75/2560 | 2485/2560 | 0/2560 | 122880 | `87210bc5b82bde329d31a92751ca62e591ae75aa02705e33f8e51e8cf05ec70e` |
| sequence 3 | 25/2560 | 25/2560 | 87/2560 | 2473/2560 | 0/2560 | 122880 | `306eb9ceecb394c6257b9152f0a4c7554d1edbc3b3c7b0bcd28fa1630b83a4d9` |
| sequence 4 | 10/2560 | 10/2560 | 50/2560 | 2510/2560 | 0/2560 | 122880 | `d00b2de290dacad7c83104ba0750f7d93e001581c88c8d3a0b8351aa0f9f7ce7` |
| grid 1 | 1/153 | 1/153 | 7/153 | 146/153 | 0/153 | 7344 | `ccd177f719830af1f3f4e6591814194421c4cace5bbc8028019c2576c7503243` |
| grid 2 | 1/122 | 1/122 | 4/122 | 118/122 | 0/122 | 5856 | `34ae3605f3da03f7be820b8417ce75a81255fbe1a5089397a2a3b508cc6f9b22` |
| grid 3 | 0/121 | 0/121 | 5/121 | 116/121 | 0/121 | 5808 | `cfa4d1630f770ec0580f42df3b9130f5bb4859d76d4bbf7969ff2a643e50b1ff` |
| grid 4 | 0/119 | 0/119 | 3/119 | 116/119 | 0/119 | 5712 | `daa451e62ce9ab6344018d4622be776759be69d1c681b75d40472761d67e138c` |

On every life, outcome-change steps equal split steps, and within-cell
raw overturns equal the same count. `[measured]`

Bandit seed 1 identity after is
`41a07f868a12a227b3fe406c14b794a51c6c0bebdf20e559593e1f097cc64431`,
the recorded first-life identity. Concepts 19. Steps 1280. The row
format is `RLB1`, 48 bytes, so this chain sha is not the previous
`RBD1` sha. `[measured]`

Sequence seed 3, decoded from the chain: Attract **2473/2560**,
Abstain **87/2560**, raw ties **62/2560**, grid ties **87/2560**,
split **25/2560**. The first three split rows are session 0 steps
108, 111, and 112. Each has raw decision 2, residual decision open,
balance 0. `[measured]`

Open kinds on sequence seed 3: settled **2473/2560**, unknown
**1/2560**, contested **86/2560**. The contested count is no longer
the thin **1/1280** of the first bandit life. `[measured]`

## 5. Kill score

**K-L1 does not fire.** Replay mismatches **0/16**. `[measured]`

**K-L2 does not fire.** Load-bearing fraction is 0 on **10/16** lives
and above 0 on **6/16**. The residual changes some outcomes.
`[measured]`

**K-L3 fires.** Best fraction **25/2560**, on sequence seed 3.
**25/2560 < 1/20**. The next fractions are **21/2560**, **20/2560**,
**10/2560**, **1/122**, and **1/153**. Every life is below the bar.
`[measured]`

**K-L4 does not fire.** Split count is above 0 on **6/16** lives.
Grid-tie is not the raw-tie bit on those lives. `[measured]`

**K-L5 does not fire.** On sequence seed 3, the grid-tie bit agrees
with the outcome-change label on **2498/2560**. The residual agrees
on **2560/2560**. **2498 < 2560**. The raw-tie diagnostic agrees on
**2473/2560**. `[measured]`

The load-bearing hypothesis fails on K-L3. The residual can be
receipted. It does not change the raw decision on a non-trivial
fraction of any life in this battery.

## 6. Old kills, rescored

These are the previous kill texts, scored on this battery and not
retuned.

- **K-R1** does not fire. Same replay as K-L1, **0/16** mismatches.
- **K-R2** does not fire on any of the 16 lives. Abstain is neither
  all nor none. The smallest Abstain count is bandit seed 8,
  **1/1280**.
- **K-R3** does not fire. Grid-leader overturns are **0** on every
  life. The arm still cannot fire: within-cell completion leaves
  every grid point unchanged. A zero here is not evidence that
  Attract is safe against a raw overturn. The raw overturn count
  equals the split count.
- **K-R4** fires on bandit seed 8. Contested **0/1280**, unknown
  **1/1280**, settled **1279/1280**. K-R4 does not fire on the other
  **15/16** lives. Sequence seed 3 has contested **86/2560**.
- **K-R5** does not fire on sequence seed 3. Residual Abstain agrees
  with the raw-tie label on **2535/2560**. The laundered noul that
  never abstains agrees on **2498/2560**. **2498 < 2535**.

## 7. Diagnostic grids, not kill arms

The same scored actions were re-quantized at 4, 8, and 32. These
counts were printed. They are not kill arms. The bar was not moved
to them. `[measured]`

- Quantum 4: split **0** on every life, **16/16**.
- Quantum 8: split **0** on every life, **16/16**.
- Quantum 32: split above 0 on sequence seeds 1–4 and grid seeds
  1–3. Sequence seed 3 split at quantum 32 is **59/2560**. Bandit
  seeds 1–8 stay at split **0/1280**. Grid seed 4 stays at
  **0/119**.

A finer grid than 16 did not create the split on these lives. The
published quantum 16 is where the split appears, and it appears
below 1/20.

## 8. Recognition and the exact substrate

first-life `ClaimClass::InsufficientEvidence` is "too little evidence
to classify." The mapping used here stays `[design]`:
`InsufficientEvidence` corresponds to `Abstain`. This battery did
not call `recognize` and did not emit a `ClaimClass`.

On sequence seed 3, Abstain is **87/2560**. Of those, **25/2560**
are outcome changes against a unique raw winner, and **62/2560**
are raw ties, where the raw decision was already open. The
recognition mapping marks the open receipt. It does not by itself
make the residual load-bearing.

The exact-substrate thesis spends learned capacity on the residual:
the determined part is enforced by construction, and the
underdetermined part is what remains. `[design]`
THE-EXACT-SUBSTRATE-THESIS. On this battery the determined decision
is the unique raw winner that the grid also separates. The
underdetermined decision is the split, **25/2560** on the best life.
The mind still learned from the policy action on every step,
including the Abstain steps. The residual was written beside the
life. It was not the training target. `[measured]` that the action
path was the published policy, and `[design]` for the thesis
connection.

## 9. Instrument

Prototype: `.research-cache/rnd/residual-load-bearing/`.

- `cargo test --offline --locked`: **4/4**.
- `cargo clippy --offline --locked --all-targets -- -D warnings`:
  clean.
- rustc 1.99.1. `dianoia` 0.2.0 requires rustc 1.77.
- GPU unused. The GPU lock was not taken.
- `publish = false`.

## 10. Not claimed

- That the residual is load-bearing. K-L3 fires.
- That the mind withheld an action on Abstain.
- A changed training trajectory, a changed reward, N6, or a society.
- That qthe 2.0.0 is linked.
- That certain means right.
- That `InsufficientEvidence` was emitted by a recognition run.
- That the network learned the residual.
- That a diagnostic quantum of 32 meets the bar. **59/2560 < 1/20**,
  and that arm was not a kill arm.
- Chess, ttt, or a life outside the frozen battery.
- GPU replay. A second machine.
