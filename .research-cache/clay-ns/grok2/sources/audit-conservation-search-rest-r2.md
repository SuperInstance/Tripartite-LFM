# Estate audit: remaining SuperInstance conservation search hits (r2)

Access date: **2026-12-30** (host local). Live fetch window: **2026-12-31T04:40:29Z** through **2026-12-31T05:34:52Z**. The named output `audit-conservation-search-rest.md` was present at write time, so this note is the r2 path. Raw bodies from this pass sit under `sources/converge-20261230/conservation-search-rest/`.

Method: `gh api -X GET search/repositories -f q='user:SuperInstance conservation' -F per_page=20 -F page=N` for pages 2, 3, and 4. For each new name: `gh api repos/SuperInstance/<name>`, `commits/<default>`, recursive `git/trees/<branch>?recursive=1`, `contents/RESULTS.md`, `contents/Cargo.toml`, `contents/pyproject.toml`, `contents/README.md`, and implementing source selected from the tree. No clone. No git. No `cargo test`. GitHub calls were paced. HTTP 403 waited on `X-RateLimit-Reset` and retried.

This is one-lens file evidence, not a Clay verdict and not an NS certification. Labels: **[verified-by-fetch]** for HTTP, metadata, and source bytes read on this pass; **[unverified]** where a claim is only in prose or was not re-executed.

---

## Verdict

None of the 58 newly fetched conservation search hits certifies a continuum conservation law or a Navier–Stokes residual. [verified-by-fetch] Across these trees, implementing source checks discrete graph spectra, conservation ratios, γ+η=C or γ+H=C ledger sums, token/CPU/memory budgets, ternary-agent totals, Shannon-entropy ratios, FLUX cycle limits, or language-port copies of the spectral SDK. `conservation-law` computes a component-sum residual `total - component_sum` in `f64` (`src/law.rs:97-98`). `conservation-core` audits ledger drift against a snapshot (`src/lib.rs:145-160`). `conservation-law-rs` monitors Noether charge drift on a finite agent trajectory (`src/noether.rs:218-247`). `si-conservation-wasm` `check` returns `true` because `gamma + eta` equals `total` by construction (`src/conservation.rs:22-24`). A grep of every fetched source body in this pass found no `Navier`, `incompressible`, `Leray`, or `continuum`. The only `Stokes` hit is a comment calling a symplectic-area check a “Stokes' theorem analog” (`conservation-tension/src/conservation_tension/gradient.py:73`). `conservation-papers/paper1-theory/main.tex` states spectral-graph theorems in manuscript prose; that file is documentation, not a checker. `conservation-composer/README.md:194` mentions a parabolic heat PDE on graphs as a pointer to `heat-spectral`; the composer tree itself is a spectral crate plus an HTML demo.

---

## Search

`gh api -X GET search/repositories -f q='user:SuperInstance conservation' -F per_page=20 -F page=N` for N=2,3,4 returned HTTP 200 on each page. [verified-by-fetch]

| Page | HTTP | total_count | incomplete_results | items |
|---|---:|---:|---|---:|
| 2 | 200 | 204 | false | 20 |
| 3 | 200 | 204 | false | 20 |
| 4 | 200 | 204 | false | 20 |

Page-2 names: `conservation-thesis`, `code-conservation`, `screenpipe-conservation`, `conservation-explorer`, `conservation-languages`, `luau-conservation`, `conservation-geometry`, `conservation-papers`, `conservation-api`, `conservation-cli`, `social-conservation`, `conservation-protocol`, `cmidi-conservation`, `conservation-tension`, `conservation-verify`, `conservation-enforcer`, `conservation-law`, `forge-conservation`, `conservation-compiler`, `conservation-anomaly`.

