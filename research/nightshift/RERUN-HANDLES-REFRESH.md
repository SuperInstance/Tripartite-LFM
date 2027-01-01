# RERUN-HANDLES-REFRESH — live re-fetch of public rerun handles

Access date: **2026-12-30 local / 2026-12-31 UTC**. Lane: grok3 rerun-ecosystem auditor. One-lens evidence. This file is not a Clay decision.
`RERUN-HANDLES-REFRESH.md` was absent before this write, so this path was used. Cache `raw/rerun-handles-refresh-20261231/` was absent before this write, so the named handles were fetched into that directory. No overwrite.
This write did not git, commit, push, clone, edit READMEs, delete files, run `lake build`, set an elan default, or kill any process. Blind lens: claim-binder `DESIGN.md` was not read.
HTTP 403 is a rate limit. HTTP 406 is not 404. Status `000` is neither. User-Agent: `grok-desk-research/1.0`. Sleep about 1.2s between `api.github.com` calls.
Labels: `[verified-by-fetch]` = HTTP status, headers, and body saved in the window below. `[measured]` = a local file, hash, listing, process, or toolchain list observed this write. `[unverified]` = a check this write did not perform.

Fetch window UTC: `2026-12-31T07:11:19Z`–`2026-12-31T07:11:52Z`. First GitHub fetch `2026-12-31T07:11:31Z`. Last fetch `2026-12-31T07:11:51Z`.
GitHub method: authenticated `gh api --include` with User-Agent `grok-desk-research/1.0`. Clay and Arena: `curl -L` with the same User-Agent. Every GitHub 200 call exited 0. The shoal 404 call exited 1 and saved the GitHub Not Found body. Every curl exit was 0. Every `.err` file except the shoal 404 stderr is empty.
Raw status, headers, body, err, and URL: `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/rerun-handles-refresh-20261231/`.

Clay URL taken from prior grok3 cache (`RERUN-LIVE-REFRESH.md`, `LEAN-ESTATE-REMAIN-r3.md`): `https://www.claymath.org/millennium/navier-stokes-equation/`.
Kernel Arena URLs taken from prior grok3 notes (`RERUN-ECOSYSTEM-LIVE.md`, `RERUN-KARP-ARENA.md`, `RERUN-LIVE-REFRESH.md`): archived test, current test, archived official run, current official run. Those four exact URLs were fetched. Arena homepage, nanoda run URL, lean4lean run URL, and sentientwave-tlean run URL were unread this pass.

## HTTP census

Fetches made: **15**. HTTP 200: **14**. HTTP 403: **0**. HTTP 404: **1**. HTTP 406: **0**. Status `000`: **0**. [measured]

| name | URL | HTTP | UTC | bytes |
| --- | --- | --- | --- | --- |
| openai-repo-api | https://api.github.com/repos/openai/NavierStokesAndEuler | 200 | 2026-12-31T07:11:31Z | 6696 |
| buckmaster-repo-api | https://api.github.com/repos/tristanbuckmaster/navier-stokes | 200 | 2026-12-31T07:11:33Z | 5777 |
| buckmaster-readme | https://api.github.com/repos/tristanbuckmaster/navier-stokes/readme | 200 | 2026-12-31T07:11:35Z | 2394 |
| papexlabs-checks-api | https://api.github.com/repos/papexlabs/checks | 200 | 2026-12-31T07:11:37Z | 6093 |
| rayman813-rebuild-api | https://api.github.com/repos/rayman813/navierstokes-lean-independent-rebuild | 200 | 2026-12-31T07:11:39Z | 6665 |
| sunnyspot-audit-api | https://api.github.com/repos/sunnyspot114514/NavierStokesAndEuler-audit | 200 | 2026-12-31T07:11:40Z | 6324 |
| shoal-navier-stokes-api | https://api.github.com/repos/shoal/navier-stokes | 404 | 2026-12-31T07:11:42Z | 118 |
| bigospeedrun-verifier-api | https://api.github.com/repos/bigospeedrun/verifier | 200 | 2026-12-31T07:11:44Z | 6592 |
| bigospeedrun-readme | https://api.github.com/repos/bigospeedrun/verifier/readme | 200 | 2026-12-31T07:11:46Z | 11244 |
| bigospeedrun-targets-md | https://api.github.com/repos/bigospeedrun/verifier/contents/docs/targets.md | 200 | 2026-12-31T07:11:47Z | 29429 |
| clay-ns-problem | https://www.claymath.org/millennium/navier-stokes-equation/ | 200 | 2026-12-31T07:11:48Z | 204107 |
| arena-archived-test | https://arena.lean-lang.org/round/2026-12/test/navier-stokes-euler/ | 200 | 2026-12-31T07:11:50Z | 36185 |
| arena-current-test | https://arena.lean-lang.org/test/navier-stokes-euler/ | 200 | 2026-12-31T07:11:50Z | 25932 |
| arena-archived-official | https://arena.lean-lang.org/round/2026-12/run/official/navier-stokes-euler/ | 200 | 2026-12-31T07:11:51Z | 4163 |
| arena-current-official | https://arena.lean-lang.org/run/official/navier-stokes-euler/ | 200 | 2026-12-31T07:11:51Z | 4165 |

