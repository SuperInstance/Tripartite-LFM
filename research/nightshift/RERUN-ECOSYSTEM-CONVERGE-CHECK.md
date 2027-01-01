# RERUN-ECOSYSTEM-CONVERGE-CHECK — parent re-read of the converge synthesis

Access UTC: 2026-12-31T06:49Z–06:50Z. Parent re-read of `RERUN-ECOSYSTEM-CONVERGE.md` (87 lines, sha256 `2e5ef5ea75bac69146a29e82535d8c1e8373c757d2eb3fbf9b52b76d5a284b53`, mtime `2026-12-31T06:39:21Z`) against the saved bodies and landed notes it cites. Original converge note left unchanged. `RERUN-ECOSYSTEM.md` left unchanged: 50 lines, sha256 `ad703a1c81434bd72256a9622f309801c5958f38262ff45d0b651a45f67e55c8`. `RERUN-ECOSYSTEM-FINAL.md` left unchanged: 86 lines, sha256 `f12f997fc21973899ee18c509dfa4bd30ab6ff3ebcdb75cdd4c570f5a5acaf91`. No git, push, delete, README edit, lake build, or live HTTP fetch. Wrapper pid 2076970, timeout pid 2572303, and elan pid 2572305 were still present at this check and were left running. Claim-binder design files were not read. HTTP 403 is a rate-limit or challenge status. Status `000` is a transport failure. HTTP 406 is a refused representation. One-lens evidence, not a Clay decision.

`RERUN-ECOSYSTEM-CONVERGE-CHECK.md` was absent before this write. This check did not run git, so the named grok3 push `2b4fe83` is unverified here.

## Matched `[measured]`