Page-3 names: `fleet-conservation`, `spectral-conservation`, `conservation-conformance`, `conservation-lint`, `conservation-core`, `conservation-composer`, `conservation-law-rs`, `conservation-enforcer-rs`, `si-conservation-wasm`, `conservation-spectral-apl`, `conservation-spectral-fortraniv`, `conservation-guardian-c`, `conservation-spectral-python`, `conservation-verify-c`, `native-conservation-core`, `conservation-spectral-chapel`, `conservation-spectral-fortran`, `conservation-spectral-js`, `conservation-spectral-lisp`, `conservation-spectral-mojo`.

Page-4 names: `si-conservation-python`, `conservation-rhythm-rs`, `conservation-spectral-c`, `conservation-spectral-ptx`, `gem-conservation-guardian`, `conservation-spectral-pascal`, `conservation-matrix-c`, `lau-conservation-engine`, `lau-conservation-matrix`, `edge-conservation-worker`, `lau-conservation-guard`, `conservation-spectral-cuda`, `conservation-spectral-forth`, `conservation-spectral-vulkan`, `conservation-spectral-webgpu`, `conservation-matrix-rs`, `entropy-conservation-rs`, `lau-conservation-laws`, `conservation-spectral-core`, `conservation-spectral-asm`.

`lau-conservation-laws` and `conservation-spectral-core` were already fetched by the prior named-family pass, so this pass did not re-fetch those two trees. The other **58** names were live-fetched here.

Prior pass paged 20 of 204. This pass paged 60 more. **Paged hits after this pass: 80. Remaining unfetched of the 204 hits: 124.** [verified-by-fetch]

---

## HTTP 403 record

Two HTTP 403 responses occurred on `repos/SuperInstance/conservation-thesis` at **2026-12-31T04:41:10Z** and **2026-12-31T04:44:11Z**. The body was `API rate limit exceeded for user ID 193104091`. Headers: `X-Ratelimit-Remaining: 0`, `X-Ratelimit-Reset: 1798693074` (2026-12-31T04:57:54Z). The fetch waited and retried after reset. Later repo calls returned HTTP 200. **Unrecovered 403 count: 0.** [verified-by-fetch]

Two contents calls returned transport `unexpected EOF` (`ERR1`): `conservation-composer/examples/basic.rs` and `lau-conservation-engine/src/conservation_error.rs`. Both were retried and returned HTTP 200. [verified-by-fetch]

---

## Fetched names

All 58 new `gh api repos/SuperInstance/<name>` calls returned HTTP 200. Trees were not truncated. **GitHub 404 count for these 58 repo lookups: 0.** [verified-by-fetch]

