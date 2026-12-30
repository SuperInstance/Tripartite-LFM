<!-- Wide-audience copy of .research-cache/tutor-scout/REPORT.md (snapshot 2026-12-29 night; late additions 2026-12-29 evening).
     Evidence artifacts live under .research-cache/tutor-scout/ (a gitignored working area on this machine);
     paths inside this report are relative to it, and STATUS.md there is canonical. -->

# V-TUTOR — compact external synthesis

> **Snapshot as of 2026-12-29 night, updated for the 2026-12-29 evening results** (reteach t17,
> cross-family t18, 6-unit bundle t19, LLM-judge headroom t20, v0.3 demo t21). **`STATUS.md` is
> canonical**; if anything here conflicts with STATUS.md, STATUS.md wins. Paths below are relative
> to `.research-cache/tutor-scout/`. Labels: **[measured]** = computed/observed in the cited run;
> **[fact]** = exact arithmetic or provenance/bookkeeping from a file; **[design]** = argued,
> specified, or recommended, not directly measured. **t22 (slot/role gate) and t23 (teacher-student
> probe) are in flight / not in this snapshot — no RESULTS.md landed.** Read STATUS.md rows 1–35
> for the full record.

## 1. Executive summary

V-TUTOR is a **vector TUTOR for agents plus a perspective-based multi-player spatial interactor**
(STATUS.md "What this is"). TUTOR primitives — unit, lesson, exercise, assess, reference, trial —
are rebuilt on a frozen sentence-embedding space: a **unit** is an E+ (positive prototypes) /
E− (mandatory negative prototypes) set scored by max-cosine and an NLI entailment signal; a
**judge** returns ACCEPT / CONFIRM / NOVEL / REJECT{cause + detail} with per-unit calibrated
thresholds; a **lesson** is a DAG of units with checks, hint ladder (10→7→3→0) and provenance; a
**trial** (failed attempt) is calibration data and candidate exemplar; a **lesson bundle** is a
canonical-JSON, hashed, verify-on-unpack artifact; **the Common** is a shared vector board G whose
per-worker view π_i(G) is one top-k cosine query under that worker's pose (double-buffered tick,
append-only log, replay). A lesson path is a trajectory through the board; a failed step is a
trial cell peers see next tick.

**What this program built and proved [measured, unless marked]:** the working judge is a **hybrid**
of pretrained NLI entailment and MiniLM cosine, calibrated by exact split-conformal thresholds —
neither a standalone "frozen embedding region = unit" nor pure NLI; a bit-deterministic pinned
5-pair scoring protocol; a valid beta-Bernoulli betting monitor (for coarse drift only); a
N=10,000-cell replay-validated board with embed-on-write; a v0.1 bundle extended to all 6 units
(verifier 12/12, tamper 14/14 rejected, conformance 20/20 exact); and an end-to-end capstone demo
(v0.3) at 36/36 checks. **What generalizes:** natural judge behavior reproduces on an independent
generator family (Seed-2.0-pro: FRR 15.13% / FAR 7.92% frozen; 15.41% / 6.67% pinned-recal; no
significant family difference; natural FAR degradation reproduced). **What it refuted:** standalone
cosine units, pure NLI, linear probes, E− augmentation, contradiction-veto calibration, accept-pool
enlargement, matched calibration negatives as a certificate, reteach as a FAR fix, GPU Hamming
look, and any deployment-level FAR/FRR certificate on natural data. Residual errors are
concentrated in **natural swap/entity near-misses** that NLI calls entailment; no signal search,
fusion, augmentation, or reteach has closed that gap, while an LLM-judge headroom test shows the
gap is NLI capacity/signal rather than dataset ambiguity.

## 2. Canonical judge and headline numbers

### 2.1 Pipeline (STATUS.md "Current best v0 design"; t4-nli-accept §6; t6; t12 BUNDLE-SCHEMA-v0.1 §4–§7) [design]

1. **Embed** x = `sentence-transformers/all-MiniLM-L6-v2` 384-d fp32 ONNX, mean-pool + L2-normalize
   (digest pinned; model.onnx 90,405,214 B, sha256 `6fd5d72f…`).
2. **Accept score** `a = 0.5·mean_{e∈E+} P(entailment | premise=x, hypothesis=e) + 0.5·max_e cos(x,e)`
   — NLI direction `qe`, one pinned 5-pair batch per query (labels 0/1/2 = contradiction / entailment
   / neutral; labels in bundle), model `Xenova/nli-deberta-v3-xsmall` **int8** ONNX (87,246,587 B,
   sha256 `3fac2500…1946b6`).
