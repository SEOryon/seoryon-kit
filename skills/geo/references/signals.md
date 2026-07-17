# The 27 signals — exact mechanics, corrected copy, evidence tiers

## TL;DR

Weights, pass rules, and partial credit below are **ported verbatim from
`SEOryon/oryon-score` `oryon_score/score.py` and must not change** — the score is parity with
score.seoryon.com or it is worthless. What *is* changed: the **fix strings**, where the
source's justification is not defensible. Where the Fix column below differs from the source,
it is marked ⚑ — use this file's wording, never the source's.

The **Tier** column rates the *justification for scoring the signal*, not the observation
(the observation is always VERIFIED — we fetched the bytes). Read it as: how much do we
actually know about why this matters?

`pt` = points earned. Bars: pass -> full weight unless a partial rule says otherwise.

---

## Crawlability — cap 15

| Signal | Wt | Pass rule | Points | Fix | Tier |
|---|---|---|---|---|---|
| HTTPS | 2 | **final** URL scheme is `https` | 2 / 0 | Move the site to HTTPS. | HEURISTIC |
| Canonical URL | 2 | `<link rel="canonical">` exists **and** has non-empty `href` | 2 / 0 | Add `<link rel="canonical" href="...">` to lock this page's canonical URL. | HEURISTIC — Google dedup docs |
| Mobile viewport | 2 | `<meta name="viewport">` with non-empty `content` | 2 / 0 | Add `<meta name="viewport" content="width=device-width, initial-scale=1">`. | HEURISTIC — mobile-first indexing |
| Open Graph tags | 2 | **>= 3** `<meta property="og:*">` | 2 / 0 | Add og:title, og:description, og:image, og:url. | HEURISTIC ⚑ — no AI vendor documents og: consumption; the real payoff is link previews. Source claims "AI summarizers lift them" — unsupported, dropped. |
| llms.txt file | 3 | `GET /llms.txt` -> 200, body **> 50** bytes, **text (not HTML)**, **and** verified against a soft-404 control probe — see below | 3 / 0 | Add `/llms.txt` **only if** you ship dev docs an IDE agent would read. | **CONTESTED** ⚑ — Ahrefs, 137k sites: 97% got zero AI-bot traffic. Mueller: "speculative". Google 2026-06-15: not required for Search. Scored 3 for parity; do not imply its absence costs visibility. |
| Robots allows AI crawlers | 4 | no matched bot has `Disallow: /` | `max(0, 4 - len(blocked))` | Remove the `Disallow: /` for: `<bots>` — unless intentional. | VERIFIED (observation) ⚑ — but the list is stale; see below. |

**llms.txt mechanics — rewritten in oryon-score 0.3.0 (2026-07-17), port these exactly.**
The old rule was `200 AND len > 50`, which passed on any SPA host whose catch-all rewrite serves
`index.html` for missing paths — the tool awarded itself 3/3 for a file that never existed. Three
gates now, and **every ambiguity fails closed** (no credit):

1. **200 + body > 50 bytes.** Otherwise "No /llms.txt found."
2. **Text, not markup.** `content-type` must be `text/*` (absent is allowed) and never
   `text/html`; the body must not open with `<` after stripping BOM/whitespace/form-feed. A real
   llms.txt is markdown and opens with `# `. A body merely *mentioning* `<html>` mid-text passes
   this gate — the sniff is starts-with only.
3. **Soft-404 control probe.** Fetch `/oryon-soft404-probe-do-not-create.txt` at the same origin
   (single hop, no redirect following) and read the verdict:

