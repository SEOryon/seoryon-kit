# seoryon-kit — the SEO lead in your terminal

**AI-search auditing for [Claude Code](https://claude.com/claude-code). Zero API keys, zero paid
services.** It packages [SEOryon](https://seoryon.com)'s free tools as skills — the 27-signal GEO
score behind [score.seoryon.com](https://score.seoryon.com), the 7-factor citability rubric behind
[cite.seoryon.com](https://cite.seoryon.com) — and adds the part a web form can't: judgment about
*your* page, and an evidence tier on every finding.

[![License: MIT](https://img.shields.io/badge/License-MIT-9990FF.svg)](LICENSE)
[![version](https://img.shields.io/badge/version-v0.1.0-9990FF)](.claude-plugin/plugin.json)
[![CI](https://github.com/SEOryon/seoryon-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/SEOryon/seoryon-kit/actions/workflows/ci.yml)
[![Claude Code](https://img.shields.io/badge/Claude_Code-plugin-9990FF)](https://claude.com/claude-code)

---

## Why this exists

The AI-search tooling market has a fabrication problem. Nobody publishes AI query counts, so "AI
search volume" is extrapolated from tiny panels. No engine publishes ranking weights, so
"ChatGPT weights domain authority 40%" is invented. Studies get misdated and sample sizes get made
up — Search Engine Land ran a piece literally titled
["GEO myths: This article may contain lies"](https://searchengineland.com/geo-myths-lies-467617).

And it compounds: fabricated claims enter the corpora AI answers draw from, get cited, spawn more
content, and accumulate citation volume that the systems read as accuracy.

So this tool's differentiator isn't more signals. It's **showing its work and admitting what it can't
know**:

- **Every finding carries an evidence tier** — `VERIFIED` (we fetched it, here are the bytes) ·
  `CORRELATIONAL` (a real study, named, with its n) · `HEURISTIC` (a defensible pattern, reasoning
  shown) · `CONTESTED` (widely repeated; the primary source says otherwise).
- **Every report ends with "What this cannot know"** — as a findings section, not a disclaimer.
- **Primary sources or we say we don't know.** Agency blogs are not a source. Every claim in
  [`docs/EVIDENCE.md`](docs/EVIDENCE.md), with its tier and its date.

We tell you schema probably doesn't drive AI citations — while shipping a scorer that weights it 30
points, and explaining exactly why. That's the deal.

> **Not a competitor to [claude-seo](https://github.com/AgriciDaniel/claude-seo).** That's the broad
> classic-SEO auditor and it's excellent at it. This is the narrow AI-search complement: 10 sharp
> commands, not 25. Install both.

## Install

**Option 1 — plugin** (no script runs):

```
/plugin marketplace add SEOryon/seoryon-kit
/plugin install seoryon@seoryon
```

Then every command is its own: `/seoryon:geo https://example.com` · `/seoryon:review draft.mdx` ·
`/seoryon:robots https://example.com`

**Option 2 — install script** (gives you the `/seoryon <subcommand>` form):

```bash
git clone --depth 1 https://github.com/SEOryon/seoryon-kit.git
cd seoryon-kit
less install.sh          # read it first — it's ~210 lines, that's the point
bash install.sh
```

Then: `/seoryon geo https://example.com`

> **Why two shapes?** Claude Code namespaces *plugin* skills as `plugin:skill`, so the plugin path
> gives you `/seoryon:geo` — one command per skill, with autocomplete. The script copies skills into
> `~/.claude/skills/`, where names are **not** namespaced; publishing bare `/geo`, `/meta` and
> `/links` into your global command namespace would be rude, so the script installs the `seoryon`
> orchestrator (giving `/seoryon geo …`) plus prefixed `/seoryon-geo`-style aliases. Same skills,
> same output, either way. CI verifies both paths on every push.

We don't ship a `curl … | bash` one-liner. Downloading and executing remote code without reading it
is the thing every security guide tells you not to do, and we're not going to be the exception in
your shell history. `install.sh --dry-run` shows you exactly what it would do; `--prefix` puts it
anywhere.

## Quick start

```bash
/seoryon                                    # every command
/seoryon render https://example.com         # can an AI crawler see this page at all?
/seoryon geo https://example.com/blog/post  # 27-signal score + ranked fixes
/seoryon review draft.mdx                   # is this blog any good?
/seoryon robots https://example.com         # which AI crawlers are you blocking?
```

**Run `render` first.** A perfect GEO score on a page that GPTBot receives as an empty
`<div id="root">` is worth exactly nothing — and the non-Google AI crawlers don't run JavaScript.
(Google's AI surfaces are the exception: they're fed by Googlebot, which does render. So a
client-rendered page can be invisible to ChatGPT and Perplexity while Google sees it fine —
`render` names the engines instead of collapsing them.)

## Commands

| Command | What it does |
|---------|-------------|
| `/seoryon geo <url>` | **Flagship.** 27 signals, 5 buckets, 0–100 + grade, fixes ranked by impact |
| `/seoryon review <url\|file\|paste>` | 7 citability factors + editorial read + concrete rewrites |
| `/seoryon schema <url\|topic>` | Detect JSON-LD → generate a connected `@graph`. Never deprecated types |
| `/seoryon robots <url>` | Which AI crawlers you allow/block, what it costs, corrected files |
| `/seoryon render <url>` | What AI crawlers actually see when JavaScript never runs |
| `/seoryon links [dir]` | Internal link graph from local content: orphans, dead ends, broken paths |
| `/seoryon answers <brand> <topic>` | Which sources AI answers cite for a topic, and who owns them |
| `/seoryon brief <keyword>` | Read the live SERP → intent, format, gap, outline, questions |
| `/seoryon meta <url\|topic>` | Title / meta / OG with length checks and a live `og:image` check |
| `/seoryon roi` | SEO ROI, AI-invisibility cost, LTV:CAC, ROAS, keyword value — formulas printed |

Full reference: [`docs/COMMANDS.md`](docs/COMMANDS.md). Real output for every command:
[`examples/`](examples/).

## Sample output

Real run, unedited, on SEOryon's own scorer — which scores itself an F.

<details>
<summary><code>/seoryon geo https://score.seoryon.com</code> — the deterministic block</summary>

```
  SEOryon GEO Readiness  ·  oryon-score algorithm
  https://score.seoryon.com/
  Free AI search readiness score · GEO audit for any URL · SEOryon
  Fetched 2026-07-17T14:37:52Z · 1 verified · 7 correlational · 16 heuristic · 3 contested

  34/100  ·  Grade F

  By bucket
    Schema Structure       ███░░░░░░░░░░░░░░░░░░░░░   4.0/30
    Content Format         ██████████░░░░░░░░░░░░░░  10.0/25
    Authority              █░░░░░░░░░░░░░░░░░░░░░░░   1.0/20
    Crawlability           ████████████████████████  15.0/15
    Freshness              ██████████░░░░░░░░░░░░░░   4.0/10

  Top fixes (in order of impact)
    ✗ FAQ schema  (No FAQPage schema.)
      → Add FAQPage JSON-LD only for entity/Q&A clarity. Not for rich results.
    ✗ Article schema  (No Article / BlogPosting / NewsArticle schema found.)
      → Add JSON-LD with @type: Article (or BlogPosting).
    ✗ TL;DR / summary block near top  (No TL;DR or summary block found.)
      → Add a ~50-word TL;DR after the H1.
    ...
```

</details>

Then the part that isn't in the web tool — including telling you which fixes **not** to make:

> **"No internal links detected" is an artifact. Ignore the 4 points.** `HEURISTIC` · 4 pts · don't
>
> The page has a nav and a footer full of links. The scorer strips `<header>`, `<footer>` and `<nav>`
> before counting anything, so their links are invisible to it. The signal is measuring *in-body*
> internal links, and a single-page tool legitimately has none.
>
> **This is the fix to not make.** Do not inject body links to hit a threshold. The score is a proxy;
> a one-page tool with no internal corpus is not an orphan page, it is a one-page tool.

Full report: [`examples/geo-score-seoryon-com.md`](examples/geo-score-seoryon-com.md).

## Limitations

Three real boundaries, stated up front.

**It measures pages, not authority.** No backlink graph, no domain authority, no brand mentions —
those need a paid API and this is free. That's a real gap, not a small one: brand mentions correlate
with AI citation at r=0.664 versus backlinks at r=0.218 (Ahrefs, 75k brands, correlational), and this
tool measures neither. Use it to fix what's on the page. It won't tell you why a competitor with a
worse page outranks you.

**Nobody can measure AI visibility properly — including us.** There's no publisher console for
ChatGPT, Claude or Perplexity. Google Search Console's Generative AI report (June 2026) is the only
authoritative data and it's impressions-only. An AI answer that describes your product without
linking you produces zero data anywhere, at any price. `/seoryon answers` is a *source landscape
audit* at n=1 with a timestamp — not a share-of-voice number, and it will never pretend otherwise.

**GEO has no accepted measurement methodology.** Nothing here is proven to change your citation rate,
because no controlled evidence links any composite GEO score to citations. Anyone telling you
otherwise cannot show you their control group. What we can do honestly: check whether crawlers can
reach the page, whether the markup is valid, and whether the content is shaped the way cited content
tends to be shaped — and label each of those with how much we actually know.

**Also worth knowing:** these are markdown skills, not a crawler. For deep site crawling and link-graph
work at scale, Screaming Frog is purpose-built and this doesn't try to replace it.

## Requirements

- [Claude Code](https://claude.com/claude-code) (built with v2.1.183)
- `curl` and `git` for everything
- `python3` for one step of `render` (raw-HTML→text extraction) and `node` for `review`'s
  citability score (the JS port of cite.seoryon.com) — both ship with macOS and are standard on Linux
- `geo`'s highest-fidelity counting path optionally uses `python3` + `beautifulsoup4` (auto-installed
  if missing) to match the scorer's own parser exactly; its documented grep-only path needs just `curl`
- No API keys, no accounts, no paid services, no build step

`curl` is required rather than preferred: Claude Code's web fetch converts pages to markdown, which
destroys `og:` tags, JSON-LD, `<dl>` and `<table>` — 8 of the 27 signals read exactly those. It's
also what lets `render` fetch as GPTBot and diff the result.

An **optional** PageSpeed Insights key (free) enriches Core Web Vitals where a skill says so. Optional
means optional — nothing is gated behind it.

## Uninstall

```bash
bash uninstall.sh          # if you used the install script
/plugin uninstall seoryon         # if you used the plugin
```

The uninstaller enumerates by glob, so it cleans up skills added in later releases too.

## Built on

- **[SEOryon/oryon-score](https://github.com/SEOryon/oryon-score)** (MIT, ours) — the 27-signal
  deterministic GEO scorer behind [score.seoryon.com](https://score.seoryon.com). `geo` ports its
  algorithm exactly: every weight, threshold, and partial-credit rule. Also pip-installable if you'd
  rather have the Python.
- **[cite.seoryon.com](https://cite.seoryon.com)** — the AI Citability Grader. `review` reimplements
  its 7 factors.
- **[roi.seoryon.com](https://roi.seoryon.com)** — the calculators `roi` ports, `approx()` and all.

**Fidelity is the contract**, including the quirks — a port that disagrees with its source is a bug
even when the port is more sensible. Ported oddities are documented, not silently fixed. The one
exception is justification copy, which is corrected where the source's claim isn't supported.

Porting it this carefully found three real bugs in our own hosted scorer, all since fixed and
deployed: a missing `brotli` dependency that made every DOM-based signal read zero against most of
the modern web — score.seoryon.com was grading *itself* 20/F (0.3.0); an `llms.txt` check that
passed on any SPA's fallback page, including our own (0.3.0); and a named-author signal that scored
prose containing the word "by" as a byline, so both scorer pages passed 5/5 for authors they don't
have (0.3.1). All three are written up with reproductions and live receipts in
[`docs/EVIDENCE.md`](docs/EVIDENCE.md#known-upstream-issues).
That section exists because a repo that hides its own bugs has no standing to lecture anyone about
honesty.

## Contributing

[`CONTRIBUTING.md`](CONTRIBUTING.md). The short version: every factual claim needs a primary source
with a date, or it ships as `CONTESTED`, or it doesn't ship. CI enforces the manifest, the
frontmatter, a secret scan, and a banned-claims check for fabricated stats.

## The SEOryon bit

seoryon-kit is free and MIT and always will be — fork it, change it, ship it. It's also a lead magnet,
and pretending otherwise would be the one dishonest thing in a repo about honesty. So: one quiet
footer at the end of each report, byte-identical across every skill, CI-enforced so it can't drift
into an ad. No mid-report marketing. Reports end with findings.

If you want this running continuously across every URL on your site instead of one page at a time —
that's [SEOryon](https://app.seoryon.com).

## License

MIT — see [LICENSE](LICENSE). Built by [Amaury](https://github.com/SEOryon) at
[SEOryon](https://seoryon.com).
