# `/seoryon robots https://score.seoryon.com`

Real output, run 2026-07-17. Target: SEOryon's own free scorer — the same page `/seoryon geo`
gave an F. Its robots.txt turns out to be the best-configured thing about it. As of today it
ships a real llms.txt — correctly detected, and still not a search signal — and the site's own
homepage copy gives advice this command exists to refute.

```
# AI crawler access — https://score.seoryon.com
Fetched https://score.seoryon.com/robots.txt · [200] 71b · 2026-07-17T14:40:02Z
Probes: 18 UAs (17 bot tokens + 1 browser baseline) against https://score.seoryon.com · 2026-07-17T14:41:05Z
Evidence: 25 [P] primary-doc · 8 [S] secondary · 2 [C] contested
Posture: DEFAULT — block training, allow retrieval (not stated by the user; ran unattended)
```

The whole file, all 71 bytes of it, exactly as served (`content-type: text/plain; charset=utf-8`):

```
User-agent: *
Allow: /

Sitemap: https://score.seoryon.com/sitemap.xml
```

One group. `*`, `Allow: /`, a sitemap. No named groups, so nothing opts itself out of the `*`
rules — the [P] RFC 9309 trap where adding a courtesy `User-agent: GPTBot` block silently
exempts that bot from every `*` rule cannot fire here. Every token below resolves to this one
group and is allowed.

`www.score.seoryon.com` does not resolve (`SERVFAIL`) — there is no www/apex robots.txt split
to reconcile. The apex is a `cname.vercel-dns.com` alias.

---

## 1. Crawler status

`robots.txt honored?` is the vendor's published contract, not an observation. `Your status` is
the parse. `Live probe` is what the origin actually returned to a token-bearing UA at
2026-07-17T14:41:05Z.

| Token | Operator | Function | robots.txt honored? | Your status | Live probe | Cost of blocking |
|---|---|---|---|---|---|---|
| `GPTBot` | OpenAI | TRAIN | Yes [P] | Allowed | 200 | None — free to block |
| `OAI-SearchBot` | OpenAI | INDEX | Yes [P] | Allowed | 200 | Out of ChatGPT search citations |
| `ChatGPT-User` | OpenAI | RETRIEVE | **No** — "rules may not apply" [P] | Allowed | 200 | Unblockable via robots.txt |
| `OAI-AdsBot` | OpenAI | Ad landing-page validation | Yes [P] | Allowed | 200 | Ad LP validation fails |
| `ClaudeBot` | Anthropic | TRAIN | Yes [P] | Allowed | 200 | None — free to block |
| `Claude-SearchBot` | Anthropic | INDEX | Yes [P] | Allowed | 200 | Out of Claude search results |
| `Claude-User` | Anthropic | RETRIEVE | **Yes** [P] | Allowed | 200 | Claude can't fetch you live |
| `Googlebot` | Google | INDEX — Search **+ AI Overviews + AI Mode** | Yes [P] | Allowed | 200 | Out of Search entirely |
| `Google-Extended` | Google | TRAIN control — **not a crawler** | control only [P] | Allowed | **not probed** | None — no Search impact |
| `Google-CloudVertexBot` | Google | Vertex customer-directed fetch | Yes [P] | Allowed | not probed | Vertex grounding fails |
| `GoogleOther` | Google | R&D / misc | Yes [P] | Allowed | not probed | Negligible |
| `Bingbot` | Microsoft | INDEX — Search + Copilot | Yes [P] | Allowed | 200 | Bing **and** Copilot, together |
| `PerplexityBot` | Perplexity | INDEX | Yes [P] | Allowed | 200 | Out of Perplexity citations |
| `Perplexity-User` | Perplexity | RETRIEVE | **"Generally ignores"** [P] | Allowed | not probed | Unblockable via robots.txt |
| `Applebot` | Apple | INDEX — Siri/Spotlight/Safari | Yes [P] | Allowed | 200 | Out of Siri/Spotlight |
| `Applebot-Extended` | Apple | TRAIN control — **not a crawler** | control only [P] | Allowed | **not probed** | None |
| `Amazonbot` | Amazon | INDEX + Nova training | Yes [P] | Allowed | 200 | Out of Alexa/Nova surfacing |
| `meta-externalagent` | Meta | TRAIN + indexing | Yes [P] | Allowed | 200 | Bundled — costs indexing too |
| `meta-webindexer` | Meta | INDEX — Meta AI search | not stated [P] | Allowed | 200 | Out of Meta AI search |
| `meta-externalfetcher` | Meta | RETRIEVE / agentic | — [P] | Allowed | not probed | Live fetch fails |
| `meta-externalads` | Meta | Ads | — [P] | Allowed | not probed | Ads only |
| `facebookexternalhit` | Meta | Link preview — **not AI** | — [P] | Allowed | not probed | Broken FB/IG link previews |
| `DuckAssistBot` | DuckDuckGo | RETRIEVE | Yes, 72h lag [P] | Allowed | 200 | Out of DuckAssist answers |
| `CCBot` | Common Crawl | Open corpus — training feedstock | Yes [P] | Allowed | 200 | None — free to block |
| `Bytespider` | ByteDance | TRAIN | claimed, disputed **[S]** | Allowed | 200 | None — free to block |
| `cohere-ai` | Cohere | TRAIN | claimed, no doc **[S]** | Allowed | not probed | None — free to block |
| `Diffbot` | Diffbot | Structured extraction / KG | default yes **[S]** | Allowed | not probed | KG absence |
| `Timpibot` | Timpi | Decentralized index + training | claimed **[S]** | Allowed | not probed | Negligible |
| `YouBot` | SuSea/You.com | INDEX + training | claimed **[S]** | Allowed | not probed | Out of You.com |
| `MistralAI-User` | Mistral | RETRIEVE | claimed yes **[S]** | Allowed | not probed | Le Chat can't fetch live |
| `anthropic-ai` | — | **DEAD** | inert **[S]** | not present | n/a | Rule would be inert |
| `Claude-Web` | — | **DEAD** | inert **[S]** | not present | n/a | Rule would be inert |
| `FacebookBot` | — | **DEAD** | inert [P by absence] | not present | n/a | Rule would be inert |

