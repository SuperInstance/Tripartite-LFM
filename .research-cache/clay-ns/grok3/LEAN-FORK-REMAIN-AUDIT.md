# LEAN-FORK-REMAIN-AUDIT

Access date: **2026-12-30 local / 2026-12-31 UTC**. Lane: grok3 Lean-lane remaining-fork README audit. One-lens evidence. This file is not a Clay decision.
`LEAN-FORK-REMAIN-AUDIT.md` did not exist, so this write uses that path. `RERUN-ECOSYSTEM.md` and existing notes were left unchanged.
This lane did not git, clone, push, edit READMEs, delete files, run `lake build`, Comparator, nanoda, or a kernel check, and did not stop the elan toolchain install.
This audit did not start a duplicate full fetch. The remain-186 fetch process had already finished.
Label: `[verified-by-fetch]` = a landed README body, status file, fetch log, or prior saved OpenAI README body opened in this write. `[measured]` = local size, hash, listing, or process check this write. `[inferred]` = a reading of those files. `[unverified]` = a check this lane did not perform.

Prior note re-read: `LEAN-ESTATE-REMAIN.md`, which left **186** never-named live forks unread. [verified-by-fetch]
Fetch window on the saved clock: `2026-12-31T05:08:15Z`–`2026-12-31T05:15:28Z`.
User-Agent on that fetch: `grok-desk-research/1.0`.
Raw: `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-fork-remain-186-20261231/`.
Audit snapshot UTC: `2026-12-31T05:24:43Z`. [measured]

---

## Fetch status

The fetch log `fetch-log.tsv` has 186 fork rows plus one Buckmaster `lean/README.md` row. `fetch-end.txt` records `2026-12-31T05:15:28Z`. `fetch-summary.json` records `readme_200: 186`, `http_403: 0`, `http_404: 0`, `names: 186`. [verified-by-fetch]

At `2026-12-31T05:19:13Z`, pid 2548394 was gone and no `fetch_readmes.py` process remained. The terminal record for that fetch shows exit 0. [measured]

Every named README in `names-186.tsv` has a landed `.status`, `.headers`, `.body`, and `.err`. No named README was missing, so this audit did not re-fetch. [measured]

---

## Counts

| Measure | Value |
| --- | --- |
| Named remaining forks | 186 |
| Landed README bodies | **186** |
| HTTP 200 | **186** |
| HTTP 404 | **0** |
| HTTP 403 | **0** |
| OpenAI-text copies | **186** |
| Independent-rebuild claims | **0** |
| nanoda claims | **0** |
| kernel-check claims | **0** |
| New Navier-Stokes result claims | **0** |
| Unread remainder of the 186 | **0** |
| Unfetched remainder of the 186 | **0** |

All 186 saved `.status` files are `200`. All 186 saved `.err` files are empty. Log HTTP, byte count, and md5 match the landed bodies. [verified-by-fetch]

---

## How OpenAI text was identified

Two OpenAI README bodies were used as references. [verified-by-fetch]

| Variant | bytes | md5 | Reference body |
| --- | --- | --- | --- |
| First-commit OpenAI README | 2018 | `2b67ccc10175c10c71e0462ea8bd8f91` | `raw/lean-estate-remain-20261231/fork-0xErgod-README.body`, byte-identical to `raw/lean-remaining-20261230/readmes/PetrefiedThunder_NavierStokesAndEuler-README.md` |
| Later OpenAI README | 2470 | `d5575afa657ac8dc36a358bd43f16282` | `raw/lean-estate-remain-20261231/fork-AdaWorldAPI-README.body`, byte-identical to the ns-rerun clone `README.md` and to `raw/lean-remaining-20261230/readmes/poyih_NavierStokesAndEuler-README.md` |

Every landed remain-186 body was opened, decoded, and compared byte-for-byte to those two texts. **120** bodies match the 2018-byte text. **66** bodies match the 2470-byte text. No other body appeared. [verified-by-fetch]

The 2018-byte text attributes the results to OpenAI and omits the later paper/blog links. The 2470-byte text is the current clone README, including those links. Both texts contain the OpenAI Navier–Stokes (C)/(D) sentences, the Euler blowup paragraph, the `lake exe cache get` / `lake build` recipe, and the heading `Independent proof checking`.

---

## Claim reading

Each landed body was searched for independent-rebuild language, Comparator, nanoda, kernel, and a new Navier-Stokes result. [verified-by-fetch]

**Independent rebuild.** No landed body contains `independent rebuild`, `independently rebuilt`, `I rebuilt`, or `we rebuilt`. There is no rebuild claim to quote.

The only build language present is the OpenAI recipe, copied onto every fork:

```
lake exe cache get
lake build
```

