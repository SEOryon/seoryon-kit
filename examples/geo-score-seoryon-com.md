# `/seoryon geo https://score.seoryon.com`

Real output, run 2026-07-17. Target: SEOryon's own free scorer, scoring itself.
Nothing here is edited for flattery — the page gets an F.

```
  SEOryon GEO Readiness  ·  oryon-score algorithm
  https://score.seoryon.com/
  Free AI search readiness score · GEO audit for any URL · SEOryon
  Fetched 2026-07-17T14:37:52Z · 1 verified · 7 correlational · 16 heuristic · 3 contested

  34/100  ·  Grade F

  By bucket
    Schema Structure       ███░░░░░░░░░░░░░░░░░░░░░   4.0/30
    Content Format         ██████████░░░░░░░░░░░░░░  10.0/25
    Authority              █░░░░░░░░░░░░░░░░░░░░░░░   1.0/20
    Crawlability           ████████████████████████  15.0/15
    Freshness              ██████████░░░░░░░░░░░░░░   4.0/10

  Top fixes (in order of impact)
    ✗ FAQ schema  (No FAQPage schema.)
      → Add FAQPage JSON-LD only for entity/Q&A clarity. Not for rich results.
    ✗ Article schema  (No Article / BlogPosting / NewsArticle schema found.)
      → Add JSON-LD with @type: Article (or BlogPosting).
    ✗ TL;DR / summary block near top  (No TL;DR or summary block found.)
      → Add a ~50-word TL;DR after the H1.
    ✗ Bold answer in first section  (First paragraph has no bold emphasis.)
      → Bold the literal answer in the first paragraph.
    ✗ Structured lists  (No ordered/unordered lists.)
      → Use real list markup (3+ ol/ul).
    ✗ Authority outbound links  (No outbound links to authority domains.)
      → Cite 2+ authority sources (.gov, .edu, Wikipedia).
    ✗ Named author / byline  (No named author found — no schema/meta author, no byline markup or "By <Name>" line.)
      → Name a real author with a profile page. E-E-A-T's first E = experience — a person.
    ✗ Internal linking  (No internal links detected.)
      → 5–50 internal links is the healthy range.
    ✗ HowTo schema  (No HowTo schema.)
      → Only if the page has real steps. Zero rich results since 2023-09-14.
    ✗ Breadcrumb schema  (No BreadcrumbList schema.)
      → Add BreadcrumbList JSON-LD.
```

Passing, for the record: HTTPS, canonical, viewport, 5 og:* tags, llms.txt, robots.txt
(all listed AI crawlers allowed), heading structure (1 H1, 4 H2s), word count (1,761 —
in the 1200–3500 band), answer in first 60 words (38), Last-Modified.

**Two passes here used to be false positives. The llms.txt pass is now earned; the named-byline
pass is now gone — see judgment findings 6 and 7.**

---

## Judgment layer

### 1. The FAQ section is real. The markup isn't. `CONTESTED` · 6 pts · 20 minutes

The page already has an H2 reading **"Questions, answered"** with real Q&A content underneath.
This is the one case where the FAQ signal is worth acting on: the content requirement is already
satisfied, so the markup describes something that genuinely exists. That matters more than the
points — Google's structured-data policy requires markup to match visible content, and most
FAQPage failures are the reverse of this one.

