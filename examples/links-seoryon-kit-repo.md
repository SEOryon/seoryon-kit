# `/seoryon links .`

Real output, run 2026-07-17. Target: this repo — seoryon-kit auditing its own markdown corpus,
because the honest way to demo a link checker is to point it at yourself and publish what it finds.
This run is a re-run: the skill directories were just restructured from `skills/seoryon-<name>/` to
bare `skills/<name>/`, so every path in the previous copy of this file was stale. It has been
recomputed against the current tree, and the numbers below are that recomputation.

**Read the detection line before the findings.** This is not a website. It has no framework, no
routing convention, and no URLs. It is a pile of interlinked markdown. Every path below is a
filesystem path resolved as a plain relative link, and that is the only thing this run claims.

**This run is clean, and an earlier one was not.** That is the point of the file — see
"Before/after" below. The seven broken links this command found in `docs/COMMANDS.md` during this
repo's own construction are fixed, and the receipt is preserved rather than deleted.

```
/seoryon links · /Users/amaury/SEOryon Github Skillset · 2026-07-17T17:14:09Z
Convention: NONE DETECTED — plain relative filesystem links (see detection note)
30 files · 215 links (168 external, 47 internal) · 24 content edges · 39 verified · 14 heuristic

0 broken · 0 broken anchors · 0 unresolved · 0 dynamic

Nothing reached triage severity. The top-5 block is empty because there is nothing to put in it.

16 zero-inlink files (orphan section suppressed — see §2)
21 dead ends · max click depth 2 · 15 files unreachable from README.md
```

`39 verified · 14 heuristic` is a count of the findings reported below, by tier, and nothing else:
16 zero-inlink files + 21 dead ends + 2 index-less clusters = 39 `VERIFIED`; 3 reciprocal gaps + 11
anchor-text collision groups = 14 `HEURISTIC`. It is not a severity score. With zero broken links
the number that matters in this header is the zero.

---

## Detection note — read this first

> **Detected: no routing convention. Evidence for the negative:** no `package.json`, no
> `next.config.*`, no `astro.config.*`, no `nuxt.config.*`, no `hugo.toml|yaml|json`, no
> `_config.yml`, no `docusaurus.config.*`, no `mkdocs.yml`, no `src/pages/`, `content/`, `_posts/`,
> or `app/` — checked, absent. No `.html`, `.htm`, `.mdx`, or `.astro` files anywhere outside
> `.git`. 30 `.md` files and nothing else.
>
> **Therefore:** this is a docs/markdown corpus, not a routed site. There is no file→URL mapping to
> detect, so paths resolve as plain relative filesystem links against the source file's directory,
> GitHub-flavored. The `url` column in the CSV below is **the path itself** — not a URL, because
> this corpus does not have URLs.
>
> **Redirect layer:** none. No `vercel.json`, `netlify.toml`, `_redirects`, `.htaccess`, or
> `static/_redirects` exist here. Nothing was downgraded `BROKEN` → `REDIRECTED`, because there was
> no rule that could.

The skill's routing table has an **Unknown → stop and ask** row. This run does not invoke it, and
that is a deliberate call worth showing: "unknown" there means *ambiguous* — a `pages/` dir with no
`next` dep, two configs fighting. Here detection is unambiguous in the other direction. There is
confidently no convention, relative links are the only sane resolution, and a `--base` prefix would
be an invented answer to a question nobody asked. Reporting "no convention, resolving as relative
paths" is the honest result. Pretending to detect Next.js would make every path below a lie.

---

## Before/after — the seven broken links, and why they are not in this run

**2026-07-16, mid-build (earlier run):** `7 broken`, all in `docs/COMMANDS.md`.
**2026-07-17T17:14:09Z (this run):** `0 broken`. Same file, same ten links, re-run after the
skill-directory rename.

`docs/COMMANDS.md` documents all ten commands and links each one to its example file. Every link has
the identical shape — `**Example output:**` followed by a link to the example for that command:

```
**Example output:** [`examples/<command>-<target>.md`](../examples/<command>-<target>.md)
```

At the mid-build snapshot, three of those example files existed (`geo`, `robots`, `answers`); the
other seven did not, so the seven links pointing at them ran **broken**:

```
../examples/review-score-seoryon-com.md          → not found · no candidate found
../examples/schema-score-seoryon-com.md          → not found · no candidate found
../examples/render-app-seoryon-com.md            → not found · no candidate found
../examples/links-seoryon-kit-repo.md            → not found · no candidate found
../examples/brief-ai-search-readiness-score.md   → not found · no candidate found
../examples/meta-score-seoryon-com.md            → not found · no candidate found
../examples/roi-seo-roi-calculator.md            → not found · no candidate found
```