3. **E− cosine veto**: `n(x)=max_{f∈E−} cos(x,f)`; REJECT{cause: negative_match} if `n ≥ τ_neg`,
   τ_neg = max n over calibration positives (exact false-veto bound 1/(n⁺+1)=1/11). NLI is **not**
   used as a veto (the contradiction-veto trap, §4).
4. **Conformal thresholds** (split-conformal, one-sided, strict `>`, per unit): reject side —
   m surviving calibration negatives, `k+1 = ⌊α(m+1)⌋`, α=0.05, `τ_reject` = (k+1)-th largest
   surviving accept-score; **exact bound (k+1)/(m+1) ≤ α; requires m ≥ 19**. Accept side — n⁺=10/unit,
   α⁺=0.10, `τ_accept` = min calibration positive accept-score; if `τ_accept ≤ τ_reject` clamp
   `τ_accept = τ_reject + 1e-6` and **the accept-side bound is VOID**.
5. **Verdict**: REJECT:veto if n ≥ τ_neg; else ACCEPT if a > τ_accept; else CONFIRM if a > τ_reject;
   else NOVEL. REJECT{cause: negation} is reserved (no active polarity veto in v0).
6. **Monitor** (live, not persisted): beta-Bernoulli betting martingale on threshold exceedances
   `I_t=1{s_t>τ_reject}`, `p̂_t=(k+1+s_{t-1})/(m+t)`, `e_t=1+c(I_t/p̂_t−1)`, c=0.10, alarm/retire at
   `E_t ≥ 20` (Ville ≤0.05). 6-unit FWER via arithmetic mean `E_avg ≥ 20`.

### 2.2 Headline numbers [measured unless marked]

