# RERUN-LIVE-REFRESH — live re-fetch against RERUN-ECOSYSTEM-FINAL.md

Access date: **2026-12-30 local / 2026-12-31 UTC**. Lane: grok3 rerun-ecosystem. One-lens evidence. Not a Clay decision.
This write did **not** run `lake build`, Comparator, nanoda, or any Arena checker. No git. No clone. No README edits. No elan process was killed.
`RERUN-ECOSYSTEM.md` (50 lines) and `RERUN-ECOSYSTEM-FINAL.md` were left unchanged.
`RERUN-LIVE-REFRESH.md` was absent before this write, so no archive move was needed.
`[verified-by-fetch]` = HTTP status, headers, and body saved in the window below.
README text, `formalization.yaml`, and Arena table sentences remain published claims until machine-checked.

Fetch window UTC: `2026-12-31T05:48:12Z`–`2026-12-31T05:48:43Z`.
Raw status, headers, and bodies: `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/rerun-live-refresh-20261231/`.
Method: unauthenticated `curl -L`. Every curl exit was 0. No HTTP 403. No HTTP 406. No status 0.

Clay URLs and Kernel Arena official-run URLs were taken from landed grok3 notes (`RERUN-KARP-ARENA.md`, `RERUN-ECOSYSTEM-FINAL.md`, `KARP-ARENA-LIVE.md`, `raw/karp-arena-20261230/fetch-log.txt`). No URL was invented.

## Live statuses

| name | URL | HTTP | UTC | bytes |
| --- | --- | --- | --- | --- |
| openai-lean-toolchain | https://raw.githubusercontent.com/openai/NavierStokesAndEuler/HEAD/lean-toolchain | 200 | 2026-12-31T05:48:12Z | 29 |
| openai-lakefile-toml | https://raw.githubusercontent.com/openai/NavierStokesAndEuler/HEAD/lakefile.toml | 200 | 2026-12-31T05:48:13Z | 662 |
| openai-lake-manifest | https://raw.githubusercontent.com/openai/NavierStokesAndEuler/HEAD/lake-manifest.json | 200 | 2026-12-31T05:48:14Z | 3810 |
| openai-formalization-yaml | https://raw.githubusercontent.com/openai/NavierStokesAndEuler/HEAD/formalization.yaml | 200 | 2026-12-31T05:48:15Z | 4555 |
| openai-repo-api | https://api.github.com/repos/openai/NavierStokesAndEuler | 200 | 2026-12-31T05:48:15Z | 6611 |
| clay-ns-problem | https://www.claymath.org/millennium/navier-stokes-equation/ | 200 | 2026-12-31T05:48:16Z | 204107 |
| clay-millennium-list | https://www.claymath.org/millennium-problems/ | 200 | 2026-12-31T05:48:31Z | 184501 |
| arena-archived-official | https://arena.lean-lang.org/round/2026-12/run/official/navier-stokes-euler/ | 200 | 2026-12-31T05:48:37Z | 4163 |
| arena-current-official | https://arena.lean-lang.org/run/official/navier-stokes-euler/ | 200 | 2026-12-31T05:48:38Z | 4165 |
| shoal-navier-stokes-api | https://api.github.com/repos/shoal/navier-stokes | 404 | 2026-12-31T05:48:40Z | 118 |
| bigospeedrun-verifier-api | https://api.github.com/repos/bigospeedrun/verifier | 200 | 2026-12-31T05:48:41Z | 6507 |

`shoal/navier-stokes` HTTP 404 is a GitHub “Not Found” body: `{"message":"Not Found","documentation_url":"https://docs.github.com/rest/repos/repos#get-a-repository","status":"404"}`. That 404 is recorded as 404.

## 1. openai/NavierStokesAndEuler raw HEAD

Live `lean-toolchain` body is exactly `leanprover/lean4:v4.34.0-rc2` plus a trailing newline. That matches the expected pin and the FINAL claim. `[verified-by-fetch]`

Live `lakefile.toml`: `defaultTargets = ["NavierStokes", "Euler", "ComparatorChallenges"]`; mathlib `rev = "v4.34.0-rc2"`; Comparator `rev = "v4.34.0-rc2"`. FINAL’s OpenAI handle row does not quote `lakefile.toml`. `[verified-by-fetch]`

