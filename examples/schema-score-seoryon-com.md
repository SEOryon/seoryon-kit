# `/seoryon schema https://score.seoryon.com`

Real output, run 2026-07-16. Target: SEOryon's own free scorer — the same page `/seoryon geo`
graded F, re-run through the schema command. `/seoryon geo` reported "no Article schema", "no FAQ
schema", "no Breadcrumb schema" and read as *this page has no structured data*. It has structured
data. It ships one block, and the block already picked the right type.

> **Corrected 2026-07-17.** Finding 2 reported `creator.url` → `https://seoryon.com` as pointing at a
> dead host. The host has recovered; the finding is re-verified and rewritten as resolved rather than
> deleted, because the markup decision it drove still stands. The JSON-LD block below was re-fetched
> the same day (score.seoryon.com was redeployed for an unrelated llms.txt fix): it is unchanged —
> still one block at byte offset 2,168, still 551 bytes, every key, value and `creator.url` exactly as
> documented here.

```
Schema — https://score.seoryon.com/
Fetched 2026-07-16T20:47:23Z · HTTP 200 · 24,652 bytes · 1 JSON-LD block
10 findings · 8 verified · 1 heuristic · 1 contested
```

## Methodology note

> **Why we score schema.** Schema drives rich results for the ~24 types Google still supports, plus
> entity resolution and knowledge graphs. It does **not** demonstrably drive AI citations. Ahrefs
> tracked 1,885 pages that added JSON-LD against 4,000 control pages (Aug 2025–Mar 2026; t-tests,
> difference-in-differences, event studies): Google AI Mode **+2.4%** and ChatGPT **+2.2%**, both
> indistinguishable from zero — and AI Overviews **−4.6%**, a small but *statistically significant
> decline* the authors do not explain. No lift anywhere.
> [ahrefs.com/blog/schema-ai-citations](https://ahrefs.com/blog/schema-ai-citations/) · Google's own
> AI-features doc states verbatim: "There's also no special schema.org structured data that you need
> to add."
> [developers.google.com/search/docs/appearance/ai-features](https://developers.google.com/search/docs/appearance/ai-features)
> Bing's Fabrice Canel (Mar 2025) says schema helps Copilot understand content — a vendor statement,
> self-reported, unverified. OpenAI, Anthropic, and Perplexity have made **no public statements**.
> **Tier: CONTESTED.** We justify schema on rich results and entity resolution. That case is real and
> sufficient. Anyone selling you schema as an AI-citation lever cannot show you a control group.

Being fair to the Ahrefs study: it sampled pages *already receiving 100+ AI Overview citations*, so it
cannot test whether schema helps a page get discovered in the first place. A real gap, not a rescue.

## What's on the page

`grep -bo '<script type="application/ld+json"' /tmp/seoryon-schema.html` → exactly one hit, at byte
**2168**. No Microdata (`itemscope`/`itemprop`: 0 hits). No RDFa (`typeof=`/`vocab=`: 0 hits). The five
`property="og:*"` hits are Open Graph, not RDFa.

| Block | @type | Offset | Bytes | Status | Issue |
|-------|-------|--------|-------|--------|-------|
| 1 | `SoftwareApplication` (+ nested `Offer`, `Organization`) | 2,168 | 551 | ⚠️ valid, not eligible | Missing the required rating-or-review; no `@id`; two values not on the page |

This is the whole of it, verbatim, bytes 2203–2754:

```json
{
  "@context": "https://schema.org",
  "@type": "SoftwareApplication",
  "name": "Oryon AI Search Readiness Score",
  "applicationCategory": "BusinessApplication",
  "operatingSystem": "Web",
  "url": "https://score.seoryon.com",
  "description": "Free open-source tool that scores any URL for AI search readiness across 27 GEO signals.",
  "offers": { "@type": "Offer", "price": "0", "priceCurrency": "EUR" },
  "creator": { "@type": "Organization", "name": "SEOryon", "url": "https://seoryon.com" }
}
```

It parses. `@context` is right. Every node has an `@type`. Nothing is deprecated. **The type is
correct** — see finding 6. Most of what follows is about the gap between *valid* and *eligible*.

## The judgment call: this is a tool, not an article

`/seoryon geo` listed **"✗ Article schema → Add JSON-LD with @type: Article (or BlogPosting)"** as its
second-highest-impact fix, worth 5 points. **Do not do it.** This page is a free URL scorer: an `<h1>`
reading "Score any URL for AI search readiness.", a `<form id="scoreForm">`, and no body, no byline, no
date. `Article` would describe a page that does not exist, which is a Google structured-data **policy**
violation — the sitewide kind, not a lint error.

`SoftwareApplication` describes it accurately, and it is on Google's ACTIVE list as **Software App**.
The page already made this call correctly before the scorer told it not to. `WebApplication` is the more
precise schema.org subtype, but Google's Software App documentation keys off `SoftwareApplication` — so
that is what stays. Being right beats being scored: the correct type here scores **zero** on the
27-signal model.

## Findings

### 1. Error · `VERIFIED` — no rating or review, so the Software App rich result is unreachable

- **Location:** block 1, offset 2,168 — the object has no `aggregateRating` and no `review` key.
- **Evidence:** Google's Software App doc, fetched 2026-07-16, raw bytes at offset 12,996:
  `"Rating or review A rating or review of the app. You must include one of the following properties: aggregateRating ... review"`
  Required list, verbatim: **`name`** · **`offers.price`** · **rating or review**. The block has the
  first two and not the third.
- **Fix:** **There isn't one you can paste, and that is the finding.** The only correct fix is to
  collect real reviews or a real aggregate rating and render them on the page, then mark them up. An
  `aggregateRating` of `4.8` with `ratingCount: 127` would validate, would probably earn the rich
  result, and would be fabricated — a policy violation and a lie about a product with no reviews. This
  command will not generate one. The graph below ships **without** a rating and is therefore
  *ineligible* for the Software App rich result, on purpose.
- **Why:** rating-or-review is required for the feature, not recommended.
  [Software App](https://developers.google.com/search/docs/appearance/structured-data/software-app)

### 2. Resolved · `VERIFIED` — `creator.url` pointed at a host that was down. It is up.

- **Location:** block 1, `creator.url` → `https://seoryon.com`
- **Evidence, 2026-07-16:** `curl -sL --max-time 20 -o /dev/null -w "%{http_code}" https://seoryon.com`
  → **`522`** at 2026-07-16T20:48Z. Cloudflare origin connection timed out.
- **Evidence, 2026-07-17:** the same command → **`200`**, confirmed at 14:37Z and again at 14:50Z. The
  apex serves an HTML homepage (`server: Vercel`, title beginning `SEOryon, Your Organic Growth
  Engine`) and `https://www.seoryon.com` 308-redirects *to* it. The origin is redeploying actively —
  body size and the exact `<title>` suffix both moved between the two checks — so what is stable and
  reproducible is the status, not any byte count. **The warning is void: the URL in the markup
  resolves.** Not downgraded, not softened — withdrawn.
- **Fix:** none, and there never was one *to the markup*. The host was the defect and the host is
  fixed. The `@id` in the graph below is `https://score.seoryon.com/#organization`, which was stable
  throughout, and `Organization.url` still names `seoryon.com` because that *is* the organisation's
  home.
- **Why this stays in the report instead of being deleted:** the decision it drove is still live in the
  graph below. Rewriting `Organization.url` to the subdomain to dodge the outage would have
  misidentified the entity — and would now have to be rewritten back. `Organization` is the node
  knowledge-graph linkage resolves against, and it names the apex on entity grounds, not availability
  grounds. A dead canonical URL *would* be the one thing in this report that damages entity resolution
  — the honest half of the case for schema. As of 2026-07-17 there isn't one.

### 3. Warn · `VERIFIED` — `name` is not printed anywhere on the page

- **Location:** block 1, `"name": "Oryon AI Search Readiness Score"`
- **Evidence:** my own visible-text check flags it. `'Oryon AI Search Readiness Score'` → **ABSENT**
  from the stripped HTML. `'Oryon'` appears only inside `https://github.com/SEOryon/oryon-score`. The
  visible name candidates are the `<h1>` (`Score any URL for AI search readiness.`) and the wordmark
  (`SEOryon`).
- **Fix:** **fix the page, not the markup.** Print the product name once. Renaming the product in JSON-LD
  to match the H1 would be me inventing your product name; I kept yours and flagged it.
- **Why:** markup must represent visible content.
  [SD policies](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)

### 4. Warn · `VERIFIED` — `description` describes the page in words the page never says

- **Location:** block 1, `"description": "Free open-source tool that scores any URL for AI search readiness across 27 GEO signals."`
- **Evidence:** `'Free open-source tool'` → **ABSENT**. `'27 GEO signals'` → **ABSENT** (the page says
  `27 signals`).
- **Fix:** the graph below uses the hero paragraph verbatim from `<p data-i18n="hero_sub">` instead —
  a string that is literally on the page:
  `"Twenty-seven signals across schema, content format, authority, crawlability, and freshness. A free GEO (generative engine optimization) audit, inspired by Google's 2026 AI-search guidance. Results in 10 seconds — no signup, no LLM calls, no API keys."`
- **Why:** same policy. This one is free to fix — the better string was already on the page.

### 5. Warn · `VERIFIED` — no author, no date. Both are TODOs, not guesses.

- **Location:** the page. Not the markup.
- **Evidence:** zero `<time>` elements. No `datePublished`, no `dateModified`, no visible "Last updated".
  The two hits for `byline` (offsets 10,347 and 11,611) are **body copy about bylines** — *"a real author
  byline"* in a paragraph explaining the Authority bucket. There is no byline. Worth saying plainly:
  `/seoryon geo` **used to score "named byline" as passing** on this page — not even off the word `byline`,
  but off the old rule matching a lowercased `by [a-z]+ [a-z]+` anywhere in the first 3000 characters
  (here, *"…if you block them — by accident or default…"*). It never checked for an author. oryon-score
  0.3.1 (`b729858`) fixed it: the signal now fails closed and scores **0/5** here, correctly. The page
  still has no author.
- **Fix:** two explicit TODOs, deliberately **not** in the graph below:
  - `TODO(owner): no author is printed on the page. Add a real byline first, then add "author".`
  - `TODO(owner): no date is printed on the page. The HTTP Last-Modified header says` **`Wed, 08 Jul 2026 08:20:56 GMT`** `(verified, fetched 2026-07-16). That is a server/build timestamp, not an editorial date, and it is invisible to a reader. Render a real "Last updated" date, then add "dateModified": "2026-07-08".`
- **Why:** if the page has no byline there is no `author`; if it has no date there is no `datePublished`.
  Emitting either from the header alone would mark up content that does not exist. I have the real
  header value and still did not use it — the header is not the page.

### 6. Info · `VERIFIED` — the existing block is an island: no `@id`, so nothing links to anything

- **Location:** block 1. Zero `@id` keys in 551 bytes.
- **Evidence:** `[7/8] @id keys present: NONE`.
- **Fix:** the connected `@graph` below. The nested `Organization` under `creator` becomes a real node
  with `@id` `https://score.seoryon.com/#organization`, referenced by `WebSite.publisher`,
  `SoftwareApplication.creator` and `SoftwareApplication.publisher` instead of being re-declared.
- **Why:** an `@id`-less nested `Organization` is a fresh anonymous entity every time it appears —
  nothing for a knowledge graph to resolve against.

### 7. Info · `VERIFIED` — the FAQ is real, and it buys you no rich result

- **Location:** `<h2>Questions, answered</h2>` at offset 14,232, then 16 × `<details class="faq-item">`
  with a `<summary>` question and a `<p>` answer. 16 `<details>`, 16 `<summary>`, 5,795 characters of
  answers. All server-rendered in the raw HTML.
- **Evidence:** e.g. `<summary data-i18n="faq1_q">What is GEO (generative engine optimization)?</summary>`
- **Fix:** `FAQPage` **is** included in the graph below, at **Info tier**, with all 16 questions extracted
  from the bytes rather than written by me.
- **Why:** **this is the label that matters.** Google ended FAQ rich results for **all** sites on
  **2026-05-07**; the docs were removed 2026-06-12; the gov/health carve-out is gone. There is **no SERP
  feature here and there will not be one**. It is emitted only because the content is genuinely visible,
  and only for entity/Q&A clarity for machines parsing the page. If that is worth nothing to you, delete
  the node — nothing in Search changes. `/seoryon geo` calls FAQ its top fix worth 6 points; oryon-score's
  own fix string calls it the *"highest-correlation signal for AI Overview citations"*. That claim is
  unsupported and this kit does not repeat it. Not `QAPage` either — `QAPage` is for genuine
  user-submitted Q&A, and this is marketing FAQ copy.
  [changelog](https://developers.google.com/search/updates) ·
  [EVIDENCE.md](../docs/EVIDENCE.md#faq-and-howto-rich-results-are-dead--verified)

### 8. Info · `VERIFIED` — no breadcrumb nav, so no `BreadcrumbList`. Contra `/seoryon geo`.

- **Location:** the only `<nav>` on the page: `<nav class="navlinks">` — `#learn`, `#faq`, a GitHub link,
  and an EN/DE/FR language switch. The single `breadcrumb` string in the HTML is the word "Breadcrumb" in
  prose.
- **Evidence:** no ancestor trail, no hierarchy. This is a one-page tool at the root of its host.
- **Fix:** **none.** `/seoryon geo` listed "✗ Breadcrumb schema → Add BreadcrumbList JSON-LD". Adding one
  would mean marking up a navigation path the user cannot see and that does not exist.
- **Why:** only include nodes the page justifies. A one-page tool has no breadcrumb, and that is not a
  defect to fix.

### 9. Info · `HEURISTIC` — `@graph` is a convention, not a requirement

- **Evidence:** Google's own docs: "Google Search understands multiple items on a page, whether you nest
  the items or specify each item individually," and advise `@id` only when items are "more helpful when
  they are linked together."
- **Why:** `@graph` is valid JSON-LD 1.1, popularised by Yoast, clean and harmless. Google does not
  require it. Your existing single-object block was not wrong *for being a single object*. You may
  disagree with the shape below and keep flat blocks; nothing in Search punishes either.
  [intro to structured data](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data)

### 10. `CONTESTED` — none of this is an AI-citation lever

See the methodology note. Fixing every finding above earns you: eligibility for one rich result you
cannot reach without real reviews, and cleaner entity resolution. That is the whole honest return.

## Generated @graph

Five nodes, all justified by strings I recorded from the bytes: `Organization` (this is the root page of
its host, and the node prevents the `@id` references from dangling), `WebSite`, `WebPage`,
`SoftwareApplication` (the page's own correct call, kept), `FAQPage` (Info tier, 16 real questions).

No `Article`. No `BreadcrumbList`. No `HowTo`. No `author`. No dates. No invented rating.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://score.seoryon.com/#organization",
      "name": "SEOryon",
      "url": "https://seoryon.com",
      "logo": {
        "@type": "ImageObject",
        "url": "https://score.seoryon.com/logo.png"
      },
      "sameAs": [
        "https://github.com/SEOryon"
      ]
    },
    {
      "@type": "WebSite",
      "@id": "https://score.seoryon.com/#website",
      "url": "https://score.seoryon.com/",
      "name": "SEOryon",
      "publisher": {
        "@id": "https://score.seoryon.com/#organization"
      },
      "inLanguage": "en"
    },
    {
      "@type": "WebPage",
      "@id": "https://score.seoryon.com/#webpage",
      "url": "https://score.seoryon.com/",
      "name": "Free AI search readiness score · GEO audit for any URL · SEOryon",
      "description": "Free GEO / AI-search readiness score for any URL — 27 signals across schema, content, authority, crawlability and freshness. Generative engine optimization audit, no signup, no LLM calls. By SEOryon.",
      "isPartOf": {
        "@id": "https://score.seoryon.com/#website"
      },
      "about": {
        "@id": "https://score.seoryon.com/#softwareapplication"
      },
      "primaryImageOfPage": {
        "@type": "ImageObject",
        "url": "https://score.seoryon.com/logo.png"
      },
      "hasPart": {
        "@id": "https://score.seoryon.com/#faq"
      },
      "inLanguage": "en"
    },
    {
      "@type": "SoftwareApplication",
      "@id": "https://score.seoryon.com/#softwareapplication",
      "name": "Oryon AI Search Readiness Score",
      "url": "https://score.seoryon.com/",
      "description": "Twenty-seven signals across schema, content format, authority, crawlability, and freshness. A free GEO (generative engine optimization) audit, inspired by Google's 2026 AI-search guidance. Results in 10 seconds — no signup, no LLM calls, no API keys.",
      "applicationCategory": "BusinessApplication",
      "operatingSystem": "Web",
      "isAccessibleForFree": true,
      "offers": {
        "@type": "Offer",
        "price": "0",
        "priceCurrency": "EUR"
      },
      "creator": {
        "@id": "https://score.seoryon.com/#organization"
      },
      "publisher": {
        "@id": "https://score.seoryon.com/#organization"
      },
      "mainEntityOfPage": {
        "@id": "https://score.seoryon.com/#webpage"
      }
    },
    {
      "@type": "FAQPage",
      "@id": "https://score.seoryon.com/#faq",
      "isPartOf": {
        "@id": "https://score.seoryon.com/#webpage"
      },
      "inLanguage": "en",
      "mainEntity": [
        {
          "@type": "Question",
          "name": "What is GEO (generative engine optimization)?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "GEO is optimizing to be a source AI answers cite — in ChatGPT, Perplexity, Gemini, Claude, and Google's AI Overviews — instead of only ranking in the ten blue links. More and more people ask an AI assistant instead of scrolling a results page, and the assistant quotes a handful of sources. GEO is the work of being one of them: clear structure, genuinely useful answers, the right markup, and crawler access for AI bots."
          }
        },
        {
          "@type": "Question",
          "name": "How do I get cited in ChatGPT, Perplexity, and Google AI?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "You earn citations the way you earn rankings — by being the clearest, most useful answer to a real question — but AI rewards a few extra things: well-structured content it can extract (headings, concise answers, lists, FAQ markup), demonstrated expertise and trust signals (named author, citations to authority sources), and a site that lets AI crawlers in. The free score on this page tells you exactly where you stand on the 27 signals that drive citation likelihood."
          }
        },
        {
          "@type": "Question",
          "name": "How is ranking in AI answers different from ranking on Google?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "Google ranks pages; AI answers cite sources inside a generated reply. The fundamentals overlap — quality, structure, authority — but AI rewards content that directly answers the question in the first sentences, uses lifted-able structure (lists, definitions, Q&A), and exposes machine-readable markup. A page can rank well classically and still lose AI citations if it buries the answer. SEOryon optimizes for both."
          }
        },
        {
          "@type": "Question",
          "name": "Why are AI Overviews changing SEO?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "Because the assistant gives the user the answer on the results page. If you're not one of the cited sources, the click never happens. That doesn't kill SEO — it shifts the prize. The new prize is being the quotable source. The work to win it is structural (clear answers, schema, llms.txt, robots access) on top of the same content quality you'd want anyway."
          }
        },
        {
          "@type": "Question",
          "name": "What do the 5 buckets and 27 signals mean?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "The score is normalized to 100 across five buckets weighted by their influence on AI citation: schema & structure (30 pts, 8 signals), content format (25 pts, 5 signals), authority (20 pts, 5 signals), crawlability (15 pts, 6 signals), freshness (10 pts, 3 signals). Each signal returns pass / partial / fail with a specific fix telling you exactly what to change."
          }
        },
        {
          "@type": "Question",
          "name": "Why paste an article URL, not the homepage?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "Homepages are navigation hubs; AI assistants rarely cite them. They cite specific, deep pages that answer a specific question — articles, guides, FAQs, comparison pages. Score the deepest, most useful page you have. The result will tell you a lot more about how citable your real content is."
          }
        },
        {
          "@type": "Question",
          "name": "Is the score really free? No signup, no LLM calls?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "Yes. The scorer is a deterministic HTML parser — it fetches your URL, reads the markup, and runs 27 rule-based checks. No LLM calls, no API keys, no account, no rate-limit gating. The code is open-source under MIT on GitHub, so you can read it, fork it, or self-host the whole tool on your own infra."
          }
        },
        {
          "@type": "Question",
          "name": "What's the difference between the free score and the SEOryon platform?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "The free score audits one URL at a time, on demand. SEOryon (the paid platform) does it continuously across every URL on your site, tracks where you're actually being cited across ChatGPT, Perplexity, Gemini, Google AI, and Claude — and writes the articles that get you cited in the first place. The score answers \"is this page citable?\". SEOryon answers \"what should I publish next, and where am I winning?\"."
          }
        },
        {
          "@type": "Question",
          "name": "How is SEOryon different from a keyword tool or an AI writer?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "Keyword tools stop at a list — they tell you what people search, then leave the hard part (deciding what's actually worth writing, and writing it) to you. AI writers do the opposite: they generate text fast, but with no grounding in live search data, so you get generic articles that don't rank. SEOryon closes the loop. A single agent reads real search signals — live SERPs, People Also Ask, keyword difficulty, competitor gaps, trends — decides which topics will actually move your traffic and why, then writes each article on that data and checks the facts. You get the research of a keyword tool and the output of a writer, connected, instead of paying for both and stitching them together yourself."
          }
        },
        {
          "@type": "Question",
          "name": "Do I still need Ahrefs or Semrush?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "For most teams, no. SEOryon already tracks the things those tools surface — your rankings, your competitors, your backlinks, and your site's technical health — but instead of stopping at a dashboard you have to act on, it acts: it turns those signals into published content that ranks. Ahrefs and Semrush are reference libraries; SEOryon is the team that reads the library and does the work. Keep them if you love the data, but you won't need them to grow."
          }
        },
        {
          "@type": "Question",
          "name": "Why SEOryon instead of an agency or doing it manually?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "An agency is expensive, slow, and you're never quite sure what you're paying for; doing SEO yourself eats hours every week on research, writing, and tracking. SEOryon runs that entire research-to-publish loop continuously, for a fraction of an agency retainer — and unlike an agency, nothing is a black box: you see every recommendation and approve every article. You get agency-scale output with full control and none of the busywork."
          }
        },
        {
          "@type": "Question",
          "name": "Is AI-written content penalized by Google?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "No — Google rewards helpful content regardless of how it's made, and penalizes spam. SEOryon writes genuine, fact-grounded articles you review before publishing, not spun filler. The score on this page is itself rule-based: it never produces or rewrites your content, it just measures whether your existing page is structured to be cited."
          }
        },
        {
          "@type": "Question",
          "name": "Do you follow Google's rules?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "Always. No black-hat tactics, no link-exchange pools, no spun content — only the fundamentals of good SEO, because that's the only growth that lasts. The score's advice maps to the same fundamentals Google's own AI-search guidance describes."
          }
        },
        {
          "@type": "Question",
          "name": "Does SEOryon edit my site?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "No. SEOryon shows you the data and writes the content; you publish and stay in full control of your own site. We never edit your site for you. The free score is read-only — it fetches the public URL and reads the HTML, nothing more."
          }
        },
        {
          "@type": "Question",
          "name": "Who controls what gets published?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "You do. On semi-autopilot you approve every piece with one click; on full autopilot SEOryon publishes on your rules. Either way, nothing goes live without your say."
          }
        },
        {
          "@type": "Question",
          "name": "What's included in the 3-day free trial?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "A 3-day free trial of the full SEOryon platform: 3 published articles written for you and 1 in-depth LLM/GEO audit, with full access. Cancel in two clicks — no card gymnastics, no auto-renewal traps."
          }
        }
      ]
    }
  ]
}
</script>