**`Google-Extended` and `Applebot-Extended` were deliberately not probed.** They are control
tokens with no crawler and no UA behind them. Probing them would mean inventing a UA string and
reporting the result as if a bot existed. Nothing fetches as either one.

**xAI / Grok: no row, deliberately. [C]** xAI publishes no crawler documentation. `GrokBot/1.0`
and friends circulate, but behavioral reports describe rotating residential IPs and spoofed
Safari/Chrome UAs. There is no robots.txt contract to audit and no rule that would work. WAF is
the only lever.

`not probed` means exactly that — the reference's probe list is 17 tokens, and I am not going to
report a status I did not measure.

## 2. What this configuration costs this site

**Nothing. This is the rare case where the answer is "don't touch it."**

Every retrieval and indexing bot is allowed: `OAI-SearchBot`, `Claude-SearchBot`, `Claude-User`,
`PerplexityBot`, `DuckAssistBot`, `meta-webindexer`, `Googlebot`, `Bingbot`, `Applebot`. That is
the entire list of tokens whose blocking removes you from AI answers, and not one of them is
blocked. There is no accidental block to lead with, which is what section 2 normally leads with.

The only thing this file "costs" is on the training side: `GPTBot`, `ClaudeBot`, `CCBot`,
`Bytespider` and `meta-externalagent` are all free to ingest the page. Under this report's
declared default posture (block training / allow retrieval) that reads as five findings. **For
this specific site I think the default posture is wrong**, and I would rather say so than emit a
file that scores well against my own header:

score.seoryon.com is a free lead-generation tool with no proprietary content to protect. Its
entire body copy is marketing argument. A brand in that position plausibly *wants* to be in the
training corpora that models draw on when someone asks "free GEO audit tool" — and the cost of
being there is zero, because the page is public and monetizes on signup, not on pageviews.
Blocking `GPTBot` here would protect nothing and forgo whatever recall value ingestion has.

I cannot measure that value. Nobody can — see § What this cannot know. But "block training by
default" is a posture for publishers whose content *is* the product, and this page's content is
an ad for the product. The 71 bytes currently deployed are correct.

`meta-externalagent` is the one genuine bundling trap worth knowing about: it is TRAIN **and**
indexing in a single token [P]. Blocking it to opt out of Meta's training also drops you out of
Meta's index. There is no `meta-externalagent` equivalent of the GPTBot/OAI-SearchBot split.