| leg | result | source |
|---|---|---|
| **Template, frozen T4** (129 pos / 344 neg eval) | FRR **20/129 = 15.50%** [10.27, 22.74]; FAR **9/344 = 2.62%** [1.38, 4.90]; flip-only **9/134 = 6.72%** [3.57, 12.27]; swap 8/34, entity 1/35, negation 0/32, opposite 0/33; non-unit 0/210. FRR ≤20% not certified; FAR ≤5% certified on the pooled 344 mix only. | t4-large-n §0, §7 |
| **Template, pinned-recal (t6)** | FRR **18/129 = 13.95%** [9.01, 20.98]; FAR **7/344 = 2.03%** [0.99, 4.14]; flip **7/134 = 5.22%** [2.55, 10.39]; **2/6 clamped** (list_files, backup_to_live). 0/473 batch flips iff calibrate = serve pinned. | t6 §0; t9 §0 (B) |
| **Natural t5, frozen T4** (358 pos / 239 neg; deepseek-v4-flash gen → deepseek-v4-pro verify 357 yes/1 no) | FRR **63/358 = 17.60%** [14.00, 21.88]; FAR **19/239 = 7.95%** [5.15, 12.08]; swap_args **9/60=15.00%** [8.10, 26.11], wrong_entity **8/60=13.33%** [6.91, 24.17], opposite 2/59=3.39%, negation 0/60=0%. FRR not certified (upper 21.88); FAR significantly worse than template (Fisher p=0.0049), root-cause swap/entity. | t5 §0 |
| **Natural t5, pinned-recal (t9 B/t13 ref)** | FRR **66/358 = 18.44%** [14.76, 22.78]; FAR **16/239 = 6.69%** [4.16, 10.60]; template 13.95% / 2.03%; 2/6 clamped. | t9 §0; t13 §0 |
| **t18 cross-family Seed-2.0-pro** (357 pos / 240 neg; Seed gen → deepseek-v4-pro verify 355 yes/2 no) | frozen T4 pinned: FRR **54/357 = 15.13%** [11.78, 19.21]; FAR **19/240 = 7.92%** [5.13, 12.03]. Pinned-recal: FRR **55/357 = 15.41%** [12.03, 19.52]; FAR **16/240 = 6.67%** [4.14, 10.55]. vs t5: no significant family difference (frozen FRR p=0.419, FAR p=1.0); natural FAR degradation reproduces vs template (7.92% vs 2.62%, p=0.0050). FRR ≤20% certified on this realization; FAR ≤5% not. | t18 §0 |
| **Conformal rule** | exact (k+1)/(m+1): m=3 → 0.2500 (emp 0.2485), m=19 → 0.05 (0.0483), m=99 → 0.05 (0.0504); loose α+1/(m+1)=0.30/0.10/0.06; strict > ; m≥19. Clamp rule: score-side accept bound **void when clamped**; **list_files always clamped** in every variant tested. | calib-sim §0, §2; t9 §0; PRO-REVIEW-V0 §1.3, §1.4 |
| **Monitor (t10 sim, 120k/cell)** | H0 fixed-p0 FA **0.415%**, beta-exchangeable **3.91%** (both ≤5%). Additive δ=0.10 persistent 85.9% det. (median 59, t80=196); δ=0.20 100% (median 19); δ=0.05 no (20.4%); relative drift p0(1+δ) undetectable δ≤0.30 (0.46–1.45%). 6-unit: **E_avg≥20 FWER 4.30%**; any20 H0 beta 21.55%. T5 stream 47/239=19.65% exceedance vs p0 4.06%, alarms 5/6 units. | t10 §0 |
| **Latency (single-thread CPU)** | pinned 5-pair median **25.43 ms** (p95 36.52, max 53.51; embed 3.54 + NLI 21.45 + cos 0.024 + verdict 0.059); t16 live judge **24.14 ms** median (p95 34.98, max 68.32, 1 tail outlier); t12 bundle demo 20.32 ms median; t21 v0.3 live judge (n=275) **28.86 ms** median (p95 35.41, max 59.93; quiet runs 24.08–28.86, loaded 42.38). Budget 50 ms met at median/p95; one tail outlier > 50 ms. | t6 §0; t16 §0; t12 §0; t21 §0 |
| **Board N=10⁴ (t11)** | content 43.58% real (4,358) + 56.42% documented filler; fp32 indexed look median **305.5 µs** (pooled p95 759 µs; fp64 898 µs); tick median 7.73 ms; live = replay-from-log = snapshot replays = fresh-process rerun (final hash `f1892be2…ede777e6`, log sha `56b79f81…`); embed-on-write **+3.442 ms/embed** (single embed median 3.160 ms); fresh-embedder replay identical (`6fcba9df…05e8`). | t11 §0 |
| **Bundle v0.1 (t12)** | `vtutor-bundle/0.1`, 3 units, provenance `sha256:cdf954fd681c286358340da60103ba27edcdc179e3cc37ac404bed514ece844e`; fresh-process verifier **12/12 PASS**; tamper **12/12 rejected** (6 requotes + 6 rehashed semantic); conformance **9/9 probes exact** (max score diff 0.0); re-embed diff 0.0, norm err 5.96e-8. | t12 §0; BUNDLE-SCHEMA-v0.1 |
| **v0.2 integrated demo (t16)** | **32/32** substantive checks PASS; bundle sha `493e005b…5ee9`, verifier 12/12 before+after; lesson L1→L2 veto trial `e001` t=10 → retry ACCEPT → L3 ACCEPT, 23 log entries, 0 refusals; state hash `a1caee76…08d4` = fresh replay = fresh rerun; judge **24.14 ms**; monitor **u-start-server alarms t=7** (E final 44.671, 10/40 exceedances); wall 18.70 s. **Not certified.** | t16 §0 |
| **Bundle v0.1, 6 units (t19)** | `bundle_v0_1_6unit.json` (263,569 B), 6 units × (5 E+ / 3 E−) = 48 vectors; **`provenance_hash = sha256:9e11551464be76abb4233767490fdb9740e1efad26d6959f3ff8743d35bf6c4e`** (file sha `88d70202…91dc`); verifier **12/12 PASS**, tamper **14/14 rejected**, conformance **20/20 exact** (max diff 0.0); **2/6 clamped** (u-list-files, u-backup-to-live; accept-side bound void). **Not certified** (integrity/coverage only). | t19 §0 |
| **LLM-judge headroom (t20)** (all 597 t5 items) | DeepSeek V4 Flash FRR **2/358 = 0.56%** [0.15, 2.01] / FAR **0/239 = 0%** [0, 1.58], catches **19/19** frozen leaks (16/16 pinned); Seed-2.0-pro FRR **1/358 = 0.28%** [0.05, 1.57] / FAR **4/239 = 1.67%** [0.65, 4.22], catches **17/19** (14/16); 590/597 = 98.83% agreement (κ 0.976). Latency amortized **213.7 / 886.7 ms/query** (4.3× / 17.7× over 50 ms budget) → offline/teacher only. Meaning-boundary caveat: prompt spells out task + what it is *not*; synthetic-natural; no conformal guarantee. | t20 §0 |
| **v0.3 integrated demo (t21)** | **36/36** checks PASS; 6-unit bundle (sha `88d70202…91dc` / provenance `9e115514…5b6c4e`) + N=10⁴ board (54 pinned protos) + 6-unit lesson L1–L6 (8 attempts, 2 veto trials `e001`/`e004`) + witness `e008` embed-on-write (2 embeds: 5.500 / 3.536 ms) + K=6 monitor **4/6** per-unit alarms (+ `E_avg` K=6 **t=8**) + fresh-process replay; live judge **28.86 ms** median (p95 35.41); final state hash `edd254cf9bb5c711eda7a5a350f3e369b005c97cd8fc2f2926f1e1204721c7bf`, log sha `ff2b05c2c9cc6975ca55655d0e5e886aaa1163c2ba34f3f153fca3d5a4df9ab9`; wall 29.19 s. **Not certified.** | t21 §0 |