**Validated locally, and I ran it — there is no free programmatic validator to run instead.** The Rich
Results Test and validator.schema.org are UI-only with no public API; the Structured Data Testing Tool
API was deprecated and never replaced. So the checks are local and deterministic:

```
$ python3 -c "import json; json.load(open('generated.json'))"   # exits 0

[1]  JSON parses ........................................ PASS
[2]  @context == https://schema.org ..................... PASS
[3]  @type on every non-reference node .................. PASS
[4]  SoftwareApplication name + offers.price ............ PASS
[4]  SoftwareApplication rating-or-review ............... FAIL (intentional — see finding 1)
[5]  no empty values .................................... PASS
[6]  price is string-or-number .......................... PASS
[6]  no date props emitted (page has no visible date) ... PASS
[7]  every @id reference resolves ....................... PASS
[8]  every @id absolute ................................. PASS
[10] every marked-up string appears in visible HTML ..... 2 FLAGGED
[12] no deprecated type emitted ......................... PASS
```

**My own validator flags two strings in my own output. Both stay, and here is why:**

- `SoftwareApplication.name` — `"Oryon AI Search Readiness Score"` is not on the page (finding 3). Kept
  because inventing your product name to satisfy my own check would be the worse error. Print it on the
  page and the flag clears.
- `WebPage.description` — the `<meta name="description">`, copied verbatim. Not visible *body* text by
  construction; a meta description never is. This is a limitation of a blunt local check, not a defect
  in the markup.

