# OPENCL-ESTATE-AUDIT-CHECK — parent re-read of the four OpenCL repos

Parent-check UTC: 2026-12-31T06:53Z. Note: `OPENCL-ESTATE-AUDIT.md`, 235 lines. First parent read saw sha256 `4c13e3cf95c434d60ba9b57ac8c3d07e49466fe3283880f454e3e075158032dc`. Re-hash at 2026-12-31T06:53:20Z: sha256 `967c7d8b145e2c8a3bf8b54696ce034ac6ad82dddce2492333cf6c2bb36bc171`, still 235 lines, mtime `2026-12-31T06:52:02Z`. The earlier bytes were not recovered. The re-opened cites below were read against the later hash. Original note left unchanged. Cache: `sources/converge-20261230/opencl-estate/`. No git. No clone. No OpenCL compile. No kernel launch. No README edit. Claim-binder design files were not read. HTTP 403 is not HTTP 404. Status 000 is neither. Raw bodies are `*.body` files. One-lens evidence, not a Clay verdict.

`OPENCL-ESTATE-AUDIT-CHECK.md` was absent before this write.

## Matched `[measured]`

- First-line recount of every `*.status` sidecar under the cache: 61 files = 57 HTTP 200 + 4 HTTP 404. HTTP 403: 0. Status 000: 0. The four 404 files are `crates/tile-opencl.status`, `crates/conservation-spectral-opencl.status`, `crates/lau-math-opencl.status`, and `crates/grand-pattern-opencl.status`.
- The four crates.io bodies are `{"errors":[{"detail":"crate \`<name>\` does not exist"}]}`.
- Cache file count 313. No `.pyc`.
- Independent case-insensitive scan of the opened `raw/**/*.body` files: `navier` 0, `stokes` 0, `leray` 0, `incompressible` 0, `continuum` 0, `residual` 5 line hits in 4 files. The five lines match the note: `conservation-spectral-opencl` README.md:40, `kernels/power_iteration.cl:83`, `kernels/power_iteration.cl:131`, `src/conservation_spectral_cl.c:510`, `include/conservation_spectral.h:354`.
- Sharp cites re-opened on the saved bodies:
  - `tile-opencl` README.md:3 names portable OpenCL acceleration for ternary kernels. README.md:38 starts `__kernel void search_topk(`. README.md:129 is `MIT`.
  - `tile-opencl` `src/kernel_search.cl:25` is `__global const float *db_vectors,`.
  - `conservation-spectral-opencl` README.md:38 is the Rayleigh-style `α(G,a)` row. README.md:40 is the residual-analysis row.
  - `kernels/conservation.cl:45` starts the projection loop. Line 51 is `*ratio_out = var;`.
  - `lau-math-opencl` README.md:8 says tiled 16×16 matrix multiply. README.md:18 says headers are bundled under `inc/CL`.
  - `lau_cl_matrix.c:9` starts the `matmul_tiled` kernel string. Line 22 is `C[row * N + col] = sum;`.
- Live table HEAD SHAs match `meta/summary.json`: `tile-opencl` `d74199bfa315c6c6175540a3baa72d89553ec30d`, `conservation-spectral-opencl` `6e0f4f40b4174c27e447c6ba8f970f1a5e6b7de6`, `lau-math-opencl` `4b0c411be417300f41e4f4558f5d5a1016e83c09`, `grand-pattern-opencl` `f6dd36e0856a45846466e2fd4b5d361e0409ed15`.
- Verdict sentence matches the opened bodies: no opened body certifies a continuum Navier–Stokes residual. The residual hits are a graph-deflation matrix and a README anomaly-table phrase.

## Disagreements, left unsmoothed

- The note records README-versus-kernel disagreements and does not smooth them: tile MIT versus GitHub Apache-2.0; tile ternary `char` search excerpt versus float `kernel_search.cl`; conservation Rayleigh formula versus variance kernel; lau-math tiled 16×16 README versus dense `matmul_tiled` loop. Those splits stay on the note.
- `grand-pattern-opencl` still has ten unopened host/test implementing paths under the 12-body cap. Those files stay unread.
- This check re-opened the sharp cites named above. It did not re-open every line range in the note.

## Verdict

The HTTP census, the residual-token scan, the re-opened sharp cites, and the NS-residual verdict match the saved cache. Commit-safe: **yes**, as one-lens evidence beside the unchanged note. Kernels were not compiled or launched. Not a Clay verdict.
