# CUDA-ESTATE-REMAIN-AUDIT-CHECK-VERIFY — parent re-read of the CUDA remain check

Parent verify UTC: **2026-12-31T07:10Z**. Original note: `CUDA-ESTATE-REMAIN-AUDIT.md` (226 lines, 21,797 bytes, sha256 `be5fe7bd9a397e040baead643eef382d45ed74220056fd5e0bd616157886187f`). Check: `CUDA-ESTATE-REMAIN-AUDIT-CHECK.md` (50 lines, sha256 `64fb0832a6db63fc49b2fa606499eb79c40f3d3cfaf6d8909305b0aebf1109af`). Both left unchanged. `ESTATE-AUDIT.md` left unchanged (157 lines, sha256 `835ba08a2949b700ebc3d42e2c3c3cb15a87adcde23d96f7b20dbff55b1dba77`). Cache `sources/converge-20261230/cuda-estate-remain/` file count **433**, no `.pyc`. Claim-binder design files were not read. No git. No clone. No cargo test. No GPU compile. No kernel launch. No new HTTP fetch. HTTP 403 is not HTTP 404. Status 000 is neither. One-lens evidence, not a Clay verdict.

`CUDA-ESTATE-REMAIN-AUDIT-CHECK-VERIFY.md` was absent before this write.

## Matched `[measured]`

- Status files: **85**. First-line codes: 77 × `200`, 8 × `404`. Sidecars: 85 `.body`, 85 `.status`, 85 `.headers`, 85 `.err`, 85 `.url`. `meta/http-counts.json` records the same 85 / 77 / 8 split. `meta/fetch-start.txt` is `2026-12-31T06:58:08Z`. `meta/fetch-end.txt` is `2026-12-31T06:59:43Z`.
- The eight HTTP 404 rows are crates.io lookups. Bodies are `{"errors":[{"detail":"crate \`<name>\` does not exist"}]}`.
- Opened raw bodies: **53**. Case-insensitive scan of those 53 bodies for `navier`, `stokes`, `leray`, `incompressible`, `continuum`, `residual`: **0** hits and **0** files for every token.
- Saved listing `sources/converge-20261230/lattice-estate-remain/repo-list/all-names.json` has **5600** dicts and **5598** unique `name` values. `name` contains `cuda`: **164**. `name` contains `gpu`: **31**. Listing `language` = `Cuda`: **39**.
- Case-sensitive union (`name` cuda/gpu, language `Cuda`, or `CUDA`/`GPU` in description): **322**. Case-insensitive description match: **325**. The note prints **317**. The check’s 322 / 325 recount matches this parent recount. The 317 print stays unsmoothed.
- `fleet_constraint_kernel.cu.body` line 39 is `float evaluate_constraint(`. Line 108 is `}`. That cite matches.
- `kernels/thread_as_room.cu.body` lines 19-23 are the kernel signature. Line 25 is `// Each thread processes one room`. Line 26 assigns `room_id`. The check’s thread-as-room cite matches this parent re-read. The note’s `:19-23` range stops before that comment.

## Disagreement left unsmoothed

The check says `fleet_constraint_kernel.cu` line 137 is `// One block per device` and line 138 is `int dev_idx = blockIdx.x`. Parent re-read of the saved body:

- line 127: `template <int MAX_CONSTRAINTS>   // compile-time bound for shared memory sizing`
- lines 128-135: the kernel signature through `{`
- line 136: `    // One block per device`
- line 137: `    int dev_idx = blockIdx.x;`

The note’s `:127-135` range still stops before the one-block comment. The check’s 137 / 138 line numbers do not match the saved body. Those two readings stay beside each other. The one-block reading itself holds on line 136.

## Verdict

No opened body certifies a continuum Navier–Stokes residual. The 53-body token scan, the 85-status census, the crates.io 404 split, and the `fleet_constraint_kernel.cu:39-108` margin cite match the saved cache. The note’s candidate-union 317 print does not match the listing recount of 322. The note’s `:127-135` and `thread_as_room.cu:19-23` ranges do not cover the cited comments. The check’s fleet comment line numbers 137 / 138 do not match the saved body lines 136 / 137. Commit-safe: **no**. The original note and the check were not edited. `ESTATE-AUDIT.md` was not edited. Kernels were not compiled or launched. Not a Clay verdict.
