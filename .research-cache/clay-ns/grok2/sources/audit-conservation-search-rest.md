# Conservation search-rest body audit (grok2)

Access date: **2026-12-30** (host local). Fetch window from `fetch-start.txt` and the last `fetch-log.jsonl` line: **2026-12-31T04:49:15Z–2026-12-31T05:01:53Z**. First log event 2026-12-31T04:49:29Z; `fetch-end.txt` 2026-12-31T05:01:53Z. Method recorded in `fetch-plan.json`: `raw.githubusercontent.com` HEAD, `github.com` HTML, and crates.io, User-Agent `grok-desk-research/1.0`. GitHub REST API was not used. Plan note: 403 is not 404.

This rest pass fetched the **58** names in `bodies-conservation-rest/fetch-plan.json`. `ESTATE-AUDIT.md` records the earlier conservation search as **20 of 204**. This note covers those 58 planned rest hits. It is not a census of all 204 search hits. `conservation-search-rest/names.json` lists 60 paged names and skips `lau-conservation-laws` and `conservation-spectral-core` as already fetched.

Stall: **none**. Fetch pid 2491719 exited. Log last line 2026-12-31T05:01:53Z. `fetch-end.txt` and `fetch-index.json` are present. Records: **58 / 58**.

This is one-lens file evidence, not a Clay verdict. Tests were not re-run. Labels: `[verified-by-fetch]`.

---

## Verdict

None of the 58 fetched rest names certifies a continuum conservation law, a Navier–Stokes residual, a 3D Leray projection, or a continuum regularity statement. `[verified-by-fetch]` A grep of every landed README and source body under `bodies-conservation-rest/raw/` found no `Navier`, `Stokes`, `Leray`, `incompressible`, or `continuum`. Landed implementing bodies check discrete budgets, ternary-agent ratios, graph-Laplacian scores, byte-entropy ratios, FLUX cycle limits, or music mappings. Thirty-one names landed README (and sometimes a manifest) while every guessed source path returned HTTP 404; those 404s are recorded as 404, and the README prose is not treated as an implementing body.

---

## Fetch inventory `[verified-by-fetch]`

| Item | Count |
|---|---:|
| Planned names | 58 |
| `record.json` files | 58 |
| README.md HTTP 200 | 58 |
| github.com HTML HTTP 200 | 55 |
| github.com HTML status 0 (`IncompleteRead`) | 3 |
| github.com HTML HTTP 404 | 0 |
| github.com HTML HTTP 403 | 0 |
| Names with at least one source path HTTP 200 | 27 |
| Names whose guessed source paths were all HTTP 404 | 31 |
| crates.io probes in the log | 63 |
| crates.io HTTP 200 (unique saved JSON) | 19 |
| crates.io HTTP 404 | 43 name/crate pairs in records |
| HTTP 403 anywhere in the log | **0** |
| Raw HTTP 404 bodies | 700, each 14 bytes (`404: Not Found`) |

HTML status 0 is a transport failure, not a 404 and not a 403:

- `lau-conservation-engine` HTML `IncompleteRead: IncompleteRead(326608 bytes read)` at 2026-12-31T04:52:37Z. README and `src/lib.rs` still HTTP 200.
- `screenpipe-conservation` HTML `IncompleteRead: IncompleteRead(461776 bytes read)` at 2026-12-31T04:53:50Z. README and `Cargo.toml` still HTTP 200.
- `lau-conservation-matrix` HTML `IncompleteRead: IncompleteRead(293832 bytes read)` at 2026-12-31T05:01:06Z. README and `src/lib.rs` still HTTP 200.

Raw 404 bodies were not saved as files. The log records status 404 and 14 bytes. Those rows are **404**, not empty implementations.

---

## 403 record

HTTP 403 count in `fetch-log.jsonl`: **0**. No `.status` file under `raw/` or `crates/` contains `403`. crates.io 403 from earlier 2026-12-30 host scans did not recur on this pass. `[verified-by-fetch]`

---

## 404 record

GitHub repo-name 404 for the 58 planned names: **none**. Every `README.md` returned HTTP 200. `[verified-by-fetch]`

crates.io HTTP 404 (repo-name probe, plus the `-rs` stripped name where the fetch script tried it):