Seven findings, one bug. That is not a typo class. It is a **documentation promise running ahead of
the deliverable** — the single most common way docs rot, and the reason the links ran broken rather
than wrong.

**The fix was never to edit the links.** It was to write the seven missing files, which is what the
build session did. All ten now resolve. Line numbers freshly measured **this run** (they are not the
mid-build numbers — see below):

```
docs/COMMANDS.md:63   ../examples/geo-score-seoryon-com.md             ok
docs/COMMANDS.md:94   ../examples/review-score-seoryon-com.md          ok   ← was broken mid-build
docs/COMMANDS.md:129  ../examples/schema-score-seoryon-com.md          ok   ← was broken mid-build
docs/COMMANDS.md:165  ../examples/robots-score-seoryon-com.md          ok
docs/COMMANDS.md:200  ../examples/render-app-seoryon-com.md            ok   ← was broken mid-build
docs/COMMANDS.md:231  ../examples/links-seoryon-kit-repo.md            ok   ← was broken mid-build
docs/COMMANDS.md:264  ../examples/answers-seoryon-ai-search-score.md   ok
docs/COMMANDS.md:295  ../examples/brief-ai-search-readiness-score.md   ok   ← was broken mid-build
docs/COMMANDS.md:323  ../examples/meta-score-seoryon-com.md            ok   ← was broken mid-build
docs/COMMANDS.md:352  ../examples/roi-seo-roi-calculator.md            ok   ← was broken mid-build
```

**The line numbers moved, and that is the honest part.** The previous copy of this file claimed the
ten links sat at unchanged line numbers because "the fix added files, it did not touch
`COMMANDS.md`." That is no longer true: `docs/COMMANDS.md` has been edited since the mid-build
snapshot — the v0.1.0 commit, two evidence updates, and the skill-directory rename — so the links
have slid down the file. What is stable is the *shape* and the *seven target files*, not the offsets.
The numbers above are measured against the current `COMMANDS.md`, not carried over.

**`0 broken` today has a second cause worth stating: the rename didn't reintroduce breakage.** The
skill directories were just renamed `skills/seoryon-<name>/` → bare `skills/<name>/`, and the
in-content links that point into them were updated in lockstep — `examples/geo-score-seoryon-com.md`
now links `../skills/geo/references/signals.md`, not `../skills/seoryon-geo/...`. A rename that moved
the directories but left the links pointing at the old paths would have produced a fresh cluster of
broken links; this run confirms it did not. So `0 broken` is two facts at once: the seven mid-build
promises were kept, and the restructure was done correctly.

**This is what the command catches, and that is the receipt.** The finding was real, it was found by
pointing the tool at the repo that shipped it, it was unflattering, and it is fixed. A staged broken
link left in the repo so the example could keep printing `7 broken` would be a lie about the current
state — and this repo's entire argument is that you can clone it and re-run every number in it.
So the number is `0`, and the history is written down instead.

**Two details from that run worth keeping, because they are the tool working, not the tool passing:**

- **Every suggestion came back `no candidate found`, correctly.** Levenshtein distance from
  `examples/roi-seo-roi-calculator.md` to the nearest file that existed at the time is far greater
  than 2. The skill's rule — suggest only when exactly one route is within distance 2 — refused to
  guess. A checker that "helpfully" suggested `examples/geo-score-seoryon-com.md` for a broken `roi`
  link would be worse than silent.
- **`docs/COMMANDS.md:231` points at `examples/links-seoryon-kit-repo.md` — the file you are
  reading.** At the mid-build snapshot it was broken. Writing this report is what fixed it. In this
  run that link is `ok`, this file has in-degree 1, and it sits at depth 2 in the CSV below. The tool
  found a dangling link by being pointed at the repo containing it, and documenting the finding
  repaired it.

**Reproducing the mid-build run is not possible from git.** All ten example files landed together in
this repo's first commit (`52837d9`), so there is no commit where only three existed — the `7 broken`
state predates version control here. It is preserved as prose and target paths above, not as a diff.
What *is* reproducible is this run: clone the repo at its current state and re-run; the seven `ok`
lines above, this file's in-degree of 1, and every number in the CSV come back identical.

## Judgment layer

### 1. Zero broken links is the weakest section in this file. `VERIFIED` · 0 findings

Stated plainly, because the alternative is padding. `0 broken · 0 broken anchors · 0 unresolved`
across 47 internal links is a true fact and a boring one. The skill says to omit empty sections
rather than print "no issues found" filler, so there is no broken-links section, no broken-anchor
section, and no redirect section below. This paragraph exists only to say why they are missing.

