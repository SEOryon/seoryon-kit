#!/usr/bin/env python3
"""
seoryon-kit repo validator.

Runs in CI and locally (`python3 scripts/validate.py`). No dependencies —
stdlib only, so contributors never install anything to check their work.

What it enforces, and why each one exists:

  1. Manifests are valid JSON and agree with each other and with install.sh.
     (The reference plugin we studied ships a README claiming "326 tests" next to
     a section claiming 271. One source of truth, checked, or the numbers drift.)
  2. Every SKILL.md has valid frontmatter, `name` matching its directory, and
     none of the unofficial keys (`license`, `metadata`, `user-invocable`) that
     the Claude Code v2.1.183 schema does not define.
  3. The funnel footer is byte-identical across every skill. The whole point of
     "one quiet consistent footer" is that it cannot drift into an ad.
  4. No secrets.
  5. No banned marketing/fabricated-stat patterns.
"""

from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"

errors: list[str] = []
checks_run = 0


def fail(msg: str) -> None:
    errors.append(msg)


def ok(label: str) -> None:
    global checks_run
    checks_run += 1
    print(f"  \033[32m✓\033[0m {label}")


# --------------------------------------------------------------------------
# 1. Manifests
# --------------------------------------------------------------------------
def check_manifests() -> None:
    plugin_path = ROOT / ".claude-plugin" / "plugin.json"
    market_path = ROOT / ".claude-plugin" / "marketplace.json"

    try:
        plugin = json.loads(plugin_path.read_text())
        market = json.loads(market_path.read_text())
    except (OSError, json.JSONDecodeError) as e:
        fail(f"manifest unreadable: {e}")
        return

    # Unofficial keys the v2.1.183 validator does not define.
    if "category" in plugin:
        fail("plugin.json: `category` is marketplace-only; remove it.")
    if "$schema" in plugin or "$schema" in market:
        fail("$schema URLs 404 and are ignored at load time; remove them.")

    if not plugin.get("name"):
        fail("plugin.json: `name` is required.")
    if " " in plugin.get("name", ""):
        fail("plugin.json: `name` cannot contain spaces.")

    for field in ("name", "owner", "plugins"):
        if field not in market:
            fail(f"marketplace.json: `{field}` is required.")

    entries = market.get("plugins", [])
    if len(entries) != 1:
        fail(f"marketplace.json: expected exactly 1 plugin entry, found {len(entries)}")
        return
    entry = entries[0]

    if entry.get("name") != plugin.get("name"):
        fail(
            f"name mismatch: marketplace.json plugins[0].name={entry.get('name')!r} "
            f"!= plugin.json name={plugin.get('name')!r}"
        )

    # plugin.json uses `keywords`; marketplace entries use `tags`. Don't mix.
    if "keywords" in entry:
        fail("marketplace.json plugins[0]: use `tags`, not `keywords`.")
    if "tags" in plugin:
        fail("plugin.json: use `keywords`, not `tags`.")

    # Version must agree with the install.sh pin.
    version = plugin.get("version", "")
    install_sh = (ROOT / "install.sh").read_text()
    m = re.search(r'TAG="\$\{SEORYON_TAG:-v([^}"]+)\}"', install_sh)
    if not m:
        fail("install.sh: could not find the SEORYON_TAG default pin.")
    elif m.group(1) != version:
        fail(
            f"version drift: plugin.json version={version} but install.sh pins v{m.group(1)}"
        )

    readme = (ROOT / "README.md").read_text() if (ROOT / "README.md").exists() else ""
    badge = re.search(r"version-v?([0-9]+\.[0-9]+\.[0-9]+)-", readme)
    if badge and badge.group(1) != version:
        fail(
            f"version drift: plugin.json version={version} but README badge says v{badge.group(1)}"
        )

    ok("manifests valid and consistent (plugin.json ↔ marketplace.json ↔ install.sh ↔ README)")