`native-conservation-core`, `conservation-spectral-python`, `conservation-spectral-c`, `conservation-spectral-cuda`, `conservation-spectral-ptx`, `conservation-geometry`, `conservation-thesis`, `code-conservation`, `screenpipe-conservation`, `conservation-explorer`, `conservation-languages`, `luau-conservation`, `conservation-papers`, `conservation-api`, `conservation-cli`, `social-conservation`, `conservation-tension`, `conservation-enforcer`, `conservation-anomaly`, `conservation-conformance`, `si-conservation-wasm`, `conservation-spectral-apl`, `conservation-spectral-fortraniv`, `conservation-guardian-c`, `conservation-verify-c`, `conservation-spectral-chapel`, `conservation-spectral-fortran`, `conservation-spectral-js`, `conservation-spectral-lisp`, `conservation-spectral-mojo`, `si-conservation-python`, `gem-conservation-guardian`, `conservation-spectral-pascal`, `conservation-matrix-c`, `edge-conservation-worker`, `conservation-spectral-forth`, `conservation-spectral-vulkan`, `conservation-spectral-webgpu`, `conservation-spectral-asm`, plus stripped names `conservation-law-rs`, `conservation-matrix-rs`, `conservation-rhythm`, and `conservation-enforcer` (probed from `conservation-enforcer-rs`).

crates.io HTTP 200, not yanked: `conservation-law` 0.2.0, `conservation-core` 0.1.4, `conservation-verify` 0.2.1, `conservation-matrix` 0.1.0, `entropy-conservation-rs` 0.1.0, `entropy-conservation` 0.1.1, `lau-conservation-engine` 0.1.0, `lau-conservation-guard` 0.1.0, `spectral-conservation` 0.2.1, `conservation-protocol` 0.2.0, `cmidi-conservation` 0.3.0, `forge-conservation` 0.1.0, `conservation-compiler` 0.1.0, `fleet-conservation` 0.2.0, `conservation-lint` 0.1.0, `conservation-composer` 0.1.0, `conservation-enforcer-rs` 0.1.0, `conservation-rhythm-rs` 0.1.0, `lau-conservation-matrix` 0.1.0.

Guessed source-path 404s are listed per name in the table as `src probes 404`. Those 14-byte 404 responses are missing files, not empty crates.

---

## Table of every planned name

README and src columns are HTTP status. crates column is HTTP and `max_version` when a JSON body was saved. NS? is yes only if the landed body certifies a continuum conservation law, an NS residual, a 3D Leray projection, or a continuum regularity statement.