The one HTTP 404 body is GitHub `{"message":"Not Found","documentation_url":"https://docs.github.com/rest/repos/repos#get-a-repository","status":"404"}` for `shoal/navier-stokes`. That 404 is recorded as 404. [verified-by-fetch]

Authenticated GitHub `x-ratelimit-limit: 5000`. After the OpenAI repo fetch, `x-ratelimit-remaining: 4897`. After the bigospeedrun repo fetch, remaining 4874. Saved 200 repo bodies include `"temp_clone_token"`. Body sizes match earlier authenticated `gh api` bodies (OpenAI 6696, Buckmaster 5777, bigospeedrun 6592) and differ from later unauthenticated curl bodies (OpenAI 6611, Buckmaster 5692, bigospeedrun 6507). Those size differences are auth-shape facts. Named star, fork, push, and branch fields are compared below. [measured]

## Live GitHub repo fields

| handle | HTTP | stars | forks | `pushed_at` | default branch | description |
| --- | --- | --- | --- | --- | --- | --- |
| openai/NavierStokesAndEuler | 200 | 2173 | 238 | `2026-09-10T15:14:13Z` | `main` | `Lean certificates accompanying Navier-Stokes and Euler results` |
| tristanbuckmaster/navier-stokes | 200 | 503 | 35 | `2026-11-20T13:33:18Z` | `main` | `null` |
| papexlabs/checks | 200 | 0 | 0 | `2026-12-30T21:04:45Z` | `main` | `Run records behind the check rows on papex.org/ai-claims` |
| rayman813/navierstokes-lean-independent-rebuild | 200 | 1 | 0 | `2026-09-11T14:51:47Z` | `main` | `Independent rebuild + Comparator/nanoda check of openai/NavierStokesAndEuler (commit f9e8bc5): lake build clean, 4/4 theorems on standard axioms, both kernels accept` |
| sunnyspot114514/NavierStokesAndEuler-audit | 200 | 0 | 0 | `2026-12-23T16:57:07Z` | `main` | `Independent audit notes for openai/NavierStokesAndEuler @ 8937a8f (Comparator replay + packaging patch)` |
| shoal/navier-stokes | 404 | unread | unread | unread | unread | unread |
| bigospeedrun/verifier | 200 | 6 | 25 | `2026-12-31T06:51:45Z` | `main` | `Public, isolated Lean proof reruns with Comparator and nanoda; pinned challenges and artifact receipts.` |

[verified-by-fetch]

`shoal/navier-stokes` HTTP 404 leaves stars, forks, `pushed_at`, default branch, and description unread. This window fetched the repo API only. User `shoal` listing and repository search were not re-fetched.