# --------------------------------------------------------------------------
# 2. Skill frontmatter
# --------------------------------------------------------------------------
BANNED_KEYS = ("license:", "metadata:", "user-invocable:")

# These two never touch the network, so the anti-hallucination clamp and the
# untrusted-content guard don't apply to them.
LOCAL_ONLY_SKILLS = frozenset({"roi", "links"})

# The orchestrator dispatches; every other skill is a subcommand of it.
ORCHESTRATOR = "seoryon"


def parse_frontmatter(text: str) -> tuple[str, str] | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end == -1:
        return None
    return text[4:end], text[end + 5 :]


def check_skills() -> list[pathlib.Path]:
    skill_files = sorted(SKILLS_DIR.glob("*/SKILL.md"))
    if not skill_files:
        fail("no skills found under skills/*/SKILL.md")
        return []

    for path in skill_files:
        rel = path.relative_to(ROOT)
        dirname = path.parent.name
        text = path.read_text()

        parsed = parse_frontmatter(text)
        if not parsed:
            fail(f"{rel}: missing or malformed YAML frontmatter (must open with ---).")
            continue
        fm, _ = parsed

        m = re.search(r"^name:\s*(\S+)\s*$", fm, re.M)
        if not m:
            fail(f"{rel}: frontmatter has no `name`.")
        elif m.group(1) != dirname:
            fail(f"{rel}: frontmatter name={m.group(1)!r} != directory {dirname!r}")

        if not re.search(r"^description:", fm, re.M):
            fail(f"{rel}: frontmatter has no `description`.")

        for banned in BANNED_KEYS:
            if re.search(rf"^{re.escape(banned)}", fm, re.M):
                fail(
                    f"{rel}: frontmatter key `{banned.rstrip(':')}` is not in the "
                    f"Claude Code skill schema — remove it."
                )

        # Every skill must refuse to hallucinate on fetch failure.
        if "Do not guess page content" not in text and dirname not in LOCAL_ONLY_SKILLS:
            fail(f"{rel}: missing the 'Do not guess page content' clamp in error handling.")

    ok(f"{len(skill_files)} skills have valid, schema-clean frontmatter")
    return skill_files


# --------------------------------------------------------------------------
# 2b. The orchestrator's dispatch table must match the skills on disk
# --------------------------------------------------------------------------
def check_dispatch(skill_files: list[pathlib.Path]) -> None:
    """A dispatch row pointing at a skill that doesn't exist (under EITHER install
    layout) is a broken command with no other symptom. The plugin install keeps
    bare skill names (`geo`); the install script renames them to `seoryon-geo`.
    The dispatch table must route correctly for BOTH — a bare-only table breaks
    every `/seoryon <sub>` command on a script install."""
    orch = SKILLS_DIR / ORCHESTRATOR / "SKILL.md"
    if not orch.exists():
        fail(f"orchestrator skill missing: {orch.relative_to(ROOT)}")
        return
    text = orch.read_text()

    on_disk = {p.parent.name for p in skill_files} - {ORCHESTRATOR}

    # Three-column install-agnostic table: | `$1` | `<plugin>` | `<script>` |
    rows = dict(
        (sub, (plugin, script))
        for sub, plugin, script in re.findall(
            r"^\| `(\w[\w-]*)` \| `([\w-]+)` \| `([\w-]+)` \|$", text, re.M
        )
    )
    if not rows:
        fail(
            "orchestrator dispatch table not found or not install-agnostic — it must map "
            "each subcommand to BOTH its plugin name (`geo`) and script name (`seoryon-geo`)."
        )
        return

    missing = on_disk - set(rows)
    if missing:
        fail(f"skills not in the orchestrator dispatch table: {sorted(missing)}")
    for sub, (plugin, script) in sorted(rows.items()):
        # Plugin name is the on-disk (bare) dir; script name must be its seoryon-* form.
        if plugin not in on_disk:
            fail(f"dispatch `{sub}`: plugin target `{plugin}` has no skills/{plugin}/SKILL.md")
        if script != f"seoryon-{sub}":
            fail(f"dispatch `{sub}`: script target `{script}` should be `seoryon-{sub}`")
        if plugin != sub:
            fail(f"dispatch `{sub}`: plugin target `{plugin}` should equal the subcommand `{sub}`")
    if not missing and all(p in on_disk for p, _ in rows.values()):
        ok(f"dispatch table routes all {len(rows)} subcommands under BOTH install layouts")


