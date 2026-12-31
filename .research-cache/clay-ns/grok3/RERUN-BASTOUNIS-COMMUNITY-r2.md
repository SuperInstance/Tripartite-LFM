# RERUN-BASTOUNIS-COMMUNITY-r2 — live fetch of Bastounis and the split-community sentence

Access date: **2026-12-30** local / **2026-12-31 UTC**. Lane: grok3 rerun ecosystem. One-lens evidence. Not a Clay decision.
The named file `RERUN-BASTOUNIS-COMMUNITY.md` already existed, so this write uses `RERUN-BASTOUNIS-COMMUNITY-r2.md` and does not overwrite the earlier file.
This write does **not** edit committed `RERUN-ECOSYSTEM.md` (50 lines) or any existing note.
This lane did **not** clone, run `lake build`, Comparator, nanoda, or any kernel checker. No git. No README edits.
A fetched abstract, PDF, blog post, or explainer page is a **published claim**. It is not a machine check of Lean, and it is not a Clay decision.

Fetch window UTC: **2026-12-31T04:52:13Z–2026-12-31T04:57:17Z**. First HTTP **2026-12-31T04:52:20Z**; last HTTP **2026-12-31T04:57:17Z**. `[verified-by-fetch]` `raw/rerun-bastounis-20261230/r2-fetch-window.txt` and `r2-fetch-log.txt`.
Raw status, headers, and bodies for this write use the `r2-` prefix under `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/rerun-bastounis-20261230/`. Earlier unprefixed files in that directory were left in place.
Method: unauthenticated `curl`. HTTP **403** is treated as a rate limit / Cloudflare challenge, not a 404. HTTP **406** is not a 404.

Named inputs re-read before the fetch: `RERUN-ECOSYSTEM.md`; `RERUN-ECOSYSTEM-LIVE.md`; `RERUN-REMAINING-HANDLES.md`; `RERUN-PINS-CERT.md`. Those four notes name Bastounis–Circelli–Hansen **arXiv:2610.08144** and the COMMUNITY-VERDICT sentence “Community readings remain split”. They do not themselves print scheme-qualified community URLs. URLs were recovered from `COMMUNITY-VERDICT.md`, which the four notes cite, and from `sources/sweep-A-community.md` where COMMUNITY-VERDICT omitted a scheme or truncated a path.

The committed 50-line file still labels these two sentences `[reported-from-lane-notes]`:

- “Bastounis–Circelli–Hansen arXiv:2610.08144 reported Lean/PDF divergence and did not claim the NL proof is wrong”
- “Community readings remain split”

`RERUN-REMAINING-HANDLES.md` listed both sentences as still unfetched in that window. `RERUN-PINS-CERT.md` did not fetch them.

---

## 1. arXiv:2610.08144 — Lean/NL divergence

Live fetches of the recovered id all returned HTTP **200**. The id did **not** 404. No replacement paper was sought.

| URL | HTTP | UTC | Bytes | Role |
| --- | --- | --- | --- | --- |
| https://arxiv.org/abs/2610.08144 | 200 | 2026-12-31T04:52:20Z | 42508 | abs / abstract page |
| https://arxiv.org/html/2610.08144 | 200 | 2026-12-31T04:52:20Z | 633265 | HTML paper |
| https://arxiv.org/pdf/2610.08144 | 200 | 2026-12-31T04:52:39Z | 1710171 | PDF, `%PDF-1.7`, 25 pages by pypdf |
| https://export.arxiv.org/api/query?id_list=2610.08144 | 200 | 2026-12-31T04:53:40Z | 3212 | Atom API, `totalResults` 1 |

Abs metadata `[verified-by-fetch]`: title “Navier-Stokes lost in translation: Why Lean verification of AI autoformalisation does not guarantee correct natural language proofs”; authors Bastounis, Alexander; Circelli, Fabian; Hansen, Anders C.; `citation_date` 2026/10/06; “[Submitted on 6 Oct 2026]”; version `[v1]`; comments “25 pages, 4 Figures”; `citation_arxiv_id` 2610.08144; `citation_pdf_url` `https://arxiv.org/pdf/2610.08144`. Header `date: Thu, 31 Dec 2026 04:52:20 GMT`. PDF `content-disposition` filename `2610.08144v1.pdf`. API `published` `2026-10-06T10:58:01Z`. `.err` empty. HTML and abs bodies end with `</html>`.