| Name | Default | pushed_at (UTC) | HEAD | Lang | Manifest | RESULTS.md |
|---|---|---|---|---|---|---|
| conservation-thesis | master | 2026-07-12T03:53:28Z | `c9b6100ea9b48e5ff87f6dc04a8c0145b99d2eda` | null | Cargo 404; pyproject 404 | 404 |
| code-conservation | main | 2026-07-12T03:49:54Z | `7149dd562ed2686cd8298be91b246aff9b8f9a27` | JavaScript | Cargo 404; pyproject 404; package.json `1.0.0` | 404 |
| screenpipe-conservation | main | 2026-07-12T05:07:59Z | `88fa6a85bae3f885b405f6685730ce503502c050` | Rust | workspace Cargo `0.3.351` | 404 |
| conservation-explorer | master | 2026-07-12T03:51:32Z | `f3a9e080c3012e440c6f3f628cb102483662a96a` | HTML | Cargo 404; pyproject 404 | 404 |
| conservation-languages | master | 2026-07-12T03:51:45Z | `203c1312f8e816801157bf367b4c796b25035755` | Lean | Cargo 404; pyproject 404 | 404 |
| luau-conservation | main | 2026-06-08T10:47:11Z | `0af15f14b6cfc1c25911f57e2f3403a9f1a747d3` | Luau | Cargo 404; pyproject 404 | 404 |
| conservation-geometry | main | 2026-07-12T03:51:35Z | `c3734e53e14757630bffa20b772c5fbb164390e9` | Python | Cargo 404; pyproject 404 | 404 |
| conservation-papers | main | 2026-07-12T03:51:58Z | `48287b150b4e10199c89881e54f980893f20b01f` | TeX | Cargo 404; pyproject 404 | 404 |
| conservation-api | main | 2026-06-14T08:22:38Z | `f1b3f4151290ebe5d723e7541d6eb877e59c7193` | Python | Cargo 404; pyproject 404 | 404 |
| conservation-cli | master | 2026-07-13T05:11:18Z | `a8d9a616ed98e1294f03be1f829b1d56becb2d2c` | Rust | Cargo `si-conservation` `0.1.0` | 404 |
| social-conservation | main | 2026-07-12T05:13:23Z | `070a72f8e6747a25e435ed7f4d52be3ae4bf4adc` | Python | Cargo 404; pyproject 404 | 404 |
| conservation-protocol | main | 2026-12-26T09:45:47Z | `444df3ffecb4c67cc04eb6fbd3793057b31af313` | Rust | Cargo `0.2.0` | 404 |
| cmidi-conservation | main | 2026-12-26T09:54:02Z | `fea692d4589bbd4774c4703f7cb6e86f53957969` | Rust | Cargo `0.3.0` | 404 |
| conservation-tension | main | 2026-05-29T17:54:42Z | `ac136fd82054b76111a7cc0259e1e60fb0fd260a` | Python | pyproject `conservation-tension-engine` `0.2.0` | 404 |
| conservation-verify | master | 2026-12-27T15:14:03Z | `1b902b28ed3d81ccef58e0192f61aa6f40d44a27` | Rust | Cargo `0.2.1` | 404 |
| conservation-enforcer | main | 2026-12-24T22:47:54Z | `50fb29b5d2c090b92bc5fa1e511411e776a8bfea` | Python | pyproject `0.2.6` | 404 |
| conservation-law | master | 2026-12-26T01:14:59Z | `a1816e35555a43cdd35cf01d4e7ebdc725d3fb6c` | Rust | Cargo `0.2.0` | 404 |
| forge-conservation | main | 2026-12-28T20:02:55Z | `75beaee5af20d348cfd2ff1450280574b82d82bc` | Rust | Cargo `0.1.0` | 404 |
| conservation-compiler | master | 2026-06-13T21:09:26Z | `3bbc1abd2692284bc6ff8c16d6e792ecec93de58` | Rust | Cargo `0.1.0` | 404 |
| conservation-anomaly | main | 2026-07-12T03:51:14Z | `98f3d000b9d144fbc56468e93ca729ae9d3480cb` | Python | pyproject `0.1.0` | 404 |
| fleet-conservation | main | 2026-12-26T09:43:46Z | `048571a7dafbf327db7a206489a7745eb3ed3b2f` | Rust | Cargo `0.2.0` | 404 |
| spectral-conservation | master | 2026-12-27T08:39:43Z | `45de3f33a20d14bc1bee91ce8259da2c1bca4136` | Rust | Cargo `0.2.1` | 404 |
| conservation-conformance | main | 2026-07-12T03:51:25Z | `9c616e4e268aa36f9bca4122d2e93b04d313f0ff` | Python | Cargo 404; pyproject 404 | 404 |
| conservation-lint | master | 2026-12-27T05:16:10Z | `24f36767af1401d7b477aea915d765d26f153de1` | Rust | Cargo `0.1.0` | 404 |
| conservation-core | main | 2026-12-27T11:15:36Z | `c22d95baa5699b0dea758157289e6664ed22223c` | Rust | Cargo `0.1.4` | 404 |
| conservation-composer | main | 2026-06-09T01:26:11Z | `d93a5efc9f6ea081b1d749fb28ab563b8b2414fe` | HTML | Cargo `0.2.0` | 404 |
| conservation-law-rs | main | 2026-07-13T05:10:19Z | `6c4a50b779cdefacca386daa9c6ea931facf37fb` | Rust | Cargo name `conservation-law` `0.1.0` | 404 |
| conservation-enforcer-rs | main | 2026-12-26T09:50:05Z | `24fb0fe3357554410a3f242464e3017f76886448` | Rust | Cargo `0.2.0` | 404 |
| si-conservation-wasm | main | 2026-07-12T05:09:50Z | `7eeaf8665481b9be0842f9186f8de3917235cca9` | Rust | Cargo `0.1.0` | 404 |
| conservation-spectral-apl | main | 2026-07-12T03:52:21Z | `33297ec31e018329b7e493c6ecd04124ef0df9e0` | APL | Cargo 404; pyproject 404 | 404 |
| conservation-spectral-fortraniv | main | 2026-07-12T03:52:43Z | `c6d6320bda00f2cf8f65e1698d40ffdefa0b974c` | Fortran | Cargo 404; pyproject 404 | 404 |
| conservation-guardian-c | main | 2026-07-12T03:51:42Z | `7351b23ec6f9ccdd45275e7f7ee4d00c308b7483` | C | Cargo 404; pyproject 404 | 404 |
| conservation-spectral-python | main | 2026-07-12T03:53:06Z | `310e66c115c97c6b7b6d3730bd45f9e011a814f1` | Python | pyproject `conservation-spectral` `0.1.0` | 404 |
| conservation-verify-c | master | 2026-06-10T16:39:37Z | `e82da02176de05c22367ee9dd59d3e28f7aa8195` | C | Cargo 404; pyproject 404 | 404 |
| native-conservation-core | master | 2026-07-12T04:50:41Z | `b77b4628a627096dc3d96e921242e2ba5db4951b` | Python | Cargo 404; pyproject 404 | 404 |
| conservation-spectral-chapel | main | 2026-07-12T03:02:09Z | `b903e7dd5c3756e0a49a7b6939ded9279b83a902` | Chapel | Cargo 404; pyproject 404 | 404 |
| conservation-spectral-fortran | main | 2026-07-12T03:52:40Z | `3ed8cc2421ecc2eb2c1bcaad16d5b03f461b11c5` | Fortran | Cargo 404; pyproject 404 | 404 |
| conservation-spectral-js | main | 2026-10-18T01:37:33Z | `5c58a4de5a6ddda46a1daea408dd954aeacfd7d5` | TypeScript | package.json `conservation-spectral` `0.1.1` | 404 |
| conservation-spectral-lisp | main | 2026-07-12T03:52:50Z | `43f884d3326b2d15a168beae6afc615f1f4d9fbc` | Common Lisp | Cargo 404; pyproject 404 | 404 |
| conservation-spectral-mojo | main | 2026-10-01T09:54:07Z | `88e2cfb2963577a1763859ebb983bf2c1eeead40` | Mojo | Cargo 404; pyproject 404 | 404 |
| si-conservation-python | main | 2026-07-12T05:09:46Z | `8add6dc8dc41a5ae6f0756a62a9196336c8e64c3` | Rust | Cargo `0.1.0`; pyproject 200 | 404 |
| conservation-rhythm-rs | main | 2026-07-13T05:10:02Z | `b81f3008425660c2dcbdb8dcf40a57638369ee4e` | Rust | Cargo `0.1.0` | 404 |
| conservation-spectral-c | main | 2026-07-12T03:52:27Z | `a66638eb10eada805e9da3d96ed362a3f17306d6` | C | Cargo 404; pyproject 404 | 404 |
| conservation-spectral-ptx | main | 2026-07-12T03:53:03Z | `2e200d44901de589656360c185ba6f0d4a425755` | Cuda | Cargo 404; pyproject 404 | 404 |
| gem-conservation-guardian | main | 2026-07-12T04:20:34Z | `23c04e0534d365dc1b212dfd10dde3006f8f4b4c` | Ruby | gemspec `0.1.0` | 404 |
| conservation-spectral-pascal | main | 2026-07-12T03:52:59Z | `d4308e9d9320365ecc9f3b7e62eb3514d46d86e9` | Pascal | Cargo 404; pyproject 404 | 404 |
| conservation-matrix-c | master | 2026-06-13T19:49:43Z | `ae31568da7d1b60af51345700057a9225758e754` | C | Cargo 404; pyproject 404 | 404 |
| lau-conservation-engine | master | 2026-12-26T18:54:32Z | `85c4b2334d73da89ca8010ec5027b446f45ac9a5` | Rust | Cargo `0.2.0` | 404 |
| lau-conservation-matrix | master | 2026-12-28T09:52:14Z | `323386630ac5e37038a03fe671edf128fb59ea56` | Rust | Cargo `0.1.0` | 404 |
| edge-conservation-worker | master | 2026-06-14T06:28:09Z | `49f6dda4e9be9bd8a6ce98049d42e9db59775332` | TypeScript | package.json `0.1.0` | 404 |
| lau-conservation-guard | main | 2026-12-26T18:55:07Z | `810a6744bd446306fb9ae9948546261c8bac1763` | Rust | Cargo `0.2.0` | 404 |
| conservation-spectral-cuda | main | 2026-07-12T03:52:33Z | `f477364ce814ec6088c00b714d6515c3cfa24c04` | Cuda | Cargo 404; pyproject 404 | 404 |
| conservation-spectral-forth | main | 2026-07-12T03:52:37Z | `0ce52ed6d2674ca0efb466cc38271f7a7743bf9b` | Forth | Cargo 404; pyproject 404 | 404 |
| conservation-spectral-vulkan | main | 2026-07-12T03:53:18Z | `9517a8bf96dcb2bfb0dfa402ac579ee2ea156921` | C++ | Cargo 404; pyproject 404 | 404 |
| conservation-spectral-webgpu | main | 2026-07-12T03:53:22Z | `1f42fb604c9a8adc03b7ee47ae14136a5ef4febc` | HTML | Cargo 404; pyproject 404 | 404 |
| conservation-matrix-rs | master | 2026-07-13T05:10:28Z | `fce39d6035b770a6e7e0bc4e3007912d5f50c067` | Rust | Cargo name `conservation-matrix` `0.1.0` | 404 |
| entropy-conservation-rs | master | 2026-12-28T22:04:34Z | `9cc85dee394052c5e4c49abfa5ef0b478edc0461` | Rust | Cargo `0.1.0` | 404 |
| conservation-spectral-asm | main | 2026-07-12T03:52:24Z | `598bdcefeb0535225ab52fd6ec7ed81599fd6e88` | Assembly | Cargo 404; pyproject 404 | 404 |