Live `lake-manifest.json`: mathlib `"inputRev": "v4.34.0-rc2"`, `"rev": "85e3a25e006c35636f0e53b0e9296caca2685bc0"`; Comparator `"inputRev": "v4.34.0-rc2"`, `"rev": "19e111e2141cf333c7daff0f64c5f24acc91dd2e"`. FINAL’s OpenAI handle row does not quote `lake-manifest.json`. `[verified-by-fetch]`

Live `formalization.yaml`: `sorry_count: 0`; `review:` / `status: "self-assessed"`; declarations `NavierStokes.Comparator.navier_stokes_breakdown_R3` and `navier_stokes_breakdown_periodic` with axioms `propext`, `Classical.choice`, `Quot.sound`. Those yaml fields are repository claims. This lane did not rebuild the package. `[verified-by-fetch]`

## 2. openai/NavierStokesAndEuler repo API

Live body: `"stargazers_count": 2173`; `"forks_count": 238`; `"pushed_at": "2026-09-10T15:14:13Z"`; `"default_branch": "main"`; `"description": "Lean certificates accompanying Navier-Stokes and Euler results"`. Header `Date: Thu, 31 Dec 2026 05:48:16 GMT`. `[verified-by-fetch]`

FINAL OpenAI row claims stars 2173, forks_count 238, `pushed_at` 2026-09-10T15:14:13Z. Those three fields agree. FINAL does not quote `default_branch` on that row; the live default branch is `main`.

FINAL also claims live Actions `total_count` 0. This window did not re-fetch the Actions API.

## 3. Clay Navier–Stokes problem page and list

Problem page URL from landed notes: `https://www.claymath.org/millennium/navier-stokes-equation/`. HTTP 200. HTML status tag: `<p class="meta-tag">Active</p>`. Title: `Navier-Stokes Equation - Clay Mathematics Institute`. The problem-page HTML does not contain the strings `OpenAI` or `settled`. `[verified-by-fetch]`

List URL from landed notes: `https://www.claymath.org/millennium-problems/`. HTTP 200. Live headings:

| Index heading | Problems listed |
| --- | --- |
| Active problems | Birch and Swinnerton-Dyer Conjecture; **Navier-Stokes Equation**; Riemann Hypothesis |
| Unsolved problems | Hodge Conjecture; P vs NP; Yang-Mills & the Mass Gap |
| Solved problems | Poincaré Conjecture |

The list still places Navier-Stokes Equation under **Active problems**. The tile sentence still includes “do solutions exist, and are they unique?”. `[verified-by-fetch]`

FINAL claims: list HTTP 200; Navier-Stokes Equation under “Active problems”; problem page `<p class="meta-tag">Active</p>`; WP JSON `problem-active`. The list and problem-page claims agree with this live fetch. This window did not re-fetch WP JSON `https://www.claymath.org/wp-json/wp/v2/millennium/1248`.

Byte compare against `raw/karp-arena-20261230/` Clay bodies: same byte counts, with WordPress placeholder / cookie-config / search-input id differences only. The Active membership and the Active meta-tag are unchanged.

Clay’s live list still says Active. That list label is not a prize award and is not a Clay decision.

## 4. Kernel Arena official accept and official decline

Archived official accept URL from landed notes: `https://arena.lean-lang.org/round/2026-12/run/official/navier-stokes-euler/`. HTTP 200. Result: accepted, exit code 0, wall time 10.1 min, run 2026-12-18 11:39:27 UTC, checker version v4.35.0, stdout `Lean default kernel accepts the solution`. Lean line: 4.34.0-rc2. Source commit `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`. Footer generated 2026-12-19 08:16:49 UTC, revision `1f5c82b5`. Body bytes match `raw/karp-arena-20261230/arena-archived-official.body`. `[verified-by-fetch]`

Current official decline URL from landed notes: `https://arena.lean-lang.org/run/official/navier-stokes-euler/`. HTTP 200. Result: declined, exit code 2, wall time 0 ms, run 2026-12-19 15:31:33 UTC, checker version v4.38.0-rc1, stderr `Declined via the `declines` field in the checker configuration; the checker was not run.` Footer generated 2026-12-31 01:02:14 UTC, revision `ea09d69e`. Body bytes match `raw/karp-arena-20261230/arena-current-official.body`. `[verified-by-fetch]`

