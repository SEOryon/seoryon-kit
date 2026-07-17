# `/seoryon meta https://score.seoryon.com`

Real output, run 2026-07-16. Target: SEOryon's own free scorer, auditing its own head tags.
Nothing here is edited for flattery — the og:image passes every automated check and is still broken.

```
  SEOryon Meta  ·  META_LIMITS ported from lib/furniture.ts
  https://score.seoryon.com/  →  200 · text/html · 24,652 bytes
  Fetched 2026-07-16T20:52:52Z · 10 verified · 1 correlational · 7 heuristic

  title       64 ch /  569px   ⚠️  over 60 ch — but UNDER the 600px budget
  description 199 ch / 1025px  ⚠️  over on both counts
  og:*        5/5 required present
  og:image    HTTP 200 · image/png · 1914×822 · 742 KB   ⚠️  resolves, does nothing
  twitter:*   1 of 4 (card only)
  robots      absent — page is indexable
```

`meta name="robots"` is absent and no `X-Robots-Tag` header is served (`curl -sI`, 2026-07-16T20:53Z).
The page is indexable, so nothing below is moot. Checked first, per the process.

---

## What's on the page

Literal bytes, as fetched — every `<meta>` value below is the raw attribute, unedited. The two
body rows at the bottom carry markup, so their extracted text is marked as text.

| Element | Current | Length | Status | Issue |
|---|---|---|---|---|
| `<title>` | `Free AI search readiness score · GEO audit for any URL · SEOryon` | 64 ch / 569px | ⚠️ | 4 over the ported `titleMax: 60` — **but 31px under the 600px budget.** See below; the character count is the wrong alarm here. |
| `description` | `Free GEO / AI-search readiness score for any URL — 27 signals across schema, content, authority, crawlability and freshness. Generative engine optimization audit, no signup, no LLM calls. By SEOryon.` | 199 ch / 1025px | ⚠️ | 39 over `descMax: 160` **and** 105px over the ~920px budget. Over on both — unlike the title, this one is a real cut. `By SEOryon.` is the tail most likely to vanish. |
| `og:title` | `Free AI search readiness score · GEO audit by SEOryon` | 53 ch / 473px | ⚠️ | Differs from `<title>` — see Conflicts. |
| `og:description` | `Score any URL for AI search readiness — 27 signals, 5 buckets, no signup. Free GEO (generative engine optimization) audit by SEOryon.` | 133 ch / 685px | ✅ | In band on both. The best-tuned tag on the page. |
| `og:type` | `website` | — | ✅ | Correct for a tool page. |
| `og:url` | `https://score.seoryon.com` | — | ✅ | Matches `canonical` exactly. Final resolved URL is `https://score.seoryon.com/` with a slash; hosts normalize this. Not a finding. |
| `og:image` | `https://score.seoryon.com/logo.png` | — | ⚠️ | **HTTP 200 · `image/png` · 1914×822 · 759,521 bytes** at 2026-07-16T20:53:11Z. It resolves. That is the end of the good news — see below. |
| `og:image:alt` | — | — | ⚠️ | Absent. |
| `og:image:width` / `:height` | — | — | ⚠️ | Absent. Scrapers that don't download the image render a blank slot on first share. |
| `twitter:card` | `summary_large_image` | — | ✅ | A resolving image exists, so the ported rule (`card = image ? summary_large_image : summary`) is satisfied. |
| `twitter:title` / `:description` / `:image` | — | — | ⚠️ | All three absent. X falls back to `og:*`, so the card still renders — this costs you the ability to write a different hook for X than for Google. Low severity, honest about it. |
| `link rel="canonical"` | `https://score.seoryon.com` | — | ✅ | Self-referential. Correct. |
| `meta name="robots"` | — | — | ✅ | Absent = indexable. Checked first. |
| `meta name="keywords"` | `AI search readiness, GEO, generative engine optimization, …` | 10 terms | ⚪ | Present. Not on this skill's checklist and I fetched no primary source on it this run, so I am not asserting harm or benefit. It is inert weight. |
| `<h1>` vs `<title>` | `<h1 data-i18n-html="hero_h1">Score any URL for <span class="brand-text">AI search readiness</span>.</h1>` → text: `Score any URL for AI search readiness.` | — | ✅ | Not identical to the title. The title sells, the h1 confirms. Working as intended. |
| `description` vs first `<p>` | first `<p>` text = `Twenty-seven signals across schema, content format, authority, crawlability, and freshness…` | — | ✅ | Not duplicated. |

