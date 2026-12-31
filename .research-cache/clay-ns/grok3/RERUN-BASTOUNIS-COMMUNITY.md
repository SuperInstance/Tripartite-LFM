# RERUN-BASTOUNIS-COMMUNITY — live fetch of the two remaining reported-from-lane-notes sentences

Access date: **2026-12-30** local / **2026-12-31 UTC**. Lane: grok3. One-lens evidence, not a Clay decision.
Fetch window: **2026-12-31T04:46:18Z–2026-12-31T04:49:29Z**. First HTTP **2026-12-31T04:46:31Z**; last HTTP **2026-12-31T04:48:52Z**. `[verified-by-fetch]` `raw/rerun-bastounis-20261230/fetch-window.txt` and `fetch-log.txt`.
`RERUN-BASTOUNIS-COMMUNITY.md` was absent at write time, so this is the primary deliverable name.
This write does **not** edit committed `RERUN-ECOSYSTEM.md`.
Raw bodies: `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/rerun-bastounis-20261230/`.
`[verified-by-fetch]` = HTTP body and headers saved in this window.
This lane did **not** run `lake build`, Comparator, nanoda, or any kernel checker. No git. No README edits. No elan/lean process was started or stopped.
A fetched abstract, PDF, blog post, or explainer page is a **published claim**. It is not a machine check of Lean, and it is not a Clay decision.

Named inputs re-read before the fetch: committed `RERUN-ECOSYSTEM.md` (50 lines); `COMMUNITY-VERDICT.md`. Exact arXiv id recovered from both files: **2610.08144**. COMMUNITY-VERDICT cites `arxiv.org/abs/2610.08144`. Sweep notes recover the scheme-qualified URL `https://arxiv.org/abs/2610.08144`.

The committed 50-line file still labels these two sentences `[reported-from-lane-notes]`:

- “Bastounis–Circelli–Hansen arXiv:2610.08144 reported Lean/PDF divergence and did not claim the NL proof is wrong”
- “Community readings remain split”

---

## 1. arXiv:2610.08144 — Lean/NL divergence

Live fetches of the recovered id all returned HTTP **200**. The id did **not** 404. No replacement paper was sought.

| URL | HTTP | UTC | Bytes | Role |
| --- | --- | --- | --- | --- |
| https://arxiv.org/abs/2610.08144 | 200 | 2026-12-31T04:46:31Z | 42508 | abs / abstract page |
| https://arxiv.org/html/2610.08144 | 200 | 2026-12-31T04:46:33Z | 633265 | HTML paper |
| https://arxiv.org/pdf/2610.08144 | 200 | 2026-12-31T04:46:55Z | 1710171 | PDF, 25 pages by pypdf |

Abs metadata `[verified-by-fetch]`: title “Navier-Stokes lost in translation: Why Lean verification of AI autoformalisation does not guarantee correct natural language proofs”; authors Bastounis, Alexander; Circelli, Fabian; Hansen, Anders C.; `citation_date` 2026/10/06; submitted 6 Oct 2026; version `[v1]`; comments “25 pages, 4 Figures”; `citation_arxiv_id` 2610.08144; `citation_pdf_url` `https://arxiv.org/pdf/2610.08144`. Header `date: Thu, 31 Dec 2026 04:46:31 GMT`. `.err` empty.

### Quoted Lean/PDF divergence sentence

The abs abstract, the HTML paper, and the PDF extract all contain this sentence `[verified-by-fetch]`:

> In particular, we show that the formalised Lean proof does not correspond to the NL proof of blow-up of solutions to the Navier-Stokes equations.

Sources: abs HTTP 200 `https://arxiv.org/abs/2610.08144`; HTML HTTP 200 `https://arxiv.org/html/2610.08144`; PDF HTTP 200 `https://arxiv.org/pdf/2610.08144`.

The abs abstract does **not** contain the authors’ disclaimer. The HTML and PDF do `[verified-by-fetch]`:

> Disclaimer: We do not make claims about the correctness of OpenAI’s NL proof, we only make statements about mistranslations into Lean.

HTML HTTP 200 `https://arxiv.org/html/2610.08144`; PDF HTTP 200 `https://arxiv.org/pdf/2610.08144`.