That recipe is an instruction. It is not a statement that this fork rebuilt the package.

**Comparator.** Every landed body contains the OpenAI sentence:

> For instructions on checking the formalizations with Comparator, see the [ComparatorChallenges README](ComparatorChallenges/README.md).

That sentence points at OpenAI checking instructions. It does not claim that this fork ran Comparator.

**nanoda.** The string `nanoda` is absent from all 186 bodies.

**Kernel check.** The string `kernel` is absent from all 186 bodies. The heading `Independent proof checking` is OpenAI text and names Comparator only.

**New Navier-Stokes result.** Every landed body repeats the OpenAI sentences that begin `For every positive viscosity, we prove two results:` and identify Clay alternatives (C) and (D). No body adds a fork-local theorem, a new blowup claim, or a statement that this fork proved a result beyond that copied OpenAI text.

Renamed repos in this 186 still carry OpenAI README text: `KETI-Andy/NS-exp`, `Millennialinformaticist/NavierStokesAndEuler-tracktrend`, `andyrandriamiarisoa-web/OpenAi_NavierStokesAndEuler`, `cos4comp/nse2`, `joshjvmes/NavierStokesAndEuler-openai`, `swxrob/fork_navierstokesandeuler`, `v5ph/navier-study`. [verified-by-fetch]

---

## Per-fork record

Each row is a landed body opened in this audit. Comparator = OpenAI instruction pointer only. [verified-by-fetch]