## 3. What the judge actually is (kill-switch) — t8-killswitch §0, §4 [measured]

**Verdict: a hybrid — "standalone frozen embedding region = unit" is falsified, and the judge is
neither "RAG-with-extra-steps" nor pure NLI.** Natural t5 (pinned protocol, each mode's own frozen
thresholds, nothing tuned):

| mode | natural FRR | natural FAR | template FRR | template FAR | natural AUC / EER |
|---|---:|---:|---:|---:|---:|
| M_cos (max-cos(E+) + E− veto) | **78.49%** [73.94, 82.43] | 1.67% [0.65, 4.22] | 56.59% | 0.58% | 0.8019 / 0.2720 |
| M_nli (pure NLI qe, no veto) | **13.41%** [10.26, 17.33] | **20.50%** [15.87, 26.07] | 19.38% | 4.94% | 0.9088 / 0.1648 |
| M_combo (0.5·NLI + 0.5·max cos + E− veto) | **17.60%** [14.00, 21.88] | **7.95%** [5.15, 12.08] | 15.50% | 2.62% | **0.9414 / 0.1255** |

- **NLI carries polarity**: natural negation/opposite captured; pure cosine raw negation AUC 0.685.
- **Cosine carries the swap/entity near-miss prior**: natural swap FAR 38.33%→15.00%, wrong_entity
  38.33%→13.33% when the cosine leg is present; raw wrong_entity AUC cos 0.9366 vs NLI 0.8079.
  Combo vs NLI: FRR +4.19 pp [0.84, 7.82] p=0.0315, FAR −12.55 pp [−17.15, −8.37] p<0.001.
- **E− cosine veto is near-decorative once cosine is in the combo** (combo_no_veto 17.32%/7.95%;
  template removes 1 false accept at +3 FRR).
- **No fusion dominates**: t13 pre-registered 13 candidates + 4 refs, pinned protocol, **0/13
  dominant** vs pinned combo (natural 18.44%/6.69%). FRR-major `F1_w060` 15.64% [12.25,19.77] /
  FAR 10.04%; FAR-major `F1_w040` FRR 21.23% [17.31,25.76] / FAR 3.77% [1.99,7.00]; 6 certify
  FRR≤20% with FAR 8.79–17.99%, 3 certify FAR≤5% with FRR 40.22–50.84% — **sets disjoint**;
  best raw AUC `F2_min_raw` 0.9498. Swap/entity FAR monotone in cosine weight. Keep pinned combo.
- **Not a certification**: on natural data no mode/combination certifies either target; the judge
  is a calibrated hybrid score, not a self-certifying region.

## 4. What failed / negative results (one line each, with evidence)

