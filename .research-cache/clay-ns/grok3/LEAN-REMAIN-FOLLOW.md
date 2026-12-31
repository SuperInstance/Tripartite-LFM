# LEAN-REMAIN-FOLLOW

Access date: **2026-12-30 local / 2026-12-31 UTC**. Lane: grok3 remaining Lean/estate follow-up. One-lens evidence. This file is not a Clay decision.
`LEAN-REMAIN-FOLLOW.md` did not exist, so this write uses that path.
Already-landed notes left unchanged: `LEAN-ESTATE-REMAIN.md`, `LEAN-FORK-REMAIN-186.md`, `RERUN-ECOSYSTEM.md`, `RERUN-ECOSYSTEM-FINAL.md`, `LEAN-FORK-SWEEP.md`.
This lane did not git, clone, push, edit READMEs, delete files, run `lake build`, or stop elan/lean processes. No toolchain install was started. Blind lens: claim-binder design files were not read.
Label: `[verified-by-fetch]` = HTTP body saved in this window, or a local file re-read this write. `[measured]` = local size, hash, listing, or process observed this write. `[inferred]` = a reading of those files. `[unverified]` = a check this lane did not perform.

Fetch window UTC: `2026-12-31T05:21:07Z`–`2026-12-31T05:22:51Z`.
User-Agent: `grok-desk-research/1.0`. Fetches made: **23**. HTTP 403: **0**. HTTP 404: **0**. HTTP 406: **0**.
GitHub REST was not used. All 23 bodies came from `raw.githubusercontent.com`. [verified-by-fetch]
Raw status, headers, bodies, and err files: `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-remain-follow-20261231/`.
README identity is not tree identity.

Prior remain notes re-read: `LEAN-ESTATE-REMAIN.md`, `LEAN-FORK-REMAIN-186.md`. Saved pin copies under `raw/lean-estate-remain-20261231/` and `raw/rerun-pins-cert-20261230/` were re-read. Saved 186 README bodies under `raw/lean-fork-remain-186-20261231/` were re-hashed. Saved Buckmaster tree `raw/lean-estate-remain-20261231/buckmaster-tree-recursive.body` was re-read. [verified-by-fetch]

---

## What the remain notes left unread that this pass could fetch

| Note | Left unread or unfetched | This pass |
| --- | --- | --- |
| `LEAN-ESTATE-REMAIN.md` | Current raw OpenAI pins were fetched at 05:03Z except `lake-manifest.json`. 186 never-named live forks were still README-unread at that write. Buckmaster tree was listed; `lean/README.md` body was unread in that window. Toolchain was not installed. | Pins and `lake-manifest.json` re-read and live-fetched. 186 READMEs were already landed by the later remain-186 note; this pass re-hashed those saved bodies and did not re-fetch them. Buckmaster tree listing re-read. `elan toolchain list` recorded. |
| `LEAN-FORK-REMAIN-186.md` | All 186 README bodies landed and matched the two OpenAI hashes. Trees of those 186 forks were not walked. `formalization.yaml` and Comparator files on those forks were not fetched. | Confirmed the 186 saved README md5 groups. Fetched `formalization.yaml` and `ComparatorChallenges/README.md` for 8 of the 186, including the four named renamed repos. Trees were not walked. |

---

## OpenAI pins

Saved copies were already present in this lane’s raw dirs, so they were re-read first. Live raw bodies were then fetched in this window and compared. [verified-by-fetch]