Further published claims from the same PDF/HTML, not a machine check of OpenAI’s Lean `[verified-by-fetch]`:

- Example 3.1: “Figure 3 concerns the estimate in Lemma 8.6, equation (8.19), of OpenAI’s Finite time blowup for Navier–Stokes.” Comparison at commit `f9e8bc5`. NL equation (8.19) uses input order \(m+4\); the cited Lean estimate uses \(m+5\).
- Remark 3.2: “Consistent mismatch between \(m+4\) and \(m+5\) derivatives.”
- Example 3.3: equation (10.19), which the paper places in the proof of Lemma 10.5. “The issue here is not only a change in the bound, but also a change in the mathematical argument used to establish it.” The PDF comparison shows the NL bound in terms of \(B_R\) and the Lean estimate also using \(A_R\).

These sentences are the authors’ published reading of the NL paper versus the Lean artifact. This lane did not rebuild Lean and did not check Lemma 8.6 or Lemma 10.5.

### Versus committed RERUN-ECOSYSTEM.md

Committed sentence: “Bastounis–Circelli–Hansen arXiv:2610.08144 reported Lean/PDF divergence and did not claim the NL proof is wrong `[reported-from-lane-notes]`.”

Live record: the id resolves HTTP 200; the abstract states that the formalised Lean proof does not correspond to the NL proof; the PDF/HTML disclaimer states that the authors do not make claims about the correctness of OpenAI’s NL proof. The committed paraphrase is consistent with those published sentences. The committed label remains `[reported-from-lane-notes]` because this write did not edit that file. The paper’s own wording is Lean versus NL proof; “PDF” is the committed file’s gloss, matching Buzzard’s later “pdf proof” wording rather than the abstract’s “NL proof”.

---

## 2. Community readings remain split

COMMUNITY-VERDICT conclusion sentence, re-read this write:

> Community readings remain split: Gowers and Buzzard treat forced blowup as known/resolved; Hou, Schneider, Aaronson, and ns.org keep unforced (A)/(B) open as of their dates; Baez and Newton et al. treat the November unforced claim as unverified.

That sentence names eight community sources. This write fetched **at most 6** community URLs, as instructed.

### URLs recovered from COMMUNITY-VERDICT.md

| Named source | URL as recoverable | In COMMUNITY-VERDICT.md? |
| --- | --- | --- |
| Gowers | `gowers.wordpress.com/2026/09/17/why-i-didnt-sign-the-fields-medallists-letter/` | yes, scheme omitted |
| Buzzard | `xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/` | yes, scheme omitted |
| Hou | `siam.org/.../openai-s-navier-stokes-construction-what-c-infty-forcing-changes/` | truncated; full path recovered from `sources/sweep-A-community.md`: `https://www.siam.org/publications/siam-news/articles/openai-s-navier-stokes-construction-what-c-infty-forcing-changes/` |
| Schneider | `terrytao.wordpress.com/2026/09/23/headlines-and-inside-stories-understanding-and-trust-in-ai-for-mathematics-science-and-engineering/` | yes, scheme omitted |
| Aaronson | `scottaaronson.blog/?p=10062` | yes, scheme omitted |
| ns.org | `navier-stokes.org/progress/` | yes, scheme omitted |
| Baez | `johncarlosbaez.wordpress.com/2026/12/29/post-millennium-problem-5/` | yes; **not fetched** (6-URL cap) |
| Newton–Gibbon–Sreenivasan | `arxiv.org/abs/2612.09131` | yes; **not fetched** (6-URL cap) |

No named split-readings URL was missing from COMMUNITY-VERDICT except that Hou’s URL is truncated there. Baez and Newton URLs are present and were left unfetched because of the cap.

### Live community fetches (6 URLs)

