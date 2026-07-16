#!/usr/bin/env bash
set -euo pipefail

# seoryon-kit uninstaller
#
# Removes skills installed by install.sh. If you installed via
# `/plugin install seoryon-kit@seoryon`, use `/plugin uninstall seoryon-kit` instead —
# this script does not touch plugin-managed installs.
#
# Skills are enumerated by glob rather than a hardcoded list, so skills added in
# future releases are cleaned up without needing a new uninstaller.

PREFIX="${SEORYON_PREFIX:-$HOME/.claude}"

usage() {
    cat <<EOF
seoryon-kit uninstaller

Usage: bash uninstall.sh [--prefix <dir>]

  --prefix <dir>   Install root to clean (default: \$HOME/.claude)
  --help           Show this message
EOF
}

main() {
    while [ $# -gt 0 ]; do
        case "$1" in
            --prefix) PREFIX="${2:?--prefix needs a directory}"; shift 2 ;;
            --help|-h) usage; exit 0 ;;
            *) printf 'error: unknown option: %s\n' "$1" >&2; exit 1 ;;
        esac
    done

    local target="${PREFIX}/skills"
    local removed=0

    shopt -s nullglob
    for d in "${target}"/seoryon "${target}"/seoryon-*; do
        [ -d "${d}" ] || continue
        rm -rf "${d}"
        printf '  removed %s\n' "$(basename "${d}")"
        removed=$((removed + 1))
    done
    shopt -u nullglob

    if [ "${removed}" -eq 0 ]; then
        cat <<EOF

Nothing to remove. seoryon-kit does not appear to be installed at ${PREFIX}/skills/.

If you installed it as a plugin, remove it with:
  /plugin uninstall seoryon-kit
EOF
        exit 0
    fi

    printf '\n✓ Removed %s seoryon-kit skills from %s\n' "${removed}" "${target}"
}

main "$@"
