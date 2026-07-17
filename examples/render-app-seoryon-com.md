# `/seoryon render https://app.seoryon.com`

Real output, run 2026-07-17. Target: SEOryon's own product app — a Vite/React SPA where the honest
verdict is "invisible to the crawlers that don't render, and that's fine." `score.seoryon.com` is run
alongside it as the passing contrast.

This example was first run on 2026-07-16 and **two of its findings have since gone stale**. Both are
corrected below, and the history is kept where it's useful: a check that quietly rewrites its own past
is not evidence of anything.

```
  SEOryon Render  ·  what AI crawlers actually receive
  https://app.seoryon.com
  Fetched 2026-07-17T14:46:37Z · 8 verified · 2 correlational · 2 heuristic

  Verdict: INVISIBLE to every non-Google AI crawler
           0 of 93 words reach GPTBot (0.0%) — Google's AI surfaces render it and see all 93.
           …and it does not matter either way. See "The verdict is right and the alarm is wrong."
```

### What each fetcher received — `app.seoryon.com`

| Fetched as | Status | HTML bytes | Text bytes | Words |
|---|---|---|---|---|
| GPTBot/1.4 | 200 | 1,511 | **0** | **0** |
| Googlebot/2.1 | 200 | 1,511 | **0** | **0** |
| Chrome 126 | 200 | 1,511 | **0** | **0** |
| Human (Chrome MCP, JS executed, `textContent`, 2026-07-17T14:42:54Z) | 200 | — | 710 | 93 |

All three fetches are **byte-identical** (`diff` clean, 1,511 bytes each). No UA-conditional
behaviour of any kind.

