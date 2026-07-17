#!/usr/bin/env bash
set -euo pipefail

# seoryon-kit installer
#
# Everything is wrapped in main() and main "$@" is the last line, so a truncated
# download executes nothing instead of running half an installer.
#
# This script copies markdown skills into your Claude Code skills directory.
# It installs no dependencies, needs no API keys, and makes no network calls
# other than a single `git clone` of this repo over HTTPS.
#
# Read it before you run it. It is short on purpose.

VERSION="0.1.0"
REPO_URL="https://github.com/SEOryon/seoryon-kit"

# Pin to a release tag so `main` can't silently change what you install.
# CI (.github/workflows/ci.yml) asserts this default matches .claude-plugin/plugin.json.
# Override for testing:  SEORYON_TAG=main bash install.sh
TAG="${SEORYON_TAG:-v0.1.0}"
PREFIX="${SEORYON_PREFIX:-$HOME/.claude}"
DRY_RUN=0
SOURCE_DIR=""

log()  { printf '  %s\n' "$*"; }
die()  { printf 'error: %s\n' "$*" >&2; exit 1; }

usage() {
    cat <<EOF
seoryon-kit installer (v${VERSION})

Usage: bash install.sh [options]

Options:
  --prefix <dir>   Install root (default: \$HOME/.claude)
  --tag <ref>      Git tag/branch to install (default: ${TAG})
  --from <dir>     Install from a local checkout instead of cloning
  --dry-run        Print what would happen; change nothing
  --help           Show this message

Environment:
  SEORYON_PREFIX   Same as --prefix
  SEORYON_TAG      Same as --tag

Installs to:  <prefix>/skills/seoryon*/
Uninstall:    bash uninstall.sh   (or /plugin uninstall seoryon)
EOF
}

parse_args() {
    while [ $# -gt 0 ]; do
        case "$1" in
            --prefix) PREFIX="${2:?--prefix needs a directory}"; shift 2 ;;
            --tag)    TAG="${2:?--tag needs a ref}"; shift 2 ;;
            --from)   SOURCE_DIR="${2:?--from needs a directory}"; shift 2 ;;
            --dry-run) DRY_RUN=1; shift ;;
            --help|-h) usage; exit 0 ;;
            *) die "unknown option: $1 (try --help)" ;;
        esac
    done
}

check_prereqs() {
    command -v git >/dev/null 2>&1 || die "git is required but was not found."
    command -v curl >/dev/null 2>&1 || \
        log "warning: curl not found. The skills use curl to fetch raw HTML; install it before running /seoryon."
}

detect_existing() {
    local stamp="${PREFIX}/skills/seoryon/.version"
    [ -f "${stamp}" ] || return 0
    local existing
    existing="$(cat "${stamp}" 2>/dev/null || echo unknown)"
    if [ "${existing}" = "${TAG}" ]; then
        log "seoryon-kit ${existing} is already installed. Reinstalling."
    else
        log "Upgrading seoryon-kit ${existing} -> ${TAG}"
    fi
}

fetch() {
    if [ -n "${SOURCE_DIR}" ]; then
        [ -d "${SOURCE_DIR}/skills" ] || die "--from ${SOURCE_DIR} has no skills/ directory."
        SRC="${SOURCE_DIR}"
        log "Installing from local checkout: ${SRC}"
        return 0
    fi
    TEMP_DIR="$(mktemp -d)"
    # shellcheck disable=SC2064
    trap "rm -rf '${TEMP_DIR}'" EXIT
    log "Downloading seoryon-kit ${TAG}..."
    # stderr is intentionally NOT suppressed: a failed clone must be debuggable.
    git clone --depth 1 --branch "${TAG}" "${REPO_URL}" "${TEMP_DIR}/seoryon-kit" \
        || die "clone failed. Check that tag '${TAG}' exists at ${REPO_URL}"
    SRC="${TEMP_DIR}/seoryon-kit"
}