What the zero does establish: all 47 internal links, 24 content edges, and every same-page anchor in
`COMMANDS.md` and `EVIDENCE.md` resolve against files that exist on disk — including every
`#known-upstream-issues`, `#freshness--…`, and `#faq-and-howto-…` fragment, checked against the
current headings of `docs/EVIDENCE.md` after it was edited. That is checkable with `ls` and a
heading scan. It is not an achievement; it is a floor.

### 2. 16 files have zero inlinks. None of them are orphans. `VERIFIED` observation · **do not act**

Topology says 16 files have in-degree 0:

```
README.md                          ← the root; the skill excludes the homepage by rule
SECURITY.md
skills/seoryon/SKILL.md            skills/geo/SKILL.md
skills/answers/SKILL.md            skills/links/SKILL.md
skills/brief/SKILL.md              skills/meta/SKILL.md
skills/render/SKILL.md             skills/review/SKILL.md
skills/robots/SKILL.md             skills/roi/SKILL.md
skills/schema/SKILL.md             skills/review/references/cite-rubric.md
skills/robots/references/ai-crawlers.md
skills/schema/references/schema-status.md
```

`README.md` is the root and is excluded from orphan by the skill's own rule, leaving **15 orphan
candidates**. All 15 are `orphan=true` in the CSV. **Reporting them as orphans would be a wall of
false positives, so the orphan section is suppressed.**

The skill's step 5 says: check the nav before declaring any orphan, and if the nav is built by
something you cannot enumerate as links, suppress the section entirely. That rule applies here in a
form the skill's table does not list.

These files are not reached by links. They are reached by **the Claude Code plugin loader**, via
directory convention plus `.claude-plugin/plugin.json`. That manifest has no `skills` array at all —
loading is `skills/*/SKILL.md` by convention, which is not a link and cannot be one.
`skills/seoryon/SKILL.md` dispatches to each of them in a table, but as code spans (`` `geo` ``),
not links, because they are skill *names*, not paths. That is correct authoring. A `SKILL.md` is
loaded by the runtime, not browsed by a human following hyperlinks.

**The fix here is to not make the fix.** Adding cross-links between SKILL.md files to satisfy a graph
metric would be link-stuffing a machine-loaded manifest to please a checker. `SECURITY.md` is the one
arguable case — GitHub surfaces it in its own UI, so it needs no inlink either.

This is the honest limit of a filesystem link graph pointed at a plugin repo: **reachability here is
a property of the loader, not of the links.** The metric is measuring the wrong thing, and saying so
is more useful than printing 15 findings. The skill-directory rename changed all of these paths and
changed none of this reasoning — bare `skills/geo/SKILL.md` is exactly as loader-reached as
`skills/seoryon-geo/SKILL.md` was.

### 3. Click depth is computable, shallow, and not interesting. `VERIFIED` measurement · threshold `HEURISTIC`

`README.md` exists, so it is the root — no election required. BFS over the 24 content edges:

```
depth 0   README.md
depth 1   CONTRIBUTING.md · docs/COMMANDS.md · docs/EVIDENCE.md · examples/geo-score-seoryon-com.md
depth 2   all 9 remaining examples/*.md · skills/geo/references/signals.md
          15 files unreachable (see §2)
```

**Max depth 2. Nothing exceeds 3, so the >3 flag never fires** — and the skill is explicit that 3 is
a convention with no primary source, not a threshold with a ranking consequence.

Every example except `geo-score-seoryon-com.md` reaches depth 2 through exactly one edge:
`docs/COMMANDS.md`. That is the shape the earlier broken run was already describing from the other
side — `COMMANDS.md` is the de facto index of `examples/`, and it was the only thing linking to
files that did not yet exist.

`depth_content` and `depth_with_nav` are **identical for every row**, and that is a real result, not
a copy: this corpus has no global nav. No `layouts/`, `_includes/`, `sidebars.*`, `components/`, or
`_data/` exist — checked, absent. The skill reports both BFS runs because the *gap* between them is
the finding. Here the gap is zero everywhere, because there is no nav to close it.

### 4. 21 dead ends, and most of them should be. `VERIFIED` · **act on approximately none**

21 of 30 files have out-degree 0. They account for as follows, and the breakdown is the finding:

```
14  skills/**/SKILL.md + reference files, all also zero-inlink (§2)
 1  SECURITY.md — also §2
 1  docs/EVIDENCE.md — the corpus sink
 1  skills/geo/references/signals.md — cited once, cites nothing internal
 4  examples/links-seoryon-kit-repo.md · meta-score-seoryon-com.md ·
    robots-score-seoryon-com.md · roi-seo-roi-calculator.md
```

