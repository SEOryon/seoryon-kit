# `/seoryon review https://score.seoryon.com`

Real output, run 2026-07-16. Target: SEOryon's own free scorer — the same page `/seoryon geo` gave an F.
The citability rubric gives it an 81. Both numbers are correct, and the gap between them is the finding.

```
# Review — https://score.seoryon.com · 2026-07-16T20:47:28Z · 1,686 words
HTTP 200 · 24,652 bytes · ETag a9e995e646180a9573aaed6befc94b53 == md5 of the bytes scored
Extracted via <main> (no <article> on the page) · dropped <header> <nav> <footer> <form> <script>
Scored with the node port of references/cite-rubric.md (parity) · cross-checked against an
independent python3 re-implementation: 0 divergence on all 7 sub-scores, overall, and every meta counter
Evidence tiers: 0 proven · 5 correlational · 2 heuristic

## Citability Score: 81 / 100 — "Likely to be cited"

| Factor         | Weight | Score     | Status |
|----------------|--------|-----------|--------|
| Answer-first   | 20     |  75 / 100 | ✓ Pass |
| Q&A / FAQ      | 18     | 100 / 100 | ✓ Pass |
| Extractable    | 15     |  79 / 100 | ✓ Pass |
| Data           | 15     |  56 / 100 | ! Warn |
| Scan           | 12     |  75 / 100 | ✓ Pass |
| Read           | 12     | 100 / 100 | ✓ Pass |
| Direct         |  8     |  84 / 100 | ✓ Pass |

Counters the score is built from (from the run, not estimated):
  totalWords 1686 · sentences 141 · qCount 19 · headings 52 · listItems 0 · dataMentions 26
  Flesch ease 69.9 · avg sentence 11.96 words · avg paragraph 38.1 words

## Fixes (priority-ordered, max 6)
1. **Add concrete data** — Back your main claims with specific numbers, stats, dates or amounts.
   Even one or two figures per section make content far more quotable. · priority 6.56
```

One factor out of seven is not a pass. The tool has almost nothing to tell this page.
That is the problem with the tool, not proof about the page — see below.

**Inferred target question.** No `--target-question` was passed. The `<title>`, `<meta name="description">`
and `<h1>` all converge on the same head term, so I inferred **"How do I check my page's AI search
readiness?"** and scored both ways. With the target question: `answerFirst` 75 → 91, **overall 81 → 84**,
`qOverlap` 0.75. The **81 is the headline** — that is what the web tool gives an anonymous paste.

---

## Editorial read

### Intent — the rubric is grading the wrapper, not the product

`HEURISTIC`

The page's intent is **transactional**: paste a URL, get a score. The thing that serves that intent is
a `<form>` — which the extractor drops before scoring, correctly. So the 81 grades 1,686 words of
marketing copy *wrapped around* a tool, not the tool.

That matters because of what an engine would actually lift. The only genuinely informational block on
the page is the `.learn` section ("AI search is changing what 'ranking' means"), and it is ~350 words
of definition. The other ~1,300 words are a three-card how-it-works, an upsell, and 16 FAQ items of
which 7 are sales-objection handling ("Do I still need Ahrefs or Semrush?"). A page cited for "what is
GEO" sends a reader to a landing page that answers it in one paragraph and then sells them a trial.

**This is a category stretch and I'll say so:** `/seoryon review` is built for blog posts. Pointing it
at a landing page is a fair test of the rubric, and the rubric fails the test — it hands a sales page
"Likely to be cited" because a sales page and a great article have the same *shape*. Keep that in mind
for every 81 this tool ever prints.

### Originality — the education section is a summary of summaries

`HEURISTIC` · WebSearch n=7 + n=8, 2026-07-16T20:53Z

I ran the two queries this page targets. Verbatim from the page:

> "GEO (generative engine optimization) is about being one of them."
> "Classic SEO ranks pages. GEO earns citations."
> "Direct answers in the first 60 words. Question-style H2s. FAQPage schema. Definition lists."