# Personal skills in ~/.claude/skills/ are NOT namespaced — the directory name IS
# the slash command. The repo names sub-skills `geo`, `review`, `meta`... because a
# PLUGIN install namespaces them (`/seoryon:geo`), but copying those names here
# verbatim would publish `/geo`, `/meta`, `/links`, `/brief` into the user's global
# command namespace and collide with anything else they own.
#
# So the script install renames sub-skills to `seoryon-*` (directory AND the
# frontmatter `name:`, which must match). The `seoryon` orchestrator ships as-is,
# which is what preserves the bare `/seoryon geo <url>` invocation.
#
#   plugin install:  /seoryon:geo <url>
#   script install:  /seoryon geo <url>   (orchestrator)  ·  /seoryon-geo <url>
#
# CI (.github/workflows/ci.yml) asserts both paths.
installed_name() {
    case "$1" in
        seoryon) printf 'seoryon' ;;
        *) printf 'seoryon-%s' "$1" ;;
    esac
}

install_files() {
    local target="${PREFIX}/skills"

    if [ "${DRY_RUN}" = "1" ]; then
        log "[dry-run] would remove stale: ${target}/seoryon*/"
        for d in "${SRC}"/skills/*/; do
            log "[dry-run] would install: ${target}/$(installed_name "$(basename "${d}")")"
        done
        return 0
    fi

    mkdir -p "${target}"

    # Remove previous seoryon* skills first, so skills deleted between releases
    # do not linger forever. Glob-enumerated, so new skills need no code change.
    shopt -s nullglob
    for old in "${target}"/seoryon "${target}"/seoryon-*; do
        [ -d "${old}" ] && rm -rf "${old}"
    done
    shopt -u nullglob

    log "Installing skills..."
    for d in "${SRC}"/skills/*/; do
        local src_name dest_name
        src_name="$(basename "${d}")"
        dest_name="$(installed_name "${src_name}")"
        mkdir -p "${target}/${dest_name}"
        cp -R "${d}." "${target}/${dest_name}/"
        if [ "${src_name}" != "${dest_name}" ]; then
            # Frontmatter `name:` must equal the directory name or the skill
            # will not resolve. Rewrite the first `name:` line only.
            awk -v new="${dest_name}" '
                !done && /^name: / { sub(/^name: .*/, "name: " new); done = 1 }
                { print }
            ' "${target}/${dest_name}/SKILL.md" > "${target}/${dest_name}/SKILL.md.tmp" \
                && mv "${target}/${dest_name}/SKILL.md.tmp" "${target}/${dest_name}/SKILL.md"
        fi
        log "  ${dest_name}"
    done

    printf '%s\n' "${TAG}" > "${target}/seoryon/.version"
}

verify_install() {
    [ "${DRY_RUN}" = "1" ] && return 0
    local target="${PREFIX}/skills"
    local expected dest_name count=0
    for d in "${SRC}"/skills/*/; do
        dest_name="$(installed_name "$(basename "${d}")")"
        expected="${target}/${dest_name}/SKILL.md"
        [ -f "${expected}" ] || die "verification failed: ${expected} did not land. Nothing was claimed installed."
        head -1 "${expected}" | grep -q '^---$' \
            || die "verification failed: ${expected} has no frontmatter."
        # The rename is load-bearing: a name/dir mismatch silently breaks the skill.
        grep -q "^name: ${dest_name}$" "${expected}" \
            || die "verification failed: ${expected} frontmatter name does not match '${dest_name}'."
        count=$((count + 1))
    done
    [ "${count}" -gt 0 ] || die "verification failed: no skills were installed."
    log "Verified ${count} skills (orchestrator + $((count - 1)) sub-skills)."
}

summary() {
    if [ "${DRY_RUN}" = "1" ]; then
        printf '\n[dry-run] Nothing was changed.\n'
        return 0
    fi
    cat <<EOF

✓ seoryon-kit ${TAG} installed to ${PREFIX}/skills/

  Start Claude Code, then try:

    /seoryon                             show every command
    /seoryon geo https://example.com     27-signal AI-search readiness score
    /seoryon render https://example.com  what AI crawlers actually see

  Uninstall:  bash uninstall.sh --prefix ${PREFIX}
EOF
}

main() {
    parse_args "$@"
    printf '\nseoryon-kit installer\n\n'
    check_prereqs
    detect_existing
    fetch
    install_files
    verify_install
    summary
}

main "$@"
