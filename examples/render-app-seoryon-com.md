# `/seoryon render https://app.seoryon.com`

Real output, run 2026-07-16. Target: SEOryon's own product app — a Vite/React SPA that turned out to
be blocked at the CDN *and* client-rendered, and where the honest verdict is "invisible, and that's
fine." `score.seoryon.com` is run alongside it as the passing contrast.

```
  SEOryon Render  ·  what AI crawlers actually receive
  https://app.seoryon.com
  Fetched 2026-07-16T20:47:25Z · 7 verified · 2 correlational · 2 heuristic

  Verdict: INVISIBLE  ·  0 of 93 words reach a non-rendering crawler (0.0%)
           …and it does not matter. See "The verdict is right and the alarm is wrong."
```

### What each fetcher received — `app.seoryon.com`

| Fetched as | Status | HTML bytes | Text bytes | Words |
|---|---|---|---|---|
| GPTBot/1.4 | **403** | 25 | 25 | 4 |
| Googlebot/2.1 | 200 | 1,511 | **0** | **0** |
| Chrome 126 | 200 | 1,511 | **0** | **0** |
| Human (Chrome MCP, JS executed, 2026-07-16T20:50:28Z) | 200 | — | 710 | 93 |

Googlebot and Chrome responses are **byte-identical** (`diff` clean). No UA-conditional rendering
between them — the 403 is a separate mechanism, below.

### The exact text GPTBot receives

```text
Your request was blocked.
```

25 bytes, complete. `HTTP/2 403`, `content-type: text/plain`, `server: cloudflare`, no
`cf-cache-status` header — this is Cloudflare's edge, not the app.

### The exact text Googlebot receives

```text

```

Zero bytes. Not a truncation — the entire `<body>` is:

```html
  <body>
    <div id="root"></div>
  </body>
```

The whole 1,511-byte document is `<head>`: favicons, a Fontshare preconnect, `theme-color`, a
`<title>`, a `<meta name="description">`, and two `/assets/index-*` links. Every word a human reads
is produced by `/assets/index-Dh-_HJK5.js` after the fact.

### Why