## Moved star and push fields

Last landed live prints used for comparison: estate r3 OpenAI / Buckmaster / shoal / bigospeedrun; remaining-handles Papex / rayman813 / sunnyspot; targets-body bigospeedrun `pushed_at`. [measured] of those landed notes and of this window’s saved bodies

| handle | last landed stars / `pushed_at` | this window | moved? |
| --- | --- | --- | --- |
| openai/NavierStokesAndEuler | 2173 / `2026-09-10T15:14:13Z` | 2173 / `2026-09-10T15:14:13Z` | no |
| tristanbuckmaster/navier-stokes | 503 / `2026-11-20T13:33:18Z` | 503 / `2026-11-20T13:33:18Z` | no |
| papexlabs/checks | 0 / `2026-12-30T21:04:45Z` | 0 / `2026-12-30T21:04:45Z` | no |
| rayman813/navierstokes-lean-independent-rebuild | 1 / `2026-09-11T14:51:47Z` | 1 / `2026-09-11T14:51:47Z` | no |
| sunnyspot114514/NavierStokesAndEuler-audit | 0 / `2026-12-23T16:57:07Z` | 0 / `2026-12-23T16:57:07Z` | no |
| shoal/navier-stokes | HTTP 404 | HTTP 404 | no |
| bigospeedrun/verifier | 6 / `2026-12-31T06:51:45Z` | 6 / `2026-12-31T06:51:45Z` | no versus estate r3 and targets-body |

No named live star field moved this window. No named live `pushed_at` field moved this window versus the last landed live print of that handle.

Against the archived 50-line `RERUN-ECOSYSTEM.md` print, `bigospeedrun/verifier` `pushed_at` is `2026-12-31T06:51:45Z` beside that file’s `2026-12-31T04:17:28Z`. Stars remain 6. That older print stays on the record.

## bigospeedrun README and `docs/targets.md`

Live README HTTP 200, 11244 bytes, 146 lines, sha256 `54ce331f314f018acd56bc8bf5041ef889a926ac9ca062ef6ee8e72dad41a7d6`. Byte-identical to the already saved fork-sweep README. Opens `# Big O Speedrun verifier`. [verified-by-fetch]

Live `docs/targets.md` HTTP 200, 29429 bytes, 511 lines, sha256 `4b827ee61a71620fe3fcb986bc0f1520879155906a861db3a003b3704004f6a3`. Byte-identical to `raw/rerun-targets-body-20261231/docs-targets-md.body`. Opens `# Fixed targets`. Last line: `Integer multiplication has no trusted statement in this gate.` [verified-by-fetch]

Case-insensitive counts, lowercase then `str.count`: [measured]

| saved body | bytes | lines | sha256 | `navier` | `stokes` |
| --- | --- | --- | --- | --- | --- |
| bigospeedrun README this window | 11244 | 146 | `54ce331f314f018acd56bc8bf5041ef889a926ac9ca062ef6ee8e72dad41a7d6` | 0 | 0 |
| bigospeedrun `docs/targets.md` this window | 29429 | 511 | `4b827ee61a71620fe3fcb986bc0f1520879155906a861db3a003b3704004f6a3` | 0 | 0 |

The live description also does not name Navier–Stokes. This window did not fetch `challenges/` or the recursive tree.

## Buckmaster README and numerical certificate

Live README HTTP 200, 2394 bytes, 49 lines, sha256 `b8f97ce84a87a523d45ba109a2a1f927f81b43faca303fab8086ea1000b6c2df`. Byte-identical to estate r3 `buckmaster-README.body`. Needle `numerical`: **0**. Needle `certificate`: **2**. [verified-by-fetch]

The README names files `paper/finite-time-blow-up-navier-stokes.pdf`, `lean/`, `lean/README.md`, `lean/NOTICE`, `Solution.lean`, `lean/Breakdown/`, and `comparator*.json`. It does **not** name a numerical certificate filename.

The README sentence about the certificate, unchanged versus estate r3: [verified-by-fetch]