| Probe result | Verdict | Why |
|---|---|---|
| **404 / 410** | **PASS 3/3** | The site genuinely 404s unknown paths, so the llms.txt is real |
| **3xx**, and `/llms.txt` was served **without** redirects | **PASS 3/3** | Distinct handler classes: the catch-all redirects, the file answers directly |
| **3xx**, but `/llms.txt` itself arrived **via** redirects | **0/3** | Same handler class — indistinguishable |
| **2xx, HTML-ish** (SPA shell) | **PASS 3/3** | The shell is the catch-all; the text file is distinct from it |
| **2xx, anything else** | **0/3** | The site 200s arbitrary paths with non-HTML — a "real" file is indistinguishable from that catch-all |
| **401 / 403 / 429 / 5xx** | **0/3** | A WAF or an error is not a verification |
| **transport failure / deadline / malformed** | **0/3** | Cannot verify → no credit |

Only a candidate that clears gates 1–2 pays for the probe, so the common case (no llms.txt → 404)
costs no extra fetch. Note the consequence for the scorer's own site: score.seoryon.com scored 3/3
under the old rule for a phantom file, and now scores it **earned** — it ships a real `text/plain`
llms.txt as of 2026-07-17.

**robots-ai mechanics.** Lowercase the whole file. For each bot in the list, match
`user-agent:\s*<bot>\s*\n((?:[a-z-]+:.*\n?)+)`; within that captured block, search
`disallow:\s*/(\s|$)`. `Disallow: /private` does **not** match — only a bare `/`. First match
per bot wins. **`robots.txt` missing or non-200 -> passes, 4/4.**

Bot list, in source order (9): `GPTBot`, `ClaudeBot`, `PerplexityBot`, `CCBot`,
`Google-Extended`, `Applebot-Extended`, `Bytespider`, `anthropic-ai`, `FacebookBot`.

⚑ **This list is wrong and the judgment layer must say so** (keep the scoring at parity):
- **Dead tokens** — `FacebookBot` is absent from Meta's current crawler docs (verified by
  absence); `anthropic-ai` is absent from Anthropic's, which list only `ClaudeBot`,
  `Claude-User`, `Claude-SearchBot`. Neither vendor published an explicit deprecation notice, so
  "inert" is **inference from absence**, not a vendor statement. Say it that way. Do not upgrade
  it to a fact we cannot cite.
- **Missing** — `OAI-SearchBot`, `Claude-User`, `Claude-SearchBot`, `Perplexity-User`,
  `DuckAssistBot`, `meta-webindexer`. These are the RETRIEVE/INDEX bots; blocking *these* is
  what actually removes you from AI answers.
- **Category error** — `GPTBot`, `ClaudeBot`, `CCBot`, `Bytespider` are TRAIN-only, and
  `Google-Extended` / `Applebot-Extended` are not crawlers at all (no UA; they gate *use*, not
  fetching). Blocking any of them costs **zero AI-search visibility** — it opts you out of
  training/grounding, which may be exactly what you want — yet each costs a point here.
  Google's docs: "Google-Extended does not impact a site's inclusion in Google Search."
  (Robots-compliance for `Bytespider` and `CCBot` is self-reported, not verifiable.)
- Route to `/seoryon robots <url>` for the real TRAIN/RETRIEVE/INDEX analysis.

## Schema & structure — cap 30