HEAD commit dates (UTC) match the `head_date` field saved beside each tree. `conservation-lint` `pushed_at` is 2026-12-27T05:16:10Z while HEAD committer date is 2026-06-09T18:04:32Z. [verified-by-fetch] That mismatch is recorded; this pass did not inspect other branches.

`screenpipe-conservation` workspace `Cargo.toml` version is `0.3.351` and the repository field is `https://github.com/screenpipe/screenpipe`. [verified-by-fetch]

---

## What the fetched bodies check

Classification used below:

- **Conservation residual**: a numeric leftover of a discrete conserved total, flux, charge, or ledger.
- **Spectral gap / CR**: a graph-Laplacian eigenvalue score or conservation ratio.
- **Budget / demo**: a token, CPU, memory, music, visualization, or policy-cycle check.
- **Certificate with a refusal path**: a typed success object plus a typed refusal when the bound does not follow.

None of these 58 trees emitted a continuum residual enclosure. Quoted arithmetic is `f64`, Python `float` / NumPy float64, JavaScript number, WGSL `f32`, or integer ternary sums.

| Name | What src / body checks | Kind |
|---|---|---|
| conservation-thesis | essay `CONSERVATION_THESIS_V2.md`; no checker | prose |
| code-conservation | call-graph Laplacian, power iteration, CR from spectral energy (`src/conservation.js:1-17`) | spectral demo |
| screenpipe-conservation | CPU/memory one-sided budgets (`crates/screenpipe-engine/src/conservation.rs:16-25`) | budget |
| conservation-explorer | D3/KaTeX `index.html` fleet-cancellation demo | demo |
| conservation-languages | γ+η=C ports in C, Fortran, COBOL, Elixir, Julia, R, MATLAB, Chapel, Lean sketch | discrete identity ports |
| luau-conservation | flow/energy/mass/tile sums (`src/Conservation.luau:8-15`, `47-48`) | discrete residual |
| conservation-geometry | Laplacian / Dirichlet / alignment plots | demo |
| conservation-papers | three TeX manuscripts on spectral conservation | prose |
| conservation-api | FastAPI spectral CR endpoints (`main.py:1-8`) | spectral demo |
| conservation-cli | Shannon identity γ+η=C on ternary signals (`src/conservation.rs:260-270`) | discrete identity |
| social-conservation | engagement CR on an SBM graph (`analysis.py:1-5`) | spectral demo |
| conservation-protocol | `|γ+η-C| <= tolerance` (`src/violation.rs:62-65`) | discrete residual |
| cmidi-conservation | maps budget drift to MIDI harmony (`src/lib.rs:1-8`) | demo |
| conservation-tension | tension-gradient / symplectic-area check (`gradient.py:72-76`) | demo |
| conservation-verify | `|conservation_ratio - 1| < tolerance` (`src/types.rs:77-79`) | demo harness |
| conservation-enforcer | policy audit log and FLUX budgets (`audit.py:1-8`) | budget |
| conservation-law | `|sum(components)-total| < tolerance`; residual `total - sum` (`src/law.rs:92-98`); Kirchhoff flux (`src/flux.rs:76-82`) | discrete residual |
| forge-conservation | byte Shannon ratio `min(H_out/H_in, 1)` (`src/lib.rs:133-145`) | entropy ratio |
| conservation-compiler | ternary op sum drift `abs(after-before) <= len` (`src/lib.rs:46`) | discrete residual |
| conservation-anomaly | CR = λ₂/λₙ with floor `1e-12` (`conservation_anomaly/core.py:67-88`) | spectral gap |
| fleet-conservation | session γ+η tracker; source says C is their sum (`src/lib.rs:1-10`) | budget |
| spectral-conservation | I = γ+H of coupling eigenvalues; source says it does not show I is conserved in general (`src/lib.rs:8-11`) | spectral monitor |
| conservation-conformance | cross-language spectral test vectors (`README.md:8-9` names tolerances; scripts fetched) | conformance harness |
| conservation-lint | named `_TOTAL`/`_SUM` constants vs sub-components (`src/checker.rs:54-63`) | static lint |
| conservation-core | ledger drift `|total_after-total_before| <= tol` (`src/lib.rs:145-160`); γ+H=C | discrete residual |
| conservation-composer | spectral CR (`src/eigen.rs:113`) plus HTML | spectral demo |
| conservation-law-rs | Noether charge drift on a trajectory (`src/noether.rs:218-247`); `ConservedQuantity::verify` is `max_drift < tolerance` (`src/conserved.rs:25-27`) | discrete Noether monitor |
| conservation-enforcer-rs | FLUX halt/cycle limit; source says text is never inspected (`src/lib.rs:1-10`) | budget |
| si-conservation-wasm | `check` returns `true` by construction (`src/conservation.rs:22-24`) | vacuous identity |
| conservation-spectral-python | CR as variance of projected-attribute gradient (`conservation.py:60-86`); `spectral_gap` is max consecutive gap (`conservation.py:106-114`) | spectral demo |
| native-conservation-core | C γ+η computation on ternary signals (`src/conservation_core.c:26-37`) | discrete identity |
| conservation-spectral-c | header SDK; `cs_spectral_gap` is max consecutive eigenvalue gap (`conservation_spectral.h:487-494`) | spectral demo |
| conservation-spectral-webgpu | WGSL Laplacian plus power iteration in `index.html` | spectral demo |
| gem-conservation-guardian | Ruby budget/profile/detect/report | budget |
| conservation-guardian-c | C guardian budget path | budget |
| si-conservation-python | PyO3 budget checks | budget |
| conservation-rhythm-rs | `|current_total - C| <= tolerance` (`src/conservation.rs:44-52`) | discrete residual |
| lau-conservation-engine | ledger spend/earn; law verify `|measured - expected| <= tolerance` (`src/conservation_law.rs:48-51`) | budget ledger |
| lau-conservation-guard | books check with slack `1e-9 * max(|budget|,1)` (`src/lib.rs:360-370`) | budget ledger |
| lau-conservation-matrix | row/column stochastic gate `1e-9` (`src/conservation_matrix.rs:29-44`) | matrix identity |
| conservation-matrix-rs | `avoidance_std() < threshold` labeled `verify_conservation` (`src/lib.rs:116-118`) | demo score |
| conservation-matrix-c | C matrix demo | demo |
| edge-conservation-worker | sum-of-parts vs total (`src/worker.ts:14-23`); entropy; det(A)=det(A^T) | discrete identity |
| entropy-conservation-rs | `|sum(original)-sum(after)| < 1e-10` (`src/hodge_decomposition.rs:157-161`) | discrete residual |
| conservation-spectral-{apl,fortraniv,chapel,fortran,js,lisp,mojo,ptx,pascal,cuda,forth,vulkan,asm} | language ports of the spectral SDK | spectral demo |
| conservation-verify-c | C verify harness | demo |