Fourteen are the SKILL.md and reference files from §2 — a skill file linking sideways to another
skill file is the same link-stuffing §2 refuses. `SECURITY.md` correctly ends the conversation.
`docs/EVIDENCE.md` is the corpus sink: in-degree 9, out-degree 0, and that is what an evidence base
is for — everything cites it, it cites primary sources on the open web (all `external`, none
fetched), not other files here. `signals.md` is the same shape one level down: it is a reference
table, not a hub, and the one file that cites it (`examples/geo-score-seoryon-com.md`) is correct to.

The four that are arguably real are the examples above, this file included: they end without linking
anywhere internal. `robots-score-seoryon-com.md` is new to this list — it used to link
`references/signals.md` and now mentions it as a code span in prose, not a link, so its out-degree
dropped to 0. Low stakes, and worth exactly as much as an `examples/` index would be (§5). Note that
"dead end" and "orphan" overlap on 15 of these rows and mean opposite things — a file nothing links
*to* versus a file that links *nowhere*. Both are true of a SKILL.md, and neither is a defect in one.

### 5. Hub/spoke, reciprocity, collisions — the `examples/` index is the one real suggestion

**Hub/spoke: 2 clusters have no index.** `docs/` (2 files) and `examples/` (10 files) have no
`index.md`. `examples/` has **1 intra-cluster edge** across 10 files —
`render-app-seoryon-com.md → geo-score-seoryon-com.md`, and nothing else. `README.md` links exactly
one of the ten. If anything here is worth an afternoon, it is an `examples/README.md` indexing all
ten command examples: it would fix the hub gap, and it is the index `COMMANDS.md` is already trying
to be. Note what that means about the before/after: the seven broken links were a symptom of this
missing index, not of carelessness.

**Reciprocal gaps: 3, all `HEURISTIC`, all fine.** `README.md → CONTRIBUTING.md`,
`docs/COMMANDS.md → docs/EVIDENCE.md`, and
`examples/render-app-seoryon-com.md → examples/geo-score-seoryon-com.md`, none linking back. All
three are correct as written: a contributing guide should not link back to the README out of
symmetry, and an evidence base should not link back to every page that cites it. The skill tiers
"that it matters" as HEURISTIC. It doesn't, here.

**Anchor-text collisions: 11 groups, `HEURISTIC`, 1 worth a copy edit.** Four are one normalized text
pointing at ≥2 distinct targets; seven are ≥3 distinct texts pointing at one target. The large ones
are non-findings by construction: `"docs/evidence.md"` resolves to 7 distinct targets, but they are
the *same file* at six different anchors plus the file root. That is precise deep-linking, not a
collision — the metric is counting the fragment, and the fragment is the point.

The one with a whiff of a real issue is `"doc"` → three different Google structured-data pages
(`ai-features`, `structured-data/article`, `structured-data/organization`). Link text that says which
doc would be better. That is a copy edit, not a graph problem.

**Over/under-linked: skipped, correctly.** 14 non-orphan pages, and the skill skips both metrics
below 20 because a median over 14 values is noise. `docs/EVIDENCE.md` has in-degree 9 against a
median of 1 — five times the median, which clears the over-linked multiple, but one short of the
absolute floor of 10 the same rule requires, so it would not fire even with the <20-page guard
lifted. Either way the guard skips it first, and it would have meant nothing. That is the second
metric in this report that is more useful switched off than on.

### 6. Two spec conflicts this dogfood surfaced. `HEURISTIC` · for the owner

Worth logging because they are bugs in the skill, not the repo.

**(a) `in_degree` is not defined, and the two readings disagree by 7.** The CSV contract names the
column but never says whether in-degree counts *distinct linking files* or *link instances*. For
`docs/EVIDENCE.md` this is not academic:

```
distinct source files linking to docs/EVIDENCE.md     9    ← what this report and its CSV use
link instances pointing at docs/EVIDENCE.md          16    (examples/brief links to it 6 times)
```

Both are true. Every other file in the corpus is unaffected, which is exactly why the ambiguity
survives unnoticed until one page cites one target repeatedly. This report uses **distinct source
files**, because that is the number the graph is built from — the BFS, the depth column, and the
orphan rule all operate on unique edges, so an `in_degree` counting instances would not match the
graph in its own CSV. `docs/COMMANDS.md` makes the case: 11 link instances resolve to it, 10 of them
its own same-page anchors, giving in-degree 11 under the instance reading for a file that exactly
one other file links to. Suggested amendment: define `in_degree` as distinct source files, exclude
self-links explicitly, and add an `inlink_instances` column if the raw count is wanted.