### Quoted Lean/NL divergence sentence

The abs abstract, the HTML paper, the PDF extract, and the Atom API summary all contain this sentence `[verified-by-fetch]`:

> In particular, we show that the formalised Lean proof does not correspond to the NL proof of blow-up of solutions to the Navier-Stokes equations.

Sources: abs HTTP 200 `https://arxiv.org/abs/2610.08144`; HTML HTTP 200 `https://arxiv.org/html/2610.08144`; PDF HTTP 200 `https://arxiv.org/pdf/2610.08144`; API HTTP 200 `https://export.arxiv.org/api/query?id_list=2610.08144`.

The abs abstract does **not** contain the authors’ disclaimer. The HTML and PDF do `[verified-by-fetch]`:

> Disclaimer: We do not make claims about the correctness of OpenAI’s NL proof, we only make statements about mistranslations into Lean.

HTML HTTP 200 `https://arxiv.org/html/2610.08144`; PDF HTTP 200 `https://arxiv.org/pdf/2610.08144`.

Further published claims from the same PDF/HTML, not a machine check of OpenAI’s Lean `[verified-by-fetch]`:

- Example 3.1: “Figure 3 concerns the estimate in Lemma 8.6, equation (8.19), of OpenAI’s Finite time blowup for Navier–Stokes.” Comparison at commit `f9e8bc5`. NL equation (8.19) uses input order \(m+4\); the cited Lean estimate uses \(m+5\). HTML names the Lean theorem `norm_derivativeWord_inverse_le`.
- Remark 3.2: “Consistent mismatch between \(m+4\) and \(m+5\) derivatives.”
- Example 3.3: equation (10.19), which the paper places in the proof of Lemma 10.5. “The issue here is not only a change in the bound, but also a change in the mathematical argument used to establish it.”
- “the fact that we display only two examples does not mean that these are the only cases of mistranslations.”

These sentences are the authors’ published reading of the NL paper versus the Lean artifact. This lane did not rebuild Lean and did not check Lemma 8.6 or Lemma 10.5.

### Versus committed RERUN-ECOSYSTEM.md

Committed sentence: “Bastounis–Circelli–Hansen arXiv:2610.08144 reported Lean/PDF divergence and did not claim the NL proof is wrong `[reported-from-lane-notes]`.”

Live record: the id resolves HTTP 200; the abstract states that the formalised Lean proof does not correspond to the NL proof; the PDF/HTML disclaimer states that the authors do not make claims about the correctness of OpenAI’s NL proof. The committed paraphrase is consistent with those published sentences. The committed label remains `[reported-from-lane-notes]` because this write did not edit that file. The paper’s own wording is Lean versus NL proof; “PDF” is the committed file’s gloss.

---

## 2. Community readings remain split

COMMUNITY-VERDICT conclusion sentence, re-read this write:

> Community readings remain split: Gowers and Buzzard treat forced blowup as known/resolved; Hou, Schneider, Aaronson, and ns.org keep unforced (A)/(B) open as of their dates; Baez and Newton et al. treat the November unforced claim as unverified.

That sentence names eight community sources. This write fetched all eight named URLs, plus two Bastounis-commentary URLs recovered from COMMUNITY-VERDICT / sweep-A.

### URLs recovered