`conservation-law-rs` is the closest of these 58 to a Noether check. It still monitors a finite agent trajectory with a caller tolerance. It does not discretize Navier–Stokes and does not enclose a continuum residual. [verified-by-fetch]

`conservation-anomaly/README.md:10` writes `CR = λ₂ / (λₙ - λ₂)`. The implementing function returns `lambda_2 / lambda_n` (`conservation_anomaly/core.py:88`). [verified-by-fetch] The README formula is prose.

`conservation-papers` abstract claims twelve-domain validation numbers. Those numbers were not re-run. [unverified] as measurements; the TeX bytes are [verified-by-fetch].

---

## 404 list

GitHub repo lookups for the 58 new names: **none**. [verified-by-fetch]

`RESULTS.md` HTTP 404 on all 58 names. [verified-by-fetch]

`Cargo.toml` HTTP 404 [verified-by-fetch]: conservation-thesis, code-conservation, conservation-explorer, conservation-languages, luau-conservation, conservation-geometry, conservation-papers, conservation-api, social-conservation, conservation-tension, conservation-enforcer, conservation-anomaly, conservation-conformance, conservation-spectral-apl, conservation-spectral-fortraniv, conservation-guardian-c, conservation-spectral-python, conservation-verify-c, native-conservation-core, conservation-spectral-chapel, conservation-spectral-fortran, conservation-spectral-js, conservation-spectral-lisp, conservation-spectral-mojo, conservation-spectral-c, conservation-spectral-ptx, gem-conservation-guardian, conservation-spectral-pascal, conservation-matrix-c, edge-conservation-worker, conservation-spectral-cuda, conservation-spectral-forth, conservation-spectral-vulkan, conservation-spectral-webgpu, conservation-spectral-asm.

`pyproject.toml` HTTP 200: conservation-tension, conservation-enforcer, conservation-anomaly, conservation-spectral-python, si-conservation-python. All other new names: pyproject HTTP 404. [verified-by-fetch]

Search-page HTTP 404: none. [verified-by-fetch]

---

## Limits of this lens

- Tests were not executed. Quoted tolerances are source literals.
- crates.io tarballs were not compared to GitHub HEAD on this pass.
- Search paged 80 of 204 hits. **124 hits remain unfetched.**
- Binary artifacts in some trees (`test_basic`, `spmain`, CUDA bench binaries) were not fetched.
- `conservation-papers` manuscripts were sampled at the abstract and title, not read cover to cover.
- This note does not certify a continuum conservation law, a discrete scheme as a continuum limit, or any Navier–Stokes residual.