> The formalization contains no data. The certificate whose hash the paper gives is not in this repository; the paper says that it will be released. That the certificate satisfies the conditions of Appendix B is verified by a rigorous computation, involving interval arithmetic (128 bits of precision, with the Arb library through FLINT), which is not part of the formalization and is not in this repository either.

That sentence is an author claim. This window did not fetch the Buckmaster tree. No tree-walk claim is made here. Live tree after earlier landed windows is `[unverified]` this write.

The November package is the unforced claim. OpenAI’s September claim is forced blowup offered as (C)/(D). Those remain different statements.

## Clay Navier–Stokes problem page

URL from prior grok3 cache: `https://www.claymath.org/millennium/navier-stokes-equation/`. HTTP 200. 204107 bytes. Title `Navier-Stokes Equation - Clay Mathematics Institute`. HTML status tag `<p class="meta-tag">Active</p>`. The problem-page HTML does not contain `OpenAI`. Case-insensitive `settled`: absent. Byte count matches estate r3. [verified-by-fetch]

This window did not re-fetch `https://www.claymath.org/millennium-problems/`. Clay’s live problem page still says Active. That page label is not a prize award and is not a Clay decision.

## Kernel Arena pages

Prior grok3 notes name the exact URLs, so the four handle pages were fetched. [verified-by-fetch]

Archived test `https://arena.lean-lang.org/round/2026-12/test/navier-stokes-euler/` HTTP 200, 36185 bytes, title `navier-stokes-euler - Lean Kernel Arena`. Table rows 50: 38 accept, 7 decline, 2 timeout, 2 crash, 1 reject. `official` 👍, table 11.2 min / wall 10.1 min. `lean4lean` ✋. `nanoda` 👍, table 8.40 min / wall 2.23 min.

Current test `https://arena.lean-lang.org/test/navier-stokes-euler/` HTTP 200, 25932 bytes, same title. Table rows 44: 29 accept, 10 decline, 3 timeout, 1 crash, 1 reject. `official` 🚫, 0 ms, 0 B. `sentientwave-tlean` ✋. Grep of this HTML finds no `nanoda` row.

Archived official run `https://arena.lean-lang.org/round/2026-12/run/official/navier-stokes-euler/` HTTP 200, 4163 bytes. Result: accepted, exit code 0, wall time 10.1 min, run 2026-12-18 11:39:27 UTC, checker version v4.35.0, stdout `Lean default kernel accepts the solution`. Lean line: 4.34.0-rc2. Source commit `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`. Footer generated 2026-12-19 08:16:49 UTC, revision `1f5c82b5`. Body byte-identical to `raw/rerun-live-refresh-20261231/arena-archived-official.body`.

Current official run `https://arena.lean-lang.org/run/official/navier-stokes-euler/` HTTP 200, 4165 bytes. Result: declined, exit code 2, wall time 0 ms, run 2026-12-19 15:31:33 UTC, checker version v4.38.0-rc1, stderr `Declined via the `declines` field in the checker configuration; the checker was not run.` Footer generated 2026-12-31 01:02:14 UTC, revision `ea09d69e`. Body byte-identical to `raw/rerun-live-refresh-20261231/arena-current-official.body`.

Unread this pass, URLs named in prior grok3 notes: `https://arena.lean-lang.org/`, `https://arena.lean-lang.org/run/nanoda/navier-stokes-euler/`, lean4lean run page, sentientwave-tlean run page.

A kernel-table accept is not a Clay prize decision. The current official decline page states that the checker was not run.

## Prints left unsmoothed