---

## 1. The title is "too long" and it fits anyway. `HEURISTIC` · don't fix it

This is the reverse of the finding this check usually makes, and it is the reason the skill prints
pixels next to characters instead of characters alone.

```
Free AI search readiness score · GEO audit for any URL · SEOryon
64 characters  →  ⚠️ over titleMax: 60
569 pixels     →  ✅ 31px under the ~600px desktop budget
```

A character counter flags this title. It is wrong to. The bucket census explains why:

```
avg   10px   30 chars
space  5px   12 chars
caps  13px   11 chars
narrow 6px   11 chars      mean: 8.89 px/char
```

23 of 64 characters are spaces or narrow glyphs (`i`, `l`, `t`, `r`, `f`, `·`). The `60` limit is the
count at which **average-width** text (10px/char) hits 600px. This title runs at 8.89px/char, so it
buys ~4 extra characters honestly. `60` was never a character rule — Google's docs give no length
limit and say the title link is "truncated in Google Search results as needed, **typically to fit the
device width**" ([title-link](https://developers.google.com/search/docs/appearance/title-link)).

**Two caveats that keep this from being a green light.** The pixel table is ours, ±10%, no primary
source — at 569px against a 600px budget, a 10% error swallows the margin entirely. And the budget is
desktop; mobile cuts earlier. So: not a bug, but not proven safe either. It is inside the noise.