| File | Saved copy re-read | Live HTTP | Live bytes | Live md5 | Pins still match `leanprover/lean4:v4.34.0-rc2` |
| --- | --- | --- | --- | --- | --- |
| `lean-toolchain` | `raw/lean-estate-remain-20261231/openai-lean-toolchain.body` (05:03Z) and `raw/rerun-pins-cert-20261230/` | 200 | 29 | `ab383bc4528cc950b0ed43e564411d4a` | yes: body is `leanprover/lean4:v4.34.0-rc2` |
| `lakefile.toml` | estate-remain and pins-cert | 200 | 662 | `308280c50b5d6a8e20c6c2eabcf1c487` | yes: mathlib `rev = "v4.34.0-rc2"`; Comparator `rev = "v4.34.0-rc2"` |
| `formalization.yaml` | estate-remain and pins-cert | 200 | 4555 | `0bd47c67539de6be3b07988c17cbf700` | yaml itself does not name the Lean toolchain; live body matches the saved 05:03Z copy |
| `lake-manifest.json` | `raw/rerun-pins-cert-20261230/openai-lake-manifest.body` (04:46Z); absent from the 05:03Z remain dir | 200 | 3810 | `3920a9188f468adf531bbfd28e753ffd` | yes: mathlib `inputRev` `v4.34.0-rc2` rev `85e3a25e006c35636f0e53b0e9296caca2685bc0`; Comparator `inputRev` `v4.34.0-rc2` rev `19e111e2141cf333c7daff0f64c5f24acc91dd2e`; Cli `inputRev` `v4.34.0-rc2` |

Live bodies match the saved copies and the local `ns-rerun/NavierStokesAndEuler/` clone files byte for byte. [verified-by-fetch] live raw; [measured] clone files.

Live `lakefile.toml` still names package `NavierStokesAndEuler`, default targets `NavierStokes`, `Euler`, and `ComparatorChallenges`, and Euler options `autoImplicit = false`, `warningAsError = true`. Live `lake-manifest.json` still names the package `fluidEquations`. Live `formalization.yaml` still records `sorry_count: 0` on the project and on the four main results, and `review.status: "self-assessed"`. Those yaml sentences are repository self-reports. This lane did not rebuild the package. [verified-by-fetch]

`ComparatorChallenges/README.md` was also live-fetched as the OpenAI baseline for the fork sample: HTTP 200, 665 bytes, md5 `b40f2073e1ae82632b77c4c756bd8bd7`. It matches `raw/refresh/ComparatorChallenges_README.md` and the clone copy. [verified-by-fetch]

Two historical OpenAI yaml bodies were fetched to identify the 4379-byte fork yaml:

| Commit | HTTP | bytes | md5 | Match |
| --- | --- | --- | --- | --- |
| `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538` | 200 | 4379 | `399af9ba064a2bbd2f6fcd82d7accb67` | earlier OpenAI yaml |
| `f9e8bc5b38b6e212696e8a30e3e91517af887bbd` | 200 | 4555 | `0bd47c67539de6be3b07988c17cbf700` | current HEAD yaml |

The only line difference between those two OpenAI yaml bodies is two added source `id` PDF URLs on current HEAD / `f9e8bc5`. [verified-by-fetch]

---

## Remain-186 README md5 confirmation

`LEAN-FORK-REMAIN-186.md` said no landed README md5 differed from the two OpenAI hashes. This pass re-hashed the saved bodies under `raw/lean-fork-remain-186-20261231/` and did not re-fetch the 186 READMEs. [verified-by-fetch]

| Check | Result |
| --- | --- |
| Names in `names-186.tsv` | 186 |
| Saved `*-README.body` files for those names | 186 |
| Saved status `200` | 186 |
| md5 `2b67ccc10175c10c71e0462ea8bd8f91` (2018 bytes) | **120** |
| md5 `d5575afa657ac8dc36a358bd43f16282` (2470 bytes) | **66** |
| Other md5 | **0** |
| README that is not OpenAI text | **none** |

The two OpenAI hashes match the 05:03Z saved bodies `fork-0xErgod-README.body` (2018) and `fork-AdaWorldAPI-README.body` (2470). Reconfirm table: `raw/lean-remain-follow-20261231/remain-186-md5-reconfirm.tsv`. The remain-186 `readme-analysis.tsv` also has 186 rows and `openai_match=True` on every row. [verified-by-fetch]

Because no README md5 differed, the outlier-tree sample named by the remain-186 note still has an empty candidate set. Trees of these 186 forks were not walked. [inferred] from the md5 groups; tree contents [unverified] this write.

---

## Eight-fork `formalization.yaml` and Comparator README sample