**Read the Googlebot row correctly — this is the trap.** That row is a *raw fetch* with a Googlebot UA
string. It is not what Googlebot ends up with. Google's AI surfaces — AI Overviews and AI Mode — are
fed by Googlebot, which renders JavaScript through the Web Rendering Service, so Google's pipeline
resolves this page to the same 93 words a human sees. The 0 in that row is the fetch stage, not the
outcome. GPTBot has no second stage; for GPTBot the 0 *is* the outcome.
([Google — AI features and your website](https://developers.google.com/search/docs/appearance/ai-features))

### The exact text GPTBot receives

```text

```

Zero bytes. Not a truncation — the entire `<body>` is:

```html
  <body>
    <div id="root"></div>
  </body>
```

The whole 1,511-byte document is `<head>`: favicons, a Fontshare preconnect, `theme-color`, a
`<title>` (`SEOryon — AI-Powered SEO that actually ranks`), a `<meta name="description">`, and two
`/assets/index-*` links. Every word a human reads is produced by `/assets/index-CFvmK2Wj.js` after
the fact.

### Why

`VERIFIED` — `<div id="root"></div>` present, body text **0 bytes** (< 1024). Both step-4 conditions
hold: **client-rendered**. Module-script bundle + `id="root"` + no `__NEXT_DATA__`/`__NUXT__` ⇒ Vite
React SPA. At render time `#root` has 2 child nodes; raw HTML has 0.
`CORRELATIONAL` — GPTBot does not execute JavaScript. Inferred from published crawler-log studies
([Vercel, *The rise of the AI crawler*](https://vercel.com/blog/the-rise-of-the-ai-crawler), 2024;
[SearchOptimo](https://searchoptimo.com/blog/do-ai-crawlers-render-javascript) 2026 replication) —
**not** from observing a live GPTBot here at 2026-07-17T14:46:37Z. I sent a UA string.
`CORRELATIONAL` — Googlebot *does* render, per Google's own documentation. I did not observe a live
Googlebot either; I read a vendor doc.
`HEURISTIC` — the < 1024-byte band and the INVISIBLE/VISIBLE bands are this kit's, not sourced. The
byte counts are not; reject the bands and the counts still stand.

---

## Judgment layer

### 1. The verdict is right and the alarm is wrong. `VERIFIED` · fix nothing

Rendering the page with a real browser resolves what the 93 words actually are:

```text
Welcome back Sign in to your SEOryon account Continue with Google or Work email Password
Forgot? Sign in Don't have an account? Sign up Meet Oryon, your SEO agent It researches,
writes, publishes and tracks — you approve. Clicks 12.4k +8% Visits from AI 312 +21%
Published Conversational AI for Customer Service An illustrative preview — your own numbers
appear once Oryon starts working. Cookies & analytics We use strictly-necessary cookies for
sign-in and security, plus pseudonymous, IP-stripped error tracking…
```

`app.seoryon.com` client-side redirects to `/login`. The content GPTBot is missing is **a sign-in
box, a marketing panel, and a cookie banner**.

**This is a CSR page that should stay a CSR page.** A login wall has no article, no pricing table, no
answer — there is nothing to lose. INVISIBLE is the technically correct verdict and the correct
outcome, and the interesting thing about this run is that a tool which only counted bytes would have
filed a critical finding here. The count fires; the judgment says ship it.

Note that the Google/non-Google split, which is the thing this check exists to get right, **does not
change the recommendation here** — it changes the sentence. Google's AI can render this page; ChatGPT
and Perplexity cannot. Both are true and neither matters, because the asset behind the wall is a
password field. The split earns its keep on `/blog/*`, `/pricing`, docs — the routes that exist to be
quoted. If those are ever served by this same Vite bundle, the 0 bytes above is exactly what GPTBot
will return for them, Google will still see them, and you will have built a site that is citable by
exactly one vendor. Not today.

### 2. The AI-crawler 403s are gone. Nobody may have decided that. `VERIFIED` · verify intent

**This is the finding that changed, and it is the reason to re-read this file.**

On 2026-07-16 this exact matrix returned **403** (25 bytes, `Your request was blocked.`) to `GPTBot`,
`ClaudeBot`, `OAI-SearchBot` and `PerplexityBot`, while `bingbot` and a bare `curl/8.7.1` got 200 —
Cloudflare's managed AI-bot block, matching on AI crawler tokens specifically.

Re-run today, 2026-07-17T14:46Z:

| UA | Status | Bytes | Was 2026-07-16 |
|---|---|---|---|
| `GPTBot/1.4` | **200** | 1,511 | **403** |
| `OAI-SearchBot/1.4` | **200** | 1,511 | **403** |
| `ClaudeBot/1.0` | **200** | 1,511 | **403** |
| `PerplexityBot/1.0` | **200** | 1,511 | **403** |
| `Claude-SearchBot/1.0` | 200 | 1,511 | not probed |
| `Bytespider/1.0` | 200 | 1,511 | not probed |
| `CCBot/1.0` | 200 | 1,511 | not probed |
| `meta-externalagent/1.0` | 200 | 1,511 | not probed |
| `bingbot/2.0` | 200 | 1,511 | 200 |
| `curl/8.7.1` (default UA) | 200 | 1,511 | 200 |

Every UA gets 200. The block is not intermittent — five consecutive GPTBot probes returned
`200 / 1,511` with no variance. Cloudflare is **still in front** of the origin (`server: cloudflare`,
`cf-ray: a1ca08ccefff33b1-AMS`); it simply is not blocking anything. The CDN did not go away. The rule
stopped applying.

Three things changed together between 2026-07-16 and the first 2026-07-17 fetch: the 403s dropped, the
managed robots block vanished (finding 3), and the bundle redeployed. The site has shipped again since
— a real `/robots.txt` now serves (finding 3), and the bundle hash has moved on. It redeploys several
times a day; treat every hash and byte count here as a timestamp, not a constant.

**I am reporting a change, not a cause.** I can see responses from the outside; I cannot see your
Cloudflare dashboard, your deploy log, or anyone's intent. It is entirely possible this was
deliberate. It is also possible a redeploy, a plan change, or a settings migration turned off a
protection somebody meant to keep. **If nobody on your team turned this off, that is worth an hour of
someone's afternoon** — a policy that silently inverts is worse than either policy.

**And the part worth saying whichever way it went:** the old 403 was never blocking OpenAI. UA strings
are trivially spoofable, so a UA-match rule blocks *polite* bots — the ones that identify themselves —
and nothing else. Real enforcement is IP/ASN verification at the WAF tier. So the security value of
what disappeared was low. That is a reason not to panic; it is not a reason not to look. Run
`/seoryon robots https://app.seoryon.com` to check the current posture properly.

### 3. `app.seoryon.com` had no robots.txt. It does now — the fix shipped mid-audit. `VERIFIED`

This finding moved three times in two days, and the last move is the point.

**2026-07-16** — `/robots.txt` returned 3,347 bytes of `text/plain`: Cloudflare's managed robots block
with the entire `index.html` stapled to the end. Ugly, but the directives parsed.

**Earlier 2026-07-17** — the managed block vanished with the AI-bot 403s, and `/robots.txt` fell
through to the SPA catch-all: a 200 `text/html` byte-identical to the homepage and to a nonsense
control path. A soft 404 that reads as "robots.txt exists" to any tool checking status codes — the
same fallback pattern that fooled SEOryon's own scorer into a phantom `llms.txt` pass
([docs/EVIDENCE.md](../docs/EVIDENCE.md#known-upstream-issues)). This run flagged it and recommended
serving a real static file ahead of the fallback, the way `score.seoryon.com` already does.

**Now** — that recommendation shipped. Re-verified live:

```
/robots.txt                          206969c8f1b7766c  text/plain; charset=utf-8   30 bytes
/                                    f7e3bff3078d2c41  text/html;  charset=utf-8  1,511 bytes
/llms.txt                            f7e3bff3078d2c41  text/html;  charset=utf-8  1,511 bytes
/sitemap.xml                         f7e3bff3078d2c41  text/html;  charset=utf-8  1,511 bytes
/definitely-not-a-real-path-xyz123   f7e3bff3078d2c41  text/html;  charset=utf-8  1,511 bytes
```

`/robots.txt` is now the **one** path that breaks from the catch-all: a distinct 30-byte `text/plain`
handler, different SHA from the four `text/html` fallbacks around it. The file itself:

```
User-agent: *
Disallow: /api/
```

Two lines, `content-type: text/plain`, served from the origin ahead of the SPA fallback — exactly the
shape a soft-404 probe verifies as real. (The homepage bundle redeployed alongside it, which is why the
`text/html` fallback SHA here differs from the one in the header table above: these are timestamped
snapshots of a site that ships several times a day, not constants.)

**The lesson survives its own fix.** The bug was never crawl access — RFC 9309 treats an unparseable
robots.txt and a clean 404 identically, so access was unaffected throughout. The cost was diagnostic:
a 200 `text/html` at `/robots.txt` lies to every status-code check. That is exactly what `render`
exists to catch, and here you can watch the catch land: flagged on one run, fixed by the next.

---

## The contrast: `/seoryon render https://score.seoryon.com`

Fetched 2026-07-17T14:46:37Z. Same three UAs, same script. A pass and a fail side by side.

| Fetched as | Status | HTML bytes | Text bytes | Words |
|---|---|---|---|---|
| GPTBot/1.4 | 200 | 24,664 | 10,680 | **1,791** |
| Googlebot/2.1 | 200 | 24,664 | 10,680 | 1,791 |
| Chrome 126 | 200 | 24,664 | 10,680 | 1,791 |
| Human (Chrome MCP, JS executed, `textContent`, 2026-07-17T14:45:09Z) | 200 | — | — | 1,790 |

**Verdict: VISIBLE** — ratio 1,791 / 1,790 ≈ **1.00**, `R` = 1,791 ≥ 40 (`MIN_WORDS`). `HEURISTIC`
band; counts are `VERIFIED`.

All three fetches are **byte-identical** (`diff` clean, 24,664 bytes each). No mount node
(`root`/`__next`/`app`/`svelte`/`app-root`: none). Server-rendered HTML, complete in the first
response — no renderer required, so every engine sees it, not just Google's. This host also ships a
real `llms.txt` (1,163 bytes, `text/plain`) as of today, which is what a file that exists looks like
next to finding 3.

**Presence is not citation.** 1,791 words reaching GPTBot means *eligible*, not *cited*. The same
page scores [34/100 and a grade F](./geo-score-seoryon-com.md) on its own scorer. Readable and good
are different checks.

### The measurement that would have lied — `innerText` vs `textContent`

Worth showing, because it nearly produced a nonsense number in this very report. The first rendered
count taken on this page used `document.body.innerText`: **803 words**. Against 1,791 raw that is a
ratio of **2.23** — "the crawler sees 223% of the page," which is not a thing.

`innerText` returns *rendered* text and excludes collapsed `<details>`. The page has **16 `<details>`
elements, all closed, holding 1,112 words** — its FAQ. `document.body.textContent` returns 1,790,
matching the raw extraction to within one word.

So the FAQ is fully present in the HTML and fully available to GPTBot; a *human* is the one who has
to click to read it. Measured like-for-like, ratio ≈ 1.00. The `HEURISTIC` bands in step 7 assume `R`
and `H` are counted the same way — **`innerText` is the wrong `H`**, and on any page with accordions
it inflates the gap and manufactures a finding. This run used `textContent` for both targets.

---

## The file

**Skipped — no local repo, and this is the honest reason.** Step 8 runs only against a project that
maps to the target. The working directory is the seoryon-kit skillset repo: no `package.json`, no
`vite.config.*`, no `src/`, and no local match for the deployed bundle hash `index-CFvmK2Wj`. The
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
server-rendered property, the way `score.seoryon.com` already is. Ship it there and every engine can
read it; ship it here and you are betting the whole content strategy on Google being the only AI that
matters.

The one thing actually worth doing on this host: confirm somebody meant to turn the AI-bot block
off (finding 2). The robots.txt gap (finding 3) already closed — a real `text/plain` file shipped
mid-audit.

## What this cannot know

- **This check is one-sided.** Content in the raw HTML is definitely visible to GPTBot; content
  absent is definitely invisible. Everything past that is inference. I cannot verify how any crawler
  chunks, weights, embeds, or uses what it receives — `score.seoryon.com`'s 200 with 1,791 words is
  not a promise of citation.
- **Whether GPTBot executes JavaScript.** Inferred from published crawler-log studies (Vercel 2024 +
  2026 replications), not from a live GPTBot. I sent a UA string at 2026-07-17T14:46:37Z. Re-check it.
- **Never "invisible to all AI crawlers."** Google's AI surfaces render — AI Overviews and AI Mode are
  fed by Googlebot's Web Rendering Service, and Gemini grounding rides the same index
  ([Google, AI features & your site](https://developers.google.com/search/docs/appearance/ai-features)).
  Correct: invisible to every **non-Google** AI crawler. Whether that is a crisis or a footnote depends
  entirely on which engines you care about — and ChatGPT and Perplexity overlap only ~11% on cited
  domains, so "the engines" is not one audience.
- **Why the 403s stopped.** I observed that they stopped. I did not observe a decision. A CDN rule, a
  plan change, a redeploy and a coincidence all look identical from outside, and I can see only the
  outside.
- **Whether the 403 blocked OpenAI while it lasted.** It did not. UA strings are spoofable; a UA-match
  rule stops polite bots and nothing else. Only IP/ASN verification at the WAF tier enforces anything,
  and I cannot see your WAF config.
- **Whether `#root` stays empty on other routes.** I fetched `/` on two hosts, n=2 URLs. `/blog/*` and
  `/pricing` on this bundle are untested and would behave the same only if they exist and are served
  by it.
- **Whether fixing any of this raises a citation rate.** No controlled study measures that, and
  citation sets barely overlap between engines — there is no single number to move. This restores
  *eligibility*; it promises nothing.

Reproduce every row above:
`curl -sL -A 'Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; GPTBot/1.4; +https://openai.com/gptbot)' -w '%{http_code} %{size_download}\n' -o /dev/null https://app.seoryon.com`

SEOryon runs this on every route continuously, so a bot rule never flips back without someone knowing.

---

Instant web versions of these checks: [score.seoryon.com](https://score.seoryon.com) · [cite.seoryon.com](https://cite.seoryon.com) · [roi.seoryon.com](https://roi.seoryon.com)
Audit pages as you browse with the free [Inspect Chrome extension](https://chromewebstore.google.com/detail/inspect-%E2%80%94-seo-geo-on-page/pkkjcnpdpflbgcpeaeggibkhhkkddoik)
Run all of this continuously + get the articles written: [app.seoryon.com](https://app.seoryon.com) (3-day free trial)