1. **bigospeedrun `pushed_at`.** Three earlier prints stay: `2026-12-31T04:17:28Z`, `2026-12-31T05:47:22Z`, `2026-12-31T06:51:45Z`. This window’s live body also prints `2026-12-31T06:51:45Z`. Stars remain 6. HTTP remains 200. [measured] this window; earlier prints [measured] of landed notes
2. **Remaining-unwalked ladder.** Landed prints **131 / 111 / 91 / 71 / 51 / 31** stay. Saved remaining lists re-counted this write: r2 131 first `Retr0z999/NavierStokesAndEuler`; r3 111 first `astrowq/NavierStokesAndEuler`; r4 91 first `fluxsully/NavierStokesAndEuler`; r5 71 first `kalmancito/NavierStokesAndEuler`; r6 51 first `oDinZu/NavierStokesAndEuler`; r7 31 first `serg-alexv/navierstokesandeuler`, last `zsliu98/NavierStokesAndEuler`. This write did not walk those trees. [measured] of the saved lists
3. **`RERUN-ECOSYSTEM.md` 50-line hash.** At the start of this write, `2026-12-31T07:11:04Z`, the live path was 50 lines, sha256 `ad703a1c81434bd72256a9622f309801c5958f38262ff45d0b651a45f67e55c8`. That print stays. After the fetch window, at `2026-12-31T07:12:22Z` and again at `2026-12-31T07:12:42Z`, the live path is 88 lines, sha256 `dc64dbe09be2dcb29ead13c297f9bd595c8a8ba39b9b03692051067d5fe59a93`, mtime `2026-12-30 22:11:43 -0900`. The archived copy `/home/proart/tmp-archive/grok-throttle-20261230/RERUN-ECOSYSTEM.50-line-20261231T0711Z.md` is still 50 lines, sha256 `ad703a1c81434bd72256a9622f309801c5958f38262ff45d0b651a45f67e55c8`. This write did not rewrite `RERUN-ECOSYSTEM.md`. Both live-path measurements stay. [measured]
4. **Toolchain.** `elan toolchain list` prints `leanprover/lean4:v4.34.0-rc2`. `lean --version` prints `no default toolchain configured`. This write did not set a default. [measured] at `2026-12-31T07:11:04Z` and again at `2026-12-31T07:12:31Z`
5. **`lake build`.** The instructed unsmoothed print is: no `lake build`. That print stays. This write did not start `lake build`. At `2026-12-31T07:12:31Z`, pid 2874950 was already running `/home/proart/.elan/toolchains/leanprover--lean4---v4.34.0-rc2/bin/lake build ComparatorChallenges.NavierStokes`. `/home/proart/tmp-archive/build.start` exists. `build.end` was absent. `build.out` was 76 bytes. The process was left running. Build outcome `[unverified]`. Earlier notes that recorded no `lake build` log stay beside this later observation. [measured] process and files

## What is readable now

Public rerun handles named in the 50-line file remain readable as other parties’ records, except `shoal/navier-stokes`, which is still HTTP 404. OpenAI, Buckmaster, Papex, rayman813, sunnyspot, and bigospeedrun repo APIs returned HTTP 200 with the star, fork, push, branch, and description fields in the table above. Buckmaster README still says the certificate whose hash the paper gives is not in the repository, and it names no numerical certificate file. bigospeedrun README and `docs/targets.md` still contain case-insensitive `navier` 0 and `stokes` 0. Clay’s problem page still says Active. Archived Arena official still records accept on 2026-12-18. Current Arena official still records decline via the `declines` field; the checker was not run.

README, Arena, and Clay sentences remain published records until machine-checked. This write did not rebuild Lean, run Comparator, or run an Arena checker.

## Gaps

- `shoal` user listing and repository search were not re-fetched.
- Buckmaster recursive tree was not fetched.
- bigospeedrun `challenges/` listing was not fetched.
- Clay millennium list was not re-fetched.
- Arena homepage, nanoda run URL, lean4lean run page, and sentientwave-tlean run page were unread this pass.
- Papex `batch1/summary.md`, rayman813 README, and sunnyspot README were not re-fetched this window; only the repo APIs were.
- The already-running `lake build` outcome was not waited on.
- One-lens evidence. Not a Clay decision.

`RERUN-ECOSYSTEM.md` was left unchanged by this write.