- `RERUN-ECOSYSTEM.md` is still 50 lines, sha256 `ad703a1c81434bd72256a9622f309801c5958f38262ff45d0b651a45f67e55c8`. The converge line that quotes that hash matches this re-hash.
- Estate r2 `raw/lean-estate-remain-r2-20261231/shoal-navier-stokes-api.status` is `404`. Body is `{"message":"Not Found","documentation_url":"https://docs.github.com/rest/repos/repos#get-a-repository","status":"404"}`. Fetch-log UTC `2026-12-31T06:08:40Z`. Live-refresh `shoal-navier-stokes-api.status` is also `404`. Fork-sweep `users_shoal.json` `public_repos` 3. `users_shoal_repos.json` names `shoal/carputer`, `shoal/RPi_Incubator`, `shoal/sIP`. Search bodies `search_navier_shoal.json` and `search_shoal_navier.json` both have `total_count` 0.
- Estate r2 `bigospeedrun-verifier-api.status` is `200`. Body: stars 6, forks 25, `pushed_at` `2026-12-31T05:47:22Z`, default branch `main`, description `Public, isolated Lean proof reruns with Comparator and nanoda; pinned challenges and artifact receipts.` Live-refresh body has the same later timestamp. Fork-sweep `repos/bigospeedrun_verifier.json` still has the older `pushed_at` `2026-12-31T04:17:28Z`. The 50-line file and FINAL still print `2026-12-31T04:17:28Z`. Both timestamps stay on the record.
- Saved fork-sweep README `raw/lean-fork-sweep-20261231/readmes/bigospeedrun_verifier-README.md`: case-insensitive `navier` 0, `stokes` 0. Saved `challenges/` listing names 23 bound folders and no Navier–Stokes challenge. Recursive tree `truncated` false, 10813 entries, 0 paths containing `navier` or `stokes`. Path `docs/targets.md` is present in that tree and in `extra/bigospeedrun_docs.json` (size 29429).
- Estate r2 OpenAI API HTTP 200: stars 2173, `forks_count` 238, `pushed_at` `2026-09-10T15:14:13Z`. Live-refresh OpenAI API matches those three fields. Estate r2 and live-refresh `lean-toolchain` bodies are `leanprover/lean4:v4.34.0-rc2`. Live-refresh and pins-cert `formalization.yaml` bodies contain `sorry_count: 0` and `status: "self-assessed"`. Pins-cert Actions body is `{"total_count":0,"workflow_runs":[]}`.
- Estate r2 Buckmaster README HTTP 200 contains `The certificate whose hash the paper gives is not in this repository`. Pins-cert README has the same sentence. Estate r2 recursive tree HTTP 200, `truncated` false, sha `ad53419de079eb8f95f60313473374624a348546`, 2305 entries, 0 paths containing `numerical`. The 11 `certificate` paths are Lean modules or Comparator JSON under `lean/`. Pins-cert tree matches those counts. Buckmaster API: stars 503, `pushed_at` `2026-11-20T13:33:18Z`.
- Parent recount of saved sample recursive trees by tree sha: HEAD 7, `8937a8f` 8, neither 0. Four sample originals were status `000` and later HTTP 200 retries; status `000` was kept as a transport failure. Next-20 saved trees: HEAD 8, `8937a8f` 12. r2 `compare-summary.json`: 3 / 17 / 0. r3: 8 / 12 / 0, remaining 111. r4: 4 / 16 / 0, remaining 91. r2 remaining list 131 names. r3 remaining list 111. r4 remaining list 91, first `fluxsully/NavierStokesAndEuler`, last `zsliu98/NavierStokesAndEuler`. Shared `lean-toolchain` blob sha `b814d987e0c93cb99938be934d9b277778495ba1` is on the r4 and r5 compare summaries. Matching that pin blob is a pin-blob fact.
- Fork census re-count: `openai-forks-count.txt` 241; `openai-forks.tsv` 241 names; exact lookup 238 live JSON bodies and 3 Not Found bodies (`FractalDevMN/NavierStokesAndEuler`, `yinxiaoxi-dev/NavierStokesAndEuler`, `yeabat8tcap/NavierStokesAndEuler`). Parent `forks_count` 238.
- Papex remaining-handles `papex-repo-api.body`: stars 0, `pushed_at` `2026-12-30T21:04:45Z`. `papex-batch1-summary-raw.body` OpenAI row `2d93eaa1` is built / pass / accepts and does not contain `f9e8bc5`. Pins-cert `papex-result-json-raw.body` carries `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`.
- Arena live-refresh archived official HTTP 200, accepted, run `2026-12-18`. Current official HTTP 200, `Declined via the \`declines\` field in the checker configuration; the checker was not run.` Karp-arena lean4lean HTTP 200, rejected, stderr contains `Bool.Reflects`. Current sentientwave HTTP 200, rejected, run `2026-12-30`. Current nanoda headers `HTTP/2 404`.
- rayman813 pins-cert API: stars 1, `pushed_at` `2026-09-11T14:51:47Z`. Saved README claims the 2026-09-10 rebuild. sunnyspot API: stars 0, `pushed_at` `2026-12-23T16:57:07Z`. Saved README claims Comparator C/D and Euler replay. Buzzard r2 body contains `640K lines of code and compiles fine on my laptop.` elmismisimoxhunca README: `Exit 0; 11,251 build jobs`. mrfentmen README claims `lake build NavierStokes` exit 0 and Comparator/nanoda pass. francescoantoniodeluca README ships Comparator + nanoda + kernel transcript paths. BlowupZoo README: Alpöge–Buckmaster certificate `have not been released yet`. JCMax1A1 README: `This verifier is ready the moment the certificate is released.`
- Bastounis r2 abs, HTML, API, and PDF extract contain the Lean-versus-NL sentence. PDF extract lines 18–19 wrap that sentence. HTML and PDF contain the disclaimer `We do not make claims about the correctness of OpenAI’s NL proof, we only make statements about mistranslations into Lean.` Abs and API do not contain that disclaimer. The 50-line file still says `Lean/PDF divergence`. r2 Hou SIAM status `403` twice. r2 New Scientist status `406` twice.
- Estate r2 Clay problem page HTTP 200, `<p class="meta-tag">Active</p>`. List page Active problems: Birch and Swinnerton-Dyer Conjecture; Navier-Stokes Equation; Riemann Hypothesis. Remaining-handles WP JSON contains `problem-active`. Karp HTML contains `29 December 2026` and `82% confidence`.
- Local clone `clay-ns/ns-rerun/NavierStokesAndEuler` is present. No `lake build` log was found under `clay-ns/ns-rerun/`.
- `LEAN-ESTATE-REMAIN-r2.md` line 220 still says 131 unwalked. That older print stays beside later remaining counts.

## Later remaining-count clocks, left unsmoothed

The converge note says the remain-186 tree walk is stopped, the latest landed batch is `LEAN-FORK-TREE-NEXT-r4.md`, and the current remaining unwalked count is **91**. Those sentences match the r4 note and the r4 remaining list of 91.

Later r5 records sit beside that 91 print:

