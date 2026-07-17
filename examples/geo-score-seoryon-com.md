# `/seoryon geo https://score.seoryon.com`

Real output, run 2026-07-16. Target: SEOryon's own free scorer, scoring itself.
Nothing here is edited for flattery — the page gets an F.

```
  SEOryon GEO Readiness  ·  oryon-score algorithm
  https://score.seoryon.com/
  Free AI search readiness score · GEO audit for any URL · SEOryon
  Fetched 2026-07-16T20:43:48Z · 1 verified · 7 correlational · 16 heuristic · 3 contested

  39/100  ·  Grade F

  By bucket
    Schema Structure       ███░░░░░░░░░░░░░░░░░░░░░   4.0/30
    Content Format         ██████████░░░░░░░░░░░░░░  10.0/25
    Authority              ███████░░░░░░░░░░░░░░░░░   6.0/20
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
    ✗ Internal linking  (No internal links detected.)
      → 5–50 internal links is the healthy range.
    ✗ HowTo schema  (No HowTo schema.)
      → Only if the page has real steps. Zero rich results since 2023-09-14.
    ✗ Breadcrumb schema  (No BreadcrumbList schema.)
      → Add BreadcrumbList JSON-LD.
    ✗ Definition lists  (No definition lists.)
      → Use <dl><dt>term</dt><dd>definition</dd></dl> for glossary content.
```

Passing, for the record: HTTPS, canonical, viewport, 5 og:* tags, llms.txt, robots.txt
(all listed AI crawlers allowed), heading structure (1 H1, 4 H2s), word count (1,759 —
in the 1200–3500 band), answer in first 60 words (38), named byline, Last-Modified.

**One of those passes is a false positive — see judgment finding 6.**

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
decompose side-effect in [`references/signals.md`](../skills/seoryon-geo/references/signals.md).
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

### 6. `llms.txt` scores 3/3. The file does not exist. `VERIFIED` · −3 pts when fixed

The signal passes on `HTTP 200 AND body > 50 bytes`. It never checks that the response is a file.
Vercel's SPA fallback serves `index.html` for every unmatched path, so the check passes on a soft 404:

```
/llms.txt                            47deb097a3068b22  (text/html; charset=utf-8)
/                                    47deb097a3068b22  (text/html; charset=utf-8)
/definitely-not-a-real-path-xyz123   47deb097a3068b22  (text/html; charset=utf-8)
```

Identical SHA-256 across all three, including a control path invented for this check. The scorer is
awarding itself 3 points for a file that has never existed — and it does this for **every SPA on any
host with a catch-all rewrite**. The score above keeps the 3 points because parity with the published
algorithm is the contract; this section is where the truth goes.

**Do not "fix" this by adding an llms.txt.** No major AI vendor consumes one: 97% of 137k sites with
one get zero AI-bot traffic, and Google said in June 2026 it isn't required for Search. Fix the
*signal* (require `text/plain`; reject a body matching the homepage) and accept that this site's
honest score is **36, not 39**. Reported at [SEOryon/oryon-score](https://github.com/SEOryon/oryon-score).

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

> **Divergence from score.seoryon.com at the time of this run (2026-07-16) — since fixed.** The
> hosted scorer returned **20/F** for this same URL, with `page_title: null`: it requested
> `Accept-Encoding: gzip, deflate, br` while shipping no `brotli` package, so httpx handed
> undecoded brotli bytes to BeautifulSoup and every DOM-based signal read binary garbage, while
> HTTPS / robots / llms.txt / Last-Modified kept passing — exactly the 20-vs-39 shape above. This
> skill fetches with `curl`, which decodes correctly, so the 39/F here was right all along. Fixed
> upstream 2026-07-17 in [oryon-score `4dd787b`](https://github.com/SEOryon/oryon-score) with a
> regression test; the production API now returns the same 39/F, verified live.

## What this cannot know

- **Whether any of this changes citations.** No controlled evidence links this composite score to
  AI citation rates. Nobody claiming otherwise can show you a control group.
- **Domain authority, backlinks, brand mentions.** None are fetched. Brand mentions correlate with
  AI citation at r=0.664 vs backlinks at r=0.218 (Ahrefs, 75k brands — correlational). This score
  measures neither.
- **Whether this page is cited today, by anything.**
- **Per-engine reality.** ChatGPT and Perplexity overlap ~11% on cited domains. This is one
  blended number, and blending is a simplification.
- **Anything JavaScript renders.** This is the raw HTML — which is what every major AI crawler
  actually receives.

SEOryon runs this across every URL on your site and writes the fixes.

---

Instant web versions of these checks: [score.seoryon.com](https://score.seoryon.com) · [cite.seoryon.com](https://cite.seoryon.com) · [roi.seoryon.com](https://roi.seoryon.com)
Audit pages as you browse with the free Inspect Chrome extension — TODO(owner): paste Chrome Web Store link
Run all of this continuously + get the articles written: [app.seoryon.com](https://app.seoryon.com) (3-day free trial)