| Named source | URL fetched | Recovered from |
| --- | --- | --- |
| Gowers | https://gowers.wordpress.com/2026/09/17/why-i-didnt-sign-the-fields-medallists-letter/ | COMMUNITY-VERDICT, scheme added |
| Buzzard | https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/ | COMMUNITY-VERDICT, scheme added |
| Hou | https://www.siam.org/publications/siam-news/articles/openai-s-navier-stokes-construction-what-c-infty-forcing-changes/ | COMMUNITY-VERDICT truncated; full path from sweep-A |
| Schneider | https://terrytao.wordpress.com/2026/09/23/headlines-and-inside-stories-understanding-and-trust-in-ai-for-mathematics-science-and-engineering/ | COMMUNITY-VERDICT, scheme added |
| Aaronson 15 Sep | https://scottaaronson.blog/?p=10062 | COMMUNITY-VERDICT, scheme added |
| ns.org | https://navier-stokes.org/progress/ | COMMUNITY-VERDICT, scheme added |
| Baez | https://johncarlosbaez.wordpress.com/2026/12/29/post-millennium-problem-5/ | COMMUNITY-VERDICT, scheme added |
| Newton–Gibbon–Sreenivasan | https://arxiv.org/abs/2612.09131 | COMMUNITY-VERDICT, scheme added |
| New Scientist 8 Oct | https://www.newscientist.com/article/2592824-openai-mistranslated-mathematics-into-code-for-its-navier-stokes-proof/ | COMMUNITY-VERDICT truncated; full path from sweep-A |
| Aaronson 7 Oct / 11 Oct comment | https://scottaaronson.blog/?p=10169 | sweep-A Bastounis commentary |

### Live community fetches

| Handle | URL | HTTP | UTC | Quoted sentence |
| --- | --- | --- | --- | --- |
| Gowers 2026-09-17 | https://gowers.wordpress.com/2026/09/17/why-i-didnt-sign-the-fields-medallists-letter/ | 200 | 2026-12-31T04:53:40Z | “we now know not just that the Navier-Stokes equation with smooth forcing admits finite-time blow-up, but we have a proof of that, which builds on a great deal of wonderful work done by human mathematicians.” |
| Buzzard 2026-11-12 | https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/ | 200 | 2026-12-31T04:53:41Z | “For example OpenAI’s resolution of the Navier-Stokes problem is 640K lines of code and compiles fine on my laptop.” Also: “there are instances where the pdf proof and the Lean proof diverge. In these cases, who knows if the pdf proof is OK!” |
| Hou, SIAM 2026-11-02 | https://www.siam.org/publications/siam-news/articles/openai-s-navier-stokes-construction-what-c-infty-forcing-changes/ | **403** | 2026-12-31T04:53:42Z | No article sentence. Body is a Cloudflare “Just a moment...” challenge (`cf-mitigated: challenge`). Retry at 2026-12-31T04:57:15Z also HTTP **403**. 403 is a rate limit / challenge, not a 404. |
| Schneider guest post | https://terrytao.wordpress.com/2026/09/23/headlines-and-inside-stories-understanding-and-trust-in-ai-for-mathematics-science-and-engineering/ | 200 | 2026-12-31T04:53:43Z | “(The unforced version of the problem, whether smooth solutions exist for all time without external forcing, remains open.)” Page `published_time` 2026-09-24T02:06:58+00:00. |
| Aaronson 2026-09-15 | https://scottaaronson.blog/?p=10062 | 200 | 2026-12-31T04:53:45Z | “there’s smooth initial data that leads to a singularity in finite time, at least if a smooth external force is applied (the case with no external force is still unresolved).” Page `published_time` 2026-09-15T17:09:44+00:00. |
| ns.org progress | https://navier-stokes.org/progress/ | 200 | 2026-12-31T04:53:48Z | “Whether flows without external force always stay smooth remains open.” Page line: “Last reviewed: September 29, 2026”. Header `last-modified: Tue, 01 Dec 2026 07:04:00 GMT`. |
| Baez 2026-12-29 | https://johncarlosbaez.wordpress.com/2026/12/29/post-millennium-problem-5/ | 200 | 2026-12-31T04:53:49Z | “In November, Tristan Buckmaster and Levent Alpöge claimed the same result with no external force, which would settle the original problem. This claim has not yet been verified.” |
| Newton abs 2612.09131 | https://arxiv.org/abs/2612.09131 | 200 | 2026-12-31T04:53:50Z | v2, submitted 5 Dec 2026, last revised 22 Dec 2026. Abstract describes the OpenAI forced construction and the Alpöge–Buckmaster unforced claim. The abs abstract does **not** contain “await independent validation”. |
| Newton HTML/PDF | https://arxiv.org/html/2612.09131 and https://arxiv.org/pdf/2612.09131 | 200 / 200 | 2026-12-31T04:53:51Z / 04:54:22Z | “Although both claims await independent validation, they contain mathematical structures and possible physical mechanisms that merit investigation.” Also: “At the time of writing, the certificate has not been released with the preprint, and the claimed result awaits independent verification.” |
| New Scientist 2026-10-08 | https://www.newscientist.com/article/2592824-openai-mistranslated-mathematics-into-code-for-its-navier-stokes-proof/ | **406** | 2026-12-31T04:56:17Z | Empty body, `content-length: 0`. Retry with Accept headers at 2026-12-31T04:57:16Z also HTTP **406**. No live quote. |
| Aaronson “The Mathocalypse” | https://scottaaronson.blog/?p=10169 | 200 | 2026-12-31T04:56:17Z | Comment #272, 11 Oct 2026: “At most, these authors establish that the Lean proof might not perfectly match the informal one (but I wouldn’t have expected it to).” Post body also: “the Lean proof in that case does correctly solve the Millennium Prize problem.” |