Eight of the 186 were fetched. The four required renamed repos are included. The other four are the remaining renamed names in the 186 list plus the first index name `5ky9uy/NavierStokesAndEuler`. All 16 fork URLs returned HTTP 200. [verified-by-fetch]

| Repo | index `pushed_at` | saved README md5 | yaml HTTP | yaml bytes | yaml vs current OpenAI HEAD | Comparator README HTTP | Comparator README vs OpenAI |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `KETI-Andy/NS-exp` | 2026-09-08T11:00:49Z | `2b67ccc1…` | 200 | 4379 | differs; matches OpenAI `8937a8f` | 200 | byte match, 665 |
| `Millennialinformaticist/NavierStokesAndEuler-tracktrend` | 2026-09-08T11:00:49Z | `2b67ccc1…` | 200 | 4379 | differs; matches OpenAI `8937a8f` | 200 | byte match, 665 |
| `5ky9uy/NavierStokesAndEuler` | 2026-09-08T11:00:49Z | `2b67ccc1…` | 200 | 4379 | differs; matches OpenAI `8937a8f` | 200 | byte match, 665 |
| `cos4comp/nse2` | 2026-09-10T15:14:13Z | `d5575afa…` | 200 | 4555 | byte match | 200 | byte match, 665 |
| `v5ph/navier-study` | 2026-09-10T15:14:13Z | `d5575afa…` | 200 | 4555 | byte match | 200 | byte match, 665 |
| `swxrob/fork_navierstokesandeuler` | 2026-09-10T15:14:13Z | `d5575afa…` | 200 | 4555 | byte match | 200 | byte match, 665 |
| `andyrandriamiarisoa-web/OpenAi_NavierStokesAndEuler` | 2026-09-10T15:14:13Z | `d5575afa…` | 200 | 4555 | byte match | 200 | byte match, 665 |
| `joshjvmes/NavierStokesAndEuler-openai` | 2026-09-10T15:14:13Z | `d5575afa…` | 200 | 4555 | byte match | 200 | byte match, 665 |

The three 4379-byte yaml bodies are byte-identical to each other and to OpenAI `formalization.yaml` at `8937a8f`. They omit the two source `id` PDF URLs present on current OpenAI HEAD. The five 4555-byte yaml bodies are byte-identical to current OpenAI HEAD. All eight Comparator README bodies are byte-identical to current OpenAI `ComparatorChallenges/README.md`. [verified-by-fetch]

The four required renamed repos therefore still carry OpenAI yaml and Comparator README text: `KETI-Andy/NS-exp` carries the earlier OpenAI yaml; `cos4comp/nse2`, `v5ph/navier-study`, and `swxrob/fork_navierstokesandeuler` carry the current OpenAI yaml. That is a two-file identity fact on this sample. It is not a tree identity fact. [inferred]

The other 178 of the 186 forks were not yaml-fetched or Comparator-README-fetched. [unverified]

---

## Buckmaster tree listing

Saved listing re-read: `raw/lean-estate-remain-20261231/buckmaster-tree-recursive.body`, HTTP 200 at 05:03Z. Same body as `raw/rerun-pins-cert-20261230/buckmaster-tree-recursive.body` and `raw/lean-fork-sweep-20261231/trees/tristanbuckmaster_navier-stokes.json`. Tree sha `ad53419de079eb8f95f60313473374624a348546`. `"truncated": false`. 2305 entries, 2285 blobs, 2271 `.lean`. [verified-by-fetch]

Path search on that saved listing:

| Needle | Hits | Reading |
| --- | --- | --- |
| `numerical` | 0 | no path |
| `hash` | 0 | no path |
| `sha256` | 0 | no path |
| `flint` | 0 | no path |
| `certificate` | 11 | Lean modules or Comparator JSON under `lean/` |