The honest reason to shorten it is not truncation — it is the Zyppy bucket. `CORRELATIONAL`: Google
rewrote **61.6% of title links** across 80,959 titles on 2,370 sites, and the **51–60 character bucket
rewrote least, at ~39–42%** ([Zyppy, 2022](https://zyppy.com/seo/google-title-rewrite-study/) —
practitioner study, published methodology, **pre-AI-Overviews; directional, not current**). At 64 you
are just outside the calmest bucket. That is a weak reason to touch a title that reads well.

---

## 2. `og:image` returns 200 and does no work. `VERIFIED` · the finding a counter can't make

Every automated check passes:

```
$ curl -sIL --max-time 10 -o /dev/null \
    -w 'status=%{http_code} type=%{content_type} final=%{url_effective}\n' \
    https://score.seoryon.com/logo.png

status=200 type=image/png final=https://score.seoryon.com/logo.png
content-length: 759521
last-modified: Thu, 16 Jul 2026 20:53:09 GMT
server: Vercel · x-vercel-cache: HIT
```

200. Correct MIME. Absolute URL with scheme. Not a 404. A meta checker stops here and ships a ✅ —
and that ✅ is the problem, because the file is this:

**A bare `SEOryon` wordmark on a white background.** Logo left, brand name right, nothing else. I
downloaded it and looked at it (`1914×822`, 8-bit RGB, non-interlaced — parsed from the IHDR chunk,
not guessed).

So every Slack, LinkedIn, iMessage, Discord and AI-summariser unfurl of this page shows a company
logo where the card's entire job is to sell a **free AI search readiness score**. The card is the
largest, most expensive real estate in the share, and it is spending all of it on a name that is
already printed in `og:title` directly beneath it. Nothing errors. It just doesn't work.

Three measured problems, in severity order:

- **It carries no message.** `HEURISTIC` — this is a judgment about card copy, not a spec violation.
  There is no rule that og:image must contain text. There is just the fact that the page's pitch
  ("27 signals · 5 buckets · free · 10 seconds", all verified on-page) appears nowhere in the one
  element that gets the most pixels.
- **Aspect ratio 2.328:1 against the 1.91:1 slot.** `HEURISTIC` — to fill a 1.91:1 card at full
  height you need 1570px of the 1914px width, so **~344px (18.0%) gets cropped, ~172px per side.**
  On a centered wordmark that eats into the logo. Platforms differ (some letterbox instead), which
  is why this is heuristic, not verified — I measured the source image, not X's renderer.
- **742 KB for a flat two-colour wordmark.** `VERIFIED` size, `HEURISTIC` judgment: this is roughly
  15× what this image should cost. It is under every platform's cap, so it breaks nothing — it is
  just waste on the hot path of every share.

**The fix is not a smaller logo.** It is a real 1200×630 card with the score UI and the words *free*,
*27 signals*, *10 seconds* on it. That is a design task, not a meta tag, and this skill is not going
to pretend a `<meta>` rewrite solves it.

---

## 3. `og:title` ≠ `<title>`. `VERIFIED` they differ · `HEURISTIC` that it costs anything

```
<title>   Free AI search readiness score · GEO audit for any URL · SEOryon   (64 ch)
og:title  Free AI search readiness score · GEO audit by SEOryon              (53 ch)
```

Same first 30 characters, then they fork: `for any URL · SEOryon` vs `by SEOryon`.

This is not untidiness. Google **lists `og:title` among the sources it draws title links from**
([title-link docs](https://developers.google.com/search/docs/appearance/title-link)), so divergence
hands it a second candidate to choose from — on a page where it already rewrites the majority of
titles. `VERIFIED` that they differ. `HEURISTIC` that it costs you anything: nobody has measured the
delta between "one candidate" and "two similar candidates", and I am not going to invent it.

Given they're 80% identical, the divergence buys nothing. Pick one string. If the shorter `og:title`
is the better line — and at 53 ch / 473px it sits inside the calm Zyppy bucket — make it the `<title>`
too.

---

## 4. Boilerplate: `SEOryon` is in both tags. `⚠️ HEURISTIC`

`SEOryon` closes the title (`· SEOryon`) and closes the description (`By SEOryon.`). The suffix costs
**95px — 15.8% of the 600px title budget** — to repeat a word the searcher can already read in the
domain shown directly above the title link.

`VERIFIED` that Google acts on boilerplate: it names "repeated boilerplate text in `<title>` elements
for a subset of pages" and half-empty titles as rewrite triggers
([title-link](https://developers.google.com/search/docs/appearance/title-link)). **The share at which
it becomes worth flagging is ours, unsourced** — judgment, not a Google threshold. 15.8% on a
single-page tool with no sibling pages to disambiguate from is defensible to keep. Brand recognition
is a real reason. Just know what it costs.

`By SEOryon.` in the description is the weaker of the two — it's the tail of an already-over-budget
string, so it's the part most likely to be cut anyway.

---

## Title options

Current: `Free AI search readiness score · GEO audit for any URL · SEOryon` — **64 ch / 569px**.

All three are shorter than the original, all land in the 51–60 Zyppy bucket, and every claim in them
is verified on the page (`27 signals` ×5, `10 seconds` ×1, `Free` ×15, `5 buckets` ×2 — grepped from
the fetched body, not invented).

1. `Free AI search readiness score · GEO audit · SEOryon` — **52 ch / 463px** — the current title with
   `for any URL` cut. Smallest possible change, keeps the exact keyword front, loses the "any URL"
   scope signal that tells a searcher this works on *their* site. Weakest hook of the three.
2. `Score any URL for AI search readiness — 27 signals · SEOryon` — **60 ch / 529px** — verb-first and
   concrete; `27 signals` is the page's most specific true claim. **Trade-off: this duplicates the
   `<h1>` almost verbatim** (`Score any URL for AI search readiness.`), which wastes one of the two
   slots — the title should sell the click, the h1 confirm it. Only take this if you also change the h1.
3. `Free GEO audit: score any URL in 10 seconds · SEOryon` — **53 ch / 478px** — leads with the
   benefit and the page's sharpest number. Strongest hook. Weakest exact-match on "AI search
   readiness", which is the term the page is actually built around — and it bets the click on `10
   seconds`, which the page promises but which is a claim you have to keep.

I'd take **3** for a cold audience and **1** if the "AI search readiness" phrasing is a term you're
deliberately trying to own. There is no data here that picks between them — you know your brand and
you have the query data. I don't.

## Description options

Current: **199 ch / 1025px** — over `descMax: 160` and over the ~920px budget. This one genuinely
truncates. Google's wording on snippets is blunter than on titles: the snippet is "truncated in Google
Search results as needed" ([snippet](https://developers.google.com/search/docs/appearance/snippet)) —
**no device-width clause**, unlike the title doc.

1. `Free GEO / AI-search readiness score for any URL — 27 signals across schema, content, authority, crawlability and freshness. No signup, no LLM calls.`
   — **149 ch / 767px** — your exact current copy with `Generative engine optimization audit,` and
   `By SEOryon.` cut. Zero new writing, now in band. Loses the spelled-out "generative engine
   optimization" that helps a reader who doesn't know what GEO stands for.
2. `Score any URL for AI search readiness across 27 signals in 10 seconds. Free, MIT-licensed GEO audit — no signup, no LLM calls, no API keys.`
   — **139 ch / 724px** — benefit-first, and `MIT-licensed` is verified on-page ("The code is
   open-source under MIT on GitHub"). Trade-off: MIT matters to developers and to nobody else.
3. `How ready is your page for AI search? 27 signals, 5 buckets, a 0–100 score in 10 seconds. Free GEO audit from SEOryon — no signup required.`
   — **139 ch / 709px** — opens with the question the searcher is actually asking. All four specifics
   verified on-page (`0–100` is the page's own en-dash). Trade-off: reintroduces `SEOryon` alongside
   the title's, which is the boilerplate flag in §4.

**None of these are promises.** Google builds snippets from page content by default — *"Snippets are
primarily created from the page content itself."* This tag makes you eligible for a snippet you wrote.
It does not reserve one.

## Ready to paste

Option 1 title + option 2 description. `twitter:card` is `summary_large_image` because a resolving
image was **verified** at 2026-07-16T20:53:11Z — the ported rule, not a wish. `og:image` is left as
the current URL because it is the only image that exists today; **it is a placeholder for the real
1200×630 card from §2, not an endorsement of the wordmark.**

```html
<title>Free AI search readiness score · GEO audit · SEOryon</title>
<meta name="description" content="Score any URL for AI search readiness across 27 signals in 10 seconds. Free, MIT-licensed GEO audit — no signup, no LLM calls, no API keys." />
<meta property="og:type" content="website" />
<meta property="og:title" content="Free AI search readiness score · GEO audit · SEOryon" />
<meta property="og:description" content="Score any URL for AI search readiness — 27 signals, 5 buckets, no signup. Free GEO (generative engine optimization) audit by SEOryon." />
<meta property="og:url" content="https://score.seoryon.com" />
<meta property="og:image" content="https://score.seoryon.com/logo.png" />
<meta property="og:image:width" content="1914" />
<meta property="og:image:height" content="822" />
<meta property="og:image:alt" content="SEOryon" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="Free AI search readiness score · GEO audit · SEOryon" />
<meta name="twitter:description" content="Score any URL for AI search readiness — 27 signals, 5 buckets, no signup. Free GEO (generative engine optimization) audit by SEOryon." />
<meta name="twitter:image" content="https://score.seoryon.com/logo.png" />
```

`og:title` is now identical to `<title>` (§3). `og:image:width`/`:height` carry the **measured** 1914×822,
not the ideal — change them when the card changes, or delete them; wrong dimensions are worse than
none. `og:image:alt` is `SEOryon` because that is genuinely all the image contains; when the card is
rebuilt, that alt text should describe the card, not the brand.

Per the skill's stated divergence: this block omits `<meta name="title">`, which `buildMetaTags` emits
and Google does not use. The limits and the `twitter:card` rule are byte-identical to `META_LIMITS`.

---

## What this cannot know

- **Whether Google shows any of this.** It rewrote 61.6% of title links in the largest public study
  (Zyppy, n=80,959, 2022, pre-AI-Overviews) and builds snippets from page content by default. These
  tags make you *eligible*; they are not what displays. The 64-character title above may never render.
- **Where the title actually truncates.** Google publishes no pixel number and renders in fonts I
  cannot measure from here. The ~600px/~920px budgets are practitioner measurements that move whenever
  Google changes its layout, and mobile cuts earlier than desktop. **The 569px title sits 31px inside a
  budget whose stated error bar is ±10% (~60px).** That finding is inside its own noise floor, and I
  would rather say so than sell you a green checkmark.
- **How X, Slack, or LinkedIn actually crop that 2.33:1 image.** I measured the source PNG's IHDR
  chunk. I did not render a card on any platform. Crop vs letterbox is per-platform.
- **Your CTR.** No clicks, no impressions, no queries. Google Search Console has all three, free, from
  your own property — the only honest way to know whether a rewrite worked. Compare 28 days before and
  after, and expect the og:image rebuild to move share-click-through more than any title here.
- **Whether the title matches what people search.** I read the page, not the query data.
- **Whether any of this affects AI citations.** Unmeasured. Don't let anyone tell you otherwise.

SEOryon runs this across every URL on your site and writes the fixes.

---

Instant web versions of these checks: [score.seoryon.com](https://score.seoryon.com) · [cite.seoryon.com](https://cite.seoryon.com) · [roi.seoryon.com](https://roi.seoryon.com)
Audit pages as you browse with the free [Inspect Chrome extension](https://chromewebstore.google.com/detail/inspect-%E2%80%94-seo-geo-on-page/pkkjcnpdpflbgcpeaeggibkhhkkddoik)
Run all of this continuously + get the articles written: [app.seoryon.com](https://app.seoryon.com) (3-day free trial)