- **potion-base-8M embedder**: FAIL — order-invariant bag of tokens, swap 1.000, polarity AUC 0.224 (reversed 0.776), judge FRR 0.50 w/ veto (`embed-battery/RESULTS.md`).
- **MiniLM raw cosine polarity**: AUC **0.4416** / EER 0.520; pincher ordering fails 5/5, negation 0.8243, swap 0.9870 (`embed-battery-minilm/RESULTS.md`).
- **Linear probe on MiniLM**: test AUC **0.8880** / EER 0.1923 vs zero-shot NLI **0.9958** / 0.0294; learning curve 0.587@20 → 0.771@120 → 0.888@262 pairs — lossy, not a hard gate (`polarity-probe/RESULTS.md`).
- **T2 cosine accept judge (E− veto, conformal)**: FRR **14/24 = 58.33%** [38.83, 75.53] FAIL; FAR 1/78; thresholds clamp τ_accept on 5/6 units (`t2-calibrated-judge/RESULTS.md`).
- **NLI contradiction-veto trap**: calibrated on own positives τ_c≈0.001–0.02 → survivors m≈4–7 (<19) → LOO FRR 60/60=100%; t7 eq direction m=0–32 in 5/6 units, τ_reject→1.0, FRR 95–129/129 (`t4-nli-accept/RESULTS.md`, `t7-swap-entity-signal/RESULTS.md` §0).
- **E− augmentation (t4-large-n-aug)**: no gain — A_swap8 identical 20/129, 9/344 (swap still 8/34); largest variant swap 7/34 but 2 NOVEL artifacts; τ_neg self-anchors, added templates self-veto out (`t4-large-n-aug/RESULTS.md` §0, §5).
- **Natural held-out certification**: neither target certified on t5 (FRR upper 21.88%; FAR 7.95% [5.15, 12.08]); ~1031 positives needed for FRR≤20% upper, FAR>5% uncertifiable by sample size (`t5-natural-heldout/RESULTS.md` §0).
- **Swap/entity-aware signal search (t7)**: no qualifying signal — both-dir NLI best con_both_min AUC swap 0.893/entity 0.928; 0/9 frozen false accepts caught by any pure both-dir oracle; classifier threshold transfer fails (FRR 36.4–40.3%); best variant flip 3.73% but +5 FRR and both-dir 59.5 ms > 50 ms budget (`t7-swap-entity-signal/RESULTS.md` §0).
- **Larger / separate calibration pools (t9)**: n⁺=50 halves natural FRR to **10.06%** [7.35, 13.61] (certified) but doubles FAR to **13.81%** [10.00, 18.76] via clamp; 4/6 clamped; **list_files never unclamps**; separate veto pool changes nothing (E2) or hurts (D2); calibration negatives not exchangeable (17.15–18.83% exceedance vs nominal 4–5%) (`t9-calibration-pools/RESULTS.md` §0).
- **Matched calibration negatives (t15)**: exchangeability fixed pooled (held-out exceedance 17.15%→**3.35%**, Fisher p=0.29), FAR point **3.35%** [1.71, 6.46] but FRR **29.61%** [25.12, 34.53], 5/6 clamped; hybrids E1/E2 FAR 4.18%/4.60% with FRR 20.11%/17.88%, 4–5/6 clamped; **no variant certifies FAR≤5% or FRR≤20% at n=239** (`t15-matched-cal-neg/RESULTS.md` §0, §5).
- **Reteach loop (t17)**: in-sample FAR→0 (16/16 leaks vetoed) but **+8 false vetoes, FRR 18.44→20.67% (+2.23 pp)**; 5-fold CV fixes only **2/16** held-out leaks (backup_to_live near-duplicates), FRR +2.18 pp, FAR 5.86% [3.52, 9.59]; targeted patch only (`t17-reteach-natural/RESULTS.md` §0).
- **Monitor as drift certifier (t10)**: coarse audit/early-warning only — blind to additive δ≤0.05, δ=0.10 step, and all relative drift δ≤0.30; mapping accepted FAR 7.95%/6.72% directly gives only 11.5%/5.2% detection (`t10-monitor-drift/RESULTS.md` §0).
- **GPU Hamming look (t14)**: not exact for cosine at any B — top-1 peaks 92.5% (B=32), top-8 set 52.0% (B=128); even B=255 not exact (top-1 91.5%); warm 0.10–0.30 ms but cold 0.13–2.95 ms; do NOT adopt (`t14-hamming-look/RESULTS.md` TL;DR).
- **v0-demo "15/15 checks" overclaim**: 13 substantive assertions + 1 hardcoded constant (`monitor_alarm_threshold_valid_c_0_10: True`) + `all_passed` summary; monitor executed but never asserted (`PRO-REVIEW-V0.md` §1.6; `v0-demo/RESULTS.md` footnote).
- **Clamped bound void**: score-side accept bound 1/11 is void on clamped units (list_files; and backup_to_live after pinned-recal); honest union ≤2/11; v0 teacher table corrected (`PRO-REVIEW-V0.md` §1.3).

## 5. What survives / correct machinery