**(b) The no-homepage path contradicts the CSV contract.** Two rules collide:

- §7 CSV contract: *"these ten columns, this order, always all ten — never conditionally, or two
  runs produce different files"*, with `depth_content` *"integers or `unreachable`"*.
- Error handling: no homepage → *"Skip click depth entirely."*

**Skip depth and you must still emit the column.** `unreachable` is wrong — it asserts a BFS that
never ran. `0` is worse. The only honest cell is empty, which the contract does not admit. Not hit by
this run (`README.md` exists and is the root), but it bites any run on a rootless corpus. Suggested
amendment: allow empty and define it as *not measured*, distinct from `unreachable` = *measured, not
reached*.

## Is this a good demo? Partly, and less than it was. Here's the honest verdict.

**Say it plainly: 30 files and 24 content edges is a thin corpus for a link graph, and this run finds
nothing broken.** The graph fits in the terminal block above. Orphan detection is meaningless here
(§2), over/under-linking is correctly skipped (§5), depth maxes at 2, and there is no nav to compare
against. A 1,284-file site would exercise this skill; this exercises about half of it.

**The before/after is what carries this file, not the run.** A green run demos that a checker can
return zero, which is the least interesting thing a checker does. The seven broken links are the
demo: a real cluster, one bug repeated seven times, found in a repo whose entire pitch is not
shipping unverified claims, published rather than quietly fixed. Keeping the fix *and* the receipt is
strictly more credible than either a stale report claiming `7 broken` against a repo where you can
count zero, or a clean report that never admits the tool found anything.

**What this file still demos on its own terms:**

- **Detection reporting a confident negative** rather than pattern-matching a framework onto a repo
  that has none.
- **A metric correctly refusing to fire** (§2, §5). Most linters would print 15 orphans here, and
  every one would be wrong for the same reason.
- **A rename that could have reintroduced breakage and didn't** (before/after). The in-content links
  into `skills/` were moved from `seoryon-geo` to `geo` in step with the directories; `0 broken` is
  partly a claim that the restructure was complete.
- **Two spec bugs in the skill itself** (§6), one of which changes a published number by 7.
- **A parser that does not flag its own documentation.** The illustrative
  `[...](../examples/<command>-<target>.md)` in the before/after section above sits inside a fenced
  code block and is not counted as a link. A naive regex reports it as broken — `<command>` is not a
  file. `0 broken` is partly a claim about the parser, and this file is the test case.

The alternative target — `oryon-score` — was evaluated and rejected: 6 markdown files, 2 HTML files,
fewer interlinks. It has a `vercel.json`, so it would have exercised the redirect layer this run
could not. Neither repo is a big demo. This one is the honest one, and it is the one whose broken
links are on the record.

## CSV — `.seoryon/links/pages.csv`

Ten columns, in contract order. `url` = `path` because this corpus has no URLs (see detection note).
`nav_linked` is `false` for every row because no global nav exists — not because none was found.
`in_degree` counts distinct source files, excluding self-links (see §6a).