| Name | README / src HTTP | crates HTTP / version | What the fetched body actually implements | NS? |
|---|---|---|---|---|
| conservation-law | README 200; `src/lib.rs` 200; `src/main.rs` 404 | conservation-law 200 / 0.2.0 | `src/lib.rs` is a module index for γ + H = C (`src/lib.rs:3-17`). Implementing modules were not fetched. | no |
| conservation-law-rs | README 200; `src/lib.rs` 200 | conservation-law-rs 404; conservation-law 200 / 0.2.0 | Central-difference gradient and time derivative on a `Float` scalar (`src/lib.rs:19-43`). Modules `lagrangian` / `noether` were not fetched. Cargo name `conservation-law` 0.1.0. | no |
| conservation-core | README 200; `src/lib.rs` 200 | conservation-core 200 / 0.1.4 | f64 ledger law `\|γ+H−C\| ≤ tol` (`src/lib.rs:194-196`); graph diffusion `x ← x − dt L x` (`src/lib.rs:282-293`); Jacobi λ₂ (`src/lib.rs:316-323`). README says `spectral_gap` is a Jacobi reading, not a residual certificate (`README.md:162`). | no |
| native-conservation-core | README 200; src probes 404 (10) | native-conservation-core 404 | Makefile 200 names `src/conservation_core.c`, `src/ternary_alu.c`, `src/ternary_mac_kernel.cu` (`Makefile:13-28`). Those C/CUDA files were not probed and did not land. README claims γ + η = C in C/CUDA. | no |
| conservation-verify | README 200; `src/lib.rs` 200 | conservation-verify 200 / 0.2.1 | Module index for ternary-agent test harnesses (`src/lib.rs:9-21`). Implementing modules were not fetched. | no |
| conservation-spectral-python | README 200; src probes 404 (18) | conservation-spectral-python 404 | `pyproject.toml` 200 names package `conservation-spectral` 0.1.0 with numpy/scipy. README describes Laplacian eigenvalues and conservation ratios. Python source did not land. | no |
| conservation-spectral-c | README 200; src probes 404 (23) | conservation-spectral-c 404 | Makefile 200. README describes a header-only C spectral-graph library and a 5-vertex path example (`README.md:1-40`). Header `conservation_spectral.h` was not probed. | no |
| conservation-spectral-cuda | README 200; `src/conservation.cu` 200 | conservation-spectral-cuda 404 | float32 CUDA kernels: attribute×eigenvector projection, 1-D gradient, variance, Fiedler-sign Cheeger cut (`src/conservation.cu:21-37,75-99`). Graph spectral scores, not a PDE residual. | no |
| conservation-spectral-ptx | README 200; src probes 404 (16) | conservation-spectral-ptx 404 | Makefile 200. README describes hand-written PTX spectral kernels. `.ptx` probes returned 404. | no |
| conservation-matrix-rs | README 200; `src/lib.rs` 200 | conservation-matrix-rs 404; conservation-matrix 200 / 0.1.0 | Ternary {-1,0,+1} tracker. `verify_conservation` is `avoidance_std() < threshold` (`src/lib.rs:115-117`). Discrete population statistic. | no |
| entropy-conservation-rs | README 200; `src/lib.rs` 200 | entropy-conservation-rs 200 / 0.1.0; entropy-conservation 200 / 0.1.1 | Landed `src/lib.rs` is one line: `pub mod hodge_decomposition;` (`src/lib.rs:1`). README describes a discrete Hodge–Helmholtz split of an entropy-change matrix (`README.md:69-84`). That module body did not land. | no |
| lau-conservation-engine | README 200; `src/lib.rs` 200; `src/main.rs` 200; HTML 0 | lau-conservation-engine 200 / 0.1.0 | Per-agent f64 ledger: spend, earn, transfer, `verify_global` sums balances (`src/lib.rs:138-151`). Cargo 0.2.0 vs crates.io 0.1.0. | no |
| lau-conservation-guard | README 200; `src/lib.rs` 200 | lau-conservation-guard 200 / 0.1.0 | Spend/refund budget. `verify_conservation` checks spent + remaining + wasted against budget within `1e-9` (`src/lib.rs:356-379`). Cargo 0.2.0 vs crates.io 0.1.0. | no |
| conservation-geometry | README 200; src probes 404 (10) | conservation-geometry 404 | README describes Python visualization scripts for graph Laplacians. No source landed. | no |
| spectral-conservation | README 200; `src/lib.rs` 200 | spectral-conservation 200 / 0.2.1 | f64 coupling-matrix monitor. γ = λ₁−λ₂ of positive eigenvalues; I = γ + participation entropy (`src/lib.rs:183-196`). Header says the monitor measures variation of I and does not show conservation in general (`src/lib.rs:9-12`). | no |
| conservation-thesis | README 200; src probes 404 (10) | conservation-thesis 404 | README is thesis prose. No implementing source landed. | no |
| code-conservation | README 200; src probes 404 (10) | code-conservation 404 | README describes source-code graph conservation ratios. No implementing source landed. | no |
| screenpipe-conservation | README 200; src probes 404 (10); HTML 0 | screenpipe-conservation 404 | Landed `Cargo.toml` is the screenpipe workspace 0.3.351, repository `https://github.com/screenpipe/screenpipe` (`Cargo.toml:1-16`). README is screenpipe product HTML. No conservation checker landed. | no |
| conservation-explorer | README 200; src probes 404 (10) | conservation-explorer 404 | README describes a ternary-fleet cancellation visualization and residual δ(n) (`README.md:5,25`). No implementing source landed. | no |
| conservation-languages | README 200; src probes 404 (10) | conservation-languages 404 | README is γ + η = C prose across languages. Guessed root source paths 404. Language files under subdirs were not probed. | no |
| luau-conservation | README 200; src probes 404 (10) | luau-conservation 404 | README claims Roblox/Luau mass, energy, and momentum checks (`README.md:1-9`). `src/` Luau files were not probed. | no |
| conservation-papers | README 200; src probes 404 (10) | conservation-papers 404 | README lists three papers. No checker source landed. | no |
| conservation-api | README 200; src probes 404 (10) | conservation-api 404 | README describes a REST API for graph conservation ratios. No implementing source landed. | no |
| conservation-cli | README 200; `src/main.rs` 200; `src/lib.rs` 404 | conservation-cli 404 | CLI `si-conservation` 0.1.0. `cmd_prove` calls `conservation_identity` and prints `γ+η` vs C (`src/main.rs:169-174`). Module `conservation` was not fetched. | no |
| social-conservation | README 200; src probes 404 (10) | social-conservation 404 | README describes engagement conservation on stochastic-block graphs. No implementing source landed. | no |
| conservation-protocol | README 200; `src/lib.rs` 200; `src/main.rs` 200 | conservation-protocol 200 / 0.2.0 | `src/lib.rs` is a module index. `src/main.rs` builds a 3-node Laplacian, reads λ₂, and checks `6+4=10` (`src/main.rs:12-30`). Modules `laplacian` / `gossip` were not fetched. | no |
| cmidi-conservation | README 200; `src/lib.rs` 200 | cmidi-conservation 200 / 0.3.0 | Maps fleet budget drift to MIDI pitch, velocity, and chord quality (`src/lib.rs:1-27`). Music encoding of a budget, not a PDE. | no |
| conservation-tension | README 200; src probes 404 (10) | conservation-tension 404 | `pyproject.toml` 200 names `conservation-tension-engine` 0.2.0. README describes pitch-class tension. Python source did not land. | no |
| conservation-enforcer | README 200; src probes 404 (10) | conservation-enforcer 404 | `pyproject.toml` 200 names `conservation-enforcer` 0.2.6, FLUX bytecode enforcement for LLM outputs. Python source did not land. | no |
| forge-conservation | README 200; `src/lib.rs` 200 | forge-conservation 200 / 0.1.0 | Byte-stream CR = `min(H(output)/H(input), 1)` (`src/lib.rs:133-145`); `verify_conservation` compares that ratio to a threshold (`src/lib.rs:149-151`). | no |
| conservation-compiler | README 200; `src/lib.rs` 200 | conservation-compiler 200 / 0.1.0 | Ternary ops on `i8` vectors. A step is conserved when `\|after_sum − before_sum\| ≤ len` (`src/lib.rs:36-51`). | no |
| conservation-anomaly | README 200; src probes 404 (10) | conservation-anomaly 404 | `pyproject.toml` 200 names `conservation-anomaly` 0.1.0. README defines CR from a graph Laplacian. Python source did not land. | no |
| fleet-conservation | README 200; `src/lib.rs` 200; `src/main.rs` 200 | fleet-conservation 200 / 0.2.0 | Session scores γ and η; `conservation = gamma + eta` (`src/lib.rs:61-68`). Header says C is their sum and nothing forces C to be 1 (`src/lib.rs:3-10`). | no |
| conservation-conformance | README 200; src probes 404 (10) | conservation-conformance 404 | README describes cross-language spectral test vectors. No implementing source landed. | no |
| conservation-lint | README 200; `src/lib.rs` 200 | conservation-lint 200 / 0.1.0 | `lint_crate` extracts constants and runs `ConservationChecker` (`src/lib.rs:28-33`). Checker module body was not fetched. Header lists sum, test-count, and probability-sum checks (`src/lib.rs:7-11`). | no |
| conservation-composer | README 200; `src/lib.rs` 200 | conservation-composer 200 / 0.1.0 | Landed body is MIDI helpers plus module index (`src/lib.rs:76-100`). Header defines CR = λ₂/λₙ as a music-style knob (`src/lib.rs:7-9`). Eigen/graph modules were not fetched. Cargo 0.2.0 vs crates.io 0.1.0. | no |
| conservation-enforcer-rs | README 200; `src/lib.rs` 200 | conservation-enforcer-rs 200 / 0.1.0; conservation-enforcer 404 | FLUX VM policy must `HALT` within a cycle budget. LLM text is not inspected (`src/lib.rs:1-12,178-199`). Cargo 0.2.0 vs crates.io 0.1.0. | no |
| si-conservation-wasm | README 200; `src/lib.rs` 200 | si-conservation-wasm 404 | WASM glue: panic hook and a greet string naming γ + η = total_budget (`src/lib.rs:8-18`). Module `conservation` was not fetched. | no |
| conservation-spectral-apl | README 200; `conservation.apl` 200 | conservation-spectral-apl 404 | Rayleigh quotient `‖L a‖² / ‖a‖²` (`conservation.apl:21-26`). Graph smoothness score. | no |
| conservation-spectral-fortraniv | README 200; src probes 404 (14) | conservation-spectral-fortraniv 404 | README lists FORTRAN IV spectral routines. `.f` / `.for` probes 404. | no |
| conservation-guardian-c | README 200; src probes 404 (23) | conservation-guardian-c 404 | Makefile 200. README describes CPU/memory/disk budget monitoring with EMA and regression. C source probes 404. | no |
| conservation-verify-c | README 200; src probes 404 (23) | conservation-verify-c 404 | README claims ternary avoidance-ratio checks across scales (`README.md:1-12`). C source probes 404. | no |
| conservation-spectral-chapel | README 200; src probes 404 (14) | conservation-spectral-chapel 404 | Makefile 200. README describes Chapel spectral SDK 0.1.0. `.chpl` probes 404. | no |
| conservation-spectral-fortran | README 200; `src/conservation.f90` 200 | conservation-spectral-fortran 404 | double-precision graph CR as variance of the projected-attribute gradient (`src/conservation.f90:29-68`); spectral gap as largest consecutive eigenvalue gap (`src/conservation.f90:71-84`). | no |
| conservation-spectral-js | README 200; src probes 404 (15) | conservation-spectral-js 404 | README describes a TypeScript spectral SDK. `.js` probes 404. | no |
| conservation-spectral-lisp | README 200; `conservation.lisp` 200 | conservation-spectral-lisp 404 | Graph CR as gradient variance of the projected attribute (`conservation.lisp:172-184`); spectral gap as largest consecutive gap (`conservation.lisp:194-201`). Uses packages `conservation-matrix` and `conservation-symbolic`, which were not fetched. | no |
| conservation-spectral-mojo | README 200; src probes 404 (14) | conservation-spectral-mojo 404 | README states an on-box 2026-10-01 note that the eigen layer is booked-defective. `.mojo` probes 404. | no |
| si-conservation-python | README 200; `src/lib.rs` 200 | si-conservation-python 404 | PyO3 module exporting Budget / FleetBudget / ConservationGauge for γ + η = total_budget (`src/lib.rs:6-21`). Modules `conservation` and `types` were not fetched. | no |
| conservation-rhythm-rs | README 200; `src/lib.rs` 200 | conservation-rhythm-rs 200 / 0.1.0; conservation-rhythm 404 | Module index for γ + H = C rhythmic energy (`src/lib.rs:1-10`). Implementing modules were not fetched. crates.io `repository` field is null. | no |
| gem-conservation-guardian | README 200; src probes 404 (10) | gem-conservation-guardian 404 | README describes a Ruby Budget → Profile → Detect → Report gem. No implementing source landed. | no |
| conservation-spectral-pascal | README 200; `conservation.pas` 200 | conservation-spectral-pascal 404 | Per-node outflow/inflow ratios on a Laplacian, threshold `1e-10` (`conservation.pas:243-270`); Cheeger estimate `√(2 λ₂)` (`conservation.pas:305-310`). | no |
| conservation-matrix-c | README 200; src probes 404 (23) | conservation-matrix-c 404 | README describes ternary γ + η = C checks in C. C source probes 404. | no |
| lau-conservation-matrix | README 200; `src/lib.rs` 200; `src/main.rs` 200; HTML 0 | lau-conservation-matrix 200 / 0.1.0 | `src/lib.rs` re-exports Birkhoff, Sinkhorn, conservation-flow, and stochastic-process modules (`src/lib.rs:1-15`). Those module bodies were not fetched. | no |
| edge-conservation-worker | README 200; src probes 404 (10) | edge-conservation-worker 404 | README describes a Cloudflare Worker checking sum, Shannon entropy, and `det(A)=det(Aᵀ)` (`README.md:1-18`). Worker source did not land. | no |
| conservation-spectral-forth | README 200; src probes 404 (15) | conservation-spectral-forth 404 | README describes Forth Laplacian / power-iteration / CR. `.fs` / `.fth` probes 404. | no |
| conservation-spectral-vulkan | README 200; src probes 404 (12) | conservation-spectral-vulkan 404 | README describes Vulkan compute Laplacians and Fiedler vectors. Shader and host source probes 404. | no |
| conservation-spectral-webgpu | README 200; src probes 404 (13) | conservation-spectral-webgpu 404 | README points at `index.html` and WGSL. Those paths were not successfully landed. | no |
| conservation-spectral-asm | README 200; src probes 404 (15) | conservation-spectral-asm 404 | Makefile 200. README lists x86-64 AVX2 spectral routines. `.s` / `.asm` probes 404. | no |

