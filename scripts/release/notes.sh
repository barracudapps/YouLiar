#!/usr/bin/env bash
# Notes d'une version tirées du CHANGELOG.
#   notes.sh 0.12.0          → section Markdown (release GitHub)
#   notes.sh 0.12.0 --play   → texte brut ≤ 500 caractères (« Nouveautés » de Google Play)
set -euo pipefail
cd "$(dirname "$0")/../.."
v="$1"
section=$(awk -v v="$v" '
  /^## \[/ { if (on) exit; if (index($0, "[" v "]")) { on = 1; next } }
  on { print }
' CHANGELOG.md)
[ -n "$(printf '%s' "$section" | tr -d '[:space:]')" ] || section="YouLiar $v"
if [ "${2:-}" != "--play" ]; then
  printf '%s\n' "$section"
  exit 0
fi
# Google Play n'affiche pas le Markdown : titres retirés, gras retiré, puces « • ».
printf '%s\n' "$section" \
  | sed -E '/^### /d; s/\*\*//g; s/^- /• /; s/^  +/ /' \
  | awk 'NF { if (prev ~ /^•/ && $0 !~ /^•/) { sub(/^ +/, " "); printf "%s", $0; next } if (NR > 1 && started) print ""; printf "%s", $0; started = 1; prev = $0 } END { print "" }' \
  | python3 -c 'import sys; t = sys.stdin.read().strip(); print(t if len(t) <= 500 else t[:t.rfind(" ", 0, 497)] + "…")'