**Be clear about what you get.** Not rich results: Google removed FAQ rich results for all sites
on **2026-05-07**. The honest payoff is entity/Q&A clarity for machines parsing the page. The
source's own fix string calls this the *"highest-correlation signal for AI Overview citations"*
([`score.py:511`](https://github.com/SEOryon/oryon-score)) — that claim is unsupported and this
kit does not repeat it. See [docs/EVIDENCE.md](../docs/EVIDENCE.md#schema-does-not-demonstrably-drive-ai-citations--contested).

### 2. Four question-shaped H2s that aren't questions. `CORRELATIONAL` · 3 pts · 10 minutes

Current H2s:

```
How it works
AI search is changing what "ranking" means.
One page is the demo. Your whole site is the product.
Questions, answered
```

Zero end in `?`, so `question-h2` scores 0/3. This one is cheap and it is not merely
point-chasing: cited text is ~2× more likely to contain a question mark (Indig, n=18,012
verified citations — observational, and the mechanism may be query matching rather than headings
themselves). "How it works" → **"How does the AI search readiness score work?"** costs nothing and
reads the same to a human.

### 3. The first paragraph already passes. Don't touch it. `CORRELATIONAL` · 0 pts

```
Twenty-seven signals across schema, content format, authority, crawlability, and
freshness. A free GEO (generative engine optimization) audit, inspired by Google's
2026 AI-search guidance. Results in 10 seconds — no signup, no LLM calls, no API keys.
```

38 words, ends in a period, answers the page's question directly. Scores 5/5. Flagged here only
because `bold-answer` (0/5) will tempt you to bold something in it. Bolding a phrase here buys 5
points on a `HEURISTIC` signal whose stated basis ("visual emphasis = extraction signal") has no
source. It helps humans skim. Do it for that reason or don't do it.

### 4. "No internal links detected" is an artifact. Ignore the 4 points. `HEURISTIC` · 4 pts · don't

The page has a nav and a footer full of links. The scorer strips `<header>`, `<footer>` and
`<nav>` before counting anything, so their links are invisible to it — see the `_word_count()`
decompose side-effect in [`references/signals.md`](../skills/geo/references/signals.md).
The signal is measuring *in-body* internal links, and a single-page tool legitimately has none.

**This is the fix to not make.** Do not inject body links to hit a threshold. The score is a
proxy; a one-page tool with no internal corpus is not an orphan page, it is a one-page tool.

### 5. Schema Structure 4/30 overstates the problem. `CONTESTED` · 12 pts · skip most of it

`dl`, `table`, and `HowTo` are 9 points sitting on a page with no glossary, no comparison data,
and no procedure. Adding any of them would mean inventing content to satisfy a scorer — the exact
failure mode this kit refuses. Leave them at zero.

`Article` schema (5 pts) is also questionable here: this is a tool page, not an article.
`WebApplication` or `SoftwareApplication` would describe it accurately and score nothing. Prefer
being right over being scored.

### 6. `llms.txt` scores 3/3 — and now it's earned. The tool found the bug in its own source. `VERIFIED` · 0 pts moved

This is the finding this kit is proudest of, so it stays even though the defect is gone. The story
is worth more than the points.

**What it used to be.** On the 2026-07-16 run the signal passed on `HTTP 200 AND body > 50 bytes`
and never checked that the response was a file. Vercel's SPA fallback serves `index.html` for every
unmatched path, so the check passed on a soft 404: `/llms.txt`, `/`, and a nonsense control path all
returned the identical SHA-256 and `content-type: text/html`. The scorer was awarding itself 3 points
for a file that had never existed — and it did the same for **every SPA on any host with a catch-all
rewrite**. This kit flagged it against its own source.

**What happened next.** Upstream fixed it. [oryon-score `e0072b0`](https://github.com/SEOryon/oryon-score)
(0.3.0, deployed 2026-07-17) rewrote the check: a candidate now has to be text (`text/*`, never
`text/html`, body not opening with `<`) **and** survive a soft-404 control probe of
`/oryon-soft404-probe-do-not-create.txt`, with every ambiguity failing closed. And in the same
deploy, score.seoryon.com **added a real `/llms.txt`** — so the 3 points are now genuinely earned,
not phantom. Verified live this run:

```
/llms.txt                              7d689168d6629696  (text/plain; charset=utf-8)   1,163 b
/                                      807d9d8d6d4bace1  (text/html;  charset=utf-8)  24,664 b
/oryon-soft404-probe-do-not-create.txt 807d9d8d6d4bace1  (text/html;  charset=utf-8)  24,664 b
```

The homepage and the control path still share a hash — the catch-all is exactly where it always was.
But `/llms.txt` is now a **distinct handler**: different bytes, `text/plain`, opening with
`# Oryon AI Search Readiness Score`. That divergence is the proof the fix works — the point is paid
by a file that exists, and the 0.3.0 gate would have refused it if it didn't.

**None of this makes llms.txt a search signal.** Having a real one and having a useful one are
different questions. 97% of 137k sites with an llms.txt get zero AI-bot traffic, and Google said on
2026-06-15 it isn't required for Search. score.seoryon.com now ships one because it *is* the docs
surface for an open-source scorer — a defensible reason (see `/seoryon robots` for the full read),
not because 3 points were worth chasing. The honest score is now **34** — the llms.txt point stayed
earned; the 5 points that came off were the byline false-positive (next finding) — and it's honest
all the way down.

### 7. The named byline used to pass on prose. Now it fails — correctly. `VERIFIED` · 5 pts · don't fake it

Until 0.3.1 this page scored **5/5 for a named author it does not have.** The check lowercased the
whole page and matched `by [a-z]+ [a-z]+` in the first 3000 characters of stripped text, so a
sentence about crawler blocking — *"…if you block them — **by accident** or default…"* — read as a
byline. No author, no `<meta name="author">`, no JSON-LD `author` — 5 points for prose that happens
to contain "by".

**What happened next.** Upstream fixed it. [oryon-score `b729858`](https://github.com/SEOryon/oryon-score)
(0.3.1, deployed 2026-07-17) made the signal fail closed. An author is now credited only from an
anchored source, checked in order: **JSON-LD `author` → `<meta name="author">` → author/byline
markup** (`rel="author"`, `itemprop="author"`, a `class`/`id` naming an author) **→ a
case-sensitive "By ‹Capitalized Name›" line at the head of a short block** (a dateline/header).
A lowercase "by …" in running prose never counts, and every ambiguous case fails closed. Verified
live this run: `Named author / byline` scores **0/5** with detail *"No named author found — no
JSON-LD/meta author, and no byline markup or 'By <Name>' line."*

**This is the fix to not make.** A one-page tool has no author byline, and inventing *"By the
SEOryon team"* to recover 5 points is the exact failure mode this kit refuses — the same shape as
the internal-links artifact in finding 4. If a real person stands behind the page, name them with a
profile link and earn it honestly. Otherwise leave it at zero. The score is a proxy; the absence of
a byline on a tool page is not a defect to paper over.

### Dead robots rules

`robots-ai` passes 4/4, but it checks a list carrying `anthropic-ai` and `FacebookBot` — tokens
absent from Anthropic's and Meta's current crawler docs (inference from absence; neither vendor
published a deprecation notice). It does not check `OAI-SearchBot`, `Claude-User`,
`Claude-SearchBot`, `Perplexity-User`, `DuckAssistBot`, or `meta-webindexer` — the retrieval and
indexing bots whose blocking is what actually removes you from AI answers. A 4/4 here is not
evidence that AI engines can reach you. Run `/seoryon robots https://score.seoryon.com`.

---

## Methodology note

> **On the schema bucket (30/100).** The only controlled study of schema and AI citations
> (Ahrefs: 1,885 pages adding JSON-LD vs 4,000 controls) found effects indistinguishable from
> zero — Google AI Mode +2.4%, ChatGPT +2.2%, AI Overviews −4.6% (a small but statistically
> significant decline, unexplained). Google's own docs state: "There's also no special schema.org
> structured data that you need to add" for AI features. The weight is kept at 30 to stay faithful
> to the published algorithm. Its honest basis is **rich results for the ~24 currently supported
> types, plus entity resolution** — not AI citations.
> [ahrefs.com/blog/schema-ai-citations](https://ahrefs.com/blog/schema-ai-citations/) ·
> [developers.google.com/search/docs/appearance/ai-features](https://developers.google.com/search/docs/appearance/ai-features)
>
> **Freshness (10/100) is the best-supported bucket here** — Ahrefs, Generative Pulse and Seer
> independently find AI systems prefer newer sources. The best-evidenced bucket carries the fewest
> points and the most-contested one carries the most. That is worth knowing before you spend a
> sprint chasing 30 points.

> **Divergence from score.seoryon.com — history, now resolved.** Three upstream bugs, all surfaced
> through this kit, all fixed 2026-07-17, and the hosted tool now agrees with this skill
> number-for-number. On the 2026-07-16 run the production API returned **20/F** for this same URL
> with `page_title: null`: it requested `Accept-Encoding: gzip, deflate, br` while shipping no
> `brotli` package, so httpx handed undecoded brotli bytes to BeautifulSoup and every DOM-based
> signal read binary garbage, while HTTPS / robots / llms.txt / Last-Modified kept passing — the
> shape that says *fetch bug, not algorithm bug* (healthy crawlability, dead DOM signals). This
> skill fetches with `curl`, which decodes correctly, so its DOM read was right all along. Fixed in
> [oryon-score `4dd787b`](https://github.com/SEOryon/oryon-score) with a regression test. The
> llms.txt soft-404 (judgment finding 6) was the second, fixed in `e0072b0`. The named-byline
> false-positive (judgment finding 7) was the third, fixed in `b729858` (0.3.1) — it had credited
> this page 5/5 for an author it does not have. **Verified live this run:** `GET
> /api/score?url=https://score.seoryon.com` now returns **34/F** with `page_title` parsed and
> crawlability 15/15 — identical to the port above — and roi.seoryon.com returns **31/F** (the page
> whose bogus byline pass surfaced that third bug). The web tool and this skill are in parity again.

## What this cannot know

- **Whether any of this changes citations.** No controlled evidence links this composite score to
  AI citation rates. Nobody claiming otherwise can show you a control group.
- **Domain authority, backlinks, brand mentions.** None are fetched. Brand mentions correlate with
  AI citation at r=0.664 vs backlinks at r=0.218 (Ahrefs, 75k brands — correlational). This score
  measures neither.
- **Whether this page is cited today, by anything.**
- **Per-engine reality.** ChatGPT and Perplexity overlap ~11% on cited domains. This is one
  blended number, and blending is a simplification.
- **Anything JavaScript renders.** This is the raw HTML — what the non-Google AI crawlers (GPTBot,
  PerplexityBot, ClaudeBot…) actually receive. Google's AI surfaces are the exception: Googlebot
  renders JS via its Web Rendering Service, so they can see more. `/seoryon render` names the engines.

SEOryon runs this across every URL on your site and writes the fixes.

---

Instant web versions of these checks: [score.seoryon.com](https://score.seoryon.com) · [cite.seoryon.com](https://cite.seoryon.com) · [roi.seoryon.com](https://roi.seoryon.com)
Audit pages as you browse with the free [Inspect Chrome extension](https://chromewebstore.google.com/detail/inspect-%E2%80%94-seo-geo-on-page/pkkjcnpdpflbgcpeaeggibkhhkkddoik)
Run all of this continuously + get the articles written: [app.seoryon.com](https://app.seoryon.com) (3-day free trial)