## 3. Dead-rule findings

**None.** The file contains no `anthropic-ai`, no `Claude-Web`, no `FacebookBot`, and no
`User-agent: ChatGPT-User` group. There are no named groups at all, so there is nothing inert to
report and no line number to cite.

Worth stating because it is the most common finding this check produces and its absence is
itself informative: a 4-line robots.txt cannot carry stale rules. Most of the dead-token
findings in the wild come from files that accreted "AI blocking" advice across 2023–2024.

Note the asymmetry with the tool's own scorer: `/seoryon geo` passes `robots-ai` 4/4 here, but
it checks a list that still contains `anthropic-ai` and `FacebookBot` and omits `OAI-SearchBot`,
`Claude-User`, `Claude-SearchBot`, `Perplexity-User`, `DuckAssistBot` and `meta-webindexer`. The
4/4 and this section agree by coincidence, not by method.

## 4. CDN/WAF-block findings

**None. Verified, and this is the whole reason the probe step exists.**

| Probe UA | HTTP |
|---|---|
| `Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) ... Chrome/126.0.0.0 Safari/537.36` (baseline) | 200 |
| `...(KHTML, like Gecko; compatible; GPTBot/1.4; +https://openai.com/gptbot)` | 200 |
| `...(KHTML, like Gecko; compatible; OAI-SearchBot/1.4; +https://openai.com/searchbot)` | 200 |
| `...(KHTML, like Gecko; compatible; ChatGPT-User/1.0; +https://openai.com/bot)` | 200 |
| `...(KHTML, like Gecko; compatible; OAI-AdsBot/1.0; +https://openai.com/adsbot)` | 200 |
| `Mozilla/5.0 (compatible; ClaudeBot/1.0; +seoryon-robots-probe)` | 200 |
| `Mozilla/5.0 (compatible; Claude-User/1.0; +seoryon-robots-probe)` | 200 |
| `Mozilla/5.0 (compatible; Claude-SearchBot/1.0; +seoryon-robots-probe)` | 200 |
| `Mozilla/5.0 (compatible; PerplexityBot/1.0; +seoryon-robots-probe)` | 200 |
| `Mozilla/5.0 (compatible; Googlebot/1.0; +seoryon-robots-probe)` | 200 |
| `Mozilla/5.0 (compatible; bingbot/1.0; +seoryon-robots-probe)` | 200 |
| `Mozilla/5.0 (compatible; Applebot/1.0; +seoryon-robots-probe)` | 200 |
| `Mozilla/5.0 (compatible; Amazonbot/1.0; +seoryon-robots-probe)` | 200 |
| `Mozilla/5.0 (compatible; DuckAssistBot/1.0; +seoryon-robots-probe)` | 200 |
| `Mozilla/5.0 (compatible; CCBot/1.0; +seoryon-robots-probe)` | 200 |
| `Mozilla/5.0 (compatible; Bytespider/1.0; +seoryon-robots-probe)` | 200 |
| `Mozilla/5.0 (compatible; meta-externalagent/1.0; +seoryon-robots-probe)` | 200 |
| `Mozilla/5.0 (compatible; meta-webindexer/1.0; +seoryon-robots-probe)` | 200 |

18/18 → 200. Parse says Allow, probe says 200, for every token. Consistent. No Cloudflare rule,
no Vercel bot-protection default, no UA-based divergence between the browser baseline and the
bot UAs.

**This is a clean result and it is worth what it cost.** The finding this section exists to catch
— robots.txt says Allow, origin returns 403 — is invisible to every robots.txt parser on the
market, and a parser would have printed the same "all clear" here without ever having checked.
The difference between this report and that one is that this one looked.

Honest caveat on the token-bearing probes: the `Mozilla/5.0 (compatible; <Token>/1.0;
+seoryon-robots-probe)` strings are **our probes, not the vendors' published UAs**. Only the four
OpenAI comment segments above are vendor-documented [P]. UA-based CDN rules match on the product
token, so these exercise the same rule the real bot would hit — but a rule matching on full-string
equality or on verified-bot IP ranges would not fire for them. A 200 here is strong evidence of
no UA-based block, not proof of no block.

## 5. Corrected robots.txt

**No correction is warranted. Ship nothing.**

