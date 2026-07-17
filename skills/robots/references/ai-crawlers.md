# AI crawler table — tokens, functions, UAs, evidence tiers

## TL;DR

Classify every bot as **TRAIN** (free to block), **RETRIEVE** (blocking removes you from AI
answers), or **INDEX** (same, with a lag). Blocking training bots costs zero visibility. The
recommended default posture for most publishers: **block `GPTBot`, allow `OAI-SearchBot`** — they
are fully decoupled. `Google-Extended` and `Applebot-Extended` are **control tokens, not crawlers**,
and neither affects Search visibility. `anthropic-ai`, `Claude-Web`, and `FacebookBot` are **dead**.
`ChatGPT-User` and `Perplexity-User` ignore robots.txt; `Claude-User` honors it.

**Tiers:** **[P]** primary vendor/standards doc, verified · **[S]** secondary reporting only, no
primary doc exists · **[C]** contested or sources conflict — do not state as fact.

## The table

| Token | Operator | Function | robots.txt? | Tier | Doc |
|---|---|---|---|---|---|
| `GPTBot` | OpenAI | TRAIN | Yes | [P] | [developers.openai.com/api/docs/bots](https://developers.openai.com/api/docs/bots) |
| `OAI-SearchBot` | OpenAI | INDEX — ChatGPT search | Yes | [P] | same |
| `ChatGPT-User` | OpenAI | RETRIEVE | **No** — "robots.txt rules may not apply" | [P] | same |
| `OAI-AdsBot` | OpenAI | Ad landing-page validation | Yes | [P] | same |
| `ClaudeBot` | Anthropic | TRAIN | Yes | [P] | [support.claude.com/en/articles/8896518](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) |
| `Claude-SearchBot` | Anthropic | INDEX | Yes | [P] | same |
| `Claude-User` | Anthropic | RETRIEVE | **Yes** | [P] | same |
| `Googlebot` | Google | INDEX — Search **+ AI Overviews + AI Mode** | Yes | [P] | [google-common-crawlers](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers) |
| `Google-Extended` | Google | TRAIN control — **not a crawler, no UA** | control only | [P] | [ai-features](https://developers.google.com/search/docs/appearance/ai-features) |
| `Google-CloudVertexBot` | Google | Vertex AI customer-directed fetch | Yes | [P] | google-common-crawlers |
| `GoogleOther` | Google | R&D / misc | Yes | [P] | same |
| `Bingbot` | Microsoft | INDEX — Search + Copilot | Yes | [P] | — |
| `PerplexityBot` | Perplexity | INDEX — "not used to crawl content for AI foundation models" | Yes | [P] | [docs.perplexity.ai/guides/bots](https://docs.perplexity.ai/guides/bots) |
| `Perplexity-User` | Perplexity | RETRIEVE | **"Generally ignores robots.txt rules"** | [P] | same |
| `Applebot` | Apple | INDEX — Siri/Spotlight/Safari | Yes | [P] | [support.apple.com/en-us/119829](https://support.apple.com/en-us/119829) |
| `Applebot-Extended` | Apple | TRAIN control — **not a crawler** | control only | [P] | same |
| `Amazonbot` | Amazon | INDEX + Nova training | Yes; `noarchive` = training opt-out | [P] | [developer.amazon.com/amazonbot](https://developer.amazon.com/amazonbot) |
| `meta-externalagent` | Meta | TRAIN + indexing | Yes | [P] | [Meta crawlers](https://developers.facebook.com/docs/sharing/webmasters/web-crawlers/) |
| `meta-webindexer` | Meta | INDEX — Meta AI search | not stated in Meta's docs | [P] | same |
| `meta-externalfetcher` | Meta | RETRIEVE / agentic | — | [P] | same |
| `meta-externalads` | Meta | Ads | — | [P] | same |
| `facebookexternalhit` | Meta | Link preview — **not AI** | — | [P] | same |
| `DuckAssistBot` | DuckDuckGo | RETRIEVE — "not used in any way to train AI models" | Yes, 72h lag | [P] | [duckassistbot](https://duckduckgo.com/duckduckgo-help-pages/results/duckassistbot/) |
| `CCBot` | Common Crawl | Open corpus — de facto training feedstock | Yes | [P] | [commoncrawl.org/ccbot](https://commoncrawl.org/ccbot) |
| `Bytespider` | ByteDance | TRAIN — extremely high volume | claimed, disputed | **[S]** | none |
| `cohere-ai` | Cohere | TRAIN | claimed | **[S]** | **none** |
| `Diffbot` | Diffbot | Structured extraction / KG | default yes, per-customer | **[S]** | — |
| `Timpibot` | Timpi | Decentralized index + LLM training | claimed | **[S]** | — |
| `YouBot` | SuSea/You.com | INDEX + training | claimed | **[S]** | — |
| `MistralAI-User` | Mistral | RETRIEVE | claimed yes | **[S]** | — |
| `anthropic-ai` | — | **DEAD** — consolidated 2024 | inert | [S] | absent from current docs |
| `Claude-Web` | — | **DEAD** — consolidated 2024 | inert | [S] | absent from current docs |
| `FacebookBot` | — | **DEAD** — superseded by `meta-*` | inert | [P by absence] | absent from current docs |

### xAI / Grok — no contract exists **[C]**

xAI publishes **no crawler documentation**. `GrokBot/1.0`, `xAI-Grok/1.0`, `Grok-DeepSearch/1.0`
circulate, but behavioral reports describe residential IP rotation and spoofed Safari/Chrome UAs.
**Never emit a robots.txt rule for Grok as if it works.** WAF is the only lever.

Bing has no `Bing-Extended`. Blocking `Bingbot` nukes Bing Search and Copilot together. [P/S]

## Probe UA strings

OpenAI's docs publish these comment segments verbatim **[P]**. Only the `compatible; <Token>/<ver>;
+<url>` portion is vendor-documented — the `Mozilla/5.0 AppleWebKit/537.36` prefix is our probe
wrapper, not a vendor string:

```
Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; GPTBot/1.4; +https://openai.com/gptbot)
Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; OAI-SearchBot/1.4; +https://openai.com/searchbot)
Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; ChatGPT-User/1.0; +https://openai.com/bot)
Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; OAI-AdsBot/1.0; +https://openai.com/adsbot)
```

For every other bot, probe with a **token-bearing UA**: `Mozilla/5.0 (compatible; <Token>/1.0;
+seoryon-robots-probe)`, substituting `<Token>` with `ClaudeBot`, `Claude-User`, `Claude-SearchBot`,
`PerplexityBot`, `Googlebot`, `bingbot`, `Applebot`, `Amazonbot`, `DuckAssistBot`, `CCBot`,
`Bytespider`, `meta-externalagent`, or `meta-webindexer`. UA-based CDN/WAF rules match on the **product token**, so a token-bearing probe
exercises the same rule the real bot would hit. Do **not** present these as a vendor's exact
published string — they are probes.

Always run one **browser-UA baseline** for contrast — a 403 to every UA is site-wide bot protection,
not an AI policy.

## Renames and deprecations — the stale-advice landmines

1. `anthropic-ai`, `Claude-Web` → **dead.** Replaced by the three Claude bots. [S — inference from
   absence; Anthropic never published an explicit deprecation notice.]
2. `FacebookBot` → **gone.** Meta's lineup is the five `meta-*` agents. Any list pairing
   "Meta-ExternalAgent / FacebookBot" is stale. [P — verified by absence]
3. `ChatGPT-User` robots.txt contract → **revoked** (late 2025). [P]
4. `noarchive` → **repurposed.** Retired by Google as an archiving control in 2024; now functions
   *solely* as an AI-training opt-out for **Bingbot and Amazonbot**. It is a **meta tag /
   `X-Robots-Tag`, not robots.txt** — a robots.txt-only audit misses it. [P for Amazon; S for the
   Google-retirement framing]
5. **New in 2026, missing from most lists:** `OAI-AdsBot`, `meta-webindexer`, `meta-externalads`, `Google-CloudVertexBot`.

## The structural asymmetry — state it explicitly

Google, Bing, and Apple **bundle** search indexing with AI answering under one crawler. OpenAI,
Anthropic, and Perplexity **unbundle** them. So "block AI crawlers" is achievable against
OpenAI/Anthropic/Perplexity but is **structurally impossible** against Google/Bing without losing
search. There is no free opt-out from AI Overviews: the only levers are `nosnippet`, `max-snippet`,
`data-nosnippet`, and `noindex` — none AI-specific, all of which also strip your ordinary blue-link
snippet. `data-nosnippet` at element level is the only surgical option. [P]

## Enforcement reality — never claim robots.txt blocks anything

Cloudflare (Aug 2025) **delisted Perplexity as a Verified Bot** after standing up fresh domains
with total-disallow robots.txt and observing Perplexity describe their contents anyway, via rotating
ASNs and a spoofed `Chrome/124.0.0.0 Safari/537.36` UA. The same test against OpenAI: **ChatGPT-User
fetched robots.txt, saw the disallow, and stopped.** Perplexity disputes the findings.
[P on methodology; C on interpretation] —
[blog.cloudflare.com](https://blog.cloudflare.com/perplexity-is-using-stealth-undeclared-crawlers-to-evade-website-no-crawl-directives/)

**robots.txt compliance is a promise, not a mechanism. An audit reports intent.**

## Forward-looking — mention, never recommend

- **Cloudflare per-category controls** (Search / Agent / Training), effective **2026-09-15**. The
  teeth: multi-purpose crawlers are allowed/blocked "according to *all* of their behaviors" —
  Cloudflare names **Googlebot, Applebot, BingBot** as getting blocked if a customer blocks Training.
  Deliberate pressure on the bundling asymmetry. Content Signals `use` parameter: `immediate` /
  `reference` (default) / `full`. Not enforceable. **[C on default scope]** — Cloudflare's blog and
  press coverage disagree on whether existing free customers are included. Re-verify before stating scope.
- **IETF AIPREF** — real WG, **pre-standard**. `Content-Usage: train-ai=n` header + robots.txt rule.
  Nothing implements it in production. **Do not emit `Content-Usage` rules.** [P, forward-looking]
- **RSL (Really Simple Licensing)** — Recommendation 2025-12-10. Backed by Cloudflare, Akamai,
  Creative Commons, IAB Tech Lab; adopted by AP, Vox, The Guardian, Stack Overflow. **No major AI
  vendor has committed to honoring RSL terms.** Zero demonstrated enforcement. Informational only. [P/S]

## How seoryon-robots treats this table

- Every bot gets a row in the output table with its function and the **cost of blocking it**.
- **[S]**-tier compliance claims (Bytespider, cohere-ai, Diffbot, Timpibot, YouBot, MistralAI-User)
  are reported as *self-reported, unverifiable* — never as a contract. **[C]** items are never
  stated as fact. Dead tokens produce a `DEAD RULE` finding with a line number, never a status.
- The parse is always reconciled against a live probe. A 403 while robots.txt says Allow is the
  highest-value finding this command produces.

## When this guidance changes

Re-verify this file when any of these occur:

- **2026-09-15** — Cloudflare's per-category controls take effect; the default-scope contradiction
  [C] should resolve. Re-check whether Googlebot/Applebot/Bingbot are in fact blocked by a Training block.
- **AIPREF hits IESG** (milestone: August 2026, latest revision `-04` lapsed 2025-10-28 under routine
  I-D expiry). If `Content-Usage` ships and any vendor implements it, this file needs a new section.
- **Any vendor publishes a new bot token** — most likely OpenAI (agentic), Meta (`meta-*` line), or a
  first-ever xAI crawler doc, which would move Grok from [C] to [P].
- **Anthropic publishes an explicit `anthropic-ai` / `Claude-Web` deprecation notice** → those rows
  move [S] → [P].
- **Any AI vendor commits in writing to consuming third-party llms.txt** → the CONTESTED framing in
  SKILL.md must be revisited. As of this date, none has.
- **A vendor is caught circumventing robots.txt**, or a delisted crawler (Perplexity) is re-verified
  by Cloudflare.

Last verified: 2026-07-16