- **Exact split-conformal (k+1)/(m+1)** with m≥19, strict `>`, clamp-void rule; 20k-trial simulation confirms bound and shows spike1's `k=⌊αm⌋` is non-monotone (m=20 → 0.095 trap) (`calib-sim` §2, §5; `SYNTHESIS-ADDENDUM` A1) [fact/measured].
- **Beta-Bernoulli bet c=0.10, alarm E≥20**; `E_avg≥20` for 6-unit FWER≤5% (4.30% beta null); never `Π1/p` (H0 FA 100%) or `(1/α)1{p≤α}` (97.97% in T2) (`calib-sim` §4; `t2-calibrated-judge` §0; `t10` §0) [measured].
- **Pinned 5-pair bit-deterministic protocol**: calibrate = serve pinned → 0/473 flips, 5 repeats × 6 units bit-identical (max diff 0.0); global batch variants flip 3–10/473; batch shape, quantization, ORT/model digests and E+ order recorded in the bundle (`t6` §0; `t12` serving_protocol) [measured].
- **Bundle v0.1**: canonical JSON + provenance hash, standalone verifier (hash → digests → R3 → thresholds/clamp/m≥19/r → batch shape → monitor → conformance), tamper rejection, known_limitations; SYNTHESIS §2 superseded fields explicitly marked (`t12` §0; `BUNDLE-SCHEMA-v0.1.md` §1–§13) [measured/design]. Extended to **all 6 units** (t19): `provenance_hash = sha256:9e11551464be76abb4233767490fdb9740e1efad26d6959f3ff8743d35bf6c4e`, verifier 12/12, tamper 14/14 rejected, conformance 20/20 exact, 2/6 clamped [measured].
- **Board**: N=10⁴ replay = live = snapshot = fresh-process (hashes identical), fp32 look 305.5 µs median, embed-on-write (+3.442 ms, vectors bit-identical, fresh-embedder replay identical), pinned judge protos equal brute force 54/54, lesson path + peer trial visibility + prefix replay (`t11` §0) [measured].
- **v0.2 capstone demo**: bundle + N=10⁴ board + pinned judge + embed-on-write + monitor + fresh-process replay, 32/32 checks PASS (`t16` §0) [measured].
- **v0.3 capstone demo (t21)**: 6-unit bundle + N=10⁴ board + 6-unit lesson L1–L6 (2 veto trials) + witness embed-on-write + K=6 monitor/`E_avg` + fresh-process replay, **36/36** checks PASS; judge median 28.86 ms; state hash `edd254cf…21c7bf` (`t21` §0) [measured].
- **Trial→E− schema compatibility**: t17 example bundle with 3 trials added to E− passes the untouched t12 verifier 12/12; provenance `cdf954fd…` → `a1be59fac59d5d200d11d6e38292f72fdd49f554b7f8799ea9d44cffe735b67d`; formal schema extension recommended (`t17` §0, §5) [measured].

## 6. Artifacts and how to run

**Key artifacts:** `t12-bundle-v0/bundle_v0_1.json` + `verify_bundle_v0_1.py` (+ `BUNDLE-SCHEMA-v0.1.md`);
`t19-bundle-6unit/bundle_v0_1_6unit.json` + `verify_bundle_v0_1_6unit.py`;
`t21-v03-demo-6unit/v03.py` (+ `transcript.txt`, `event_log.jsonl`); `t16-v02-demo/v02.py`;
datasets `t4-large-n/dataset.json` (129 pos / 344 neg), `t5-natural-heldout/dataset.json` (358/239),
`t9-calibration-pools/dataset.json` (+240 pos), `t15-matched-cal-neg/dataset.json` (372 matched negs),
`t18-crossfamily-heldout/dataset.json` (357/240); `t17/.../bundle_v0_1_reteach_example.json`;
`t20-llm-judge-headroom/dataset/sample.json` + `features/results.json`.
**Models (read-only, pinned):** `embed-battery-minilm/model/` MiniLM-L6-v2 fp32 ONNX; `polarity-probe/model_nli/`
nli-deberta-v3-xsmall int8 ONNX; digests in `BUNDLE-SCHEMA-v0.1.md` §1 and `t6` header.
**Environment:** Python 3.14.4, onnxruntime 1.32.0, numpy 2.6.0, tokenizers 0.23.3 in
`embed-battery-minilm/venv`; single-thread env always:
`OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 TOKENIZERS_PARALLELISM=false`.
**LLM regeneration** (optional; cached raw outputs reused unless `FORCE_LLM=1`): `../llm_direct.py`
via `t9/t15` `venv-llm` / provider deepseek. **Library break:** optional SuperInstance/AI-Writings
entries were read via raw.githubusercontent (no clone); notes in `.research-cache/library/entries/`
and `library-note.md`.

## 7. Open questions and honest blockers