| Signal | Wt | Pass rule | Points | Fix | Tier |
|---|---|---|---|---|---|
| Article schema | 5 | `@type` intersects `Article`, `NewsArticle`, `BlogPosting`, `TechArticle` | 5 / 0 | Add JSON-LD `@type: Article` (or `BlogPosting`). | HEURISTIC ⚑ — Article is a live rich-result type. Source says "Required for most AI Overview citations" — **false**, dropped. |
| FAQ schema | 6 | `FAQPage` in types | 6 / 0 | Add `FAQPage` JSON-LD **only** for entity/Q&A clarity. **Not for rich results.** For genuine user Q&A, `QAPage`. | **CONTESTED** ⚑ — `score.py:511` calls this "highest-correlation signal for AI Overview citations". Unsupported, and Google killed FAQ rich results for all sites **2026-05-07**. Scored 6 for parity; the honest basis is entity resolution, never citations. |
| HowTo schema | 3 | `HowTo` in types | 3 / 0 | Only if the page has real steps. **Zero rich results** since 2023-09-14. | **CONTESTED** ⚑ — source says "Heavily lifted by AI summarizers"; no evidence. Deprecated. Never recommend for rich results. |
| Breadcrumb schema | 3 | `BreadcrumbList` in types | 3 / 0 | Add `BreadcrumbList` JSON-LD. | HEURISTIC — Breadcrumb **is** a currently supported rich result. Best-justified node in this bucket. |
| Heading structure | 4 | h1 == 1 **and** h2 >= 3 | 4; else `2 if (h1>=1 and h2>=2) else 1` | Exactly one `<h1>`; add H2 sectioning. | HEURISTIC |
| Definition lists | 3 | >= 1 `<dl>` | 3 / 0 | Use `<dl><dt>term</dt><dd>definition</dd></dl>` for glossary content. | HEURISTIC ⚑ — source calls it a "strong lift signal"; untraceable, dropped. |
| Table markup | 3 | >= 1 `<table>` | 3 / 0 | Real `<table>` markup, not images of tables. | HEURISTIC ⚑ — "AI lifts these" is unsourced. Honest basis: machine-readable beats a screenshot. |
| Question-style H2s | 3 | >= 2 `<h2>` ending in `?` | `min(3, q_count)` | Convert >= 2 H2s to actual user questions. | CORRELATIONAL — cited text ~2x more likely to contain question marks (Indig, n=18,012). Mechanism unclear; could be query matching, not headings. |

**Implicit H1 fallback:** if h1 count is 0 **and** a `<title>` exists, set h1 count to **1** and
append `(no explicit <h1>; using <title> as implicit primary heading)` to the detail. Because
`<header>` is stripped first, a header-bound `<h1>` routinely lands here.

**JSON-LD extraction:** on the **original** HTML, before stripping. Per block: if `@graph`
present, read every node in it; else read the block. `@type` may be a string or an array.
A block that is a JSON array contributes each dict element. Malformed JSON -> skipped silently.

## Content / format — cap 25

| Signal | Wt | Pass rule | Points | Fix | Tier |
|---|---|---|---|---|---|
| Word count | 5 | `1200 <= wc <= 3500` | 5; `2` if `800..1199` or `3501..5000`; else 0 | Aim 1500-2500 words, one clear answer per section. | HEURISTIC ⚑ — no primary source sets this band. Treat as a shape heuristic, not a target. |
| Answer in first 60 words | 5 | first real `<p>` is 15-60 words **and** ends with `.`/`!`/`?` | 5; `2` if words >= 15; else `1`; **0** if no region or no candidate | Open with a 15-60 word direct answer. | CORRELATIONAL — 44.2% of ChatGPT citations come from the first 30% of content (Indig, n=18,012; via SEL, primary paywalled). Observational: writers already front-load. |
| TL;DR / summary near top | 5 | `\btl;dr\b|\btldr\b|\bin short\b|\bsummary\b` in the **first 2000 characters** of stripped text (lowercased) | 5 / 0 | Add a ~50-word TL;DR after the H1. | HEURISTIC ⚑ — "lifted at much higher rates" is untraceable, dropped. |
| Bold answer in first section | 5 | the **first** `<p>` in the region contains `<strong>` or `<b>` | 5 / 0 | Bold the literal answer in the first paragraph. | HEURISTIC ⚑ — "visual emphasis = extraction signal" is unsourced. Honest basis: it helps humans skim. |
| Structured lists | 5 | >= 3 `<ol>`/`<ul>` | `min(5, count)` | Use real list markup. | HEURISTIC ⚑ — **never cite "28-40% more likely"; it is untraceable.** |

**Content region** = first `<article>`, else `<main>`, else `<body>`. None -> 0.
**First real paragraph** = first `<p>` with non-empty text of **>= 8** `\b\w+\b` words; shorter
ones (captions, bylines) are skipped. `bold-answer` uses the **first `<p>` outright** — not the
filtered one. These two disagree on purpose; port both.