The 11 `certificate` paths: `lean/Breakdown/CertCell/Certificate.lean`, `CertificateEnclosureStatements.lean`, `CertificateStatements.lean`, `lean/Breakdown/CertTorus/CertificateCorollary.lean`, `lean/Breakdown/FracCell/CertificateOfCell.lean`, `lean/Breakdown/FracCert/CertificateWeakProfile.lean`, `lean/CertificateChallenge.lean`, `lean/ExtendedCertificateChallenge.lean`, `lean/FractionalCertificateChallenge.lean`, `lean/comparator-certificate.json`, `lean/comparator-fractional-certificate.json`.

The earlier tree listing named no numerical path and no hash path. The `certificate` hits are formalization filenames. This pass therefore did not fetch Buckmaster formalization or Lean file bodies. No certificate payload was invented. [verified-by-fetch] of the listing.

Saved Buckmaster `lean/README.md` from the remain-186 window was re-read: 9236 bytes. The body says “The formalization contains no data.” That sentence is a repository self-report. Certificate bytes were not found in the listing. This is not a proof that no off-repo copy exists. [verified-by-fetch]

---

## elan toolchain

Recorded at `2026-12-31T05:23:11Z`. No install was started. No elan/lean process was stopped. [measured]

```
elan toolchain list
no installed toolchains
```

`elan show` printed `no active toolchain`. Saved output: `raw/lean-remain-follow-20261231/elan-toolchain-list.txt`. `~/.elan/toolchains/` still holds only `leanprover--lean4---v4.34.lock`. Observed install processes at the same snapshot, left running: pid 2076970 (retry loop), pid 2572303 (`timeout 27000 elan toolchain install leanprover/lean4:v4.34.0-rc2`), pid 2572305 (`elan toolchain install leanprover/lean4:v4.34.0-rc2`). Earlier remain notes named pid 2076974; that pid was not present in this snapshot. [measured]

---

## Live fetch table

All 23 URLs returned HTTP 200. [verified-by-fetch]

| # | UTC | HTTP | bytes | URL |
| --- | --- | --- | --- | --- |
| 1 | 05:21:09Z | 200 | 29 | `https://raw.githubusercontent.com/openai/NavierStokesAndEuler/main/lean-toolchain` |
| 2 | 05:21:10Z | 200 | 662 | `https://raw.githubusercontent.com/openai/NavierStokesAndEuler/main/lakefile.toml` |
| 3 | 05:21:13Z | 200 | 4555 | `https://raw.githubusercontent.com/openai/NavierStokesAndEuler/main/formalization.yaml` |
| 4 | 05:21:14Z | 200 | 3810 | `https://raw.githubusercontent.com/openai/NavierStokesAndEuler/main/lake-manifest.json` |
| 5 | 05:21:18Z | 200 | 665 | `https://raw.githubusercontent.com/openai/NavierStokesAndEuler/main/ComparatorChallenges/README.md` |
| 6 | 05:21:22Z | 200 | 4379 | `https://raw.githubusercontent.com/KETI-Andy/NS-exp/HEAD/formalization.yaml` |
| 7 | 05:21:23Z | 200 | 665 | `https://raw.githubusercontent.com/KETI-Andy/NS-exp/HEAD/ComparatorChallenges/README.md` |
| 8 | 05:21:24Z | 200 | 4555 | `https://raw.githubusercontent.com/cos4comp/nse2/HEAD/formalization.yaml` |
| 9 | 05:21:25Z | 200 | 665 | `https://raw.githubusercontent.com/cos4comp/nse2/HEAD/ComparatorChallenges/README.md` |
| 10 | 05:21:29Z | 200 | 4555 | `https://raw.githubusercontent.com/v5ph/navier-study/HEAD/formalization.yaml` |
| 11 | 05:21:30Z | 200 | 665 | `https://raw.githubusercontent.com/v5ph/navier-study/HEAD/ComparatorChallenges/README.md` |
| 12 | 05:21:33Z | 200 | 4555 | `https://raw.githubusercontent.com/swxrob/fork_navierstokesandeuler/HEAD/formalization.yaml` |
| 13 | 05:21:35Z | 200 | 665 | `https://raw.githubusercontent.com/swxrob/fork_navierstokesandeuler/HEAD/ComparatorChallenges/README.md` |
| 14 | 05:21:39Z | 200 | 4379 | `https://raw.githubusercontent.com/Millennialinformaticist/NavierStokesAndEuler-tracktrend/HEAD/formalization.yaml` |
| 15 | 05:21:40Z | 200 | 665 | `https://raw.githubusercontent.com/Millennialinformaticist/NavierStokesAndEuler-tracktrend/HEAD/ComparatorChallenges/README.md` |
| 16 | 05:21:41Z | 200 | 4555 | `https://raw.githubusercontent.com/andyrandriamiarisoa-web/OpenAi_NavierStokesAndEuler/HEAD/formalization.yaml` |
| 17 | 05:21:43Z | 200 | 665 | `https://raw.githubusercontent.com/andyrandriamiarisoa-web/OpenAi_NavierStokesAndEuler/HEAD/ComparatorChallenges/README.md` |
| 18 | 05:21:44Z | 200 | 4555 | `https://raw.githubusercontent.com/joshjvmes/NavierStokesAndEuler-openai/HEAD/formalization.yaml` |
| 19 | 05:21:46Z | 200 | 665 | `https://raw.githubusercontent.com/joshjvmes/NavierStokesAndEuler-openai/HEAD/ComparatorChallenges/README.md` |
| 20 | 05:21:47Z | 200 | 4379 | `https://raw.githubusercontent.com/5ky9uy/NavierStokesAndEuler/HEAD/formalization.yaml` |
| 21 | 05:21:48Z | 200 | 665 | `https://raw.githubusercontent.com/5ky9uy/NavierStokesAndEuler/HEAD/ComparatorChallenges/README.md` |
| 22 | 05:22:49Z | 200 | 4379 | `https://raw.githubusercontent.com/openai/NavierStokesAndEuler/8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538/formalization.yaml` |
| 23 | 05:22:51Z | 200 | 4555 | `https://raw.githubusercontent.com/openai/NavierStokesAndEuler/f9e8bc5b38b6e212696e8a30e3e91517af887bbd/formalization.yaml` |

