# ESTATE-UNREAD-FAMILY-r3-CHECK — parent re-read of the CUDA-search remainder note

Parent-check UTC: **2026-12-31T06:45Z**. Original: `ESTATE-UNREAD-FAMILY-r3.md` (156 lines, sha256 `19c6e66d9134002f57700b17c0bc66dc7f2c99cc9ccaaa3c3b20133bc50eb031`). Original left unchanged. `ESTATE-AUDIT.md` and `ESTATE-UNREAD-FAMILY-r2.md` left unchanged. Cache named by the note: `sources/converge-20261230/estate-unread-family-r3/`. Claim-binder design files were not read. No git. No clone. No cargo test. No GPU compile. No new HTTP fetch. HTTP 403 is not HTTP 404. Status 0 is neither. One-lens evidence, not a Clay verdict.

`ESTATE-UNREAD-FAMILY-r3-CHECK.md` was absent before this write.

## Matched `[measured]`

- Search page 1: HTTP 200, `total_count` 110, `incomplete_results` false, 100 items. Page 2: HTTP 200, `total_count` 110, 10 items. `search/remain-names.txt` has 100 names, first `cudaclaw`, last `flux-importer`.
- Status files under the r3 cache: **820**, all first-line HTTP 200. Split: `search/` 2, `repos/` 100, `trees/` 100, `raw/` 618. HTTP 404: 0. HTTP 403: 0. Status 0: 0.
- `meta/http-counts.json` records API 202 × 200 and raw first-wave 348 × 200. `meta/followup-http-counts.json` records 270 × 200. 348 + 270 = 618.
- `meta/fetch-start.txt` is `2026-12-31T06:12:06Z`. `meta/fetch-end.txt` is `2026-12-31T06:26:33Z`. `meta/followup-start.txt` is `2026-12-31T06:27:24Z`. `meta/followup-end.txt` is `2026-12-31T06:32:49Z`.
- Raw status mtimes: 348 at or before 06:26:33Z, first 06:12:36Z, last 06:26:33Z; 270 at or after 06:27:24Z, first 06:27:25Z, last 06:32:49Z.
- All 100 recursive trees parsed. Truncated true: **0**. Remain names and `raw/` directories are the same 100 names.
- `SuperInstance` tree: truncated false, 863 entries, 727 blobs. `flux-tensor-midi` tree: truncated false, 7076 entries, 6041 blobs. `cuda-claw` tree: 4 blobs, `CHARTER.md`, `DOCKSIDE-EXAM.md`, `LICENSE`, `README.md`. `jetsonclaw1` tree: 3 blobs, `.gitignore`, `LICENSE`, `README.md`.
- Raw bodies that are not sidecars: **618**. Case-insensitive scan for `navier`, `stokes`, `leray`, `incompressible`: **0**. `continuum`: **1**, at `raw/SuperInstance/README.md:250`, a link to `continuum-runtime`.
- Opened-body counts re-read from `raw/` match the note’s per-name table for the named rows, including `cudaclaw` 12, `snapkit-cuda` 32, `lau-math-cuda` 8, `flux-tensor-midi` 245, `conservation-languages` 20, `cuda-claw` 3, `jetsonclaw1` 1, and `SuperInstance` 13.
- Sharp cites re-opened: `lau_heat_kernel_cuda.cu:2` is the `e^{-tL}` sentence. `lau_laplacian_cuda.cu:2-4` is the graph Laplacian / CSR sentence. `conservation-spectral-cuda` `src/laplacian.cu:95` is `L = D - W`. `src/eigen.cu:4` says `dsyevd`. Line 205 calls `cusolverDnSsyevd`. `gpu-persistent-homology` `src/h0_persistence.cu:4-10` is union-find H0. `marine-gpu-edge` `src/sonar_beamformer.cu:7-10` writes the delay-and-sum formula. `snapkit-cuda` `src/eisenstein_snap.cu:5-6` prints the `H¹ = 0 guarantee` sentence. `oxide-energy-balance` `src/lib.rs:3-5` and `:8` match. `conservation-languages` `lean/CONSERVATION_PROOF_SKETCH.lean:172` is `theorem conservation_law`. Line 175 is `mutualInfo X g + condEntropy X g = ternaryEntropy`. Line 208 is `sorry`. The file has 16 `sorry` tokens. `cuda-claw` `README.md:1-3` and `CHARTER.md:4` match. `jetsonclaw1` `README.md:1-3` matches. `cuda-constraint-checker` `src/constraint_checker.cu:10-18` is the int8 bounds kernel. `cudaclaw` `kernels/executor.cu:4-7` is the persistent GPU kernel sentence. `eisenstein-cuda` `include/eisenstein.cuh:6` is the Eisenstein norm.
- No opened implementing body in this recount certifies a continuum operator or a Navier–Stokes residual.

## Disagreements, left unsmoothed

- The note’s `SuperInstance` row and gaps say the pass opened README plus 12 `fleet-metrics` sources. The saved `raw/SuperInstance/` bodies are 13 files: `README.md`, six `fleet-metrics/src` files, and six recipe verify bins (`RECIPES` three and `recipes` three). `meta/opened.json` lists those 12 non-README paths and does not list README. The 12-file count matches. The “12 fleet-metrics sources” description does not.
- The note’s `flux-tensor-midi` row says `245 CUDA/Lean + first-wave 12`. The gaps say the pass opened 244 CUDA/PTX files, one Lean file, and the first-wave 12 bodies. Saved `raw/flux-tensor-midi/` bodies are **245**: 244 CUDA-like names plus `research__XOR-ISOMORPHISM-PROOF.lean`. `meta/opened.json` lists 12 first-wave paths. `meta/followup-opened.json` lists 233 later `flux-tensor-midi` paths. 12 + 233 = 245. The first-wave 12 sit inside the 245. They are not an extra 12.
- Several sharp cites are range cites whose first line is a file header or comment opener. Heat-kernel sentence is line 2; the note cites `:1-2`. Laplacian sentence is line 2; the note cites `:1-3`. Snapkit `H¹` sentence is lines 5-6; the note cites `:3-6`. Executor persistent-kernel sentence is lines 4-7; the note cites `:1-6`. The quoted sentences match. The range starts do not.
- `meta/opened.json` and `meta/followup-opened.json` saved paths name `estate-unread-family-r2/raw/`, not the r3 cache named by the note. r3 `raw/` and r2 `raw/` each hold 618 bodies. Every common path has the same md5. Earliest and latest raw mtimes are the same on both trees: `2026-12-31T06:12:35Z` and `2026-12-31T06:32:49Z`. The note’s r3 cache name and the metadata saved-path root stay beside each other.
- `conservation-languages` first-wave `opened.json` lists 11 paths. Follow-up lists 9. Saved raw bodies are 20. 11 + 9 = 20. The note’s opened count 20 matches the raw directory.

## Verdict

The 100-name remainder, the 820 HTTP 200 status census, the zero NS-token scan except the SuperInstance README link, and the re-opened sharp sentences match the saved r3 cache. The SuperInstance body description, the flux-tensor-midi first-wave addend, the range-cite starts, and the metadata saved-path root do not match the note’s wording. Commit-safe: **no**. The original note was not edited. GPU kernels were not compiled. `ESTATE-AUDIT.md` left unchanged. Not a Clay verdict.