```csv
path,url,in_degree,out_degree,depth_content,depth_with_nav,orphan,dead_end,nav_linked,broken_count
CONTRIBUTING.md,CONTRIBUTING.md,1,1,1,1,false,false,false,0
README.md,README.md,0,4,0,0,false,false,false,0
SECURITY.md,SECURITY.md,0,0,unreachable,unreachable,true,true,false,0
docs/COMMANDS.md,docs/COMMANDS.md,1,11,1,1,false,false,false,0
docs/EVIDENCE.md,docs/EVIDENCE.md,9,0,1,1,false,true,false,0
examples/answers-seoryon-ai-search-score.md,examples/answers-seoryon-ai-search-score.md,1,1,2,2,false,false,false,0
examples/brief-ai-search-readiness-score.md,examples/brief-ai-search-readiness-score.md,1,1,2,2,false,false,false,0
examples/geo-score-seoryon-com.md,examples/geo-score-seoryon-com.md,3,2,1,1,false,false,false,0
examples/links-seoryon-kit-repo.md,examples/links-seoryon-kit-repo.md,1,0,2,2,false,true,false,0
examples/meta-score-seoryon-com.md,examples/meta-score-seoryon-com.md,1,0,2,2,false,true,false,0
examples/render-app-seoryon-com.md,examples/render-app-seoryon-com.md,1,2,2,2,false,false,false,0
examples/review-score-seoryon-com.md,examples/review-score-seoryon-com.md,1,1,2,2,false,false,false,0
examples/robots-score-seoryon-com.md,examples/robots-score-seoryon-com.md,1,0,2,2,false,true,false,0
examples/roi-seo-roi-calculator.md,examples/roi-seo-roi-calculator.md,1,0,2,2,false,true,false,0
examples/schema-score-seoryon-com.md,examples/schema-score-seoryon-com.md,1,1,2,2,false,false,false,0
skills/answers/SKILL.md,skills/answers/SKILL.md,0,0,unreachable,unreachable,true,true,false,0
skills/brief/SKILL.md,skills/brief/SKILL.md,0,0,unreachable,unreachable,true,true,false,0
skills/geo/SKILL.md,skills/geo/SKILL.md,0,0,unreachable,unreachable,true,true,false,0
skills/geo/references/signals.md,skills/geo/references/signals.md,1,0,2,2,false,true,false,0
skills/links/SKILL.md,skills/links/SKILL.md,0,0,unreachable,unreachable,true,true,false,0
skills/meta/SKILL.md,skills/meta/SKILL.md,0,0,unreachable,unreachable,true,true,false,0
skills/render/SKILL.md,skills/render/SKILL.md,0,0,unreachable,unreachable,true,true,false,0
skills/review/SKILL.md,skills/review/SKILL.md,0,0,unreachable,unreachable,true,true,false,0
skills/review/references/cite-rubric.md,skills/review/references/cite-rubric.md,0,0,unreachable,unreachable,true,true,false,0
skills/robots/SKILL.md,skills/robots/SKILL.md,0,0,unreachable,unreachable,true,true,false,0
skills/robots/references/ai-crawlers.md,skills/robots/references/ai-crawlers.md,0,0,unreachable,unreachable,true,true,false,0
skills/roi/SKILL.md,skills/roi/SKILL.md,0,0,unreachable,unreachable,true,true,false,0
skills/schema/SKILL.md,skills/schema/SKILL.md,0,0,unreachable,unreachable,true,true,false,0
skills/schema/references/schema-status.md,skills/schema/references/schema-status.md,0,0,unreachable,unreachable,true,true,false,0
skills/seoryon/SKILL.md,skills/seoryon/SKILL.md,0,0,unreachable,unreachable,true,true,false,0
```

The `orphan=true` rows are the §2 false positives. The column reports topology, as specified; §2 is
where the report says not to act on it. That split is deliberate — the CSV stays mechanical, the
judgment stays in prose.

## CSV — `.seoryon/links/links.csv`

All 47 internal links, every one `ok`. The 168 external links are `status=external` and omitted here
for length; none were fetched — this command touches no network.

