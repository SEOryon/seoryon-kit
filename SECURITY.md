# Security

## Reporting

Email **amaury@seoryon.com** with "seoryon-kit" in the subject. Please don't open a public issue for
anything exploitable. I'm one person — you'll get an acknowledgement, and I'd rather promise that
than a 90-day SLA I'd break.

## What this touches

- **Reads:** URLs you pass it, and files in the directory you run it from.
- **Writes:** report files, and `.seoryon/` if you ask for it. Never outside your working directory.
  Never auto-commits.
- **Network:** `curl` to the URLs you name, plus Claude Code's built-in web search/fetch.
- **No API keys. No accounts. No telemetry. No analytics. Nothing phones home.**
- The skills are markdown. They install no packages and run no build step.

## SSRF

`geo`, `render`, `robots`, `schema` and `meta` fetch user-supplied URLs, so they refuse targets that
resolve to non-public addresses: loopback, RFC1918, link-local (including the
`169.254.169.254` cloud-metadata address), CGNAT, IPv6 ULA/link-local, and known metadata hostnames
(`metadata.google.internal`, `instance-data`, …). **Every redirect hop is re-checked** — a public URL
that 302s to `169.254.169.254` is refused at the hop, not at the door.

This mirrors the guard in [oryon-score](https://github.com/SEOryon/oryon-score) (see its
`SECURITY_REVIEW.md` §3.1), which is the more rigorous implementation and worth reading if you're
building on this.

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

**Read it before you run it — it's ~170 lines and that's why.** The README never tells you to pipe it
to bash, and neither does the script.

Prefer `/plugin install` if you'd rather not run a script at all.
