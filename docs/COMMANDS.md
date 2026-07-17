# Commands reference

Every seoryon-kit command runs the `seoryon` skill set — as `/seoryon:<sub>` when installed as a
plugin, or `/seoryon <sub>` via the install script (see the form note below).

> **Which form do I type?** It depends how you installed.
> - **Plugin** → `/seoryon:geo <url>` — each command is its own skill, namespaced as `plugin:skill`.
> - **Install script** → `/seoryon geo <url>` via the orchestrator, plus `/seoryon-geo <url>`
>   aliases. (Personal skills aren't namespaced, so the script prefixes them rather than publishing
>   bare `/geo` and `/meta` into your global command namespace.)
>
> This page uses the `/seoryon geo` form. Same skills, same output, either way — type `/seoryon`
> and let autocomplete finish it.

| Command | Does |
|---|---|
| [`geo`](#seoryon-geo-url) | 27-signal AI-search readiness score + ranked fixes |
| [`review`](#seoryon-review-url--file--paste) | 7-factor citability score + editorial read |
| [`schema`](#seoryon-schema-url--topic) | Detect JSON-LD, generate a connected `@graph` |
| [`robots`](#seoryon-robots-url) | Which AI crawlers you allow/block, and what it costs |
| [`render`](#seoryon-render-url) | What AI crawlers actually see when JS never runs |
| [`links`](#seoryon-links-dir) | Internal link graph from local content |
| [`answers`](#seoryon-answers-brand-topic) | Which sources AI answers cite for a topic |
| [`brief`](#seoryon-brief-keyword) | Read the live SERP → content brief |
| [`meta`](#seoryon-meta-url--topic) | Title / meta / OG with length checks |
| [`roi`](#seoryon-roi) | SEO ROI, AI-invisibility cost, LTV:CAC, ROAS, keyword value |

Every command supports `--verified-only` except `roi` and `links` (`links` is entirely VERIFIED;
`roi` computes arithmetic on your numbers and fetches nothing).

---

## `/seoryon geo <url>`

Score a URL for AI-search readiness on 27 deterministic signals, then explain what the score can't.

**Example:**
```
/seoryon geo https://example.com/blog/your-best-post
```

**What it does:**
1. Refuses non-public targets, then fetches the page, `/robots.txt` and `/llms.txt` with `curl`
   (plus a soft-404 control probe, so an SPA fallback page can't pass as a real `llms.txt`)
2. Scores 27 signals across 5 buckets — schema & structure 30, content format 25, authority 20,
   crawlability 15, freshness 10 — using the [oryon-score](https://github.com/SEOryon/oryon-score)
   algorithm
3. Grades it: ≥90 A+ · ≥80 A · ≥70 B · ≥60 C · ≥45 D · else F
4. Ranks fixes by points lost
5. Adds a judgment layer: why each fix matters *for this page*, and which fixes to skip
6. Prints an evidence tier per signal, and says plainly where the weights outrun the evidence

**Output:** terminal report. Optional `.seoryon/geo/<slug>.json`.

**Honest limits:** measures the page, not your authority, backlinks, brand mentions, or whether
you're cited today. It's one blended number, and ChatGPT/Perplexity overlap only ~11% on cited
domains. See [EVIDENCE.md](EVIDENCE.md).

**Parity:** tracks [oryon-score 0.3.1](https://github.com/SEOryon/oryon-score) (deployed
2026-07-17). Three upstream bugs this kit found are fixed there, so the hosted tool and this command
now agree: the brotli decode failure that made every DOM signal read 0 on brotli origins, the
llms.txt check that passed on SPA fallback pages, and a named-author signal that read prose
containing "by" as a byline. See [EVIDENCE.md](EVIDENCE.md#known-upstream-issues).

**Example output:** [`examples/geo-score-seoryon-com.md`](../examples/geo-score-seoryon-com.md)

---

## `/seoryon review <url | file | paste>`

"Is this blog any good?" — the deterministic citability rubric plus an actual editorial read.

**Examples:**
```
/seoryon review https://example.com/blog/post
/seoryon review content/blog/draft.mdx
/seoryon review          # then paste the draft
```

**What it does:**
1. Extracts the main content (says which region or file it used)
2. Scores 7 factors reimplementing [cite.seoryon.com](https://cite.seoryon.com): answer-first 20,
   Q&A structure 18, extractable passages 15, data density 15, scannability 12, readability 12,
   direct-answer sentences 8
3. Verdict: ≥75 "Likely to be cited" · ≥50 "Needs work" · <50 "AI will probably skip this"
4. Lists the top 6 fixes, ranked by `weight × (1 − score)`
5. Adds the editorial read a rubric can't: intent match, originality, E-E-A-T, answer-first intro
6. Gives concrete rewrites — the actual replacement sentence, not "tighten this"

**Output:** terminal report. Refuses to score under 40 words.

**Honest limits:** the rubric is CORRELATIONAL at best — answer-first placement is observational
(writers already front-load their best material), and no controlled test exists. It never rewrites
your voice into AI prose.

**Example output:** [`examples/review-score-seoryon-com.md`](../examples/review-score-seoryon-com.md)

---

## `/seoryon schema <url | topic>`

Detect existing JSON-LD; generate a connected `@graph` that describes what's actually on the page.

**Examples:**
```
/seoryon schema https://example.com/about
/seoryon schema "pricing page for a B2B SaaS"
```

**What it does:**
1. Extracts and parses every `<script type="application/ld+json">`
2. Reports what exists, what's invalid, and what has dangling `@id` references
3. Generates a connected `@graph`: Organization → WebSite → WebPage → BreadcrumbList → the page's
   actual type, linked by absolute `@id`
4. Validates locally (there is no free programmatic validator — the Rich Results Test and
   validator.schema.org are UI-only with no public API)
5. Emits a ready-to-paste `<script>` block

**Output:** terminal report + JSON-LD block. Can patch a local file (dry-run by default, never
auto-commits).

**Hard rules:** never emits deprecated types. **FAQ rich results died 2026-05-07** and HowTo is
deprecated — neither is ever recommended for rich results. FAQPage is emitted only when FAQ content
is visibly on the page, at Info tier. Markup must match visible content — that's a Google policy
violation, not a lint error.

**Honest limits:** schema drives rich results and entity resolution. It does **not** demonstrably
drive AI citations — the only controlled study (n=1,885 vs 4,000 controls) found ~zero, and Google's
docs say no special schema is needed for AI features. This command justifies schema on rich results.

**Example output:** [`examples/schema-score-seoryon-com.md`](../examples/schema-score-seoryon-com.md)

---

## `/seoryon robots <url>`

Which AI crawlers you allow, which you block, and which of those actually costs you anything.

**Example:**
```
/seoryon robots https://example.com
```

**What it does:**
1. Fetches and parses `robots.txt` and `llms.txt`
2. **Verifies the block live** — `curl -A "<bot UA>"` per major bot and records real status codes.
   CDN and WAF blocks never appear in robots.txt; this is the finding no parser catches.
3. Classifies every bot **TRAIN / RETRIEVE / INDEX** — the distinction the whole command exists for
4. Flags dead rules (`anthropic-ai`, `Claude-Web`, `FacebookBot` — absent from their vendors'
   current docs)
5. Outputs a corrected `robots.txt` for your stated posture

**Output:** crawler table + trade-off analysis + corrected files.

**The rule it teaches:** training bots are free to block; retrieval and indexing bots are what get
you cited. `GPTBot` and `OAI-SearchBot` are fully decoupled — blocking the first and allowing the
second keeps you out of training and still citable in ChatGPT search.

**Gotchas it gets right:** `Google-Extended` isn't a crawler and doesn't affect Search inclusion or
ranking. `ChatGPT-User` and `Perplexity-User` ignore robots.txt; `Claude-User` honors it — same
category, opposite contract. xAI/Grok publishes no crawler docs, so no robots rule is offered as if
it works.

**On llms.txt:** demoted, honestly. 97% of 137k sites with one get zero AI-bot traffic; Google says
it isn't required. It's a dev-docs channel for IDE agents, not a search signal.

**Example output:** [`examples/robots-score-seoryon-com.md`](../examples/robots-score-seoryon-com.md)

---

## `/seoryon render <url>`

What AI crawlers actually see — because the non-Google ones don't run JavaScript.

**Example:**
```
/seoryon render https://example.com/pricing
```

**What it does:**
1. Fetches with GPTBot, Googlebot, and browser UAs, then **diffs all three** — UA-conditional
   rendering, cloaking, and accidental bot-blocking all fall out for free
2. Reports the bytes and words an AI crawler actually receives
3. Detects client-rendering with no renderer: body text under ~1KB plus a mount node
   (`<div id="root">`, `__NEXT_DATA__`, `ng-app`) is dispositive
4. Walks the repo if one is present, detects the framework, and **names the component** causing the gap
5. Gives the framework-specific fix

**Output:** byte/word comparison table, the verdict, the actual text a crawler receives, the named
file(s), the fix.

**The nuance it never collapses:** Google's AI surfaces (AI Overviews, AI Mode) are fed by
Googlebot, which **does** render JavaScript. So a client-rendered page can be invisible to ChatGPT
and Perplexity while Google sees it fine. The finding names the engines; it never says "invisible
to AI".

**Honest limits:** one-sided. Content present in raw HTML is definitely visible; content absent is
definitely invisible to the crawlers that don't render. It cannot verify how a crawler chunks or weights what it gets, and a 200 with
content is not a promise of citation. Crawler JS behaviour is inferred from published crawler-log
studies, not observed live.

**Example output:** [`examples/render-app-seoryon-com.md`](../examples/render-app-seoryon-com.md)

---

## `/seoryon links [dir]`

The internal link graph of your local content. No crawl, no crawl budget, no rate limit.

**Examples:**
```
/seoryon links
/seoryon links content/
```

**What it does:**
1. Detects the routing convention (Next.js, Astro, Nuxt, Hugo, Jekyll, Docusaurus, plain) — and says
   which it found and how. If it can't tell, it asks rather than guessing.
2. Parses links from `.md` / `.mdx` / `.html` / `.astro`, skipping code fences
3. Resolves relative paths and builds the adjacency list
4. Reports **broken internal links** (the highest-value finding), orphans, dead ends, click depth
   from home, anchor-text collisions, and hub/spoke coverage
5. Checks nav/layout/footer components before declaring orphans — otherwise it's a false-positive
   machine

**Output:** terminal triage with `file:line` + CSV (one row per page). Optional `.seoryon/links/`.

**Honest limits:** filesystem paths are not live URLs — redirects, rewrites and CMS content are
invisible. It does not know PageRank flow and won't pretend to. Dynamic `[slug]` routes are reported
as a class, not enumerated. **Everything it reports is VERIFIED** — it touches no network and infers
nothing.

**Example output:** [`examples/links-seoryon-kit-repo.md`](../examples/links-seoryon-kit-repo.md)

---

## `/seoryon answers <brand> <topic>`

A citation-source landscape audit: which domains own the sources AI answers draw from for a topic.

**Example:**
```
/seoryon answers Acme "invoice automation"
```

**What it does:**
1. Derives 6–10 real buyer queries and **prints them** — reproducibility requires it
2. Runs each through web search, recording every domain with the timestamp
3. Aggregates: which domains recur, where the brand appears, who owns the answer instead
4. Classifies the source mix — brand / competitors / Reddit / YouTube / aggregators / publishers /
   Wikipedia / docs
5. Fetches the top recurring sources and characterises *why* they own it
6. Reports counts honestly: "appeared in 2 of 8 query result sets, n=1 per query, sampled
   `<timestamp>`, US-region, unpersonalized"

**Output:** source landscape table + the query list + timestamps.

**What it will never produce:** a share-of-voice percentage, an AI visibility score, a trend line, or
a claim about what ChatGPT returns in general. One run is n=1 on a probabilistic, personalized,
temporally unstable system.

**The honest core:** this observes **web search results as a proxy** for the retrieval corpus AI
engines draw from — not the engines' actual internal retrieval. Nobody can tell you when an AI
mentions you without linking you, at any price.

**Example output:** [`examples/answers-seoryon-ai-search-score.md`](../examples/answers-seoryon-ai-search-score.md)

---

## `/seoryon brief <keyword>`

Read the live SERP; produce a brief a writer can actually work from.

**Example:**
```
/seoryon brief "how to reduce churn"
```

**What it does:**
1. Searches the keyword plus real variants; records the result set and timestamp
2. Fetches the top results (caps it, and says why it stopped)
3. Derives intent **with the evidence** — what the ranking pages actually are. A mixed SERP is
   itself a finding.
4. Counts what actually ranks: "6 of 8 are comparison tables"
5. Pulls real questions from real H2s and forum results, quoted verbatim
6. Builds an outline from what's there and — more valuable — **what's missing across all of them**
7. Suggests real internal links by walking your repo, or says it can't and skips

**Output:** `.seoryon/briefs/<slug>.md`, with the exact queries and timestamp at the top so it's
reproducible.

**Hard limits:** no search volume, no keyword difficulty, no traffic estimate — we have no data
source for them, and saying so is the point. Word counts are **observed** with n disclosed, never a
target. It never claims a ranking factor. If the SERP is agency blogs, it flags the contamination
rather than summarising it as truth.

**Example output:** [`examples/brief-ai-search-readiness-score.md`](../examples/brief-ai-search-readiness-score.md)

---

## `/seoryon meta <url | topic>`

Title, meta description and OG tags — with the honest version of the length rules.

**Examples:**
```
/seoryon meta https://example.com/pricing
/seoryon meta "pricing page for a project management tool"
```

**What it does:**
1. Extracts the real `<title>`, description, `og:*`, `twitter:*`, canonical and meta robots
2. Checks presence, length, truncation risk, duplication and conflicts
3. **Verifies `og:image` actually resolves** (`curl -I`) — a 404 og:image is a VERIFIED finding no
   character-counter catches
4. Flags `noindex` first and loudly, since it makes everything else moot
5. Generates 2–3 real options with different angles, counts, and trade-offs

**Output:** element table + options + a ready-to-paste HTML block.

**Honest limits:** limits are `titleMax 60 / descMax 160 / descMin 70`, but these are **pixel-width
approximations, not character rules** — Google truncates on rendered width, so a wide title
truncates earlier than a narrow one. And Google rewrites titles regardless. HEURISTIC tier.

**Example output:** [`examples/meta-score-seoryon-com.md`](../examples/meta-score-seoryon-com.md)

---

## `/seoryon roi`

Conversational calculators. Your numbers, our arithmetic, formulas printed.

**Example:**
```
/seoryon roi
```

**What it does:**
1. Asks which calculation: SEO ROI · cost of AI invisibility · organic traffic value · LTV:CAC ·
   ROAS · keyword value
2. Collects inputs one at a time, with defaults shown as **editable assumptions**
3. Prints the formula in plain algebra, the substitution with your numbers, and the result
4. Rounds with `approx()` — 2 significant figures, because fake precision is a lie
5. Cites the agency cost range to [Ahrefs' survey of 439 companies](https://ahrefs.com/blog/seo-pricing/)

**Output:** a transcript with every formula visible, every output labelled an estimate.

**The guards, which are the point:** every input is your own number — it never estimates your
conversion rate, customer value, or traffic. It answers *"what would X be worth **if** you achieved
it"* — a conditional, not a forecast. Nothing here is evidence that SEO or GEO work produces these
numbers. Keyword value needs search volume, which we cannot provide; bring it from Search Console
(free) or a paid tool.

**Example output:** [`examples/roi-seo-roi-calculator.md`](../examples/roi-seo-roi-calculator.md)

---

## Chaining

These compose. The loop most teams run:

```
/seoryon brief "topic"        → what to write, and the gap nobody filled
        ↓  (write the draft)
/seoryon review draft.mdx     → is it citable? concrete rewrites
/seoryon schema draft.mdx     → JSON-LD that matches what's on the page
/seoryon meta draft.mdx       → title/description options
/seoryon links                → did we orphan it? is it linked from the hub?
```

And for diagnosis, in order of what's most often actually wrong:

```
/seoryon render <url>   → can an AI crawler see the page at all?
/seoryon robots <url>   → are you blocking the bots that cite you?
/seoryon geo <url>      → is the page shaped to be extracted?
/seoryon answers <brand> <topic>  → who owns the answer instead?
```

Run `render` first. A perfect GEO score on a page GPTBot receives as an empty `<div id="root">` is
worth nothing.

## Errors and exit conditions

Every command shares these. None of them guess.

| Scenario | Behaviour |
|---|---|
| DNS failure / connection refused / timeout | Reports the exact error. Does not guess page content. Does not score. |
| HTTP 403 / 401 | Names the UA that was refused. That's itself a finding — an AI crawler gets the same wall. |
| HTTP 404 / 429 / 5xx | Reports the status. Does not score. Does not retry more than once. |
| Non-public / internal URL | Refuses. Does not fetch. |
| JS-rendered page | Headline finding, not a footnote. Scores the raw HTML and says so. Routes to `render`. |
| Missing or ambiguous argument | Prints the command table. Does not guess intent. |