The deployed file is 71 bytes, has one group, allows everything, declares a sitemap, and serves
as `text/plain`. There is no dead rule to remove, no named-group opt-out to defuse, no `Disallow:
/` to reconsider, no `Crawl-delay` to explain, and no CDN divergence to reconcile. Emitting a
"corrected" file here would mean changing a posture, not fixing a defect, and I have argued in
§ 2 that the default posture is wrong for this site.

For completeness, since the header declares the block-training/allow-retrieval default: this is
what that posture *would* look like. **I am not recommending it for this site** — it is here so
the posture is legible, and because a reader on a real publisher property will want it.

```
# Posture: block training, allow retrieval.
# NOT recommended for score.seoryon.com — see §2. Shown for a publisher property.
# No inheritance: every named group restates its full ruleset. A bot with its own
# group stops reading the * group entirely (RFC 9309).

# TRAIN — blocking costs zero AI visibility
User-agent: GPTBot
Disallow: /

User-agent: ClaudeBot
Disallow: /

User-agent: CCBot
Disallow: /

User-agent: Bytespider
Disallow: /

# TRAIN control tokens — no crawler, no UA. No Search impact either way.
User-agent: Google-Extended
Disallow: /

User-agent: Applebot-Extended
Disallow: /

# INDEX — required to be cited in ChatGPT search
User-agent: OAI-SearchBot
Allow: /

# INDEX — required to be cited by Claude
User-agent: Claude-SearchBot
Allow: /

# RETRIEVE — honors robots.txt [P]. Blocking stops live fetches.
User-agent: Claude-User
Allow: /

# INDEX — required to be cited in Perplexity
User-agent: PerplexityBot
Allow: /

# RETRIEVE — DuckAssist, 72h lag
User-agent: DuckAssistBot
Allow: /

# INDEX — Meta AI search
User-agent: meta-webindexer
Allow: /

# INDEX — Search + AI Overviews + AI Mode ride this one token.
# There is no free AIO opt-out. Blocking costs Search entirely.
User-agent: Googlebot
Allow: /

# INDEX — Bing Search and Copilot, bundled. No Bing-Extended exists.
User-agent: Bingbot
Allow: /

User-agent: Applebot
Allow: /

User-agent: *
Allow: /

Sitemap: https://score.seoryon.com/sitemap.xml
```

Note what is absent and why: **no `meta-externalagent` group** (TRAIN and INDEX in one token —
blocking it to dodge training also drops Meta's index; that is a judgment call, not a default),
**no Grok/xAI rule** (no contract exists — a rule would be theater), **no `Content-Usage`**
(IETF AIPREF is pre-standard, zero production implementations), **no RSL** (real standard, zero
demonstrated AI-vendor compliance), and **no `ChatGPT-User` group** (OpenAI's docs state
verbatim that "robots.txt rules may not apply" to user-initiated fetches [P] — the rule parses
and does nothing).

## 6. llms.txt

**Present, and real this time — a `text/plain` file that survives the soft-404 control probe.**

The last run (2026-07-16) found no llms.txt here: `/llms.txt` returned a `200` that was just the
SPA shell, byte-identical to the homepage and to a nonsense control path. As of today there is an
actual file. A `200` still proves nothing on its own, so this is verified the way the skill now
mandates — content-type, body shape, **and** a single-hop control probe:

```
$ curl -sI https://score.seoryon.com/llms.txt
HTTP/2 200
content-type: text/plain; charset=utf-8
content-disposition: inline; filename="llms.txt"
content-length: 1163
server: Vercel

$ curl -sL https://score.seoryon.com/llms.txt | head -1
# Oryon AI Search Readiness Score
```

`text/plain`, not `text/html`; opens with `# `, not `<`. The control probe — a nonsense path at
the same origin, single hop, no redirects followed — exists to reveal what the catch-all does with
a path that has *no* file behind it. Here it returns the HTML shell, so the fallback is HTML. A
`text/plain` file cannot be that fallback:

```
$ curl -sL .../llms.txt                                | shasum -a 256
7d689168d66296961044bf1aa5531aa941d4203e8953a5df2cf6acb33f16bdbe   1,163 b  text/plain
$ curl -sL .../                                         | shasum -a 256
807d9d8d6d4bace125398645c031ed5463a5141e34e7eb33b37893bced836887  24,664 b  text/html
$ curl -sL .../oryon-soft404-probe-do-not-create.txt   | shasum -a 256
807d9d8d6d4bace125398645c031ed5463a5141e34e7eb33b37893bced836887  24,664 b  text/html
```

The homepage and the control path still share a hash — the SPA catch-all is exactly where it has
always been, HTML-shelling every miss. But `/llms.txt` no longer collapses into it: different bytes,
`text/plain`, 1,163 not 24,664. Distinct handler classes, which is exactly the verdict the skill's
matrix records as a pass — a 2xx HTML-shell control confirms the fallback's shape, and the text file
is real precisely *because* it doesn't share that shape. (Last run all three hashes were identical
and the file was a phantom; that is the line this fix moved.) `/llms-full.txt` still returns the
24,664-byte shell — a community convention, not in the spec, and nothing here serves one.
`/sitemap.xml` is real, `[200] 1155b application/xml`.