## Authority — cap 20

| Signal | Wt | Pass rule | Points | Fix | Tier |
|---|---|---|---|---|---|
| Authority outbound links | 5 | >= 2 links to `.gov` / `.edu` / `.ac.uk` / `wikipedia.org` | `min(5, count)` | Cite 2+ authority sources. | CORRELATIONAL — "Cite Sources" +24.9% in the GEO paper (Aggarwal, KDD 2024) — on a **simulated gpt-3.5-turbo** engine, not production. |
| Internal linking | 4 | `5 <= internal <= 50` | 4; else `2 if internal else 0` | 5-50 internal links. Below = orphan; above = link soup. | HEURISTIC |
| Named author / byline | 5 | An **anchored** author, first match wins: JSON-LD `author` on any node → `<meta name="author">`/`article:author` → author/byline **markup** → a case-sensitive **"By ‹Name›"** dateline. Lowercase "by …" in prose never counts; ambiguity fails closed. Rewritten in 0.3.1 — see mechanics below. | 5 / 0 | Name a real author with a profile page — or leave it at zero; never fabricate one. | HEURISTIC — E-E-A-T is Google quality-rater guidance, not a documented ranking input. |
| Outbound link density | 3 | `3 <= external <= 30` | 3; **else 1** (never 0) | Cite sources liberally (3-30 outbound). | CORRELATIONAL — same GEO-paper caveat. |
| Quotes & citations markup | 3 | >= 1 `<blockquote>` or `<cite>` | 3 / 0 | Wrap quotes in `<blockquote>`. | CORRELATIONAL — "Quotation Addition" +27.8%, the **strongest single lever** in the GEO paper. Same simulated-engine caveat. |

⚠️ **`authority-links` quirk — port it, don't fix it.** Pass is `>= 2` but points are
`min(5, count)`. So a page with exactly 2 authority links **passes and scores 2/5**. Full marks
need 5. `passed` and `points` genuinely disagree here.
⚠️ **`outbound-density` floor:** a page with **zero** outbound links scores **1**, not 0.

**Named-author mechanics — rewritten in oryon-score 0.3.1 (2026-07-17, `b729858`), port these exactly.**
The old rule lowercased the whole page and matched `by [a-z]+ [a-z]+` in the first 3000 characters,
so ordinary prose scored a byline: roi.seoryon.com passed on *"…backed **by a public** poll…"* and
score.seoryon.com on *"…if you block them — **by accident** or default…"* — both pages name no
author. (`re.search` scans only `text[:3000]`, so the first in-window match flips the signal.) Credit
an author from the **first** source that matches, in order, and fail closed on every ambiguity:

1. **JSON-LD `author`** — any node carries a non-empty `author` (walk `@graph`).
2. **`<meta name="author">`** (or `<meta property="article:author">`) with non-empty `content`.
3. **Author/byline markup** — an element with `rel="author"`, `itemprop="author"`, or a `class`/`id`
   matching `\b(author|byline)\b` **but not `authority`** — that contains a capitalized full name.
   A "name" made only of UI words (`Read More`, `View All`) is rejected.
4. **A visible "By ‹Name›" dateline** — a short block (**≤ 120 chars, never an `<h1>`–`<h6>`**) whose
   text *starts with* a **case-sensitive** "By" followed by a capitalized multi-token name. The name
   must end on a letter and may not be followed by a lowercase word or a possessive: **"By Jane
   Smith" passes**, while "By Jane Smith's estimate…", a mid-sentence "…popularized by Rand Fishkin…",
   and Title-Case headings like "By Popular Demand" **do not**.

Case-sensitivity is the load-bearing change: a real byline names a person, so proper-noun
capitalization is what separates it from a lowercase "by" in running prose. Every ambiguous case
scores **0/5** — do not award the point and caveat it. This kit surfaced the false positive on
roi.seoryon.com; upstream fixed it in 0.3.1 with `tests/test_byline_check.py`.