---

## What remains unread

After this bounded pass, the following remain unread or unfetched:

1. Trees of the 186 forks, and trees of the 8 forks sampled in `LEAN-ESTATE-REMAIN.md`. File-by-file comparison of any of those fork trees to `openai/NavierStokesAndEuler`.
2. `formalization.yaml` and `ComparatorChallenges/README.md` for the other **178** of the 186 forks.
3. Fork `lean-toolchain`, `lakefile.toml`, `lake-manifest.json`, and Comparator JSON on the 186.
4. Local `lake build`, Comparator, nanoda, or `#print axioms` output. The toolchain is not installed.
5. Log bodies named by `LEAN-FORK-SWEEP.md`.
6. BlowupZoo `VERIFICATION.md`, SangmuanValte Actions run bodies, and Formal Conjectures `NavierStokes.lean`, listed unread by `LEAN-ESTATE-REMAIN.md` and not fetched here.
7. Current raw `lakefile.lean`. Pins-cert recorded HTTP 404 at 04:46Z; this pass did not re-fetch it.
8. Buckmaster Lean `Certificate*` bodies. The saved listing names those formalization paths and names no numerical or hash payload path. Those bodies were not fetched.

The 186 README bodies remain OpenAI text. README identity is not tree identity.

---

## Gaps

- This lane produced no local `lake build`, Comparator, nanoda, or `#print axioms` output.
- `formalization.yaml` `sorry_count: 0` and `self-assessed` remain repository claims.
- Eight sampled forks carry OpenAI yaml and Comparator README text, with three of those yaml bodies matching OpenAI `8937a8f` rather than current HEAD. The other 178 forks were not sampled for those two files.
- Identical README, yaml, or Comparator README bytes do not show that a fork tree still matches OpenAI.
- Buckmaster numerical-certificate absence is a listing fact plus the saved README sentence. Certificate bytes were not found. This is not a proof that no off-repo copy exists.
- Toolchain install was still in flight at `2026-12-31T05:23:11Z`. Those processes were not stopped.
- No lake build. One-lens snapshot. A later blind re-run is expected.
