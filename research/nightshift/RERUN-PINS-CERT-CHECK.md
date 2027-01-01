# RERUN-PINS-CERT-CHECK — parent re-read of saved pin bodies

Access date 2026-12-30. Parent re-read of the saved bodies under `raw/rerun-pins-cert-20261230/`. `RERUN-PINS-CERT.md` and `RERUN-ECOSYSTEM.md` were left unchanged. No lake build.

Fetch window on the saved clock: `2026-12-31T04:46:08Z`–`2026-12-31T04:46:56Z`.

## Fields that matched the saved bodies

- OpenAI repo JSON: stars 2173, `pushed_at` `2026-09-10T15:14:13Z`, default branch `main`. The saved body is compact JSON, so the note’s spaced quotes are a reprint of those fields.
- `lean-toolchain`: `leanprover/lean4:v4.34.0-rc2`.
- `lakefile.toml`: `rev = "v4.34.0-rc2"`. `lakefile.lean` status 404.
- `formalization.yaml`: `sorry_count: 0`, `self-assessed`, `navier_stokes_breakdown_R3`.
- `lake-manifest.json`: mathlib `85e3a25e006c35636f0e53b0e9296caca2685bc0`, Comparator `19e111e2141cf333c7daff0f64c5f24acc91dd2e`.
- Actions body contains `"total_count":0`.
- Buckmaster repo JSON: stars 503, `pushed_at` `2026-11-20T13:33:18Z`.
- Buckmaster README contains `The certificate whose hash the paper gives is not in this repository` and `The patched package was not rebuilt when this repository was assembled.`
- Recursive tree: `truncated` false, 2305 entries, 2285 blobs, 0 paths containing `numerical`, 11 certificate paths, 15 residual paths.
- Papex `result.json`: `f9e8bc5` appears 3 times, each as `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`. Kernel lines `nanoda kernel accepts the solution` and `Lean default kernel accepts the solution` are present.
- sunnyspot `AUDIT_REPORT.md` contains `**PASS**`, `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538`, and `does **not** assert official Clay recognition`.
- rayman `RESULTS.md` contains `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`, `11,424 jobs`, and `nanoda accepts`.
- sunnyspot stars 0, pushed `2026-12-23T16:57:07Z`. rayman stars 1, pushed `2026-09-11T14:51:47Z`.

## Limits

README, yaml, audit, rebuild, and Papex JSON remain published claims. This check did not rebuild Lean. Not a Clay decision. Committed `RERUN-ECOSYSTEM.md` still labels several of these rows `[reported-from-lane-notes]`.