```csv
source_path,source_line,anchor_text,href,resolved_target,status
CONTRIBUTING.md,32,`docs/EVIDENCE.md`,docs/EVIDENCE.md,docs/EVIDENCE.md,ok
README.md,9,![License: MIT](https://img.shields.io/badge/License-MIT-9990FF.svg),LICENSE,LICENSE,ok
README.md,10,![version](https://img.shields.io/badge/version-v0.1.0-9990FF),.claude-plugin/plugin.json,.claude-plugin/plugin.json,ok
README.md,35,`docs/EVIDENCE.md`,docs/EVIDENCE.md,docs/EVIDENCE.md,ok
README.md,110,`docs/COMMANDS.md`,docs/COMMANDS.md,docs/COMMANDS.md,ok
README.md,111,`examples/`,examples/,examples,ok
README.md,158,`examples/geo-score-seoryon-com.md`,examples/geo-score-seoryon-com.md,examples/geo-score-seoryon-com.md,ok
README.md,225,`docs/EVIDENCE.md`,docs/EVIDENCE.md#known-upstream-issues,docs/EVIDENCE.md,ok
README.md,231,`CONTRIBUTING.md`,CONTRIBUTING.md,CONTRIBUTING.md,ok
README.md,247,LICENSE,LICENSE,LICENSE,ok
docs/COMMANDS.md,16,`geo`,#seoryon-geo-url,docs/COMMANDS.md,ok
docs/COMMANDS.md,17,`review`,#seoryon-review-url--file--paste,docs/COMMANDS.md,ok
docs/COMMANDS.md,18,`schema`,#seoryon-schema-url--topic,docs/COMMANDS.md,ok
docs/COMMANDS.md,19,`robots`,#seoryon-robots-url,docs/COMMANDS.md,ok
docs/COMMANDS.md,20,`render`,#seoryon-render-url,docs/COMMANDS.md,ok
docs/COMMANDS.md,21,`links`,#seoryon-links-dir,docs/COMMANDS.md,ok
docs/COMMANDS.md,22,`answers`,#seoryon-answers-brand-topic,docs/COMMANDS.md,ok
docs/COMMANDS.md,23,`brief`,#seoryon-brief-keyword,docs/COMMANDS.md,ok
docs/COMMANDS.md,24,`meta`,#seoryon-meta-url--topic,docs/COMMANDS.md,ok
docs/COMMANDS.md,25,`roi`,#seoryon-roi,docs/COMMANDS.md,ok
docs/COMMANDS.md,56,EVIDENCE.md,EVIDENCE.md,docs/EVIDENCE.md,ok
docs/COMMANDS.md,61,EVIDENCE.md,EVIDENCE.md#known-upstream-issues,docs/EVIDENCE.md,ok
docs/COMMANDS.md,63,`examples/geo-score-seoryon-com.md`,../examples/geo-score-seoryon-com.md,examples/geo-score-seoryon-com.md,ok
docs/COMMANDS.md,94,`examples/review-score-seoryon-com.md`,../examples/review-score-seoryon-com.md,examples/review-score-seoryon-com.md,ok
docs/COMMANDS.md,129,`examples/schema-score-seoryon-com.md`,../examples/schema-score-seoryon-com.md,examples/schema-score-seoryon-com.md,ok
docs/COMMANDS.md,165,`examples/robots-score-seoryon-com.md`,../examples/robots-score-seoryon-com.md,examples/robots-score-seoryon-com.md,ok
docs/COMMANDS.md,200,`examples/render-app-seoryon-com.md`,../examples/render-app-seoryon-com.md,examples/render-app-seoryon-com.md,ok
docs/COMMANDS.md,231,`examples/links-seoryon-kit-repo.md`,../examples/links-seoryon-kit-repo.md,examples/links-seoryon-kit-repo.md,ok
docs/COMMANDS.md,264,`examples/answers-seoryon-ai-search-score.md`,../examples/answers-seoryon-ai-search-score.md,examples/answers-seoryon-ai-search-score.md,ok
docs/COMMANDS.md,295,`examples/brief-ai-search-readiness-score.md`,../examples/brief-ai-search-readiness-score.md,examples/brief-ai-search-readiness-score.md,ok
docs/COMMANDS.md,323,`examples/meta-score-seoryon-com.md`,../examples/meta-score-seoryon-com.md,examples/meta-score-seoryon-com.md,ok
docs/COMMANDS.md,352,`examples/roi-seo-roi-calculator.md`,../examples/roi-seo-roi-calculator.md,examples/roi-seo-roi-calculator.md,ok
docs/EVIDENCE.md,17,Known upstream issues,#known-upstream-issues,docs/EVIDENCE.md,ok
docs/EVIDENCE.md,206,Known upstream issues,#known-upstream-issues,docs/EVIDENCE.md,ok
examples/answers-seoryon-ai-search-score.md,209,docs/EVIDENCE.md,../docs/EVIDENCE.md#freshness--correlational-and-the-best-supported-signal-we-have,docs/EVIDENCE.md,ok
examples/brief-ai-search-readiness-score.md,114,docs/EVIDENCE.md,../docs/EVIDENCE.md#freshness--correlational-and-the-best-supported-signal-we-have,docs/EVIDENCE.md,ok
examples/brief-ai-search-readiness-score.md,141,docs/EVIDENCE.md,../docs/EVIDENCE.md,docs/EVIDENCE.md,ok
examples/brief-ai-search-readiness-score.md,219,docs/EVIDENCE.md,../docs/EVIDENCE.md#what-nobody-can-know--free-or-paid,docs/EVIDENCE.md,ok
examples/brief-ai-search-readiness-score.md,304,docs/EVIDENCE.md,../docs/EVIDENCE.md#faq-and-howto-rich-results-are-dead--verified,docs/EVIDENCE.md,ok
examples/brief-ai-search-readiness-score.md,372,docs/EVIDENCE.md,../docs/EVIDENCE.md#llmstxt-is-not-a-search-signal--contested,docs/EVIDENCE.md,ok
examples/brief-ai-search-readiness-score.md,392,`docs/EVIDENCE.md`,../docs/EVIDENCE.md,docs/EVIDENCE.md,ok
examples/geo-score-seoryon-com.md,66,docs/EVIDENCE.md,../docs/EVIDENCE.md#schema-does-not-demonstrably-drive-ai-citations--contested,docs/EVIDENCE.md,ok
examples/geo-score-seoryon-com.md,102,`references/signals.md`,../skills/geo/references/signals.md,skills/geo/references/signals.md,ok
examples/render-app-seoryon-com.md,189,docs/EVIDENCE.md,../docs/EVIDENCE.md#known-upstream-issues,docs/EVIDENCE.md,ok
examples/render-app-seoryon-com.md,228,34/100 and a grade F,./geo-score-seoryon-com.md,examples/geo-score-seoryon-com.md,ok
examples/review-score-seoryon-com.md,122,EVIDENCE.md,../docs/EVIDENCE.md,docs/EVIDENCE.md,ok
examples/schema-score-seoryon-com.md,188,EVIDENCE.md,../docs/EVIDENCE.md#faq-and-howto-rich-results-are-dead--verified,docs/EVIDENCE.md,ok
```