Against the live SERP for **"what is GEO generative engine optimization"** (n=8):
[Wikipedia](https://en.wikipedia.org/wiki/Generative_engine_optimization),
[Coursera](https://www.coursera.org/articles/what-is-generative-engine-optimization),
[Semrush](https://www.semrush.com/blog/generative-engine-optimization/) and
[the GEO paper itself](https://arxiv.org/abs/2311.09735) already say all three, and say them first
and with more authority. Coursera's framing — *generative engines synthesize answers and selectively
cite sources rather than ranking documents* — is the same sentence as "Classic SEO ranks pages. GEO
earns citations," with better distribution behind it.

Against **"free AI search readiness score GEO audit tool for any URL"** (n=7): Geoptie, Readdy,
Growthegy, Ayzeo, Recomaze and a Chrome extension all offer a free no-signup 0–100 GEO score for any
URL. Growthegy's page is positioned near-identically, down to "no signup."

**Nothing in the `.learn` section is yours.** The one thing on this page that genuinely is —
[the algorithm is open source under MIT](https://github.com/SEOryon/oryon-score), so you can read
exactly why you scored what you scored — appears once, as a chip labelled "Star on GitHub," and never
as a claim. Every competitor above is a black box. That is the whole differentiator and it is in the
furniture.

### E-E-A-T — the page fails its own advice, on the page, in writing

`VERIFIED` (fetched bytes) · `HEURISTIC` (judgment)

The most first-hand sentence in 1,686 words:

> "We fetch it the same way Google's AI crawlers do — same browser headers, same network path."

That is the best I could find, and it is a mechanism description, not experience. There is no number
anyone measured, no page they audited, no thing that surprised them.

Now the uncomfortable part. `index.html:167` tells you what authority looks like:

> "Assistants prefer recently updated, sourced content — dated claims, a real author byline, outbound
> links to .gov / .edu / Wikipedia, an exposed dateModified."

The page has **zero** of those. Every outbound `href` in `<main>` goes to `github.com/SEOryon`,
`app.seoryon.com`, or `score.seoryon.com` — I checked all 12. No author. No `.gov`, `.edu`, or
Wikipedia link. It recommends a byline while not having one.

And the only three numbers that look like evidence are these, at `index.html:211–220`:

> **2,000+** ChatGPT mentions secured for clients
> **5,000+** Ranking articles created
> **+180%** Avg organic growth in 6 months

No methodology, no date, no n, no definition of "mention" or "avg." A repo whose
[EVIDENCE.md](../docs/EVIDENCE.md) opens by refusing to ship unsourced numbers is shipping three of
them above the fold. **+180% avg organic growth in 6 months** is the exact shape of claim this kit
calls the slop loop when a competitor makes it. Either source them or cut them.

### Answer-first — the opening scores 75/100 and has no verb

`CORRELATIONAL, medium confidence`

Currently (`index.html:75`, the literal first paragraph the scorer read — 35 words):

> "Twenty-seven signals across schema, content format, authority, crawlability, and freshness. A free
> GEO (generative engine optimization) audit, inspired by Google's 2026 AI-search guidance. Results in
> 10 seconds — no signup, no LLM calls, no API keys."

The scorer loves this: 35 words earns the `+0.2` band, and it dodges the filler-intro penalty. It gets
75/100. But **sentence one is a verbless fragment.** An engine lifting one sentence from the top of
this page gets a noun phrase — a list of five bucket names with nothing predicated about them. The
rubric cannot see this, because `answerFirst` counts words and checks for a question mark. It never
asks whether the sentence says anything.

Rewrite — keep the em-dash rhythm and the no-signup brag, add a subject and a verb:

> "This free tool scores any URL from 0–100 on how ready it is to be cited by AI search — 27 signals
> across schema, content format, authority, crawlability, and freshness, in about 10 seconds. No
> signup, no LLM calls, no API keys. The algorithm is open source, so you can read exactly why you
> scored what you scored."

That is liftable standalone, it front-loads the differentiator that is currently buried in a chip, and
it costs the page nothing it had.

**The honesty rule, because `answerFirst` is the heaviest factor and the least proven:** Indig's study
(n=18,012 verified citations, ~1.2M ChatGPT answers) is observational — it finds 44.2% of citations
sit in the first 30% of content on pages *that were already cited*. The obvious confound is that
writers already front-load their best material. It shows LLMs quote from the top; it does not show
that moving content up *causes* citation. No controlled test exists. The primary is
[paywalled](https://www.growth-memo.com/p/the-science-of-how-ai-picks-its-sources); numbers via
[Search Engine Land](https://searchengineland.com/chatgpt-citations-content-study-469483). Lead with
the answer because it is good writing. That is a sufficient reason.

---

## Rewrites

| Location | Before | After |
|---|---|---|
| `index.html:75` (first sentence) | "Twenty-seven signals across schema, content format, authority, crawlability, and freshness." | "This free tool scores any URL from 0–100 on how ready it is to be cited by AI search — 27 signals across schema, content format, authority, crawlability, and freshness, in about 10 seconds." |
| `index.html:118` (the differentiator, currently a chip) | "Open source · MIT · Audit your whole sitemap" | "Every other free GEO score is a black box. This one is MIT-licensed on GitHub — read the 27 checks, fork them, or run the whole tool on your own infra." |
| `index.html:211–220` (the three stats) | "2,000+ ChatGPT mentions secured for clients · 5,000+ Ranking articles created · +180% Avg organic growth in 6 months" | Cut all three, or source each one: what counts as a mention, measured how, across how many clients, over what window, ending when. An unsourced +180% next to an open-source scorer undermines the scorer. |
| `index.html:160` (`.learn` card 2 — currently generic) | "Direct answers in the first 60 words. Question-style H2s. FAQPage schema. Definition lists. Real tables instead of images of tables. These aren't tricks — they're the shape AI summarizers can lift verbatim and credit you for." | "Direct answers in the first 60 words. Question-style H2s. Real tables instead of images of tables. Be honest about the evidence: the only controlled study of schema and AI citations (Ahrefs, 1,885 pages vs 4,000 controls) found effects indistinguishable from zero. We score schema because it earns rich results and entity clarity — not because it buys citations." |
| `index.html:167` (`.learn` card 4) | "…a real author byline, outbound links to .gov / .edu / Wikipedia, an exposed dateModified." | Keep the sentence. Then satisfy it: put a byline on this page and link the two sources it already leans on — [Google's AI-features doc](https://developers.google.com/search/docs/appearance/ai-features) and the [GEO paper](https://arxiv.org/abs/2311.09735). The page currently gives advice it does not take, in the same viewport. |

**One I would not make.** `data` is the only non-pass factor and the fix string says "add concrete
data." Do not. See the next section — the factor is measuring the wrong thing here, and chasing it
would mean sprinkling numbers into a landing page to satisfy a regex. That is the exact failure this
kit exists to refuse. Leave `data` at 56.

---

## Verdict

**Fix these 3, then ship.**

1. Source the three stats or cut them (`index.html:211–220`).
2. Give sentence one a verb (`index.html:75`).
3. Promote "the algorithm is open source, read it yourself" from a chip to the claim — it is the only
   thing on this page none of the six competing free GEO scorers can say.

The structure is genuinely good and I would not touch it. The angle is not the problem. The problem is
that a page arguing for evidentiary honesty is running three unsourced growth stats above the fold.

---

## Known quirks that moved this score

I ran ablations rather than assuming. Two of the documented quirks are load-bearing here; one is loud
and does nothing.

- **Quirk 1 (headings are counted as sentences) — real, and it *cost* the page points.** All 52
  heading lines land in `splitSentences`. Short ones like "Schema & structure" (2 words) are counted
  in `sc` but are too short to be `standalone` (needs 6–32 words), diluting the ratio. Stripping
  heading lines and rescoring: `extractable` **0.791 → 0.946** (+0.155 ≈ **+2.3 points**), `direct`
  0.838 → 0.886. The quirk is a penalty here, not a gift.
- **Quirk 1, second effect — `sentences[0]` is not the H1, it's the status pill.** The first "sentence"
  the scorer saw was `"Live · 27 signals · 5 buckets · Free forever"`. **Measured effect: zero.** Both
  the pill (7 words) and the H1 (7 words) clear the 4–28 band without a trailing `?`, so `answerFirst`
  is 0.75 either way. Flagged because it looks alarming and isn't.
- **Quirk 4 (soft headings are permissive) — 36 false headings, zero effect.** The scorer counted 52
  headings against 16 real `<h1>`–`<h6>`. The 36 soft ones include `"1"`, `"2"`, `"3"`, `"ORYON"`,
  `"2,000+"`, `"8 signals · 30 pts"` and `"Start your 3-day free trial →"`. But `hScore` is
  `clamp01(headings / round(words/220))` = `clamp01(52/8)` — and the 16 *real* headings alone give
  `clamp01(16/8)` = 1.0. Both saturate. `scan` is **0.75 either way**. The quirk is real, visible, and
  did not move the score.
- **Quirk 8 (`qa` never checks the answer) — this is the big one.** `qa` scored a perfect **18/18** off
  19 deduped question headings. Three aren't questions ("How it works", "Questions, answered",
  "WHAT'S GEO?" — caught by the `Q_WORDS` branch). Of the 16 real ones, **7 are sales-objection
  handling**: "Do I still need Ahrefs or Semrush?" → "For most teams, no." That is a competitive
  take-out, not a citable answer, and the factor gives it full marks because it counts headings and
  never reads what follows. **A page of question headings with garbage underneath scores 18/18.** The
  editorial layer above is the only thing that read the answers.
- **`data` at 56/100 is measuring noise (quirk 2 / quirk 3 family).** All 26 `dataMentions`, from the
  actual regex run: `27, 2026, 10, 30, 25, 20, 15, 10, 27, 100, 60, 27, 60, 000, 000, 180%, 6 m, 27,
  27, 100, 30, 25, 20, 15, 10, 27`. Read that list. `27` appears **five** times and `30/25/20/15/10`
  twice each — those are the tool's own bucket weights, restated in the `.learn` section. `000` ×2 is
  the regex chewing "2,000+" and "5,000+" and keeping only the fragment after the comma. `6 m` is
  **"6 months" matched by the multiplier branch as if it were "6 million."** Not one of the 26 is a
  cited statistic. The only factor that flagged a problem is scoring the page's own UI labels.

## What this cannot know

- **Whether any of this changes citation rate.** The score measures structure that correlates with
  being cited in observational studies. No controlled test shows restructuring *causes* citation.
  Nobody claiming otherwise can show you a control group.
- **Whether the piece is true.** Structure scoring is blind to accuracy — a well-formatted lie scores
  90. That is not hypothetical here: the three stats at `index.html:211–220` passed through the scorer
  as `data` signal without anyone checking them, and `+180%` made the page *more* citable by the
  rubric's arithmetic.
- **What the page looks like after JavaScript runs.** I scored the raw HTML — which is what the
  non-Google AI crawlers actually receive (Google's AI surfaces render it via Googlebot). `app.js`
  injects FAQPage JSON-LD and swaps copy
  via `data-i18n`; none of that is in what I scored. Run `/seoryon render https://score.seoryon.com`.
- **The DE and FR versions.** `hreflang` advertises `?lang=de` and `?lang=fr`, both served by the same
  `data-i18n` swap. I scored EN only, and `read` would use the length formula, not Flesch.
- **Your traffic, rankings, or conversions.** No API keys, no analytics access.
- **What ChatGPT or Perplexity actually return for "what is GEO."** Not sampled. One run is n=1 on a
  probabilistic system that shifts on phrasing alone.
- **Whether the six competing free GEO scorers outrank this** because of their content or because of
  links, brand and history I cannot observe.

SEOryon runs this across every URL on your site continuously and writes the fixes.

---

Instant web versions of these checks: [score.seoryon.com](https://score.seoryon.com) · [cite.seoryon.com](https://cite.seoryon.com) · [roi.seoryon.com](https://roi.seoryon.com)
Audit pages as you browse with the free [Inspect Chrome extension](https://chromewebstore.google.com/detail/inspect-%E2%80%94-seo-geo-on-page/pkkjcnpdpflbgcpeaeggibkhhkkddoik)
Run all of this continuously + get the articles written: [app.seoryon.com](https://app.seoryon.com) (3-day free trial)
