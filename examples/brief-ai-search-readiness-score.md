# `/seoryon brief "AI search readiness score"`

Real output, run 2026-07-16. Target keyword chosen because it is the term SEOryon's own free
scorer competes for — and because an SEO keyword is the hardest honesty test this kit has.
The corpus turned out worse than expected. That is the finding, and it is not edited down.

```
# Brief: AI search readiness score
2026-07-16T20:53Z · 16 verified · 2 correlational · 2 heuristic · 4 contested
Fetched 8 of top 8 (all HTTP 200). Word counts n=8.
Position 9 excluded: aimodeboost.com does not resolve (DNS SERVFAIL).

Intent: TRANSACTIONAL — 7 of 8 are free-tool lead-gen pages. Zero informational
        articles in the top 8. The only real article ranks #10.
The gap: 0 of 8 pages say what the score means, how it is computed, or whether it
        predicts anything. 0 of 8 cite a single primary source.
```

---

## Queries run

`n=4`. Four queries is a small sample of a personalized, temporally unstable surface. Disclosed
so this is re-runnable — diff it next month.

| # | Query | Type | Timestamp (UTC) |
|---|-------|------|-----------------|
| 1 | `AI search readiness score` | head | 2026-07-16T20:52Z |
| 2 | `what is an AI search readiness score` | question | 2026-07-16T20:52Z |
| 3 | `best AI search readiness score tools` | commercial | 2026-07-16T20:53Z |
| 4 | `AI search readiness score reddit` | forum | 2026-07-16T20:53Z |

**Two things the queries themselves revealed, before any page was fetched:**

`VERIFIED` — **Queries 1 and 2 returned the identical 10 results in near-identical order.** Adding
"what is" — an explicitly informational modifier — changed nothing. The engine is not holding a
separate informational result set for this term. It has one answer for this keyword, and that
answer is "here are tools."

`VERIFIED` — **Query 4 (`reddit`) returned 2 results, neither from reddit.com.** There is no forum
layer for this keyword. Nobody is discussing these scores in public where I can see it. Per §6 of
the skill, forum results are where the unanswered questions live; here that source is simply empty,
and I am not going to invent what it would have said. See *What this cannot know*.

## Intent — Transactional `HEURISTIC` (evidence `VERIFIED`)

**7 of 8 fetched pages are free-tool lead-gen pages.** That clears the skill's 5-of-8 line
comfortably, so the intent is not contested. The raw split:

`7 free-tool pages · 1 off-topic enterprise page · 0 informational articles`

Evidence, page by page — every one of these is a string read from the HTML I fetched at
2026-07-16T20:53Z:

| # | URL | What it actually is |
|---|-----|---------------------|
| 1 | trustworthydigital.com/ai-readiness-tool/ | Free tool + agency lead-gen (H2: *"This is only a snapshot. Is the rest of your site ready?"*) |
| 2 | cisco.com/…/readiness-index/assessment-tool.html | **Off-topic.** Enterprise AI-infrastructure readiness. Not search. |
| 3 | sitespeak.ai/tools/ai-score-my-site | Free tool, upsells a customer-service chatbot |
| 4 | webaloha.co/tools/ai-search-visibility-checker/ | Free tool + agency |
| 5 | grandranker.com/free-tools/ai-search-readiness | Free tool, SaaS platform upsell |
| 6 | discoveredlabs.com/tools/aeo-content-evaluator | Free tool, paste-content grader |
| 7 | rankprompt.com/tools/free-ai-readiness-checker/ | Free tool, SaaS upsell |
| 8 | verityai.co/tools/ai-search-readiness | **12-question self-assessment quiz** — no crawl at all |

`VERIFIED` — **Position 2 is not about this topic.** Cisco's page is enterprise AI adoption
readiness (H3s: *"3 obstacles to agentic AI adoption…"*, *"AI Workforce Consortium"*). It ranks on
the string "AI readiness assessment" and shares no entity with the other seven beyond the word
"AI". One of the eight slots on this SERP is occupied by a keyword collision. Excluded from topical
counts below where noted; kept in n for honesty about what the SERP actually returns.

**What this intent means for a writer, stated plainly:** the engine has decided this query wants a
*form to paste a URL into*, not a page to read. An article competing here is competing against
utility. That is a strategic fact, not a formatting one, and no amount of H2 tuning changes it.
The one article that does rank (ziptie.dev) sits at **#10** — below every tool.

