#!/usr/bin/env bash
# Régénère les captures d'écran du Play Store dans store/screenshots/phone.
# Prérequis : Google Chrome, `npm install` dans scripts/e2e (puppeteer-core).
set -euo pipefail
cd "$(dirname "$0")/../.."
export PATH="$HOME/.cargo/bin:$PATH"
work="${TMPDIR:-/tmp}/youliar-store"
rm -rf "$work" && mkdir -p "$work"
cargo run -q -p youliar-core --example store_views -- "$work/views"
# Copie de l'interface avec le faux cœur chargé avant app.js.
cp -R ui "$work/site"
cp scripts/store/mock.js "$work/site/mock.js"
sed -i '' 's#<script type="module" src="app.js">#<script src="mock.js"></script><script type="module" src="app.js">#' "$work/site/index.html"
[ -d scripts/e2e/node_modules ] || (cd scripts/e2e && npm install --silent)
port=18765
if lsof -nP -iTCP:$port -sTCP:LISTEN > /dev/null; then
  echo "Port $port déjà pris (ancien aperçu ?) : lsof -iTCP:$port" >&2
  exit 1
fi
python3 -m http.server $port --bind 127.0.0.1 --directory "$work/site" > /dev/null 2>&1 &
server=$!
trap 'kill $server 2> /dev/null' EXIT
sleep 1
rm -rf store/screenshots/phone
NODE_PATH="$PWD/scripts/e2e/node_modules" node scripts/store/shots.js http://127.0.0.1:$port "$work/views" store/screenshots/phone