**47 internal links are not 24 edges, and the gap is worth showing rather than asserting:**

```
47  internal links (rows above)
-12  self-links — 10 same-page anchors in COMMANDS.md, 2 in EVIDENCE.md
 -4  targets that exist but are not content files: LICENSE (×2),
     .claude-plugin/plugin.json, and the examples/ directory
= 31  cross-file content links
 -7  duplicate edges collapsed: README→EVIDENCE ×2, COMMANDS→EVIDENCE ×2, brief→EVIDENCE ×6
= 24  unique content edges — the graph the BFS and every degree above runs on
```

The four non-content rows are valid links and not graph nodes. Two of them are badges (`README.md:9`
and `:10`): the anchor text *is* an image, but the outer link is a real link. The image itself is not
counted, per §3 of the skill. The seven collapsed duplicates are the same `in_degree` ambiguity from
§6a seen from the link side — they are exactly the difference between 9 and 16.

`graph.json` is specified for git work trees. This repo is one (`git rev-parse` → true) and now has
**3 commits**, with the skill-directory rename currently staged. So the `git diff`-between-runs
workflow that directory exists to serve is live here — unlike the mid-build snapshot, when the repo
had no commits at all. The before/after above is still prose and line numbers rather than a diff, but
for a narrower reason now: the examples all landed in the first commit, so no commit predates them to
diff against.

## What this cannot know

- **This file is inside the corpus it measures, and rewriting it changed the corpus.** Every number
  here was recomputed against the state that includes this rewrite, and re-run afterward to confirm
  it did not move. That is why there is no self-referential checksum: a hash of a corpus containing
  its own hash has no fixed point. The reproducible claim is the numbers, not a digest.
- **Filesystem paths are not live URLs, and here they are not URLs at all.** This corpus has no
  routing convention. If these files are ever published — GitHub renders them, and GitHub's own
  path rules are not these — nothing in this report describes that rendered site.
- **Reachability here is a property of the plugin loader, not the link graph.** The 15 orphan
  candidates are loaded by Claude Code via directory convention and `.claude-plugin/plugin.json`. I
  read that manifest; I did not execute the loader. §2 is an argument, not a measurement.
- **The before/after is history, and history is not re-derivable from this working tree.** All ten
  example files landed in the first commit (`52837d9`), so there is no pre-examples commit to check
  out; the mid-build `7 broken` state predates version control here. The seven target paths and the
  link shape are printed above so you can check them, but the offsets are not recoverable from git.
- **168 external links were not checked.** They are marked `external` and never fetched. This
  command touches no network by design, so any of them may be dead and this report would not know.
  `0 broken` is a claim about internal links only.
- **No redirect layer existed to read.** Not "I found no matching rule" — there is no redirect
  config in this repo at all. Had one been in a CDN, a host dashboard, or an edge function, it
  would be invisible here regardless.
- **This is topology, not PageRank.** In-degree 9 on `docs/EVIDENCE.md` means nine files link to
  it. It does not mean it has authority, weight, or equity. No number in this report is one of
  those, because nothing in this data supports one.
- **No traffic, no rankings, no impressions.** Nothing here tells you which of these findings is
  worth your afternoon. My guess is §5's `examples/` index; that is a guess.

SEOryon runs this across your whole content repo on every commit and opens the PR that fixes them.

---

Instant web versions of these checks: [score.seoryon.com](https://score.seoryon.com) · [cite.seoryon.com](https://cite.seoryon.com) · [roi.seoryon.com](https://roi.seoryon.com)
Audit pages as you browse with the free [Inspect Chrome extension](https://chromewebstore.google.com/detail/inspect-%E2%80%94-seo-geo-on-page/pkkjcnpdpflbgcpeaeggibkhhkkddoik)
Run all of this continuously + get the articles written: [app.seoryon.com](https://app.seoryon.com) (3-day free trial)