`VERIFIED` — `<div id="root"></div>` present, body text **0 bytes** (< 1024). Both step-4 conditions
hold: **client-rendered**. Module-script bundle + `id="root"` + no `__NEXT_DATA__`/`__NUXT__` ⇒ Vite
React SPA. At render time `#root` has 2 child nodes; raw HTML has 0.
`CORRELATIONAL` — GPTBot does not execute JavaScript. Inferred from published crawler-log studies
([Vercel, *The rise of the AI crawler*](https://vercel.com/blog/the-rise-of-the-ai-crawler), 2024;
[SearchOptimo](https://searchoptimo.com/blog/do-ai-crawlers-render-javascript) 2026 replication) —
**not** from observing a live GPTBot here at 2026-07-16T20:47:25Z. I sent a UA string.
`HEURISTIC` — the < 1024-byte band and the INVISIBLE/VISIBLE bands are this kit's, not sourced. The
byte counts are not; reject the bands and the counts still stand.

---

## Judgment layer

### 1. The verdict is right and the alarm is wrong. `VERIFIED` · fix nothing

Rendering the page with a real browser resolves what the 93 words actually are:

```text
Welcome back Sign in to your SEOryon account Continue with Google or Work email Password
Forgot? Sign in Don't have an account? Sign up Cookies & analytics We use strictly-necessary
cookies for sign-in and security, plus pseudonymous, IP-stripped error tracking…
```

`app.seoryon.com` client-side redirects to `/login`. The content GPTBot is missing is **a sign-in
box and a cookie banner**. 20 of the 93 words are the consent notice.

**This is a CSR page that should stay a CSR page.** A login wall has no article, no pricing table, no
answer — there is nothing to lose. INVISIBLE is the technically correct verdict and the correct
outcome, and the interesting thing about this run is that a tool which only counted bytes would have
filed a critical finding here. The count fires; the judgment says ship it.

The check earns its keep on `/blog/*`, `/pricing`, docs — the routes that exist to be quoted. If
those are ever served by this same Vite bundle, the 0 bytes above is exactly what they will return,
and then it is an emergency. Not today.

### 2. Four AI crawlers get a 403. It's deliberate, and it's the CDN. `VERIFIED` · working as configured

The GPTBot 403 is not the app. Extending the fetch matrix per step 2:

| UA | Status | Bytes |
|---|---|---|
| `GPTBot/1.4` | **403** | 25 |
| `ClaudeBot/1.0` | **403** | 25 |
| `OAI-SearchBot/1.0` | **403** | 25 |
| `PerplexityBot/1.0` | **403** | 25 |
| `bingbot/2.0` | 200 | 1,511 |
| `curl/8.7.1` (no browser UA at all) | 200 | 1,511 |

AI crawler tokens are refused; a bare `curl/8.7.1` sails through. That rules out generic bot
protection — it is a rule that matches AI crawler tokens specifically.

`app.seoryon.com/robots.txt` confirms intent. It is Cloudflare's **managed** block
(`# BEGIN Cloudflare Managed content`), disallowing `GPTBot`, `ClaudeBot`, `CCBot`, `Bytespider`,
`Amazonbot`, `Applebot-Extended`, `Google-Extended`, `meta-externalagent`, and carrying
`Content-Signal: search=yes,ai-train=no,use=reference`. The 403 matches the declared policy. Someone
turned on Cloudflare's AI-bot blocking, and it is doing what it says.

**The part worth saying out loud:** UA strings are trivially spoofable, so a UA-match rule is not
blocking OpenAI — it blocks *polite* bots, the ones that identify themselves. Real enforcement is
IP/ASN verification at the WAF tier. For a login wall that's an academic point. Before this pattern
reaches a marketing route, run `/seoryon robots https://app.seoryon.com`.

### 3. Your robots.txt has a whole SPA stapled to the end of it. `VERIFIED` · real bug · 10 minutes

Found while checking the 403. This is not a render finding, but it is the only genuine defect in this
run and it would be dishonest to bury it:

```
HTTP/2 200
content-type: text/plain; charset=utf-8
content-length: 3347
```

The first ~1,836 bytes are the Cloudflare managed robots block. The remaining ~1,511 are **the
complete `index.html`**, doctype and all:

```
User-agent: meta-externalagent
Disallow: /

# END Cloudflare Managed Content

<!doctype html>
<html lang="en">
…
    <div id="root"></div>
  </body>
</html>
```

**Cause:** the origin has no `/robots.txt`, so the SPA catch-all serves `index.html` for it;
Cloudflare's managed-robots feature then prepends its block to that response. The result is served as
`text/plain`, so nothing complains.

**Honest impact: low.** The directives come first and parse fine; RFC 9309 parsers skip unparseable
lines, so the HTML tail is ignored. It is not costing crawl access today. But you are shipping a
robots.txt whose second half is a web page, and the next person to debug crawler behaviour here will
lose an hour to it.

**Fix:** serve a real static `/robots.txt` from the origin ahead of the SPA fallback so the route
stops falling through to `index.html`.

---

## The contrast: `/seoryon render https://score.seoryon.com`

Fetched 2026-07-16T20:49Z. Same three UAs, same script. A pass and a fail side by side.

| Fetched as | Status | HTML bytes | Text bytes | Words |
|---|---|---|---|---|
| GPTBot/1.4 | **200** | 24,652 | 10,668 | **1,785** |
| Googlebot/2.1 | 200 | 24,652 | 10,668 | 1,785 |
| Chrome 126 | 200 | 24,652 | 10,668 | 1,785 |
| Human (Chrome MCP, JS executed, 2026-07-16T20:49:25Z) | 200 | — | — | 1,784 |

**Verdict: VISIBLE** — ratio 1,785 / 1,784 ≈ **1.00**, `R` = 1,785 ≥ 40 (`MIN_WORDS`). `HEURISTIC`
band; counts are `VERIFIED`.

All three fetches are **byte-identical** (`diff` clean, 24,652 bytes each). No mount node
(`root`/`__next`/`app`/`svelte`/`app-root`: none). Server-rendered HTML, complete in the first
response. **GPTBot gets a 200 here** — the Cloudflare AI-bot block is on `app`, not on `score`, so
the two properties have genuinely different policies.

**Presence is not citation.** 1,785 words reaching GPTBot means *eligible*, not *cited*. The same
page scores [39/100 and a grade F](./geo-score-seoryon-com.md) on its own scorer. Readable and good
are different checks.

### The measurement that would have lied — `innerText` vs `textContent`

Worth showing, because it nearly produced a nonsense number in this very report. The first rendered
count I took used `document.body.innerText`: **797 words**. Against 1,785 raw that is a ratio of
**2.24** — "the crawler sees 224% of the page," which is not a thing.

`innerText` returns *rendered* text and excludes collapsed `<details>`. The page has **16 `<details>`
elements, all closed, holding 1,112 words** — its FAQ. `document.body.textContent` returns 1,784,
matching the raw extraction to within one word.

So the FAQ is fully present in the HTML and fully available to GPTBot; a *human* is the one who has
to click to read it. Measured like-for-like, ratio ≈ 1.00. The `HEURISTIC` bands in step 7 assume `R`
and `H` are counted the same way — **`innerText` is the wrong `H`**, and on any page with accordions
it inflates the gap and manufactures a finding. This run used `textContent` for both targets.

---

## The file

**Skipped — no local repo, and this is the honest reason.** Step 8 runs only against a project that
maps to the target. The working directory is the seoryon-kit skillset repo: no `package.json`, no
`vite.config.*`, no `src/`, and no local match for the deployed bundle hash `index-Dh-_HJK5`. The
`app.seoryon.com` source is not on this machine.

Per the skill's own rule — *"No repo → stop at the URL-level finding; never infer file names from the
URL"* — there is no `file:line` here. Naming a plausible `src/App.tsx` would be filler. Re-run with
`--repo <dir>` pointed at the app checkout to resolve the route and the cause.

## The fix — Vite / plain SPA

Per step 9, and stated with its real cost: **there is no SSR to turn on.** Vite + React Router has no
config flag that fixes this. The options are a prerender step at build (`vite-plugin-ssr` /
`vite-react-ssg`) or moving the route to a server-rendered framework.

**For `app.seoryon.com`, do neither.** It is a login wall; the correct amount of effort is zero. The
recommendation is narrower: **do not serve public marketing or content routes from this bundle.**
Anything meant to be quoted — `/blog/*`, `/pricing`, docs — should be a prerendered or
server-rendered property, the way `score.seoryon.com` already is. That page is the proof the
right pattern is already in the building.

## What this cannot know

- **This check is one-sided.** Content in the raw HTML is definitely visible to GPTBot; content
  absent is definitely invisible. Everything past that is inference. I cannot verify how any crawler
  chunks, weights, embeds, or uses what it receives — `score.seoryon.com`'s 200 with 1,785 words is
  not a promise of citation.
- **Whether GPTBot executes JavaScript.** Inferred from published crawler-log studies (Vercel 2024 +
  2026 replications), not from a live GPTBot. I sent a UA string at 2026-07-16T20:47:25Z. Re-check it.
- **Never "invisible to all AI crawlers."** Gemini renders — it rides Googlebot's Web Rendering
  Service ([Google, AI features & your site](https://developers.google.com/search/docs/appearance/ai-features)).
  Correct: invisible to every **non-Google** AI crawler.
- **Whether the 403 blocks OpenAI.** It does not. UA strings are spoofable; a UA-match rule stops
  polite bots and nothing else. Only IP/ASN verification at the WAF tier enforces anything, and I
  cannot see your WAF config.
- **Whether the app/browser 403 split is deliberate.** Here robots.txt says yes. I read a config, not
  an intention.
- **Whether `#root` stays empty on other routes.** I fetched `/` on two hosts, n=2 URLs. `/blog/*` and
  `/pricing` on this bundle are untested and would behave the same only if they exist and are served
  by it.
- **Whether fixing any of this raises a citation rate.** No controlled study measures that, and
  citation sets barely overlap between engines (~11% of domains shared between ChatGPT and
  Perplexity) — there is no single number to move. This restores *eligibility*; it promises nothing.

Reproduce every row above:
`curl -sL -A 'Mozilla/5.0 (compatible; GPTBot/1.4; +https://openai.com/gptbot)' -w '%{http_code} %{size_download}\n' -o /dev/null https://app.seoryon.com`

SEOryon runs this on every route continuously, so a CSR bundle never quietly ends up serving your blog.

---

Instant web versions of these checks: [score.seoryon.com](https://score.seoryon.com) · [cite.seoryon.com](https://cite.seoryon.com) · [roi.seoryon.com](https://roi.seoryon.com)
Audit pages as you browse with the free Inspect Chrome extension — TODO(owner): paste Chrome Web Store link
Run all of this continuously + get the articles written: [app.seoryon.com](https://app.seoryon.com) (3-day free trial)