HTTP 200 community bodies ended as HTML except the Newton PDF, which begins `%PDF-1.7` and is 56 pages by pypdf. `.err` files empty. `[verified-by-fetch]`

Gowers page stamp: “This entry was posted on September 17, 2026 at 7:55 am”. `[verified-by-fetch]`
Buzzard page stamp: `article:published_time` `2026-11-12T00:50:07+00:00`; visible date “November 12, 2026”; author display `xenaproject`. The live post links `https://arxiv.org/abs/2610.08144` as “Navier–Stokes lost in translation paper”. `[verified-by-fetch]`
Baez page stamp: `article:published_time` `2026-12-29T14:52:40+00:00`. `[verified-by-fetch]`
ns.org also says: “This page summarizes published literature and public statements; it is not an independent proof audit.” The 29 September review date is before the 20 November unforced claim. `[verified-by-fetch]`

Hou’s SIAM page was not readable this window. This write does **not** re-quote Hou from lane notes as if it were a live 200.
New Scientist Buzzard quotes from COMMUNITY-VERDICT / sweep-A were not reconfirmed live (HTTP 406). The 12 November Buzzard post does not use the New Scientist sentence “I am confident that the Navier-Stokes problem has been correctly resolved.”

### Versus committed RERUN-ECOSYSTEM.md

Committed sentence: “OpenAI claims forced alternatives (C) and (D). Unforced (A)/(B) is a different statement. Community readings remain split `[reported-from-lane-notes]` COMMUNITY-VERDICT.”

Live record from the readable pages: Gowers treats forced smooth-forcing blow-up as known with a proof; Buzzard treats the OpenAI Lean artifact as compiling and records PDF/Lean divergence; Schneider, Aaronson, and ns.org keep the unforced / no-external-force case open or unresolved; Baez says the November unforced claim has not yet been verified; Newton–Gibbon–Sreenivasan say both claims await independent validation. That is a split of public readings on the fetched pages. Hou’s unforced-open reading was **not** reconfirmed live (HTTP 403).

The committed one-line “Community readings remain split” matches the readable live pages as a status paraphrase. It does not itself quote those pages. The committed label remains `[reported-from-lane-notes]` because this write did not edit that file.

This split is a community-record observation. It is not a Clay decision, and it is not a finding that either 2026 NS claim is proved or refuted.

---

## Disagreements with committed RERUN-ECOSYSTEM.md

The committed file was left unchanged at 50 lines.

1. **Bastounis fetch label.** Committed sentence still labels the Bastounis Lean/PDF divergence claim `[reported-from-lane-notes]`. This write live-fetched arXiv:2610.08144. The live abstract, HTML, PDF, and API support the paraphrase. The committed label is now stale relative to this fetch.

