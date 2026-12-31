# FLEET-MATH-REMAIN-AUDIT — parent re-fetch of PROLOGUE, EPILOGUE, Chapter 9, and zhc-yang-mills

Access date: 2026-12-30. Lane: grok2. Parent window: `2026-12-31T05:54:09Z`–`05:54:43Z`. Cache: `sources/converge-20261230/parent-recheck-fleet-math-remain/`. Method: GitHub HTML root trees, then `raw.githubusercontent.com`. HEAD 404 retried `master` then `main`. No clones. No `cargo test`. `zhy.py` was not executed. Every sharp row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

The fleet-math-remain worker SUMMARY covered the same six raw bodies. This file records the parent re-fetch. All six parent raw bodies byte-matched the worker cache. The two parent HTML trees returned HTTP 200 and the same byte counts as the worker trees; the HTML bytes themselves were not identical. `ESTATE-AUDIT.md` is unchanged.

## Verdict `[verified-by-fetch]`

Parent status rows: **20**. HTTP 200: **8**. HTTP 404: **12**. HTTP 403: **0**.

The 8 HTTP 200 rows are 2 HTML trees plus `PROLOGUE.md`, `EPILOGUE.md`, `CHAPTER-9-PHYSICS-BRIDGE.md`, `README.md`, `theory.md`, and `zhy.py`. The 12 HTTP 404 rows are `zhc-yang-mills` `Cargo.toml`, `pyproject.toml`, `src/lib.rs`, and `RESULTS.md`, each on HEAD, `master`, and `main`.

Case-insensitive token scan of the six parent raw bodies:

| Token | Hits |
|---|---:|
| Navier | 0 |
| Stokes | 0 |
| Leray | 0 |
| incompressible | 0 |
| continuum | 23 |
| residual | 0 |

None of the six parent raw bodies states a Navier–Stokes equation or an NS residual formula. The continuum hits are 2-D U(1) Yang–Mills lattice language.

## Sharp cites `[verified-by-fetch]`

| Body | What the parent fetch shows |
|---|---|
| `fleet-math-foundations/CHAPTER-9-PHYSICS-BRIDGE.md` | Conjecture 9.1 starts `:9`. Limit formula `:11` `lim S_ZHC(Γ_n) = S_YM(M) = ∫_M tr(F ∧ *F)`. Wilson action `:25`. Theorem 9.2 `:29`. Continuum Wilson limit `:39-41`. Open Problem 9.1 `:211` still asks to prove Conjecture 9.1. |
| `fleet-math-foundations/EPILOGUE.md` | `:80` says the numerical proof confirms Open Problem 1.1, with 64×64 error 0.06 and rate `O(1/N^0.68)`. `:84` marks the continuous limit **PROVEN NUMERICALLY**. `:96` repeats `O(1/N^0.68)`. `:98` says error ≤ 6% at N = 64. |
| `fleet-math-foundations/PROLOGUE.md` | `:18` dates Pythagorean48 to 2025. |
| `zhc-yang-mills/README.md` | `:3-5` names the Chapter 9 conjecture. `:30` `Continuum S_YM = 0.789568`. `:47` `Convergence rate: O(1/N^0.59)`. `:66` `Pure Python 3`. |
| `zhc-yang-mills/theory.md` | `:22` `S_YM = ½ ∫_M F² d²x`. `:41` `S_ZHC = Σ_□ (1 − cos θ_□)`. `:63` boxed `S_ZHC / a² → S_YM`. `:105` `0.08π² ≈ 0.789568`. |
| `zhc-yang-mills/zhy.py` | `:153` `S_ZHC = sum (1 - cos(theta))`. `:184` exact continuum `S_YM`. `:192` returns `0.08 * math.pi * math.pi`. |

Parent HTML for `fleet-math-foundations` contains `CHAPTER-9-PHYSICS-BRIDGE.md`, `PROLOGUE.md`, `EPILOGUE.md`, and `implementations`. It does not contain `CHAPTER-9.md`. Parent HTML for `zhc-yang-mills` contains `README.md`, `theory.md`, and `zhy.py`. It does not contain `Cargo.toml` or `RESULTS.md`.

## Rate disagreement `[verified-by-fetch]`

`zhc-yang-mills/README.md:47` prints convergence rate `O(1/N^0.59)`. `EPILOGUE.md:80` and `:96` print `O(1/N^0.68)`. Chapter 9 `:211` still lists Yang–Mills convergence as an open problem. The epilogue calls the same limit proven numerically.

## Gaps

- `zhy.py` was not executed. The README table was not recomputed.
- `fleet-math-foundations/implementations/` was not fetched.
- Chapters other than Chapter 9 were not re-fetched in this parent pass. Chapter 11 was parent-fetched earlier in `ESTATE-UNREAD-REMAIN-AUDIT.md`.
- HTML trees were re-fetched HTTP 200 and were not byte-identical to the worker HTML cache.

## Seams

1. `zhy.py` can sum a 2-D U(1) ZHC action today. That receipt is a lattice gauge comparison.
2. Chapter 9 still calls Yang–Mills convergence a conjecture. The epilogue calls the same limit proven numerically, and the README rate `0.59` disagrees with the epilogue rate `0.68`.