NS? is **no** on every row.

---

## Landed implementing bodies — what they check

These notes cite only files that landed in this fetch.

**Discrete two-term budgets.** `conservation-core` `Law::holds` tests `|γ + H − C| ≤ tol` in f64 (`src/lib.rs:194-196`). `fleet-conservation` adds normalized γ and η (`src/lib.rs:61-68`). `lau-conservation-guard` checks ledger totals within `1e-9 * budget` (`src/lib.rs:360-379`). `lau-conservation-engine` sums account balances (`src/lib.rs:138-151`). None of these is a continuum conservation law.

**Graph spectral scores.** `conservation-core` builds `L = D − A` and returns Jacobi λ₂ (`src/lib.rs:297-323`). CUDA, Fortran, Lisp, Pascal, and APL ports compute graph CR, consecutive-eigenvalue gaps, or Fiedler Cheeger cuts in float32 or double. `spectral-conservation` sets γ = λ₁ − λ₂ on positive eigenvalues of a coupling matrix and adds participation entropy (`src/lib.rs:183-196`). The crate header states that I depends on C alone and that the monitor does not show conservation in general (`src/lib.rs:9-12`).

**Ternary and byte scores.** `conservation-matrix-rs` treats conservation as avoidance-ratio standard deviation below a threshold (`src/lib.rs:115-117`). `conservation-compiler` accepts a ternary step when the integer sum moves by at most the vector length (`src/lib.rs:46-47`). `forge-conservation` uses a Shannon-entropy ratio of byte strings (`src/lib.rs:133-145`).

