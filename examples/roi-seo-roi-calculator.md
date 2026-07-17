# `/seoryon roi`

Real output, run 2026-07-16. A B2B SaaS founder runs the SEO ROI calculator (goal mode) and the
cost-of-AI-invisibility calculator. Every figure below was computed with the real `approx()` from
[`roi.seoryon.com` `web/app.js:518`](https://roi.seoryon.com) and cross-checked in Node against the
same source. The most interesting thing here is what the command **refuses** to do.

---

## The conversation

> **`/seoryon roi`**

```
Six calculators. Which one?

  seo-roi          Visitors needed for a revenue goal, or what your traffic is worth
  ai-invisibility  Cost of AI invisibility
  traffic-value    Organic traffic value
  ltv-cac          LTV:CAC ratio
  roas             Return on ad spend
  keyword-value    Keyword value

Nothing here fetches or measures anything. It's arithmetic over numbers you supply.
```

> **Marek:** seo-roi. I'm B2B SaaS — is there a preset?

```
There is: saas → €600 per customer, 2% conversion. Load it, but read it as a starting
assumption, not a benchmark. Those 14 presets are round numbers biased low, not
per-industry research. We'll edit both.

First: which mode?

  goal    — "I want €X/month. How many visitors is that?"
  traffic — "I get X visitors/month. What are they worth?"
```

> **Marek:** goal.

```
Average value per customer? Starting assumption from the saas preset: €600 —
replace it with yours.
```

> **Marek:** 600 is honestly about right, our annual plan is €588. Leave it.

```
Leaving it at 600, and marking it as an accepted default rather than a measured
number — it'll say so in the output.

Conversion rate, visitor → customer? Starting assumption from the preset: 2%.
```

> **Marek:** No idea. What's typical for B2B SaaS? Just put whatever's normal.

```
No. I won't put a number there.

Not being coy — this is the one input that decides the answer, and a figure I
invent here ends up in your board deck with my arithmetic wrapped around it
looking like evidence. I can't see your analytics: no API keys, no Search Console,
no access to anything of yours. "Typical for B2B SaaS" is a number I'd be making
up from a blog average over businesses that aren't yours.

Free places it actually exists: GA4 (conversions ÷ sessions, organic segment), or
Search Console clicks against your own signup count. Ten minutes. I'll wait —
without it the calculator doesn't run.
```

> **Marek:** ok fine. Pulled GA4, organic sessions → trial signups, last 90 days: 1.4%.

```
1.4% it is — yours, measured.

Target: how much new revenue per month? Starting assumption: €5,000.
```

> **Marek:** 12000.

---

## SEO ROI — estimate

**Your inputs**

| Input | Value | Source |
|-------|-------|--------|
| Mode | `goal` | yours |
| Average customer value | €600 | `saas` preset default, accepted unedited — a round placeholder, not research |
| Conversion rate | 1.4% | yours — GA4, organic → trial, 90d |
| Revenue goal | €12,000/month | yours |

**The math**

```
customers = goal / value        → 12000 / 600      = 20 customers/month
visitors  = customers / 0.014   → 20 / 0.014       = 1428.5714…  → ~1,400 visitors/month
annual    = goal * 12           → 12000 * 12       = 144000      → ~€140,000/year
```

**Result: ~1,400 visitors/month** — rounded to 2 significant figures.

Look at the annual line. The raw number is €144,000; the tool prints **~€140,000**. That is
`approx()` doing its job — 2 significant figures, because an output cannot be more precise than
the inputs that made it, and one of your inputs is a preset default you didn't edit. Any tool that
hands you "€144,000/year" off these inputs is showing you precision it did not earn.

**Read this as the conditional it is:** *if* you were getting 1,400 organic visitors a month, and
*if* they converted at the 1.4% your existing traffic converts at, and *if* each was worth €600,
that would be €12,000/month. Nothing above is a forecast, and nothing above is evidence that SEO
or GEO work would get you those 1,400 visitors. This calculator has no model of your market, your
competitors, or your execution. It multiplied four numbers you typed.

**Cost comparison**

```
saving = approx(AGENCY_LOW - SEORYON_PRICE) → approx(1000 - 39) = approx(961) = €960
k      = max(1, ceil(SEORYON_PRICE / value)) → max(1, ceil(39 / 600)) = max(1, 1) = 1
```

| | €/month |
|---|---|
| SEO agency (low end) | €1,000 – €5,000 |
| SEOryon Starter | €39 |
| **Saving vs the low end** | **€960+** |

At €600 per customer, SEOryon pays for itself after **one customer** (`k = 1`).

> SEO agency pricing: €1,000–€5,000/month, per
> [Ahrefs' poll of 439 SEO service providers](https://ahrefs.com/blog/seo-pricing/) (Aug 2024) — SEO averages
> ~$2,917/mo; agencies ~$3,209/mo.

The comparison is against the **low** end, never the average — the conservative comparison is the
honest one. But that citation as the tool ships it has three problems, and I checked. See below.

---

## The citation doesn't survive its own source `CONTESTED`

Fetched [ahrefs.com/blog/seo-pricing/](https://ahrefs.com/blog/seo-pricing/) 2026-07-16T20:53:22Z,
HTTP 200, 624,108 bytes. The article is by Joshua Hardwick, updated **August 15, 2024**. What it
actually says, quoted:

```
Sidenote. We polled 439 SEO service providers for the data in this post.
```

```
Key takeaways
SEO costs $2,917 per month on average.
...
On average, agencies charge $3,209 per month, while freelancers charge $1,348.
```

1. **"439 companies" was wrong — it's 439 *SEO service providers*.** At the time of this run the
   card string at `web/app.js:174` read *"Ahrefs' survey of 439 companies"*. It is a supply-side
   poll of people **selling** SEO, not a survey of businesses **buying** it. That distinction
   matters for a card whose entire job is telling a buyer what buying costs. `VERIFIED` — the
   source says so in one line.

   **Fixed upstream on 2026-07-17**: roi.seoryon.com now reads *"poll of 439 SEO service
   providers"* in all three locales, citation and link unchanged. This finding is kept as the
   receipt — it is what the command caught, and the reason to run it.
2. **The €1,000–€5,000 range is not in the Ahrefs article.** It's a pair of hardcoded constants
   (`AGENCY_LOW = 1000`, `AGENCY_HIGH = 5000`, `web/app.js:22-23`) printed directly above an Ahrefs
   citation, which reads as if Ahrefs produced the range. Ahrefs' own framing is *"$250 to $10,000
   per month, with most businesses (63%) spending between $500 and $5,000"*. The verified numbers
   in that citation are the **$2,917 / $3,209 averages**. The range beside them is the tool's.
3. **The currency swaps silently.** The averages are USD (`$2,917`, `$3,209`); the comparison is
   EUR (`€1,000`, `€39`). The code hardcodes EUR with no conversion — a dollar figure and a euro
   figure sit in the same card being implicitly compared. At any 2026 EURUSD rate they are not the
   same unit.

None of this changes the arithmetic — `saving` is €960 whatever the range's provenance, because it
is `1000 − 39`. It changes what the €1,000 is *evidence of*: it is a conservative assumption the
tool chose, not a measured agency floor. Worth knowing before it goes in a deck.

---

> **Marek:** Right. Second thing — everyone's telling me we're invisible in ChatGPT and it's
> costing us. Can you put a number on that?

```
I can put a number on your assumption. I can't put a number on the thing itself,
and neither can anyone charging you for it. Let's do it and you'll see exactly
where the number comes from.

Monthly searches for the terms you'd want to be in?
```

> **Marek:** 6,400/mo across our tracked keyword set (Ahrefs, our own list).

```
Yours, from a paid tool — good, that's the one number here with a real source.

Capturable share — what % of those searches could realistically end up as your
visit or mention?
```

> **Marek:** That's what I'm asking you. What do people get?

```
No. This is the same refusal as the conversion rate, and it's the more important
one, because this output looks like a measurement and isn't.

Nobody — free or paid, including this command and including SEOryon — can tell
you your real share of AI search. GEO has no consensus definition or accepted
measurement methodology as of 2026, and nobody selling you a number can show you
their control group. Any vendor quoting your "AI visibility share" is quoting a
number from a methodology they won't publish.

If you want to run it anyway, the share has to be your guess, and the output is
arithmetic on your guess. That's a legitimate thing to do — sensitivity analysis
is real work. It is not a measurement, and I'll stamp that above the result.
```

> **Marek:** Fine. It's a guess: 10%. Conversion 1.4% like before, value 600.

---

## Cost of AI invisibility — estimate

> ⚠️ **This is a what-if on *your* assumption.** Nobody — free or paid, including this command and
> including SEOryon — can tell you your real share of AI search: GEO has no consensus definition
> or accepted measurement methodology as of 2026, and nobody selling you a number can show you
> their control group. You did not measure the 10%. **This is arithmetic on a guess**, and the
> result below inherits every bit of that uncertainty.

**Your inputs**

| Input | Value | Source |
|-------|-------|--------|
| Monthly searches | 6,400 | yours — Ahrefs, own tracked keyword set |
| Capturable share | 10% | **yours — an explicit guess, not measured, not measurable** |
| Conversion rate | 1.4% | yours — GA4, organic → trial, 90d |
| Average customer value | €600 | `saas` preset default, accepted unedited |

**The math**

```
missedCustomers = monthlySearches * (capturableSharePct / 100) * (conversionPct / 100)
                → 6400 * 0.10 * 0.014   = 8.96          → 9 customers/month
lostRevenue     = missedCustomers * avgValue
                → 8.96 * 600            = 5375.999…     → €5,376/month
```

**Result: 9 missed customers/month · €5,376/month.**

That €5,376 is rendered by the formatting contract (currency, 0 decimals) exactly as
`seoryon.com/tools` renders it. Do not let those four digits fool you: in prose this kit prints it
as **~€5,400** — `approx(5376) = 5400` — because two of the four inputs are a guess and an unedited
default. The tile is precise; the number is not.

Your follow-up, since you asked for the annual figure: `5376 * 12 = 64511.99…`, and
`approx(64512) = 65000` → **~€65,000/year**. Twelve times a guess is still a guess, now with a
bigger number attached to it. If your 10% is really 3%, the same arithmetic gives ~€1,600/month
(`6400 * 0.03 * 0.014 * 600 = 1612.8`) — that's a 3.3× swing on the one input nobody can measure.
The honest use of this calculator is the range, not the point estimate.

**The conditional, plainly:** *if* 10% of those 6,400 searches were capturable, and *if* they
converted like your current organic traffic, that would be worth ~€5,400/month. This is not
evidence that you are losing €5,376/month. It is not evidence that AI search is costing you
anything. And it is emphatically not evidence that GEO work would recover it — this command has no
data on whether any optimisation causes any outcome.

---

## What this cannot know

- **Your actual traffic, conversion rate, or revenue.** No analytics access, no API keys, no
  Search Console. Every input above is a number you typed or a default you didn't edit. The 1.4%
  and the 6,400 are yours; I verified neither.
- **Whether you will achieve any of this.** Both results are conditionals, not forecasts. No model
  of your market, competition, content, or execution — and no evidence that SEO or GEO work causes
  any of these outcomes.
- **Attribution.** Even if €12,000/month arrives, this cannot tell you search caused it.
- **Your real AI-search share.** The 10% is your guess and it drives the entire second result.
  Nobody can measure it, free or paid, and the €5,376 is only ever as good as that 10%.
- **Whether €600 fits you.** It's a round, conservative placeholder from a 14-entry preset table,
  not research. You accepted it unedited, so the SEO ROI estimate is partly about a business that
  isn't precisely yours. Your stated €588 annual plan is close enough that it barely moves the
  output — `12000/588 = 20.4` customers, `approx` → 20, same answer — but that's luck, not rigour.
- **What an agency would actually charge you.** €1,000–€5,000 is a hardcoded constant, and the
  survey behind the citation polled sellers, not buyers.

SEOryon is €39/month against the €1,000 low end you just compared against — a constant this report
just told you is the tool's assumption rather than Ahrefs' finding.

---

Instant web versions of these checks: [score.seoryon.com](https://score.seoryon.com) · [cite.seoryon.com](https://cite.seoryon.com) · [roi.seoryon.com](https://roi.seoryon.com)
Audit pages as you browse with the free [Inspect Chrome extension](https://chromewebstore.google.com/detail/inspect-%E2%80%94-seo-geo-on-page/pkkjcnpdpflbgcpeaeggibkhhkkddoik)
Run all of this continuously + get the articles written: [app.seoryon.com](https://app.seoryon.com) (3-day free trial)