## Format + depth

| Signal | Observed | n |
|--------|----------|---|
| Format | 7 of 8 are tool pages with a thin explainer wrapper | 8 |
| FAQ section | 6 of 8 have an explicit FAQ H2 | 8 |
| `FAQPage` schema | 5 of 8 | 8 |
| Comparison table | **1 of 8** has any `<table>` (trustworthydigital, ×1) | 8 |
| Definition list | **1 of 8** has any `<dl>` (sitespeak.ai) | 8 |
| Words | **405 – 1,468 · median 915.5** | 8 |
| Freshness | 3 of 8 expose any date; **5 of 8 expose none** | 8 |

**Word-count method** (travels with the number, per §3 — without it the number is noise): stripped
`<script>`, `<style>`, `<nav>`, `<header>`, `<footer>`, `<aside>` and HTML comments from the raw
curl'd HTML, then counted whitespace-separated tokens in what remained. Another tool will disagree
with these by ±30% on boilerplate stripping alone.

**This is not a target.** These eight numbers are eight editorial decisions someone made, not a
threshold anyone enforced. The 405-word page ranks **#8**; the 1,468-word page ranks **#4**; the
6,039-word article ranks **#10**, last. If word count were doing the work here, that ordering would
not exist. Do not read a median off this table and write to it.

`VERIFIED` — **#8 (verityai.co) has zero `<h2>` and zero `<h3>` elements.** 405 words, 47.5 KB of
body HTML, 39 script tags, headings rendered as styled `<div>`s. It ranks 8th anyway. Reported
because it is a direct counterexample to the heading advice the pages themselves sell.

**Freshness `VERIFIED` (dates) / `CORRELATIONAL` (value):**

| Page | `datePublished` | `dateModified` |
|---|---|---|
| trustworthydigital | 2025-06-30 | 2026-04-25 |
| webaloha | — | **2026-07-12** (4 days old) |
| discoveredlabs | 2026-01-27 | — |
| cisco, sitespeak, grandranker, rankprompt, verityai | **none exposed** | **none exposed** |

