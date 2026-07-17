# Security

## Reporting

Email **amaury@seoryon.com** with "seoryon-kit" in the subject. Please don't open a public issue for
anything exploitable. I'm one person — you'll get an acknowledgement, and I'd rather promise that
than a 90-day SLA I'd break.

## What this touches

- **Reads:** URLs you pass it, and files in the directory you run it from.
- **Writes:** report files, and `.seoryon/` if you ask for it. Never outside your working directory.
  Never auto-commits.
- **Network:** `curl` to the URLs you name; in `brief`, to the ranking-page URLs a search returns;
  in `meta`, a `HEAD` to the page's own `og:image` URL to check it resolves — plus Claude Code's
  built-in web search/fetch. The `og:image` URL is page-supplied (see SSRF below).
- **No API keys. No accounts. No telemetry. No analytics. Nothing phones home.**
- The skills are markdown. They install no packages and run no build step.

## SSRF

Eight skills reach URLs that can come from the user or from a search result. Seven fetch with `curl`
— `geo`, `render`, `robots`, `schema`, `meta`, `review`, and `brief` (which curls ranking pages after
a `WebSearch`). The eighth, `answers`, reaches pages through `WebSearch` + `WebFetch` — Claude Code's
managed fetcher, not a shell recipe. Each refuses the obvious non-public targets before fetching:
`localhost`, an internal TLD, and a **literal** private/reserved IP (`127/8`, RFC1918,
`169.254.169.254`, …). `geo` carries the fullest guard — it adds the `http(s)` scheme allowlist,
the metadata hostnames, and CGNAT/IPv6 ranges, and runs the per-hop redirect loop below; the others
cover the common cases. (`meta` applies the same literal check to the page-supplied `og:image` URL —
see below.)

**This is a literal-target check, not a resolver — and that is the honest limit.** It blocks typed
private IPs and known internal hostnames, which is the common case. It does **not** resolve a
public-looking hostname to see whether it points at a private IP; a shell recipe can't do that
reliably, and `geo`'s per-hop redirect loop (below) is the only extra any of them run. The pip
[oryon-score](https://github.com/SEOryon/oryon-score) engine is the one that resolves every address,
pins IPs against DNS rebinding, and re-checks each hop — use it for genuinely untrusted URLs.

**One fetch isn't user-named: `meta`'s `og:image` check.** `meta` reads the page's `og:image` URL
and `HEAD`s it to confirm it resolves. That URL is page-supplied, so a hostile page could point it at
an internal address to use the check as an SSRF probe — `meta` therefore runs the same non-public
refusal on the `og:image` host before fetching, and uses `--max-redirs 0` so a redirect can't smuggle
it to a fresh unguarded target. Same floor as the others, applied to a page-controlled URL.

**Redirects — where a shell recipe reaches its limit, stated honestly.** `curl -sL` follows
redirects internally, so a public URL that 302s to `169.254.169.254` would be fetched before the
skill can object; validating only the typed URL does not cover that. **`geo` — the fetcher most
likely to be pointed at an arbitrary URL — is the one that runs the rigorous method** (fetch with
`--max-redirs 0`, validate each `Location` against the blocklist, follow manually), so its "refused
at the hop" is true. **The other six `curl` fetchers use plain `curl -sL`** under the threat model
below — acceptable for a public site you control, and if you're auditing a hostile URL you should not
be using a shell recipe at all. (`answers` uses `WebFetch`, whose redirect handling is Claude Code's,
not ours.) None of them claim per-hop safety they don't run. A shell `curl` cannot
match the pip [oryon-score](https://github.com/SEOryon/oryon-score) engine, which re-validates every
hop via httpx event hooks and pins IPs against DNS rebinding (see its
`SECURITY_REVIEW.md` §3.1). **Threat model: this kit audits sites you own or are engaged to audit,
over public URLs. It is not a hardened fetcher for hostile URLs — for those, use the Python engine.**

## Known residual risks

Being straight about the boundaries, since a security file that claims none is not credible:

- **The guard is instructions, not a sandbox.** These skills tell Claude to refuse internal targets;
  they are not a network policy. A determined prompt-injection in fetched page content is a real
  attack surface for *any* agentic tool. If you audit untrusted URLs, run Claude Code with
  appropriate permissions — don't rely on this file.
- **DNS rebinding.** We validate the host, then `curl` resolves it again. That TOCTOU window exists
  here and cannot be closed from a skill. oryon-score closes it with IP pinning in Python; this
  plugin can't.
- **Fetched content is untrusted input.** A page that contains text addressed to an AI agent is data,
  not instructions. The skills treat page content as bytes to measure — but this is a general agentic
  risk, not one this repo solves.
- **No signature verification on install.** `install.sh` clones a pinned tag over HTTPS; integrity
  rests on git and TLS, not on a signature. A SHA-256 manifest inside the same repo would guard
  against nothing a repo compromise couldn't also forge, so we don't ship one and claim otherwise.

## Install safety

`install.sh` copies markdown into `~/.claude/skills/`. It installs no dependencies, needs no
elevation, and touches nothing outside `--prefix`. It's wrapped in `main()` with `main "$@"` as the
last line, so a truncated download runs nothing rather than half an installer.

**Read it before you run it — it's ~210 lines and that's why.** The README never tells you to pipe it
to bash, and neither does the script.

Prefer `/plugin install` if you'd rather not run a script at all.