- **Certification is still not achieved; blocked by accept-score separation on natural swap/entity
  near-misses**, not by sample size or calibration population: matched negatives fix exchangeability
  but cost FRR; more positives clamp units and double FAR; reteach overfits near-duplicates (t17:
  in-sample FAR 0 but FRR 18.44→20.67% with +8 false vetoes; 5-fold CV only 2/16 held-out leaks
  fixed, FRR +2.18 pp); cross-family t18 reproduces natural FAR ~7.9% in a second generator family;
  no signal/fusion currently certifies both targets on natural data (STATUS.md open questions 1–2,
  11–12; t7, t9, t13, t15, t17, t18).
- **Shared-LLM-family caveat — addressed by t18:** independent ByteDance/Seed-2.0-pro generator
  (DeepSeek verifier) gives frozen FRR **15.13%** [11.78, 19.21] / FAR **7.92%** [5.13, 12.03],
  pinned-recal 15.41% / 6.67%; no significant family difference vs t5 (FRR p=0.419, FAR p=1.0), and
  natural FAR degradation vs template reproduces (p=0.0050). FRR ≤20% is certified on this Seed
  realization (unlike t5) but FAR >5% is not; do not treat a single-family FRR certification as a
  multi-family guarantee, and do not claim natural FAR ≤5%.
- **LLM-judge headroom → offline audit / distillation path (t20; t23 in flight):** stronger LLM
  judges reach FRR 0.28–0.56% / FAR 0–1.67% on all 597 t5 items and catch 17–19/19 leaks, showing
  the gap is NLI-model capacity/signal rather than dataset ambiguity; but latency is 213.7–886.7
  ms/query amortized (4.3–17.7× over the 50 ms budget), the prompt's meaning text spells out the
  boundary (semantics-boundary caveat), there is no conformal guarantee, and inputs are LLM-generated
  synthetic-natural → offline audit/teacher (distillation) only, not a live drop-in judge.
  **t23 teacher-student probe and t22 slot/role gate are in flight / not in this snapshot** (no
  RESULTS.md landed).
- **fp32 NLI untested** — no local fp32 ONNX/checkpoint; int8 batch sensitivity is handled only by
  pinning the 5-pair shape (t6); fp32 could change borderline probabilities and is an open risk.
- **Latency tail:** pinned median 25.43 / t16 24.14 ms, but p95 ≤36.5 ms and max 53.5–68.3 ms exceed
  the 50 ms budget in outliers (single CPU thread); both-direction or E− NLI (43–80 ms) is out of budget.
- **Monitor is coarse:** valid H0 and useful for large persistent additive score-exceedance drift,
  blind to small additive and relative drift; not a certification instrument (t10).
- **Board gaps:** 56.42% of the 10⁴ cells are documented filler; determinism is CPU-only (no GPU);
  trial→prototype promotion is simulated only in t17 (not a live board loop).
- **"Release numbers" wording:** *may claim* — exact conformal reject-side bound per unit on
  calibration survivors (m 47–59 ≥19); FAR≤5% certified on the pooled 344-negative template mix only
  (2.62% [1.38, 4.90] frozen; 2.03% [0.99, 4.14] pinned-recal); veto-side 1/11 on unclamped units;
  bit-deterministic pinned protocol; H0-valid monitor; verifier/tamper/conformance (6-unit bundle
  12/12, 14/14, 20/20); v0.3 demo 36/36; board replay; median latency. *Must not claim* — natural
  FAR≤5% (t5 7.95% [5.15, 12.08] frozen / 6.69% [4.16, 10.60] pinned-recal; t18 7.92% [5.13, 12.03]
  / 6.67% [4.14, 10.55]); natural FRR≤20% (t5 17.60% [14.00, 21.88] frozen / 18.44% [14.76, 22.78]
  pinned-recal; t18 15.13% [11.78, 19.21] / 15.41% [12.03, 19.52]); flip-only template FAR≤5%
  (6.72% [3.57, 12.27]; pinned-recal 5.22%); accept-side bound on clamped units; deployment
  certification; exact GPU Hamming look; monitor as drift certification; LLM-judge numbers as a
  drop-in judge (headroom only).

## 8. Evidence index and quick reproduce