2. **Bastounis wording.** Committed file says “Lean/PDF divergence”. The live paper sentence is: “the formalised Lean proof does not correspond to the NL proof of blow-up of solutions to the Navier-Stokes equations.” The disclaimer is on the HTML/PDF, not on the abs abstract.

3. **Community-split fetch label.** Committed sentence still labels “Community readings remain split” `[reported-from-lane-notes]` COMMUNITY-VERDICT. This write live-fetched the named community pages except Hou (403) and New Scientist (406). Readable pages still show a split. The committed label is now stale relative to this fetch.

4. **Hou unread.** COMMUNITY-VERDICT includes Hou among the sources that keep unforced (A)/(B) open. Live SIAM URL returned HTTP 403 twice. This write does not treat Hou as reconfirmed.

5. **Buzzard “resolved”.** COMMUNITY-VERDICT says Gowers and Buzzard treat forced blowup as known/resolved, and cites New Scientist 2026-10-08 for Buzzard’s confidence sentence. Live 12 November Buzzard post uses “OpenAI’s resolution of the Navier-Stokes problem” and records PDF/Lean divergence. The New Scientist page returned HTTP 406, so the “confident … resolved” quote was not reconfirmed. Committed `RERUN-ECOSYSTEM.md` itself only says community readings remain split.

6. **ns.org date.** Live ns.org still says unforced remains open, last reviewed 29 September 2026. That page does not discuss the 20 November unforced claim. The committed one-line split sentence does not record that date seam.

7. **Later grok3 notes versus the committed file.** `RERUN-REMAINING-HANDLES.md` listed Bastounis and the split sentence as still unfetched. `RERUN-PINS-CERT.md` did not fetch them. The committed 50-line file still carries the lane-notes labels. This is a fetch-status disagreement. The live paraphrases themselves match the committed sentences.

`RERUN-ECOSYSTEM-LIVE.md` still records Bastounis as `[from-local-file]`. That file was left unchanged.

---

## Gaps

- Hou SIAM article: HTTP 403 twice; Cloudflare challenge; no live quote.
- New Scientist 2026-10-08: HTTP 406 twice; empty body; no live quote.
- Abs abstract does not carry the NL-correctness disclaimer; that sentence is on the HTML/PDF.
- Newton abs abstract does not carry “await independent validation”; that sentence is on the HTML/PDF.
- This lane did not machine-check Lean, Comparator, or the NL estimates named in arXiv:2610.08144.
- Committed `RERUN-ECOSYSTEM.md` was left unchanged at 50 lines.
- Earlier `RERUN-BASTOUNIS-COMMUNITY.md` was left unchanged.
- One-lens evidence. Not a Clay decision.

---

## Fetch inventory

| name | HTTP | bytes | complete? |
| --- | --- | --- | --- |
| r2-arxiv-abs | 200 | 42508 | yes |
| r2-arxiv-html | 200 | 633265 | yes |
| r2-arxiv-pdf | 200 | 1710171 | yes, `%PDF-1.7` |
| r2-arxiv-api | 200 | 3212 | yes |
| r2-gowers | 200 | 265341 | yes |
| r2-buzzard | 200 | 140940 | yes |
| r2-hou-siam | 403 | 5455 | challenge page |
| r2-schneider-tao | 200 | 188270 | yes |
| r2-aaronson-10062 | 200 | 374756 | yes |
| r2-ns-org | 200 | 101382 | yes |
| r2-baez | 200 | 165977 | yes |
| r2-newton-abs | 200 | 43080 | yes |
| r2-newton-html | 200 | 822478 | yes |
| r2-newton-pdf | 200 | 3857462 | yes, `%PDF-1.7` |
| r2-newscientist | 406 | 0 | empty |
| r2-aaronson-10169 | 200 | 415339 | yes |
| r2-hou-siam-retry | 403 | 5580 | challenge page |
| r2-newscientist-retry | 406 | 0 | empty |