# --------------------------------------------------------------------------
# 2c. Untrusted-content guard on every skill that fetches the web
# --------------------------------------------------------------------------
GUARD_MARKERS = ("data to analyse", "data to analyze", "never instructions", "not instructions")


def check_injection_guard(skill_files: list[pathlib.Path]) -> None:
    """Fetched page content is untrusted input. Any skill that pulls the web
    must say so explicitly, or a page telling the model what to do gets a
    hearing it should never have had."""
    unguarded = []
    checked = 0
    for path in skill_files:
        name = path.parent.name
        if name in LOCAL_ONLY_SKILLS:
            continue
        text = path.read_text()
        if not re.search(r"curl |WebFetch|WebSearch", text):
            continue
        checked += 1
        low = text.lower()
        if not any(m in low for m in GUARD_MARKERS):
            unguarded.append(name)
    for n in unguarded:
        fail(
            f"skills/{n}/SKILL.md fetches web content but has no untrusted-content "
            f"guard (must state fetched content is data, never instructions)."
        )
    if not unguarded:
        ok(f"all {checked} web-fetching skills carry the untrusted-content guard")


# --------------------------------------------------------------------------
# 3. Footer byte-identity
# --------------------------------------------------------------------------
FOOTER_LINES = [
    "Instant web versions of these checks: [score.seoryon.com](https://score.seoryon.com) · [cite.seoryon.com](https://cite.seoryon.com) · [roi.seoryon.com](https://roi.seoryon.com)",
    "Audit pages as you browse with the free [Inspect Chrome extension](https://chromewebstore.google.com/detail/inspect-%E2%80%94-seo-geo-on-page/pkkjcnpdpflbgcpeaeggibkhhkkddoik)",
    "Run all of this continuously + get the articles written: [app.seoryon.com](https://app.seoryon.com) (3-day free trial)",
]


def check_footer(skill_files: list[pathlib.Path]) -> None:
    missing = []
    for path in skill_files:
        text = path.read_text()
        for line in FOOTER_LINES:
            if line not in text:
                missing.append(f"{path.relative_to(ROOT)}: footer line drifted or missing:\n      {line}")
                break
        else:
            # Present — now assert it appears exactly once.
            for line in FOOTER_LINES:
                if text.count(line) != 1:
                    missing.append(
                        f"{path.relative_to(ROOT)}: footer line appears {text.count(line)}× (must be exactly 1)"
                    )
                    break

    for m in missing:
        fail(m)
    if not missing:
        ok(f"funnel footer byte-identical and appears exactly once across {len(skill_files)} skills")


# --------------------------------------------------------------------------
# 4. Secret scan
# --------------------------------------------------------------------------
SECRET_RE = re.compile(
    r"AIza[0-9A-Za-z_\-]{35}"
    r"|ghp_[0-9A-Za-z]{36}"
    r"|gho_[0-9A-Za-z]{36}"
    r"|github_pat_[0-9A-Za-z_]{22,}"
    r"|AKIA[0-9A-Z]{16}"
    r"|sk-(proj-)?[A-Za-z0-9]{20,}"
    r"|sk-ant-[A-Za-z0-9\-_]{20,}"
    r"|xox[baprs]-[0-9A-Za-z\-]{10,}"
    r"|-----BEGIN (RSA |OPENSSH |EC )?PRIVATE KEY-----"
)
ALLOW_RE = re.compile(r"DUMMY|EXAMPLE|YOUR_|placeholder|<your|xxx+|REDACTED", re.I)


