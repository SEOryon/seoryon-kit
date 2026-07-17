# Evidence base

Every claim seoryon-kit makes about AI search, with its tier and its primary source.

This file exists because the AI-search field has a fabrication problem. Search Engine Land's
["GEO myths: This article may contain lies"](https://searchengineland.com/geo-myths-lies-467617)
documents the pattern: studies misdated, sample sizes invented, conclusions attributed to papers
that make no such claims. And the mechanism is self-reinforcing — fabricated claims enter the
corpora that AI answers draw from, get cited, spawn more content, and accumulate citation volume
that the systems read as accuracy ([Lily Ray](https://lilyraynyc.substack.com/p/the-ai-slop-loop),
[ppc.land](https://ppc.land/the-ai-slop-loop-how-fake-seo-advice-is-gaming-search-results/)).

SEO is the most contaminated corpus on the web. A tool that summarises agency blogs launders that
contamination into its users' strategy decks. So: **primary sources or we say we don't know.**

**Last verified: 2026-07-16.**

## Tiers

| Tier | Means |
|------|-------|
| `VERIFIED` | We fetched it. URL + bytes + timestamp. Reproducible on your machine. |
| `CORRELATIONAL` | A real study found an association. Not causal. Study, n, and date named. |
| `HEURISTIC` | A defensible pattern. Reasoning shown. You may disagree. |
| `CONTESTED` | Widely repeated; the primary source is absent or says the opposite. |

Source ranking, applied throughout: vendor docs/blogs > peer-reviewed papers / gov data >
crawler-log studies with published methodology > individual practitioners with receipts >>
agency blogs (default: **not a source**).

---

## What is actually supported

### AI crawlers do not execute JavaScript — `VERIFIED` (observation) / `CORRELATIONAL` (generalisation)

GPTBot, OAI-SearchBot, ClaudeBot, Claude-SearchBot, PerplexityBot, Meta-ExternalAgent and Bytespider
consume raw HTML. ClaudeBot downloads JavaScript in ~24% of requests and never executes it. Gemini is
the exception — it rides Googlebot's rendering service.

- [Vercel — The rise of the AI crawler](https://vercel.com/blog/the-rise-of-the-ai-crawler)
- [SearchOptimo — Do AI crawlers render JavaScript? (2026)](https://searchoptimo.com/blog/do-ai-crawlers-render-javascript)

**Honest limit:** we infer crawler behaviour from published crawler-log studies, not from observing a
live GPTBot in your terminal. What `/seoryon render` verifies directly is what the *raw HTML contains* —
that part is VERIFIED and reproducible. The step from "absent in raw HTML" to "invisible to GPTBot"
rests on those studies.

### Freshness — `CORRELATIONAL`, and the best-supported signal we have

Three independent vendors (Ahrefs, Generative Pulse, Seer Interactive) each find AI systems prefer
newer sources. This is the strongest cross-vendor agreement in the field — and notably, it is worth
only 10 of 100 points in the ported oryon-score model. We flag that honestly rather than quietly
reweighting a scorer that must stay in parity with score.seoryon.com.

### Brand mentions beat backlinks — `CORRELATIONAL`

Ahrefs, 75,000 brands: web mentions correlate with AI citation at **r=0.664**; backlinks at **r=0.218**.
Unlinked mentions count.

**Not causal.** Plausibly both are caused by a third variable: being a large, well-known brand.

### Citations concentrate — `CORRELATIONAL`

Top 30 domains capture roughly 67% of AI citations for a given topic (Kevin Indig).

### Engines disagree almost completely — `CORRELATIONAL`

Only ~11% of domains are cited by both ChatGPT and Perplexity (Averi, ~680M citations, three
converging methodologies).

**Consequence we act on:** a single blended "AI visibility score" is a category error. Visibility is
per-engine. `/seoryon answers` reports per-source-set and never blends.

### Cited passages skew to the top of the page — `CORRELATIONAL`, medium confidence

44.2% of ChatGPT citations come from the first 30% of content; cited text is ~2× more likely to contain
a question mark; pages cited repeatedly are broad category-level guides rather than narrow
single-intent pages (Kevin Indig, ~1.2M ChatGPT answers, 18,012 verified citations).

- Primary is [paywalled](https://www.growth-memo.com/p/the-science-of-how-ai-picks-its-sources); numbers via
  [Search Engine Land](https://searchengineland.com/chatgpt-citations-content-study-469483). **Medium confidence.**

**The confound, stated plainly:** writers already put their best, most quotable material first. The study
shows LLMs quote from the top — *not* that moving your content up causes citation. No controlled
intervention exists for answer-first formatting. Compare with the schema study below, which *did* run a
control group and found nothing.

### Schema drives rich results and entity resolution — `VERIFIED`

For the ~24 currently supported types. This is the honest, sufficient case for writing good schema.

---

## What is contested — and what we therefore refuse to claim

### Schema does not demonstrably drive AI citations — `CONTESTED`

The single most important finding for this kit, because the ported model weights schema at 30/100.

**Google's own documentation contradicts the premise:**

> "You don't need to create new machine readable files, AI text files, or markup to appear in these
> features. There's also no special schema.org structured data that you need to add."
> — [Google, AI features and your website](https://developers.google.com/search/docs/appearance/ai-features)

**The only controlled study points to ~zero.** Ahrefs tracked 1,885 pages that added JSON-LD
(Aug 2025–Mar 2026) against 4,000 control pages, using t-tests, difference-in-differences, event
studies, and sensitivity testing:

| Surface | Effect |
|---|---|
| Google AI Mode | +2.4% (indistinguishable from zero) |
| ChatGPT | +2.2% (indistinguishable from zero) |
| Google AI Overviews | **−4.6%** (small, statistically significant *decline*, unexplained) |

[Ahrefs — We tracked 1,885 pages adding schema](https://ahrefs.com/blog/schema-ai-citations/)

**Being fair to the study:** it sampled only pages already receiving 100+ AI Overview citations — i.e.
already in the consideration set. It cannot isolate schema from concurrent page changes, covers JSON-LD
only, and uses a 30-day window. It does **not** test whether schema helps a page get discovered or
parsed in the first place. That is a real gap — not a rescue.

**Vendor statements, unverified:** Bing's Fabrice Canel says schema helps Microsoft's LLMs understand
content for Copilot (self-reported). OpenAI, Anthropic and Perplexity have said **nothing** publicly.

**How this kit behaves:** `/seoryon geo` keeps the 30-point weight, because parity with
score.seoryon.com is the contract. But it labels the bucket honestly — the weight's basis is rich
results and entity clarity, not AI citations — and prints the evidence in its methodology note.
`/seoryon schema` justifies schema on rich results only.

### llms.txt is not a search signal — `CONTESTED`

- Ahrefs, 137,000 sites: **97% of llms.txt files received zero AI-bot traffic** in May 2026.
- Server-log study: **84 of 62,100** AI-bot requests targeted it (0.1%).
- John Mueller (Google) compares it to the keywords meta tag and calls it "purely speculative."
  [SEJ](https://www.searchenginejournal.com/google-says-llms-txt-is-purely-speculative-for-now/577576/) ·
  [SER](https://www.seroundtable.com/google-does-not-endorse-llms-txt-40789.html)
- Google (2026-06-15): llms.txt files are not required for Google Search visibility or rankings.
- No major AI vendor consumes it.

**Where it genuinely matters:** distributing developer documentation to IDE agents and in-product
assistants (Cursor, Claude Code, MCP servers). Stripe, Cloudflare, Vercel and Supabase adopt it for
exactly that reason. That is a real use case — it is just not a search one.

**How this kit behaves:** `/seoryon geo` scores it 3 points for parity with score.seoryon.com, tiered
CONTESTED. `/seoryon robots` generates one **only** if you ship dev docs, and otherwise says: skip it.

### FAQ and HowTo rich results are dead — `VERIFIED`

- **FAQ rich results: removed for all sites on 2026-05-07.**
- **HowTo: deprecated**, no rich results.

[Google Search Central changelog](https://developers.google.com/search/updates) ·
[FAQPage doc](https://developers.google.com/search/docs/appearance/structured-data/faqpage)

`/seoryon schema` never recommends either for rich results, and emits FAQPage only when FAQ content is
visibly on the page — at Info tier, for entity resolution.

### The GEO paper is narrower than its reputation — `CONTESTED`

[Aggarwal et al., KDD 2024](https://arxiv.org/abs/2311.09735) is cited constantly, usually for claims it
never made.

**What it actually tested,** and the only things it may be cited for here:

| Tactic | Reported visibility lift |
|---|---|
| Quotation addition | +27.8% |
| Statistics addition | +25.9% |
| Fluency optimisation | +25.1% |
| Cite sources | +24.9% |
| Keyword stuffing | **−17.8%** (harmful) |

**Its methodology, stated honestly:** the "generative engine" was **simulated** — top-5 Google results fed
to **gpt-3.5-turbo**. Real-world validation was ~200 samples on Perplexity. "Subjective impression"
metrics were scored by GPT-3.5, which the authors concede is ill-calibrated. Queries were synthetically
augmented. There is no dedicated limitations section. It was published November 2023 — a
pre-AI-Overviews, pre-ChatGPT-Search artifact tested on a 2023-era model.

**It did not test answer-first placement, question-style headings, structured lists, or schema.**
Anyone citing it for those is misattributing it. Search Engine Land specifically documents an analysis
falsely claiming the paper "confirms" schema improves AI inclusion — the paper makes no claim about
schema at all.

---

## Claims this repo will not ship

CI (`scripts/validate.py`) fails the build on several of these.

| Claim | Why |
|---|---|
| AI "share of voice" %, AI search volume | No vendor publishes query counts. Every number is extrapolated from a small panel. [Alev Digital](https://alevdigital.com/blog/ai-search-volume-tools/) |
| Keyword difficulty, estimated traffic | We have no data source. GSC is free and is yours. |
| "28–40% more likely to cite formatted content" / "40% more likely" | Untraceable and circular across vendor blogs. No primary study exists. |
| "ChatGPT weights domain authority ~40%..." | Invented. OpenAI has published no weighting system. |
| "FAQPage is the highest-correlation signal for AI Overview citations" | Unsupported; see the schema section. (This string ships today in oryon-score — see [Known upstream issues](#known-upstream-issues).) |
| Any ranking-factor claim sourced from an agency blog | The slop loop. Not a source. |

---

## What nobody can know — free or paid

Stated in every report, because it is the most useful true thing we can say:

- **Whether you are mentioned without being linked.** This is the majority case and it is invisible at
  any price. Google Search Console counts impressions where *links* were shown. An AI Overview that
  describes your product without linking you produces zero data, anywhere.
- **ChatGPT / Claude / Perplexity visibility.** No publisher console exists for any of them. Nothing
  analogous to Search Console.
- **Reproducible measurement.** Personalisation, memory, sampling temperature, geography and
  per-session retrieval mean the same prompt yields different answers. There is no stable rank to track.
  Paid tools brute-force many prompts many times and average — that is a sampling budget, not
  proprietary insight.
- **Whether any of this changes your citation rate.** GEO has no consensus definition or accepted
  measurement methodology as of 2026 ([Wikipedia](https://en.wikipedia.org/wiki/Generative_engine_optimization)).
  Nobody claiming otherwise can show you a control group.

**What you *can* measure for free:**

1. **Google Search Console → Generative AI performance report** (announced June 2026) — the only
   authoritative, non-estimated AI-surface data that exists. Impressions only, no clicks; AI Overviews
   and AI Mode merged; subset of properties.
   [Announcement](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports)
2. **Server logs.** Grep for `GPTBot`, `OAI-SearchBot`, `ClaudeBot`, `PerplexityBot`. Shows crawl, not
   citation — but it is ground truth you own, with no vendor in the middle.
3. **Referral traffic**, filtered by referrer. Catches ChatGPT/Perplexity clicks only.

---

## Known upstream issues

Found while porting SEOryon's own tools and running the commands against SEOryon's own properties.
Listed publicly, with reproductions, because a repo that hides its own bugs has no standing to lecture
anyone about honesty. All verified 2026-07-16.

### ✅ FIXED 2026-07-17 — score.seoryon.com scored almost every modern site as an empty page

**The hosted scorer requested brotli and could not decode it.** `_fetch()` sends
`Accept-Encoding: gzip, deflate, br`, but neither `api/requirements.txt` nor `pyproject.toml`
included `brotli`/`brotlicffi` — and httpx only decodes brotli when that package is present. Against
any brotli-serving origin (Vercel, Cloudflare and Netlify all default to it) httpx handed undecoded
bytes to BeautifulSoup, which parsed binary garbage.

The signature: **every DOM-based signal silently returned 0** while the non-DOM signals (HTTPS,
robots.txt, llms.txt, `Last-Modified`) kept passing. Reproduction — same engine, same URL, only the
dependency differed:

| | score | `page_title` | crawlability |
|---|---|---|---|
| without `brotli` (production until 2026-07-17) | **20 / F** | `None` | 9/15 |
| with `brotli` (production now) | **39 / F** | parsed correctly | **15/15** |

`score.seoryon.com` scored *itself* 20/F this way.

**Fixed in [oryon-score `4dd787b`](https://github.com/SEOryon/oryon-score)**: `brotli>=1.1` added to
`api/requirements.txt` and `pyproject.toml`, plus `tests/test_brotli.py` — a tripwire that fails if
the backend is ever dropped, and an end-to-end test pushing genuinely br-compressed HTML through
httpx's decode pipeline and `score_url`'s exact parse path. Verified live post-deploy
(2026-07-17T11:29Z): the production `/api/score` now returns 39/F for score.seoryon.com with
`page_title` parsed and crawlability 15/15, and 36/F for roi.seoryon.com (was 17/F, title null).
`/seoryon geo` (curl-based) and the web tool now agree.

### 🟠 The llms.txt signal passes on files that do not exist

`_check_llms_txt` passes on `200 AND len(body) > 50`. Any SPA host with a catch-all rewrite returns
`200` and the full `index.html` for **every** unmatched path, so the check passes on a soft 404.

Reproduced on score.seoryon.com — `/llms.txt`, `/`, and a nonsense control path all return the
identical SHA-256 and `content-type: text/html`:

```
/llms.txt                            47deb097a3068b22  (text/html; charset=utf-8)
/                                    47deb097a3068b22  (text/html; charset=utf-8)
/definitely-not-a-real-path-xyz123   47deb097a3068b22  (text/html; charset=utf-8)
```

So the tool **awards itself 3/3 for a file that has never existed**, and so does every SPA it scores.
Fix: require `content-type: text/plain` and reject a body that matches the homepage. Worth noting
this cuts against the measured "adoption" of llms.txt generally — Ahrefs found SEO audit tools are
the single largest category of llms.txt requests at 21.7%, and some share of that is plausibly tools
checking status codes against fallbacks.

Honest consequence: fixing it drops score.seoryon.com's own score by 3 points. It should.

### 🟠 app.seoryon.com blocks the AI crawlers by CDN rule

Cloudflare's managed AI-bot block returns **403** to `GPTBot`, `ClaudeBot`, `OAI-SearchBot` and
`PerplexityBot` (25 bytes: `Your request was blocked.`) while `bingbot` and a bare `curl/8.7.1` get
200 — an AI-token rule, not generic bot protection. It appears nowhere in robots.txt, which is
exactly why `/seoryon robots` verifies blocks with a live per-UA fetch instead of parsing.

Low impact as it stands (the page behind it is a sign-in wall — nothing to lose), but it is
per-property, not company-wide: `score.seoryon.com` serves GPTBot a clean 200.

Separately, `app.seoryon.com/robots.txt` returns 3,347 bytes of `text/plain` consisting of the
managed robots block **with the entire `index.html` appended** — the SPA catch-all serving
`index.html` for the missing route, with Cloudflare prepending to it.

### ✅ The ROI calculator miscited its own source — fixed 2026-07-17

roi.seoryon.com described [Ahrefs' SEO pricing data](https://ahrefs.com/blog/seo-pricing/) as a
"survey of 439 companies", in the cited-range card, the method note, and the FAQ. The article says
verbatim: **"We polled 439 SEO service providers."**

That is a *supply-side* poll of people selling SEO, not a survey of companies buying it — on a card
whose entire job is telling a buyer what buying costs. Sellers' list prices are not buyers' paid
prices. The figures were always real and the citation was always linked; only the framing was wrong.

**Corrected on 2026-07-17** across EN/DE/FR, with the citation and link unchanged, plus an added
clause noting it is what providers say they charge rather than what buyers report paying. The post's
date is worth carrying too: August 2024, not 2026. `/seoryon roi` uses the accurate wording.

Ironic placement, while it lasted: the same FAQ says *"We'd rather use a real, cited figure than
invent a scary one."* The instinct was right — the label just needed to match the source.

### 🟡 Ported quirks — documented, not fixed

| Where | Issue |
|---|---|
| [oryon-score](https://github.com/SEOryon/oryon-score) `score.py` | The FAQ signal's fix string calls it the "highest-correlation signal for AI Overview citations." Unsupported (see above), and FAQ rich results died 2026-05-07. seoryon-kit keeps the 6-point weight for parity but does not repeat the claim. |
| oryon-score `AI_CRAWLERS` | Contains dead tokens (`anthropic-ai`, `FacebookBot`) whose robots.txt rules are inert, and omits `OAI-SearchBot`, `Claude-User`, `Claude-SearchBot`, `Perplexity-User`, `DuckAssistBot`, `meta-webindexer`. `/seoryon geo` scores at parity; `/seoryon robots` does the current analysis. |
| oryon-score `score.py` | `_word_count()` calls `.decompose()` and runs *before* the 27 checks, permanently stripping `<header>`, `<footer>` and `<nav>` from the parsed document. Every later DOM signal sees the stripped tree — so nav/footer links never count toward internal/outbound/authority links. Surprising, undocumented, and the #1 parity trap when porting. |
| oryon-score `score.py` | The JS-rendered-SPA warning reads `script_count` *after* the decompose, so it is always 0 and the note never fires. Display-only; scores nothing. |
| cite.seoryon.com | The `data` factor's regex contains a `b= ` alternative, almost certainly a typo for `b` (as in "5b"). The `(?:19\|20)\d{2}` year branch is unreachable — an earlier `\d{2,}` alternative matches first. Ported as-is for parity; documented in `/seoryon review`. |
| cite.seoryon.com | The Q&A factor's description says it checks whether each question "is followed by a clean, standalone answer." The code only counts deduplicated question headings; it never inspects what follows. |

### ⚪ Not a code bug, but you'll want to know

**seoryon.com (the apex domain) is down** — Cloudflare 522 / connection refused on `/`, `/tools`,
`/sitemap.xml` and `www`, with zero Wayback snapshots. Every subdomain (`score`, `cite`, `roi`,
`app`, `inspect`) is live and serving. Noticed because the 19 calculators at `seoryon.com/tools`
had to be ported from local source instead.

## When this guidance changes

Re-verify this file when any of these happen:

- Google, OpenAI, Anthropic or Perplexity publish guidance on structured data for AI features.
- A controlled study (with a control group) tests answer-first formatting, headings, or lists.
- Any major AI vendor announces llms.txt consumption.
- Google's structured-data changelog adds or removes a supported type.
- A publisher console ships for a non-Google AI engine.

Last verified: 2026-07-16.
