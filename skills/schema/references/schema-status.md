# Schema type status — ACTIVE / NO RICH RESULTS / DEPRECATED

**TL;DR:** FAQ rich results ended for **all** sites on **2026-05-07** — the 2023 gov/health carve-out
is gone. HowTo has been dead since **2023-09-14**. Both are still *valid Schema.org*; both produce
*zero Google surface*. Schema.org and Google are different authorities — a type can be perfectly
valid and completely useless for rich results at the same time. Never emit anything from the
DEPRECATED list.

Primary source for every date below: [Google Search Central changelog](https://developers.google.com/search/updates)
and the [search gallery](https://developers.google.com/search/docs/appearance/structured-data/search-gallery).

---

## ACTIVE — produces a Google rich result today (recommend freely when content justifies)

Per the search gallery, July 2026 — 24 types:

Article · Breadcrumb · Carousel · Course List · Discussion Forum · Education Q&A · Employer Aggregate
Rating · Event · Image Metadata · Job Posting · Local Business · Math Solver · Movie · Organization ·
Product · Profile Page · Q&A (`QAPage`) · Recipe · Review Snippet · Software App · Speakable ·
Subscription/Paywalled Content · Vacation Rental · Video

**No FAQ. No HowTo.**

Notes that matter:
- **`QAPage`** is the live replacement for genuine user-submitted Q&A pages (one question, multiple
  answers). It is *not* a drop-in for marketing FAQ sections — those are `FAQPage` content and belong
  in the list below.
- **`Organization`** goes on the home page **or a single about page — not every page**. Google:
  "your home page, or a single page that describes your organization."
  [doc](https://developers.google.com/search/docs/appearance/structured-data/organization)
- **`Article` / `NewsArticle` / `BlogPosting` have NO required properties.** `author`, `headline`,
  `image`, `datePublished`, `dateModified` are all *recommended*. The "required" lists in circulation
  are AMP-era and stale.
  [doc](https://developers.google.com/search/docs/appearance/structured-data/article)
- ⚠️ **`Product`, `Event`, `Recipe`, `JobPosting` DO have genuinely required properties.** Do not
  generalize "nothing is required" from Article/Organization. Verify each type against its own doc.

---

## NO RICH RESULTS — valid Schema.org, zero Google SERP feature

This is the category the model gets wrong. These are **not** errors and **not** deprecated. They are
inert for rich results. Emit only when the content is **visibly on the page**, and label **Info tier**.

### `FAQPage` — killed for all sites 2026-05-07

| Date | What happened |
|------|---------------|
| Aug 2023 | Restricted to "well-known, authoritative government and health websites" |
| **2026-05-08 changelog** | "This feature will no longer appear in Google Search starting May 7, 2026" — the gov/health carve-out removed too |
| **2026-06-12** | "Removed the FAQ rich result feature documentation. The FAQ rich result feature is no longer shown in Google Search results." |
| Jun 2026 | FAQ search-appearance filter, rich result report, and Rich Results Test support removed. Search Console API callers had until Aug 2026. |

**Rule:** generate `FAQPage` **only** when FAQ content is visibly rendered on the page. Label it
*Info: no SERP feature, retained for entity resolution.* Never justify it with "rich results". For
genuine Q&A pages use `QAPage`.

Do **not** claim it helps AI citations — that is CONTESTED and the evidence points to ~zero
([Ahrefs, n=1,885 vs 4,000 controls](https://ahrefs.com/blog/schema-ai-citations/)).

### `Dataset` — ambiguous, verify before asserting

The 2025-11-05 changelog says Dataset was removed from Search results; Dataset still powers **Dataset
Search**, a separate product. The search gallery appeared to still list it. **Unresolved
discrepancy — do not assert rich-result eligibility for Dataset without re-checking the live doc.**

---

## DEPRECATED — never recommend, never generate

| Type | Killed | Note |
|------|--------|------|
| **HowTo** | **2023-09-14** | "No longer shown in search results, on both desktop and mobile devices." Docs removed. Never recommend. |
| Home Activity | Jun 2024 | Docs removed |
| Special Announcement | Apr 2025 (effective 2025-07-31); docs removed 2025-09-09 | |
| Book Actions | 2025-06-12 | Deprecation banner |
| Course Info | 2025-06-12; docs removed 2025-09-09 | `Course List` is still ACTIVE — different type |
| Estimated Salary | 2025-06-12; docs removed 2025-09-09 | |
| **ClaimReview** | 2025-06-12 | |
| Learning Video | 2025-06-12; docs removed 2025-09-09 | |
| Vehicle Listing | 2025-06-12; docs removed 2025-09-09; removed from Search 2025-11-05 | |
| Practice Problem | 2025-11-05 | Deprecation notice |

Also: reporting for deprecated types was removed from Search Console / Rich Results Test around
**Jan 2026** (secondary sources — **medium confidence**, verify before citing).

Most recent additive change: **2026-07-07**, `category` added to Merchant listing.

---

## Framing to keep

John Mueller's framing is the accurate one: **"Google is not killing schema."** Types come and go;
the mechanism is fine. What changes is *which* types buy you a SERP feature. Report the type status,
not a narrative about schema's decline.

Do not blend the next claim into Mueller's: the Google Search team said (Apr 2025) that structured
data "gives an advantage" **in search results**. That is a vendor statement, it is about Search and
not AI, and it sits in tension with Google's own AI-features doc below. Attribute it separately or
leave it out.

## What this list does NOT tell you

- **Whether Google awards you a rich result.** ACTIVE means *eligible*. Google still decides.
- **Whether a type helps AI citations.** No type does, demonstrably. Google's AI-features doc:
  "There's also no special schema.org structured data that you need to add."
  [doc](https://developers.google.com/search/docs/appearance/ai-features)
- **Schema.org validity.** Every type here is valid Schema.org, including the dead ones. This list
  is about Google surfaces only.

## When this guidance changes

Google's rich-result deprecations land in the
[Search Central changelog](https://developers.google.com/search/updates) and the
[search gallery](https://developers.google.com/search/docs/appearance/structured-data/search-gallery)
— the gallery is the fastest ground truth: if a type is not listed there, it produces no rich result,
regardless of what any blog says.

Re-verify this file when:
- A type in ACTIVE disappears from the search gallery.
- A changelog entry says "removed the ... documentation" or "no longer appear in Google Search".
- The `Dataset` discrepancy above resolves either way.
- Any AI vendor (OpenAI, Anthropic, Perplexity) makes a **public, primary** statement about schema —
  that would move the CONTESTED tier for the first time.

Re-verify by fetching the gallery and changelog directly. Do not accept an SEO blog as evidence that
a type is alive or dead — SEO is the web's most contaminated corpus, and the FAQ/HowTo advice still
circulating years after both died is the proof.

**Last verified: 2026-07-16**