Five of eight pages publish no machine-readable date at all. Ahrefs, Generative Pulse and Seer
Interactive independently find *AI systems* prefer newer sources
([docs/EVIDENCE.md](../docs/EVIDENCE.md#freshness--correlational-and-the-best-supported-signal-we-have)).
That is about **AI citation, not Google rankings**, and I am not importing it as a ranking claim —
these five undated pages rank fine today. It is an opening for AI-surface citation, nothing more.

## The gap

### Contamination check — run first, per §7. This is the most valuable line in the brief.

`CONTESTED` — **0 of 8 ranking pages cite a single primary source.** Not one. I grepped all eight
for outbound links to `developers.google.com`, `openai.com`, `anthropic.com`, `arxiv.org`, `.gov`
or `.edu` (excluding schema.org boilerplate). The result is zero across the board:

```
trustworthydigital   0        grandranker      0
cisco                0        discoveredlabs   0
sitespeak.ai         0        rankprompt       0
webaloha             0        verityai         0
```

Eight pages telling you how AI engines choose sources, and none of them links to anything an AI
engine's makers published.

**The #10 article is worse, and it is the one everyone will copy.** ziptie.dev is the only real
article on this keyword. I mapped every outbound domain in its `entry-content`: **23 domains, of
which zero are primary.** The list is ahrefs, semrush, surferseo, seranking, exposureninja,
salt.agency, wellows, pushleads, mikekhorev, marketingltb, alloutseo, seomator, relixir.ai,
digitaloft, getcito, aleydasolis, wix — agency and vendor blogs, end to end. This is the slop loop
described in [docs/EVIDENCE.md](../docs/EVIDENCE.md) with a bibliography.

**Two of its four headline statistics have broken citation chains. I checked them.** `VERIFIED`

> *"AI search traffic has grown 527% year-over-year, yet 78% of businesses report zero visibility
> in AI-generated answers."* — ziptie.dev/blog/ai-search-readiness/, fetched 2026-07-16T20:53Z

| Claim | Cited to | What I found when I fetched the citation |
|---|---|---|
| **527% YoY** | semrush.com/blog/ai-seo-statistics/ | **Real but badly mis-framed.** Traces to the 2025 Previsible AI Traffic Report: **19 GA4 properties**, ~17,000 → ~107,000 LLM referral sessions, Jan–May 2024 vs Jan–May 2025. That is n=19 sites and a 17k-session base. ziptie presents it as a property of "AI search traffic" as a channel. (fetched 2026-07-16T20:55Z) |
| **78% zero visibility** | getcito.com/ultimate-generative-engine-optimization-checklist | **The figure is not on the page.** I curl'd it, stripped `<script>`/`<style>`, and searched the remaining 3,093 body words for `78%`. **Zero hits.** (fetched 2026-07-16T20:55Z) |
| **5x more citations** | getcito.com (same page) | **Also not on the page.** Zero hits for `5x more` in 3,093 body words. |
| **22% of brands optimizing** | aleydasolis.com | Agency blog. Not chased further. |

The only `22%` on the cito page is *"…22% of the total training data for GPT-3…"* — a completely
unrelated fact about Reddit in GPT-3's training set. Two of ziptie's four opening statistics are
hyperlinked to a page that does not contain them.

**Do not repeat 527%, 78%, 22%, or 5x.** Not in the draft, not in a slide, not "as context."

**And here is the loop closing in real time, in this session:** the search engine's own AI summary
for query 2 handed me *"AI search traffic has grown 527% year-over-year, yet 78% of businesses
report zero visibility"* as a flat statement of fact, unhedged and unattributed. One agency blog
with two dead citations is now the machine-generated answer to this question. I nearly pasted it
into this brief. **The gap on this keyword is that nobody has checked.**

*A methodological note against my own finding:* I searched the fetched HTML. If getcito renders
those figures client-side, they exist and I cannot see them. But ziptie's own claim was that a
*reader* can follow that link and verify — and a reader with curl cannot.

### Table stakes — H2 on ≥5 of 8. Cover these or look incomplete. `VERIFIED`

| Topic | Count | Example H2 (verbatim) |
|---|---|---|
| A "how it works" / "what we check" block | **6/8** | *"How the AI Search Readiness Checker Works"* (webaloha) |
| An FAQ section | **6/8** | *"AI Readiness Checker FAQ"* (rankprompt) |
| A named dimension list | **5/8** | *"What We Analyze"* (grandranker) |
| A closing upsell CTA | **6/8** | *"Ready to get cited by AI engines?"* (grandranker) |

### Differentiators — H2 on only 1–2 of 8. Someone thought these were worth writing. `VERIFIED`

- *"Why Technical AI Search Readiness Matters"* — webaloha, **1/8**
- *"How to Improve AI Search Readiness"* — webaloha, **1/8**
- *"Who should use the AI visibility checking tool?"* — trustworthydigital, **1/8**
- *"Optimize for Every AI Engine"* (per-engine breakdown) — grandranker, **1/8**
- *"Example AEO content evaluation results"* — discoveredlabs, **1/8**

### The actual gap — topics with **0 of 8** H2 coverage `VERIFIED` observation · `HEURISTIC` that it's worth writing

**1. No two of these tools measure the same thing, and nobody says so. 0/8.** `VERIFIED`

I pulled the scored dimensions straight from each page's H3s:

| Tool | Dimensions it scores | n |
|---|---|---|
| trustworthydigital | Extractability · Structure · Authority · Freshness | 4 |
| grandranker | Content Freshness · Structure & Schema · Authority & Citations · AI Extractability · Topical Depth | 5 |
| rankprompt | AI Bot Access · Schema.org · Meta Tags · Open Graph · SSL Certificate · Sitemap | 6 |
| verityai | 12 self-reported questionnaire answers — **no crawl** | 12 |
| webaloha | Structured data · Content structure · Standard web signals | 3 |

Five tools, five different rubrics, all emitting a number "out of 100", all called the same thing.
rankprompt scores **SSL certificate**; trustworthydigital scores **Extractability**. These numbers
are not comparable, and a reader running two tools and getting 40 and 80 has no way to learn why.
**Zero of eight pages acknowledge that another tool's score exists.**

**2. Nobody publishes their weights or methodology. 0/8.** `VERIFIED` — Not one page states how its
0–100 is computed. Every one of them asks you to act on a number whose derivation is unpublished.

**3. Nobody validates the score against anything. 0/8.** `VERIFIED` — I grepped all eight for
`correlat*`, `validat*`, `control group`, `predict`, `proven`, `study of`, `we tested`. No page
presents evidence that its score relates to any observed citation outcome. `discoveredlabs` asserts
bands — *"Scores above 70 indicate strong AI search readiness"*, *"Scores below 50 suggest
significant optimization opportunities"* — with no stated basis for 70 or 50. It is the only page
that defines bands at all, and it defines them from nowhere.

**4. Nobody says GEO has no consensus measurement methodology. 0/8.** `CONTESTED` — as of 2026
there is no agreed definition or accepted measurement method for generative engine optimization
([docs/EVIDENCE.md](../docs/EVIDENCE.md#what-nobody-can-know--free-or-paid)). Eight pages sell a
measurement; none mentions that the field has not agreed on what is being measured.

**5. One page tells the truth, and it should be named.** `VERIFIED` — webaloha.co:

> *"The combined 0-100 score is a Web Aloha diagnostic heuristic. It is useful for prioritization,
> but it is not a platform score or prediction."*
> — webaloha.co/tools/ai-search-visibility-checker/, fetched 2026-07-16T20:53Z

The same page also writes *"there is no special AI schema and no citation guarantee"* and *"These
are useful web foundations, not secret GEO factors."* That is **1 of 8**. It is correct, it matches
Google's own documentation, and it is a differentiator precisely because seven competitors won't
say it. It is also the page with the freshest `dateModified` (2026-07-12). Credit where it is due —
the honest page exists and it ranks #4.

### Evidence gap `VERIFIED`

**0 of 8 carry original data.** No page publishes a crawl, a sample, a log study, or a number it
generated itself. Eight pages, zero primary sources, zero original data. **The corpus is opinion.**

### Format gap `VERIFIED`

**1 of 8 has a `<table>`. 1 of 8 has a `<dl>`. 0 of 8 has a tool comparison of any kind.** The one
artifact that would actually answer this query — a table of what each grader checks — does not
exist on this SERP. I built a partial one above from raw HTML in about a minute.

## Outline

Every heading justified inline by a count or a gap. An unjustified H2 is a guess the writer has to
obey. Given the transactional intent, **this outline is for a page attached to a working tool** —
shipping it as a standalone article means competing with utility using prose. Say that out loud in
the kickoff, not after the draft.

```markdown
# What an AI search readiness score actually measures (and what it can't)

[Answer-first, ~50 words, before the first H2: an AI search readiness score is one
 vendor's heuristic checklist rendered as a number. No two vendors check the same
 things. None publishes weights. None has validated the score against citations.
 Here is what they check and what the number is good for.]
<!-- CORRELATIONAL: 44.2% of ChatGPT citations come from the first 30% of content
     (Indig, n=18,012 verified citations, via Search Engine Land — primary paywalled).
     Observational: good writers already front-load, so it cannot separate cause from
     habit. Front-load anyway, because it is good writing. -->

## What an AI search readiness score is
<!-- 5/8 cover this ("What Is AI Readiness?", "What is an AI readiness score?").
     Table stakes. Keep it short — this is the commodity part. -->

## What the free graders actually check
<!-- 0/8 cover this comparatively. THE GAP. Five tools, five rubrics, all "out of 100".
     Ship the table from this brief; it is the artifact the SERP is missing. -->
   ### The dimensions nobody agrees on
   ### Why one tool gives you 40 and another gives you 80
   <!-- 0/8 acknowledge another tool exists -->

## What the score cannot tell you
<!-- 0/8 cover this. 1/8 (webaloha) gestures at it and ranks #4 with it. -->
   ### It is not a prediction, and no vendor claims a control group
   <!-- 0/8 present validation evidence. GEO has no consensus measurement
        methodology as of 2026 — docs/EVIDENCE.md -->
   ### Nobody publishes their weights
   <!-- 0/8 disclose methodology — verified by grep across all 8 -->

## The statistics circulating on this topic don't survive a fetch
<!-- 0/8 cover this. The strongest differentiator available: 527% is n=19 GA4
     properties; 78% and 5x are hyperlinked to a page that does not contain them.
     This is checkable in 10 minutes and nobody has checked. -->

## What to actually do instead
<!-- 2/8 gesture at this ("How to Improve AI Search Readiness" — webaloha, 1/8).
     Route to things that are real: server logs, GSC Generative AI performance
     report, referral traffic. Free, yours, not extrapolated. -->
   ### Check crawler access first — it is binary and it is verifiable
   <!-- 4/8 mention robots.txt; 2/8 mention GPTBot. The one check with a
        ground truth you own. -->
   ### Measure what is measurable, name what isn't

## Questions, answered
<!-- 6/8 have an FAQ H2. Table stakes. Use the verbatim questions below. -->
```

**On `FAQPage` schema for that last section:** 5 of 8 ship it. Add it only because the Q&A content
genuinely exists on the page — not for rich results. Google removed FAQ rich results for all sites
on **2026-05-07**
([docs/EVIDENCE.md](../docs/EVIDENCE.md#faq-and-howto-rich-results-are-dead--verified)). The honest
payoff is entity/Q&A clarity for machines parsing the page. `CONTESTED`

## Questions to answer

Verbatim, per §6. Every one is a string I read out of HTML I fetched at 2026-07-16T20:53Z. **None
is paraphrased and none is invented.**

> **People Also Ask was not exposed in these results — I can't see it from here; check the browser
> SERP.**

From real H2s and H3s of ranking pages:

| Question (verbatim) | Source | Element |
|---|---|---|
| *"What Is AI Readiness?"* | trustworthydigital.com/ai-readiness-tool/ | H2 |
| *"What is an AI readiness score?"* | sitespeak.ai/tools/ai-score-my-site | H2 |
| *"Why your AI Readiness Scores matter"* | trustworthydigital.com/ai-readiness-tool/ | H2 |
| *"Who should use the AI visibility checking tool?"* | trustworthydigital.com/ai-readiness-tool/ | H2 |
| *"What is a good AI search readiness score?"* | discoveredlabs.com/tools/aeo-content-evaluator | H3 |
| *"What dimensions does the evaluator score?"* | discoveredlabs.com/tools/aeo-content-evaluator | H3 |
| *"How is this different from traditional SEO tools?"* | discoveredlabs.com/tools/aeo-content-evaluator | H3 |
| *"Does this help with ChatGPT, Claude, and Perplexity citations?"* | discoveredlabs.com/tools/aeo-content-evaluator | H3 |
| *"What does "citation-ready" content mean?"* | discoveredlabs.com/tools/aeo-content-evaluator | H3 |
| *"Which AI Crawler Bots Should You Allow?"* | ziptie.dev/blog/ai-search-readiness/ (#10) | H3 |
| *"What Is llms.txt and Do You Need One?"* | ziptie.dev/blog/ai-search-readiness/ (#10) | H3 |
| *"Can I test if AI crawlers can access my site right now?"* | ziptie.dev/blog/ai-search-readiness/ (#10) | H3 |
| *"Why GA4 and Search Console Can't Measure AI Search Performance"* | ziptie.dev/blog/ai-search-readiness/ (#10) | H3 |

**The most important question on this list is *"What is a good AI search readiness score?"*** — it
is asked once, on one page, and answered with three unsourced bands. It is the question every user
of every one of these eight tools has the second they see their number, and the corpus has one
unsupported answer to it.

**From forums:** nothing. Query 4 returned no reddit.com results. This section would normally carry
the real language of the query; here it is empty and I am not filling it.

## Entities

Terms on **≥3 of 8** fetched pages (the ≥3 line is this skill's convention). These are things the
topic cannot be discussed without. **They are not keywords to hit a density on** — keyword stuffing
measured **−17.8%** in the GEO paper (Aggarwal et al., KDD 2024 — on a *simulated* GPT-3.5 engine,
so treat the magnitude loosely; the sign is the point). No density target appears in this brief.

```
Perplexity              — on 7/8 pages
ChatGPT                 — on 6/8 pages
Gemini                  — on 5/8 pages
llms.txt                — on 5/8 pages
citation(s)             — on 5/8 pages
Google AI Overviews     — on 4/8 pages
Claude                  — on 4/8 pages
robots.txt              — on 4/8 pages
AEO                     — on 4/8 pages
entity / entities       — on 4/8 pages
structured data         — on 4/8 pages
Schema.org / JSON-LD    — on 3/8 pages
GEO                     — on 3/8 pages
extractability          — on 3/8 pages
freshness               — on 3/8 pages
```

Below the reporting line, and interesting for it: **GPTBot 2/8 · Copilot 1/8 · Bing 1/8.**

`CONTESTED` — **llms.txt appears on 5 of 8 pages, more often than Google AI Overviews (4/8).** It is
the second-most-common technical entity in this corpus. Ahrefs found **97% of llms.txt files
received zero AI-bot traffic** across 137,000 sites (May 2026); a server-log study found **84 of
62,100** AI-bot requests targeted it; John Mueller calls it *"purely speculative"*
([docs/EVIDENCE.md](../docs/EVIDENCE.md#llmstxt-is-not-a-search-signal--contested)). Cover it
because the corpus made it table stakes and readers will ask. Cover it **with that evidence
attached**, which is a differentiator on a SERP where 0/8 pages cite anything.

## Internal links

**Skipped — and not because the repo is missing.**

I walked `/Users/amaury/SEOryon Github Skillset`. It is a real content repo: **28 markdown files,
0 `.mdx`, 0 `.astro`, 0 `.html`, no `.seoryon/links/graph.json`.** But it is a **Claude Code plugin
distributed on GitHub** — skill definitions, `docs/`, and `examples/`. It is not the site this brief
is for. An article targeting "AI search readiness score" would publish on **seoryon.com**, a
property this repo does not contain and whose URL structure I have not fetched and will not guess.

Suggesting `docs/EVIDENCE.md → "the evidence behind these claims"` as an *internal link* would put a
path in a brief that becomes a broken link the moment the draft ships to a web CMS — and the writer
would trust it, because the brief looks authoritative. §9 exists to prevent exactly that.

**What is true instead:** this repo is the *source material* for the article outlined above, not its
link graph. The gap section of this brief is largely
[`docs/EVIDENCE.md`](../docs/EVIDENCE.md) applied to a SERP — it already contains the primary-sourced
versions of the llms.txt, schema, freshness and GEO-paper claims that 0 of 8 ranking pages sourced.
If the article ships on seoryon.com, those become **outbound citations to a public GitHub URL**,
which on this SERP is a differentiator, not a formality. To generate a real internal link graph,
run `/seoryon links` **against the seoryon.com content directory** — not this one.

## Sources fetched

UA: `Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko)
Chrome/126.0.0.0 Safari/537.36 OryonAISearchScore/1.0 (+https://seoryon.com)` — same UA as
`/seoryon geo`, so a page that answers one command answers the other.

| # | URL | Status | Bytes | Words | H2s | Modified | Fetched (UTC) |
|---|-----|--------|-------|-------|-----|----------|---------------|
| 1 | trustworthydigital.com/ai-readiness-tool/ | 200 | 139,911 | 1,222 | 15 | 2026-04-25 | 2026-07-16T20:53Z |
| 2 | cisco.com/…/assessment-tool.html | 200 | 59,080 | 594 | 4 | — | 2026-07-16T20:53Z |
| 3 | sitespeak.ai/tools/ai-score-my-site | 200 | 271,704 | 1,192 | 9 | — | 2026-07-16T20:53Z |
| 4 | webaloha.co/tools/ai-search-visibility-checker/ | 200 | 160,028 | 1,468 | 6 | 2026-07-12 | 2026-07-16T20:53Z |
| 5 | grandranker.com/free-tools/ai-search-readiness | 200 | 206,355 | 545 | 5 | — | 2026-07-16T20:53Z |
| 6 | discoveredlabs.com/tools/aeo-content-evaluator | 200 | 118,849 | 1,409 | 6 | 2026-01-27 (pub) | 2026-07-16T20:53Z |
| 7 | rankprompt.com/tools/free-ai-readiness-checker/ | 200 | 118,307 | 639 | 4 | — | 2026-07-16T20:53Z |
| 8 | verityai.co/tools/ai-search-readiness | 200 | 53,816 | 405 | **0** | — | 2026-07-16T20:53Z |
| 9 | aimodeboost.com/tools/readiness-assessment/ | **DNS SERVFAIL** | — | — | — | — | 2026-07-16T20:53Z |
| 10 | ziptie.dev/blog/ai-search-readiness/ | 200 | 150,026 | 6,039 | 12 | — | 2026-07-16T20:53Z |

**Why I stopped at 8, and what I did with 9 and 10.** §2 caps the corpus at the top 8 organic
results. **Every count in this brief is n=8 — positions 1 through 8 of query 1.** Two disclosures:

- **Position 9 (`aimodeboost.com`) does not exist.** `curl` exit 6; `host aimodeboost.com` returns
  **SERVFAIL**. Not a 403, not a timeout — the domain does not resolve. A dead domain is being
  returned as a ranking result for this keyword. Excluded from n; **it would have been out of the
  corpus at the cap anyway**, so it costs the counts nothing. Reported because it is a real
  observation about this SERP's quality.
- **Position 10 (`ziptie.dev`) is outside the cap and is excluded from every count.** I fetched it
  because it was the **top result on query 4** and is the only informational article the keyword
  surfaces anywhere. It is quoted for its citation chain and its H3s, always labelled `#10`, and it
  is in none of the 0/8, 5/8 or 6/8 tallies. Its 6,039 words are excluded from the word-count range.

Secondary fetches, chasing citations (not part of n): `semrush.com/blog/ai-seo-statistics/` and
`getcito.com/ultimate-generative-engine-optimization-checklist`, both 2026-07-16T20:55Z.

## What this cannot know

- **Search volume, keyword difficulty, CPC, and traffic estimates.** There is no free, honest source
  for these and this tool has none. Not estimated here, not once. For real numbers: **Google Search
  Console** — free, your own data, actual impressions and clicks for queries you already rank for —
  or a paid tool that will tell you its methodology. Every AI-search-volume figure on the market is
  extrapolated from a small panel. A number invented here would be the only unfalsifiable thing in
  this file.
- **Why any of these pages rank.** This reports what ranks. Links, brand, domain history, and user
  signals are invisible to me and may be the entire explanation. **Nothing in this brief is a
  ranking factor and nothing is stated as one** — including the observation that a 405-word page
  with zero H2s ranks 8th.
- **The SERP you would see.** n=4 queries, one surface, one timestamp, one location. Yours is
  personalized, localized, and device-dependent.
- **Whether the gap is a gap or a graveyard.** Nobody covering "what does this score actually
  measure" may mean nobody wants it — and given the transactional intent, that is a live
  possibility, not a rhetorical hedge. I can see the subtopic is uncovered. I cannot see whether it
  is worth covering. The honest test is cheap: ship it attached to a working scorer, not alone.
- **What these pages look like after JavaScript runs.** I read raw HTML — which is what the
  non-Google AI crawlers actually receive (Google's AI surfaces render it via Googlebot). #8's
  headings may exist visually; they do not exist in
  the markup. If getcito renders the 78% client-side, my broken-citation finding is about what a
  reader with curl can verify, not about what the page displays.
- **Whether any of these tools' scores are wrong.** I verified that **none of them shows its work**.
  That is not the same as verifying they are inaccurate — and I have not run any of them.
- **Whether writing this brief changes anything.** No before/after, no control group, no
  attribution.

## SERP features seen

AI-summary block (queries 1, 2, 3, 4 — with the unsourced 527%/78% figures presented as fact on 2
and 4) · no People Also Ask exposed · no video · no images · **no forum/discussion block** · no top
stories.

> **This is WebSearch's view, not a browser's SERP.** Feature presence differs by device, location,
> login state, and query phrasing. **AI Overview presence is especially volatile** — it triggers and
> untriggers on the same query within a day. Treat this list as a snapshot at
> **2026-07-16T20:52Z–20:53Z**, not as the SERP's shape.

---

`/seoryon review <draft>` checks the draft against this brief once it's written.

SEOryon runs the checks these eight pages sell — and publishes the weights they don't.

---

Instant web versions of these checks: [score.seoryon.com](https://score.seoryon.com) · [cite.seoryon.com](https://cite.seoryon.com) · [roi.seoryon.com](https://roi.seoryon.com)
Audit pages as you browse with the free [Inspect Chrome extension](https://chromewebstore.google.com/detail/inspect-%E2%80%94-seo-geo-on-page/pkkjcnpdpflbgcpeaeggibkhhkkddoik)
Run all of this continuously + get the articles written: [app.seoryon.com](https://app.seoryon.com) (3-day free trial)