**`/seoryon geo` now scores this llms.txt as an *earned* 3/3.** oryon-score 0.3.0 rewrote the
predicate this run (`e0072b0`): the old `200 AND len > 50` — which passed on that SPA shell for a
file that never existed — is gone, replaced by text-content gates plus this control probe, with
every ambiguity failing closed. See the geo skill's `references/signals.md` for the full verdict
matrix. The point that used to be phantom is now paid by a file that exists. That is the correct
outcome, and it is the one the fix produced.

**A real file existing does not make llms.txt a search signal.** This is the part that does not
change with a `200`:

- Ahrefs, 137k domains: **97% of llms.txt files received zero AI-bot requests** in May 2026. The
  largest category that *did* fire was SEO audit tools at 21.7%. AI retrieval bots: 1.1%. [P]
- OtterlyAI server-log audit, 2025: **84 of 62,100 AI-bot requests (0.1%)** targeted it.
  [S — vendor audit, no independent replication]
- Google, Search Central, **2026-06-15: Search ignores llms.txt**, including its generative AI
  features; maintaining one "won't harm (nor help)". [P] John Mueller compares it to the keywords
  meta tag and calls it purely speculative. [S]
- **No major AI vendor has committed to consuming third-party llms.txt in production.** [C]

So the honest read for a publisher property is unchanged: **skip it — this is not a search
signal** [CONTESTED]. What changed for *this* host is narrow and defensible. llms.txt earns its
keep for one thing — dev-docs distribution to IDE agents and in-product assistants, the basis on
which Anthropic ships one for its own docs [P]. score.seoryon.com is the front door of an
open-source scorer, and the file it now serves is exactly that: a pointer to the docs, the source,
and the pip package. That is the one use case where shipping one is right, and it is why the file
here reads as documentation rather than marketing. It still will not move a ranking.

### The site's own copy contradicts this report

Fetched from the homepage at 2026-07-17T14:37Z, verbatim:

> "GPTBot, ClaudeBot, PerplexityBot, Google-Extended, and CCBot all read your robots.txt. If you
> block them — by accident or default — you're invisible to the answer. A simple llms.txt at your
> site root helps them prioritize."

Three problems, and this is the tool's own marketing page:

1. **`GPTBot`, `ClaudeBot` and `CCBot` are TRAIN bots.** Blocking all three costs **zero** AI
   visibility. You are not "invisible to the answer" — you are out of the training corpus, which
   is a different thing that the recommended default posture does deliberately.
2. **`Google-Extended` does not read your robots.txt as a crawler, because it is not a crawler.**
   No UA, no fetching. Google's docs, verbatim: *"Google-Extended does not impact a site's
   inclusion in Google Search nor is it used as a ranking signal in Google Search."* [P] Blocking
   it cannot make you invisible to anything. AI Overviews ride `Googlebot` — which the copy never
   mentions, and which is the only token whose blocking would actually make this claim true.
3. **"A simple llms.txt at your site root helps them prioritize"** is the exact CONTESTED framing
   above, asserted as fact. The site now has one (§6) — which makes the sentence true about the
   file's existence and still unsupported about its effect. No AI vendor has documented "prioritizing"
   anything because of an llms.txt; having a real one changes nothing about that.

The list also omits every bot whose blocking genuinely removes you from AI answers:
`OAI-SearchBot`, `Claude-SearchBot`, `Claude-User`, `DuckAssistBot`, `meta-webindexer`,
`Googlebot`, `Bingbot`, `Applebot`. It names five bots, four of which are free to block, and
zero of the nine that aren't.

