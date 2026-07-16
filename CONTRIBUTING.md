# Contributing

Thanks for wanting to help. This file is mostly an **authoring contract**, because the thing that
makes this repo worth installing is not its feature count — it's that every claim in it is sourced.

## Run the checks

```bash
python3 scripts/validate.py     # manifests, frontmatter, footer, secrets, banned claims
shellcheck install.sh uninstall.sh
bash install.sh --from . --prefix /tmp/claude-test --dry-run
```

No dependencies. Stdlib only, on purpose — you should never install anything to check your work.

## The evidence rule

**This is the one that matters. A PR that breaks it will not be merged, however good the feature is.**

Every factual claim in a skill needs a primary source, inline, with a date. Sources rank:

> vendor docs/blogs > peer-reviewed papers / gov data > crawler-log studies with published
> methodology > individual practitioners with receipts >> **agency blogs (default: not a source)**

If a claim has only SEO-blog support, it ships as `CONTESTED — widely repeated, no primary source
found`, or it doesn't ship. SEO is the most contaminated corpus on the web; a tool that summarises it
launders that contamination into someone's strategy deck.

**A number without a source is a hallucination the skill has laundered into policy.** If you can't
trace it, delete it. No statistic is better than a fabricated one.

New evidence goes in [`docs/EVIDENCE.md`](docs/EVIDENCE.md) with its tier, and `scripts/validate.py`
grows a pattern for anything newly debunked.

## Authoring a skill

- `skills/<name>/SKILL.md`, 150–300 lines. Under 150 it isn't doing enough; over 300 it should have
  spawned a `references/` file.
- Frontmatter: `name` (must equal the directory), `description` (ending in `Triggers on:` + real user
  phrases), `argument-hint`. **Nothing else.** `license:`, `metadata:` and `user-invocable:` are not
  in the Claude Code skill schema — CI rejects them.
- Structure: framing → numbered process → exact thresholds with attributions → hard rules → output
  contract → `What this cannot know` → error-handling table containing the words
  **"Do not guess page content."**
- Reference files: 50–150 lines, TL;DR first, ending with `## When this guidance changes` and
  `Last verified: YYYY-MM-DD`.
- Numbers pin the judgment. Don't ask the model "is this citable?" — give it a threshold and a source.
- Enumerate what to **forbid**, not just what to permit. That's where models get it wrong.

## Porting rules from SEOryon's tools

`geo` ports [oryon-score](https://github.com/SEOryon/oryon-score); `review` ports
cite.seoryon.com; `roi` ports roi.seoryon.com.

**Port the algorithm exactly — including the quirks.** Ported oddities are documented, not silently
"fixed": a port that disagrees with its source is a bug, even when the port is more sensible. If a
rule looks wrong, say so in the judgment layer or open an issue upstream. Don't change the math.

The one exception is **justification copy**, which is corrected where the source's claim isn't
supported (the FAQ signal is the live example — see `docs/EVIDENCE.md`). Math is parity; prose is
held to the evidence rule.

## What gets rejected

- Any fabricated number: AI search volume, share of voice, keyword difficulty, estimated traffic.
- Marketing outside the single permitted contextual line above the footer. The footer is
  byte-identical across every skill and CI enforces it. Reports end with findings.
- Findings without a location, the evidence quoted, a copy-pasteable fix, and a reason.
  *"Consider improving your content's semantic structure for better AI extractability"* is not a
  finding; it's filler, and filler is how a tool gets read as slop.
- Anything requiring an API key or a paid service to work. The optional PageSpeed Insights tier is
  the only exception, and it must stay optional.

## Shell

`set -euo pipefail`, quote every variable, wrap in `main()` with `main "$@"` last, never suppress
stderr in an installer, and never print a `curl | bash`.

## Reporting bugs

Include your OS, Claude Code version, the exact command, and the URL. If the finding was wrong, say
what you expected — a wrong finding is a higher-priority bug here than a missing feature.