| n | repo | HTTP | bytes | OpenAI text | Comparator | nanoda | kernel | rebuild | new NS |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `5ky9uy/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 2 | `AMChristian/navierstokesandeuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 3 | `AdvancedAI-NL/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 4 | `Allan70/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 5 | `Appeon-a-Lew/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 6 | `Bibars-Amangeldy/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 7 | `BochaoKong/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 8 | `Bohr-niels/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 9 | `Chavosier/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 10 | `Craftyleosteel/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 11 | `Cronikoff/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 12 | `Davipar/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 13 | `DonCervantes/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 14 | `Duy-Thanh/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 15 | `Edwind9675/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 16 | `Egogorka/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 17 | `Eldo-F-Chagas/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 18 | `EsmaeilNarimissa/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 19 | `GPappasGR/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 20 | `George-Downing/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 21 | `Guillhermm/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 22 | `HermioneGranger1017/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 23 | `Hipposhark/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 24 | `J-Zhoufei/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 25 | `JimyZ13/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 26 | `Jxw2425/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 27 | `KETI-Andy/NS-exp` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 28 | `KINGjetkong/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 29 | `Kallenhard1/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 30 | `KenyaDonDraper/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 31 | `Khankindle/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 32 | `Kitanotora/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 33 | `KonstantinSerebryakov/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 34 | `LarryMai/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 35 | `LazyThree/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 36 | `Louie5172/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 37 | `Lucreitus/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 38 | `MING-ZCH/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 39 | `MahmoudAshrafAshmawy/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 40 | `Meljarak/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 41 | `MetinovAdik/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 42 | `Millennialinformaticist/NavierStokesAndEuler-tracktrend` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 43 | `Moustafa-Elgammal/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 44 | `MrAlcan/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 45 | `Mulugeta-Solomon/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 46 | `NS73/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 47 | `PediMathematician/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 48 | `PeterZs/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 49 | `Phelixh/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 50 | `RP-gustavofonseca/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 51 | `Retr0z999/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 52 | `Rodbourn/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 53 | `Sasha-Yan/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 54 | `Sharad30A20/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 55 | `SpotTheKitty/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 56 | `Tomster-1/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 57 | `UbajakaCJ/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 58 | `UlrikRibler/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 59 | `VMSolidus/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 60 | `WHY-Op109/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 61 | `YYXLN/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 62 | `ZhuJincheng-git/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 63 | `ZimoLiao/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 64 | `aas20262027-sketch/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 65 | `akarasulu/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 66 | `akatie/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 67 | `alanyao91168/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 68 | `alhermann/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 69 | `andyrandriamiarisoa-web/OpenAi_NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 70 | `annwy12/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 71 | `arashalghasi/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 72 | `astrowq/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 73 | `atul355/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 74 | `ayranamo/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 75 | `ayush-9s/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 76 | `bebekim/navierstokesandeuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 77 | `boorluck/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 78 | `bp-purana52127/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 79 | `caguerra/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 80 | `catnip-evergreen/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 81 | `chicodelarosa/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 82 | `clearnature/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 83 | `cnaples79/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 84 | `cos4comp/nse2` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 85 | `d142857/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 86 | `divanibarbosa/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 87 | `dreamerdad/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 88 | `eiketinen/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 89 | `erico-cfd/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 90 | `eurjc/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 91 | `existeundelta/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 92 | `facquah20/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 93 | `fluxsully/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 94 | `g2malik/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 95 | `gangolfkohnen/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 96 | `gantayatss/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 97 | `gazzola/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 98 | `haibianshifeng/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 99 | `hajunho/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 100 | `hamza-webdev/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 101 | `haoyi1118/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 102 | `haroya01/navierstokesandeuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 103 | `hexpert/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 104 | `hungdangdinhphu-svg/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 105 | `id5463/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 106 | `in-c0/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 107 | `isenbek/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 108 | `ivossos/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 109 | `jagg-ix/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 110 | `jaysontree/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 111 | `joaosuende/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 112 | `joshjvmes/NavierStokesAndEuler-openai` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 113 | `jzhe3/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 114 | `kalmancito/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 115 | `kwrjoseph/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 116 | `lane27/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 117 | `lava12005/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 118 | `livingbehindthemoon/navierstokesandeuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 119 | `low1408/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 120 | `lyurgg/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 121 | `maercaestro/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 122 | `mathematicalobsession/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 123 | `matteo-ax/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 124 | `mayishpacifi-cell/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 125 | `mconsidine/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 126 | `michaldziechcinski/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 127 | `mojealterego/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 128 | `molodiuc/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 129 | `morgen-code/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 130 | `mru33/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 131 | `nihalchoww/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 132 | `nomarinapps-boop/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 133 | `nu-ink/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 134 | `oDinZu/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 135 | `ofekbetzalel/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 136 | `or4nge19/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 137 | `peaklight-ai/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 138 | `phil-shenk/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 139 | `pupubear007/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 140 | `pzk3/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 141 | `qas2100/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 142 | `ralphptorres/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 143 | `riddickzhou/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 144 | `rifont/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 145 | `riverspoon608-hash/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 146 | `rohanmenon-dev/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 147 | `rohen97/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 148 | `rootcn/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 149 | `s9931016-coder/navierstokesandeuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 150 | `samuelahmed/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 151 | `sandipanb01/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 152 | `sankeerthrao/navierstokesandeuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 153 | `sebastian9/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 154 | `serg-alexv/navierstokesandeuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 155 | `shankch/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 156 | `shikharblacksea-debug/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 157 | `shloktech/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 158 | `shubhu121/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 159 | `siffi26/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 160 | `slavazeph-coder/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 161 | `solomonvimal/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 162 | `sonatturkan/navierstokesandeuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 163 | `sparowjake-troll/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 164 | `srcres258/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 165 | `stvdio-luisgui/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 166 | `subhasisjena1643/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 167 | `sunilgknair051/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 168 | `swxrob/fork_navierstokesandeuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 169 | `synabreu/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 170 | `tazeemc/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 171 | `temptgithub/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 172 | `thethinkmachine/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 173 | `triphon0/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 174 | `ttfrdg/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 175 | `ttvssssdwa/navierstokesandeuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 176 | `uuhan/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 177 | `v5ph/navier-study` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 178 | `vicks0704/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 179 | `violethz/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 180 | `vjirgale/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 181 | `walterhu1015/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 182 | `weidujianchazhe/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 183 | `white-wolf97/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 184 | `wisamreid/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 185 | `zluscher/NavierStokesAndEuler` | 200 | 2470 | yes, 2470-byte later | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |
| 186 | `zsliu98/NavierStokesAndEuler` | 200 | 2018 | yes, 2018-byte first-commit | OpenAI instruction pointer | no | no | no | OpenAI (C)/(D) copy only |

---

## Extra landed body

The same fetch also saved Buckmaster `lean/README.md` at `2026-12-31T05:15:27Z`. HTTP 200. 9236 bytes. md5 `236812d2938ec7b8cc1271e2c6fa5f96`. That body is not one of the 186 fork READMEs. It is an Alpöge–Buckmaster formalization note. It says “The formalization contains no data.” This audit records the landed body and does not treat it as an OpenAI-fork README. [verified-by-fetch]

---

## Gaps

- Identical README bytes do not show that a fork tree still matches `openai/NavierStokesAndEuler`. Trees of these 186 forks were not walked. [unverified]
- `formalization.yaml`, Comparator JSON, and Lean sources on these forks were not fetched. [unverified]
- This lane produced no local `lake build`, Comparator, nanoda, or kernel-check output. [unverified]
- The OpenAI (C)/(D) sentences on these forks are copied repository text. They are not an independent check of the paper or the Lean package.
- Buckmaster numerical-certificate absence remains a README sentence on a separate repository. Certificate bytes were not sought in this README audit.
- One-lens snapshot. A later blind re-run is expected. This is not a Clay decision.
