#!/usr/bin/env bash
# Visuels du Play Store (icône, bannière, 8 captures légendées) et bandeau du README.
# Part des captures de docs/screenshots : lancer d'abord scripts/docs/readme.sh après un
# changement visible de l'interface.
set -euo pipefail
cd "$(dirname "$0")/../.."
[ -f docs/screenshots/reveal.png ] || { echo "Lancer d'abord scripts/docs/readme.sh" >&2; exit 1; }
sips -z 512 512 src-tauri/app-icon.png --out store/graphics/icon-512.png > /dev/null
[ -d scripts/e2e/node_modules ] || (cd scripts/e2e && npm install --silent)
NODE_PATH="$PWD/scripts/e2e/node_modules" node scripts/store/promo.js "$PWD/scripts/store/promo.html" docs/screenshots store docs
# Galerie du README : les visuels du Play Store en 540 × 960.
rm -rf docs/promo/phone && mkdir -p docs/promo/phone
for f in store/screenshots/phone/*.png; do
  sips -Z 960 "$f" --out "docs/promo/phone/$(basename "$f")" > /dev/null
done
sips -g pixelWidth -g pixelHeight store/graphics/feature-1024x500.jpg store/screenshots/phone/1-revelation.png docs/promo/banner.png | grep pixel