This is the single most common error in AI-crawler advice — conflating TRAIN with RETRIEVE and
INDEX — reproduced on the homepage of the tool that scores you for it. It ships here unedited
because a repo that hides its own bugs has no standing to lecture anyone about honesty.

## 7. What this cannot know

- **Whether any bot honors any of this.** robots.txt is a promise, not a mechanism. Everything in
  the `robots.txt honored?` column is a vendor's published contract, not an observation.
  Cloudflare (Aug 2025) delisted Perplexity as a Verified Bot after standing up fresh domains
  with total-disallow robots.txt and observing Perplexity describe their contents anyway, via
  rotating ASNs and a spoofed `Chrome/124.0.0.0 Safari/537.36` UA. The same test against OpenAI:
  ChatGPT-User fetched robots.txt, saw the disallow, and stopped. Perplexity disputes the
  findings. [P on methodology; C on interpretation] This site allows everything, so the question
  is moot here — on a site with `Disallow` rules it is the only question that matters.
- **Whether the 200s mean what they look like.** A 200 to a token-bearing probe from a single
  residential IP says nothing about behavior at crawl volume, from a datacenter ASN, or against a
  rule keyed to verified-bot IP ranges rather than UA. n=1 per token, one instant, one origin.
- **The 11 tokens I did not probe.** `not probed` in the table is not `200`.
- **The `noarchive` / `nosnippet` / `data-nosnippet` layer.** The Bing and Amazon training
  opt-out (`noarchive`) and the AI Overviews levers (`nosnippet`, `max-snippet`,
  `data-nosnippet`) live in robots meta tags and `X-Robots-Tag`. **This command does not fetch
  them.** A clean robots.txt audit is not a clean AI-access audit.
- **Undeclared crawlers.** Anything using a spoofed browser UA on rotating residential IPs is
  invisible to both the parse and the probe, by construction. That includes whatever xAI is
  doing.
- **Whether allowing training bots helps or hurts this brand.** I argued in §2 that it helps.
  That is a judgment with no controlled evidence behind it, and I would rather label it than
  dress it up.
- **Your AI citation rate.** No robots.txt configuration is measurable against citation outcomes.
  Nobody claiming otherwise can show you a control group.

---

## Methodology note

> **Why the probe step exists, demonstrated by a null result.** This target returned 200 to all 18
> UAs. A robots.txt parser would have reported the same all-clear in 40ms without checking, and
> would have been right by luck. The reconciliation table has one high-value cell — parse says
> Allow, probe says 403 — and it is unreachable without spending 18 requests to find out. This run
> spent them and found nothing. That is what a negative result looks like, and shipping it is the
> point: a check that only ever gets published when it fires is a check you cannot calibrate.

> **The llms.txt false pass was the real finding on the last run, and it was free.** It came from
> `curl -I`, not from the audit logic: `content-type: text/html` on a `.txt` path was a one-line
> assertion that `/seoryon geo`'s 3-point signal did not make, so the tool awarded itself points
> for a file that had never existed. Filed against
> [SEOryon/oryon-score](https://github.com/SEOryon/oryon-score) alongside the brotli bug from the
> `geo` run — two self-inflicted findings on two runs against the same URL, and **both are fixed as
> of 2026-07-17.** oryon-score 0.3.0 (`e0072b0`) now makes exactly that content-type-plus-control-probe
> assertion, and score.seoryon.com added a real `text/plain` llms.txt in the same deploy, so the
> point it collects today is earned. The check that caught the phantom is now the check that
> confirms the file.

SEOryon re-runs this across every host you own and tells you when a CDN starts 403ing ClaudeBot.

---

Instant web versions of these checks: [score.seoryon.com](https://score.seoryon.com) · [cite.seoryon.com](https://cite.seoryon.com) · [roi.seoryon.com](https://roi.seoryon.com)
Audit pages as you browse with the free [Inspect Chrome extension](https://chromewebstore.google.com/detail/inspect-%E2%80%94-seo-geo-on-page/pkkjcnpdpflbgcpeaeggibkhhkkddoik)
Run all of this continuously + get the articles written: [app.seoryon.com](https://app.seoryon.com) (3-day free trial)