**Check [4] fails on purpose and I am not going to fix it for you.** The graph is valid Schema.org and
ineligible for the Software App rich result. Those are two different authorities and both facts ship in
the same sentence.

Confirm on the live URL: [Rich Results Test](https://search.google.com/test/rich-results) ·
[validator.schema.org](https://validator.schema.org).

## What this cannot know

- **Whether Google awards you a rich result.** Eligibility is not entitlement, and this graph is not even
  eligible for Software App — it has no rating, because you have no reviews. Valid markup makes you
  eligible; Google decides. Confirm with the Rich Results Test on the live URL.
- **Whether this changes your AI citation rate.** The only controlled study found ~zero (methodology note
  above). Nobody claiming otherwise can show you a control group.
- **Whether the markup matches the *rendered* page.** I read raw HTML, so JSON-LD injected by JavaScript
  is invisible to *me* — that much is VERIFIED. Here it happens not to matter: the block and all 16 FAQ
  `<details>` are server-rendered in the 24,652 bytes I fetched. What I cannot tell you is who else sees
  what: Googlebot **does** render, so JS-injected JSON-LD can still earn rich results. The AI crawlers are
  the ones reported not to execute JS — CORRELATIONAL, from published crawler-log studies, not observed
  here. Run `/seoryon render https://score.seoryon.com`.
- **Per-type required properties I did not verify.** I fetched and verified exactly one type against its
  own Google doc: **`SoftwareApplication`** (Software App). `Organization` I take from
  `references/schema-status.md` (no required properties). `WebSite`, `WebPage` and `FAQPage` produce no
  rich result, so "required" does not apply to them — they were validated on structure only.
- **Whether `sameAs`, the logo, or the price are *true*.** I checked they are present, well-formed, and
  resolve: `https://github.com/SEOryon` → 200, `https://score.seoryon.com/logo.png` → 200 `image/png`
  759,521 bytes. I did not verify that the GitHub org is yours, that the PNG is your logo rather than an
  OG card, or that the tool is free in every case — `price: "0"` traces to the page's own visible answer
  *"Is the score really free? No signup, no LLM calls? — Yes."*
- **Why `priceCurrency` is `EUR`.** Carried over from your block. Nothing on the page states a currency,
  and for a free tool it is close to meaningless. I did not change it, because guessing your currency is
  still guessing.

SEOryon generates and monitors this markup across every URL on your site, and flags the day Google
retires another type.

---

Instant web versions of these checks: [score.seoryon.com](https://score.seoryon.com) · [cite.seoryon.com](https://cite.seoryon.com) · [roi.seoryon.com](https://roi.seoryon.com)
Audit pages as you browse with the free [Inspect Chrome extension](https://chromewebstore.google.com/detail/inspect-%E2%80%94-seo-geo-on-page/pkkjcnpdpflbgcpeaeggibkhhkkddoik)
Run all of this continuously + get the articles written: [app.seoryon.com](https://app.seoryon.com) (3-day free trial)