| Handle | URL | HTTP | UTC | Quoted sentence |
| --- | --- | --- | --- | --- |
| Gowers 2026-09-17 | https://gowers.wordpress.com/2026/09/17/why-i-didnt-sign-the-fields-medallists-letter/ | 200 | 2026-12-31T04:48:05Z | “we now know not just that the Navier-Stokes equation with smooth forcing admits finite-time blow-up, but we have a proof of that, which builds on a great deal of wonderful work done by human mathematicians.” |
| Buzzard 2026-11-12 | https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/ | 200 | 2026-12-31T04:48:15Z | “For example OpenAI's resolution of the Navier-Stokes problem is 640K lines of code and compiles fine on my laptop.” Also: “there are instances where the pdf proof and the Lean proof diverge. In these cases, who knows if the pdf proof is OK!” |
| Hou, SIAM 2026-11-02 | https://www.siam.org/publications/siam-news/articles/openai-s-navier-stokes-construction-what-c-infty-forcing-changes/ | **403** | 2026-12-31T04:48:17Z | No article sentence. Body is a Cloudflare “Just a moment...” challenge (`cf-mitigated: challenge`). Retry at 2026-12-31T04:48:50Z also HTTP **403**. 403 is a rate limit / challenge, not a 404. |
| Schneider guest post 2026-09-23 | https://terrytao.wordpress.com/2026/09/23/headlines-and-inside-stories-understanding-and-trust-in-ai-for-mathematics-science-and-engineering/ | 200 | 2026-12-31T04:48:19Z | “(The unforced version of the problem, whether smooth solutions exist for all time without external forcing, remains open.)” |
| Aaronson 2026-09-15 | https://scottaaronson.blog/?p=10062 | 200 | 2026-12-31T04:48:22Z | “there’s smooth initial data that leads to a singularity in finite time, at least if a smooth external force is applied (the case with no external force is still unresolved).” Page `published_time` 2026-09-15T17:09:44+00:00. |
| ns.org progress | https://navier-stokes.org/progress/ | 200 | 2026-12-31T04:48:26Z | “Whether flows without external force always stay smooth remains open.” Page line: “Last reviewed: September 29, 2026”. |

All five HTTP 200 community bodies ended as HTML. `.err` files empty. `[verified-by-fetch]`

Gowers page stamp: “This entry was posted on September 17, 2026 at 7:55 am”. `[verified-by-fetch]`

Buzzard’s live 12 November post uses “OpenAI's resolution of the Navier-Stokes problem” and records PDF/Lean divergence. The word “resolved” as a confidence claim is **not** on that fetched page. COMMUNITY-VERDICT also cites New Scientist 2026-10-08 for Buzzard “confident the problem is resolved”; that New Scientist URL was not in the six-URL community set and was not fetched here.

Hou’s SIAM page was not readable this window. This write does **not** re-quote Hou from lane notes as if it were a live 200.

### Versus committed RERUN-ECOSYSTEM.md

Committed sentence: “OpenAI claims forced alternatives (C) and (D). Unforced (A)/(B) is a different statement. Community readings remain split `[reported-from-lane-notes]` COMMUNITY-VERDICT.”

Live record from the five readable pages: Gowers treats forced smooth-forcing blow-up as known with a proof; Buzzard treats the OpenAI Lean artifact as compiling and records PDF/Lean divergence; Schneider, Aaronson, and ns.org keep the unforced / no-external-force case open or unresolved. That is a split of public readings on the fetched pages. Hou’s unforced-open reading was **not** reconfirmed live (HTTP 403). Baez and Newton, named in the COMMUNITY-VERDICT split sentence for the November claim, were not fetched.

The committed one-line “Community readings remain split” matches the readable live pages as a status paraphrase. It does not itself quote those pages. The committed label remains `[reported-from-lane-notes]` because this write did not edit that file.

This split is a community-record observation. It is not a Clay decision, and it is not a finding that either 2026 NS claim is proved or refuted.

---

## Gaps

- Hou SIAM article: HTTP 403 twice; Cloudflare challenge; no live quote.
- Baez 2026-12-29 and arXiv:2612.09131: URLs present in COMMUNITY-VERDICT; not fetched (6-URL cap).
- New Scientist 2026-10-08 Buzzard quotes: not re-fetched this write.
- Abs abstract does not carry the NL-correctness disclaimer; that sentence is on the HTML/PDF.
- This lane did not machine-check Lean, Comparator, or the NL estimates named in arXiv:2610.08144.
- Committed `RERUN-ECOSYSTEM.md` was left unchanged at 50 lines.