| clock | UTC | remaining unwalked |
| --- | --- | ---: |
| r4 remaining list mtime | 2026-12-31T06:22:02Z | 91 |
| r5 fetch window | 2026-12-31T06:30:19Z–06:33:19Z | — |
| r5 `remaining-unwalked.txt` mtime | 2026-12-31T06:34:43Z | 71 |
| converge note mtime | 2026-12-31T06:39:21Z | 91 printed as current |
| `LEAN-FORK-TREE-NEXT-r5.md` mtime | 2026-12-31T06:41:44Z | 71 |
| r5 check mtime | 2026-12-31T06:44:51Z | 71 |
| this parent check | 2026-12-31T06:49Z | 71 on the r5 remaining list |

`LEAN-FORK-TREE-NEXT-r5.md` records a later 10 / 10 / 0 batch and remaining unwalked **71**. r5 `compare-summary.json` class counts: identical_HEAD 10, identical_8937a8f 10, neither 0, unread 0, `remaining_unwalked` 71, first `kalmancito/NavierStokesAndEuler`, last `zsliu98/NavierStokesAndEuler`. r5 remaining list line count this check: **71**. r5 status files: 40, all `200`. 186 − 15 − 20 − 20 − 20 − 20 − 20 = 71.

The r5 fetch and the r5 remaining list of 71 were already on disk before the converge mtime `06:39:21Z`. The r5 note itself landed after that converge write, at `06:41:44Z`. The converge note still prints remaining **91** and still names r4 as the latest landed batch. This check does not treat 91 as the current remaining count. Both prints stay on the record. The converge note was not rewritten.

At this check, `raw/lean-fork-trees-next-r6-20261231/` exists, `fetch-start.txt` is `2026-12-31T06:46:30Z`, `LEAN-FORK-TREE-NEXT-r6.md` is absent, and r6 `remaining-unwalked.txt` is absent. r6 remaining count: unread. That in-progress raw dir is left unsmoothed beside 91 and 71.

## Disagreements left unsmoothed

- Converge remaining **91**, printed as current, versus later r5 remaining **71**. r5 fetch window ended `06:33:19Z`. r5 remaining list mtime `06:34:43Z`. Converge mtime `06:39:21Z`. r5 note mtime `06:41:44Z`. The walk-stopped / latest-batch-r4 sentences match the notes that had landed as named files at the converge write. They do not match the later r5 remaining list.
- Saved `docs/targets.md` body: absent under grok3, clay-ns, tmp-archive, and grok-desk. The converge `[measured]` sentence says README and `docs/targets.md` contain no `navier` or `stokes`. This check re-read the saved README and found 0 / 0. This check could not re-read a saved `docs/targets.md` body. Estate r2 and live refresh fetched the bigospeedrun repo API only. The docs listing and recursive tree show the path; they do not supply the file text.
- Estate r2 saved bodies include OpenAI stars, forks, `pushed_at`, and `lean-toolchain`. Estate r2 did not save `formalization.yaml` or Actions. Those two OpenAI fields match live-refresh and pins-cert saved bodies.
- bigospeedrun `pushed_at` `2026-12-31T04:17:28Z` on the 50-line file, FINAL, and fork-sweep repo JSON stays beside `2026-12-31T05:47:22Z` on the live refresh and estate r2 body.
- Bastounis wording on the 50-line file remains `Lean/PDF divergence`. Saved r2 abs/HTML/PDF/API use the Lean-versus-NL sentence. The disclaimer is on HTML/PDF and absent from abs/API.
- Hou SIAM saved status is `403`. New Scientist saved status is `406`. Shoal saved status is `404`.
- `LEAN-ESTATE-REMAIN-r2.md` line 220 still says 131. r3 remaining 111, r4 remaining 91, and r5 remaining 71 stay beside that line.
- This check did not re-fetch live GitHub, Clay, or Arena after the saved windows named above.

## Verdict

The converge shoal 404, bigospeedrun later `pushed_at`, OpenAI stars/forks/toolchain/yaml, Buckmaster certificate-absent sentence and 0 `numerical` paths, fork-tree table through r4, Bastounis Lean-versus-NL wording, and Clay Active label match the saved bodies re-read here. The later r5 remaining-**71** print is recorded unsmoothed beside the converge remaining-**91** print. The saved `docs/targets.md` body is absent, so the converge `[measured]` targets.md content claim is unmatched to a saved body.

Commit-safe: **no**. The later r5 remaining-71 print is recorded beside 91. The targets.md content claim does not match a saved body. `RERUN-ECOSYSTEM.md`, `RERUN-ECOSYSTEM-FINAL.md`, and `RERUN-ECOSYSTEM-CONVERGE.md` were not rewritten. No lake build. Not a Clay decision.