| claim | primary file(s) |
|---|---|
| canonical status, rows 1–35, best v0 design, errata | `STATUS.md` |
| calibration bound, monitors, m≥19, strict ties | `calib-sim/RESULTS.md` §0, §2, §4 |
| embedder batteries (potion / MiniLM) | `embed-battery/RESULTS.md`; `embed-battery-minilm/RESULTS.md` |
| polarity probe vs NLI | `polarity-probe/RESULTS.md` §0, claim table |
| T2 cosine judge FAIL / monitor H0 / bundle round-trip | `t2-calibrated-judge/RESULTS.md` §0 |
| T4 accept-side NLI + combo + veto; NLI veto trap | `t4-nli-accept/RESULTS.md` §0, §6 |
| template large-n frozen 15.50%/2.62% | `t4-large-n/RESULTS.md` §0, §7 |
| E− augmentation no gain | `t4-large-n-aug/RESULTS.md` §0, §5 |
| natural t5 17.60%/7.95% | `t5-natural-heldout/RESULTS.md` §0 |
| pinned determinism / recalibration / latency | `t6-deterministic-scoring/RESULTS.md` §0 |
| swap/entity signal search NEG | `t7-swap-entity-signal/RESULTS.md` §0 |
| kill-switch hybrid verdict | `t8-killswitch/RESULTS.md` §0, §4 |
| calibration pools NEG | `t9-calibration-pools/RESULTS.md` §0; `PREREGISTRATION.md` |
| monitor drift power + aggregation | `t10-monitor-drift/RESULTS.md` §0; `PREREGISTRATION.md` |
| board N=10⁴ replay + embed-on-write | `t11-board-scale/RESULTS.md` §0 |
| bundle v0.1 + verifier + tamper + conformance | `t12-bundle-v0/RESULTS.md` §0; `BUNDLE-SCHEMA-v0.1.md` |
| fusion frontier, no dominance | `t13-score-fusion/RESULTS.md` §0; `PREREGISTRATION.md` |
| GPU Hamming look not exact | `t14-hamming-look/RESULTS.md` TL;DR |
| matched calibration negatives | `t15-matched-cal-neg/RESULTS.md` §0, §5; `PREREGISTRATION.md` |
| v0.2 demo 32/32, monitor alarm t=7 | `t16-v02-demo/RESULTS.md` §0 |
| reteach loop + trial→E− bundle | `t17-reteach-natural/RESULTS.md` §0, §5; `PREREGISTRATION.md` |
| v0 audit, overclaims, E1–E7 | `PRO-REVIEW-V0.md` §1, §3, §4, §5 |
| superseded spec rulings A1–A4, scoreboard | `SYNTHESIS-ADDENDUM.md` §A, §C |
| cross-family natural held-out (Seed-2.0-pro) | `t18-crossfamily-heldout/RESULTS.md` §0 |
| 6-unit bundle + verifier/tamper/conformance | `t19-bundle-6unit/RESULTS.md` §0 |
| LLM-judge headroom (597 t5 items) | `t20-llm-judge-headroom/RESULTS.md` §0 |
| v0.3 demo 36/36, 6-unit lesson, K=6 monitor | `t21-v03-demo-6unit/RESULTS.md` §0 |
| t22 slot/role gate; t23 teacher-student probe (in flight / not in this snapshot) | no RESULTS.md landed |

```bash
cd /home/proart/projects/tripartite-lfm/.research-cache/tutor-scout
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 TOKENIZERS_PARALLELISM=false
VENV=../embed-battery-minilm/venv/bin/python

# canonical judge + demo (fast)
$VENV t12-bundle-v0/verify_bundle_v0_1.py --bundle t12-bundle-v0/bundle_v0_1.json
$VENV t12-bundle-v0/test_tamper_v0_1.py
$VENV t16-v02-demo/v02.py                                   # ~19 s; 32/32 checks
$VENV t16-v02-demo/v02.py --fresh-replay                    # fresh-process replay
$VENV t19-bundle-6unit/verify_bundle_v0_1_6unit.py --bundle t19-bundle-6unit/bundle_v0_1_6unit.json --base-dir t19-bundle-6unit
$VENV t21-v03-demo-6unit/v03.py                             # ~29 s; 36/36 checks

# key evaluations (offline; cached LM outputs reused)
$VENV t5-natural-heldout/eval_frozen.py && $VENV t5-natural-heldout/test_t5.py
$VENV t18-crossfamily-heldout/evaluate.py && $VENV t18-crossfamily-heldout/test_t18.py
$VENV t8-killswitch/compute_features.py && $VENV t8-killswitch/evaluate.py
$VENV t9-calibration-pools/score_pinned.py && $VENV t9-calibration-pools/calibrate_eval.py
$VENV t15-matched-cal-neg/score_new.py && $VENV t15-matched-cal-neg/calibrate_eval.py
$VENV t17-reteach-natural/scripts/build_features.py && $VENV t17-reteach-natural/scripts/run_reteach.py

# board at N=10^4
$VENV t11-board-scale/run_t11.py                            # ~52 s

# calibration / monitor simulation
python3 calib-sim/sim.py                                    # ~13 s, deterministic
```