**Non-numeric “conservation”.** `conservation-enforcer-rs` admits LLM text when a FLUX policy halts within a cycle limit (`src/lib.rs:178-199`). `cmidi-conservation` maps budget drift to MIDI (`src/lib.rs:1-27`).

**Module indexes.** Several landed `src/lib.rs` files only declare modules: `conservation-law`, `conservation-verify`, `conservation-protocol`, `conservation-rhythm-rs`, `entropy-conservation-rs`, `lau-conservation-matrix`, `si-conservation-python`, `si-conservation-wasm`, `conservation-lint`, `conservation-composer`. The implementing modules were outside the guessed path list.

A source grep for interval arithmetic, `i128`, and `no_std` was not required for the NS question. The landed numeric paths quoted above are f64, float32, double precision, or integer sums.

---

## Gaps and seams

1. **31 of 58 names have no landed source.** The fetch guessed common and language-hint paths. HTTP 404 on those guesses means the file was absent at that path. It does not prove the repository has no source. `native-conservation-core` Makefile names `src/conservation_core.c`, which was not in the probe list.
2. **Module bodies missing** on the index crates listed above. `entropy-conservation-rs` README describes a Hodge–Helmholtz split; landed `src/lib.rs` is `pub mod hodge_decomposition;`.
3. **`conservation-cli`** landed `src/main.rs`, which calls `conservation_identity`; `src/lib.rs` is 404 and `src/conservation.rs` was not probed.
4. **HTML IncompleteRead (status 0)** on three names. Raw README still 200. Status 0 is recorded separately from 404 and 403.
5. **Version seams.** GitHub `Cargo.toml` is ahead of crates.io for `lau-conservation-engine` 0.2.0 vs 0.1.0, `lau-conservation-guard` 0.2.0 vs 0.1.0, `conservation-composer` 0.2.0 vs 0.1.0, and `conservation-enforcer-rs` 0.2.0 vs 0.1.0. `conservation-law-rs` Cargo name is `conservation-law` 0.1.0; crates.io `conservation-law` 0.2.0 points at `SuperInstance/conservation-law`.
6. **`screenpipe-conservation`** landed the screenpipe workspace manifest and README. The conservation search hit is a name collision with that tree.
7. **`conservation-rhythm-rs`** crates.io JSON has `"repository": null`.
8. **Search coverage.** Prior estate note: 20 of 204. This plan: 58 names. This note does not list or fetch the remaining search hits.
9. **404 bodies** were logged at 14 bytes for raw GitHub and 65–80 bytes for crates.io. They were not written as body files. They remain 404 records.
10. An earlier contents-API cache exists under `conservation-search-rest/`. This audit used only `bodies-conservation-rest/` raw, crates, log, and plan.

Tests were not re-run. crates.io tarball bytes were not compared to GitHub HEAD. No clone. No git.

One-lens evidence from this fetch. A later blind re-run is expected.
