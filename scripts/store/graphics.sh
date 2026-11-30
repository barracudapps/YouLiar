#!/usr/bin/env bash
# Icône 512 × 512 et bannière 1024 × 500 du Play Store, dans store/graphics.
set -euo pipefail
cd "$(dirname "$0")/../.."
work="${TMPDIR:-/tmp}/youliar-graphics"
rm -rf "$work" && mkdir -p "$work"
sips -z 512 512 src-tauri/app-icon.png --out store/graphics/icon-512.png > /dev/null
cp scripts/store/feature.html "$work/feature.html"
cp store/graphics/icon-512.png "$work/icon.png"
[ -d scripts/e2e/node_modules ] || (cd scripts/e2e && npm install --silent)
NODE_PATH="$PWD/scripts/e2e/node_modules" node scripts/store/graphics.js "$work/feature.html" store/graphics/feature-1024x500.jpg
sips -g pixelWidth -g pixelHeight store/graphics/icon-512.png store/graphics/feature-1024x500.jpg | grep pixel