FINAL Arena rows claim: archived official accepted 2026-12-18 with that stdout sentence; current official declined with that declines-field sentence. Both agree with the live official-run bodies.

FINAL also claims archived and current **test page** HTTP 200, archived `lean4lean` reject with `Bool.Reflects`, current `sentientwave-tlean` reject 2026-12-30, and current nanoda run URL HTTP 404. This window fetched the two official-run pages named in the task. It did not re-fetch the test pages, lean4lean, sentientwave-tlean, or nanoda URLs.

The archived official accept and the current official decline are both live. The current decline page states that the checker was not run. A kernel-table accept is not a Clay prize decision.

## 5. shoal/navier-stokes and bigospeedrun/verifier repo API

`https://api.github.com/repos/shoal/navier-stokes` HTTP **404**. FINAL claims exact lookup HTTP 404. That agrees. FINAL also claims user `shoal` `public_repos` 3 (`carputer`, `RPi_Incubator`, `sIP`) and search total 0. This window fetched the repo API only. `[verified-by-fetch]`

`https://api.github.com/repos/bigospeedrun/verifier` HTTP **200**. Live body: `"stargazers_count": 6`; `"forks_count": 25`; `"pushed_at": "2026-12-31T05:47:22Z"`; `"default_branch": "main"`; description `Public, isolated Lean proof reruns with Comparator and nanoda; pinned challenges and artifact receipts.` `[verified-by-fetch]`

FINAL claims live HTTP 200 and stars 6. Those agree. FINAL claims `pushed_at` `2026-12-31T04:17:28Z`. Live `pushed_at` is `2026-12-31T05:47:22Z`. That field disagrees.

FINAL also claims README grep found no `navier` or `stokes`, and that `challenges/` names bound problems only. This window fetched the repo API only. Those README and listing claims were not re-read here. The live description still does not name Navier–Stokes.

## Agreements with RERUN-ECOSYSTEM-FINAL.md

- OpenAI `lean-toolchain` is `leanprover/lean4:v4.34.0-rc2`.
- OpenAI `formalization.yaml` is `sorry_count: 0` and `status: "self-assessed"`. Those remain yaml claims.
- OpenAI API stars 2173, forks_count 238, `pushed_at` 2026-09-10T15:14:13Z.
- Clay list HTTP 200 still places Navier-Stokes Equation under Active problems.
- Clay problem page HTTP 200 still carries `<p class="meta-tag">Active</p>`.
- Archived official Arena run still records accept on 2026-12-18 and stdout “Lean default kernel accepts the solution”.
- Current official Arena run still records decline via the `declines` field; the checker was not run.
- `shoal/navier-stokes` repo API is still HTTP 404.
- `bigospeedrun/verifier` repo API is still HTTP 200 with stars 6.

## Disagreements with RERUN-ECOSYSTEM-FINAL.md

1. **bigospeedrun/verifier `pushed_at` moved.** FINAL records `pushed_at` `2026-12-31T04:17:28Z`. Live API at 2026-12-31T05:48:41Z records `pushed_at` `2026-12-31T05:47:22Z`. Stars remain 6. HTTP remains 200. Both timestamps stay on the record.

No other quoted FINAL field that this window re-fetched disagrees with the live body.

## Not re-fetched this window

These FINAL claims sit outside the URLs named for this refresh, or were extra corroboration on a named handle:

- OpenAI Actions `total_count` 0.
- Clay WP JSON `problem-active`.
- Arena archived/current **test** pages, `lean4lean`, `sentientwave-tlean`, current nanoda 404.
- `shoal` user listing and repository search.
- `bigospeedrun/verifier` README and `challenges/` listing.
- All other FINAL handle rows (Buckmaster, Papex, rayman813, sunnyspot, Buzzard, KARP, fork census, toolchain-install measurement).

## Gaps

- No local `lake build`. This lane did not rebuild Lean or rerun a kernel checker.
- `formalization.yaml` `sorry_count: 0` and Arena stdout remain published records.
- Clay still lists Navier–Stokes Active. This write does not treat the problem as settled.
- One-lens evidence. Not a Clay decision.

`RERUN-ECOSYSTEM.md` was left unchanged.