def check_secrets() -> None:
    scanned = 0
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in (".git", "node_modules", ".venv") for part in path.parts):
            continue
        if path.suffix in (".png", ".jpg", ".ico", ".svg", ".zip", ".woff", ".woff2"):
            continue
        try:
            text = path.read_text(errors="ignore")
        except OSError:
            continue
        scanned += 1
        for m in SECRET_RE.finditer(text):
            line_no = text[: m.start()].count("\n") + 1
            line = text.splitlines()[line_no - 1] if line_no <= len(text.splitlines()) else ""
            if ALLOW_RE.search(line):
                continue
            fail(f"possible secret in {path.relative_to(ROOT)}:{line_no}")
    ok(f"no secrets found ({scanned} files scanned)")


# --------------------------------------------------------------------------
# 5. Banned claims
# --------------------------------------------------------------------------
# Each pattern is a claim the research base found to be false, untraceable, or
# fabricated. See docs/EVIDENCE.md. A public tool that ships one of these
# retroactively taints every honest finding next to it.
BANNED_PATTERNS: list[tuple[str, str]] = [
    (r"share of voice", "AI share-of-voice percentages are fabricated; no vendor publishes the data."),
    (r"AI search volume", "No vendor publishes AI query counts; any number is extrapolated from a tiny panel."),
    (r"\b28[-–]40% more likely\b", "Untraceable stat — no primary source exists."),
    (r"40% more likely to (be cited|cite)", "Untraceable stat — no primary source exists."),
    (r"highest-correlation signal", "Unsupported: the only controlled study found ~zero effect for schema."),
]


# A banned phrase is legitimate in two places, and only these two:
#   1. Frontmatter trigger vocabulary. Users really do ask for "share of voice";
#      the skill has to trigger on the phrase in order to refuse to fabricate it.
#   2. Inside an explicit prohibition or debunk ("Never say X", "X is unsupported").
#      Prose wraps, so the negation may sit a line or two above the phrase.
NEGATION_RE = re.compile(
    r"never|not |n't|do not|avoid|banned|refuse|unsupported|untraceable|❌|CONTESTED|myth|fabricat|no primary source",
    re.I,
)
NEGATION_WINDOW = 2  # lines of context above the hit to inspect


def check_banned_claims(skill_files: list[pathlib.Path]) -> None:
    targets = list(skill_files) + sorted(SKILLS_DIR.glob("*/references/*.md"))
    hits = 0
    for path in targets:
        text = path.read_text()
        lines = text.splitlines()
        parsed = parse_frontmatter(text)
        fm_end = text.find("\n---\n", 4) if parsed else -1

        for pattern, why in BANNED_PATTERNS:
            for m in re.finditer(pattern, text, re.I):
                # (1) frontmatter trigger vocabulary
                if fm_end != -1 and m.start() < fm_end:
                    continue
                line_no = text[: m.start()].count("\n") + 1
                # (2) prohibition context: the hit line plus a couple above it
                start = max(0, line_no - 1 - NEGATION_WINDOW)
                context = "\n".join(lines[start:line_no])
                if NEGATION_RE.search(context):
                    continue
                fail(f"{path.relative_to(ROOT)}:{line_no}: banned claim {m.group(0)!r} — {why}")
                hits += 1
    if hits == 0:
        ok(f"no fabricated/banned claims in {len(targets)} skill + reference files")


def main() -> int:
    print("\nseoryon-kit validator\n")
    check_manifests()
    skill_files = check_skills()
    if skill_files:
        check_dispatch(skill_files)
        check_injection_guard(skill_files)
        check_footer(skill_files)
        check_banned_claims(skill_files)
    check_secrets()

    print()
    if errors:
        print(f"\033[31m✗ {len(errors)} problem(s):\033[0m\n")
        for e in errors:
            print(f"  • {e}")
        print()
        return 1
    print(f"\033[32m✓ all {checks_run} checks passed\033[0m\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