## Freshness — cap 10

| Signal | Wt | Pass rule | Points | Fix | Tier |
|---|---|---|---|---|---|
| Last modified date | 4 | `Last-Modified` response header **or** `dateModified` on any JSON-LD node | 4 / 0 | Expose `dateModified` in JSON-LD or a `Last-Modified` header. | CORRELATIONAL |
| Dated claims in body | 3 | `\b(in\|as of\|updated\|since)\s+(202[3-6]\|january\|...\|december)\b`, case-insensitive, full stripped text | 3 / 0 | Use "As of {month} 2026" on time-sensitive claims. | CORRELATIONAL |
| Year in title | 3 | `\b(202[4-6])\b` in **`<h1>` if present, else `<title>`** | 3 / 0 | Include the year in the title if the content is time-sensitive. | HEURISTIC |

**Freshness is the best-supported bucket in the whole scorer** — Ahrefs, Generative Pulse, and
Seer independently find AI systems prefer newer sources. It carries **10 points**. Schema, which
the only controlled study found ~zero effect for, carries **30**. Say this out loud in the
methodology note; do not quietly reweight.

---

## Parity notes — known source quirks, ported as-is

1. **`_word_count()` mutates the document.** It `.decompose()`s `<script> <style> <noscript>
   <header> <footer> <nav>` and runs **before all 27 checks**. Every DOM signal sees the
   stripped document: nav/header/footer links, headings, lists, `<dl>`, `<table>`, and
   `<blockquote>` are all invisible to scoring. This is the #1 cause of a mismatched score.
   `<head>` is untouched — `<header>` != `<head>`.
2. **The SPA note can never fire in the shipped tool.** `script_count` is read *after* the
   decompose, so it is always 0. Count scripts on the **original** HTML instead. The note is
   display-only and scores nothing, so emitting it preserves parity.
3. **"Top fixes (in order of impact)" isn't.** `result.fixes` is signal order, `[:10]`. Ranking
   by points lost is presentational and touches no score.
4. **`_grade` bands are contiguous, but D is double-wide.** A+ 90-100, A 80-89, B 70-79,
   C 60-69, **D 45-59**, F 0-44. There is no gap — D just spans 15 points where every other
   band spans 10. Port the bands as written; do not "even them out".
5. **`round()` is banker's rounding.** `62.5 -> 62`, `63.5 -> 64`. Match it on the final score.
6. **`parsed_url` is post-redirect**, so HTTPS / robots / llms are all evaluated on the final host.
7. **Normalization is currently the identity** — raw weights sum exactly to each cap. Apply the
   formula regardless, so a future weight change cannot silently break the total.

Owner follow-ups (do not fix here — parity): `score.py:511` FAQ copy; the `AI_CRAWLERS` list;
the decompose side-effect; the unreachable SPA note.

## When this guidance changes

Re-verify if any of these move:
- `SEOryon/oryon-score` changes any weight, threshold, regex, grade band, or the `AI_CRAWLERS`
  list — **parity breaks the moment upstream ships.** Diff `oryon_score/score.py` first.
- Google restores FAQ or HowTo rich results, or publishes any schema requirement for AI features.
- A **controlled** study (with a real control group) finds a schema -> AI-citation effect, or
  replicates/refutes Ahrefs n=1,885.
- Indig's first-30% finding gets a primary, non-paywalled publication, or is refuted.
- llms.txt gets adopted by a major AI system, or Google reverses its 2026-06-15 position.
- Any vendor ships, renames, or retires a crawler token in the `robots-ai` list.

Last verified: 2026-07-17 (named-author mechanics re-ported from oryon-score 0.3.1 `b729858`; llms.txt mechanics from 0.3.0 `e0072b0`; the other 25 signals re-read against `score.py` the same day)
