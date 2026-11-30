#!/usr/bin/env bash
# Film publicitaire de 32 s, vertical (1080 × 1920) et horizontal (1920 × 1080), fait avec
# les Craft Apps d'ArtCraft :
#   - rushes : la vraie interface filmée par Chrome (footage.js) ;
#   - musique : composée note par note dans SoundCraft (music.py) ;
#   - cadre du téléphone et bloc logo : PhotoCraft (frame.py) ;
#   - montage, titres animés, fondus, mixage et export H.264 : FilmCraft (edit.py, via MCP).
# Sorties : docs/promo/video/youliar-{vertical,horizontal}.mp4 et leurs vignettes. Le dossier
# de travail store/promo/video/projet (non versionné) garde les projets FilmCraft (.fcproj),
# la session SoundCraft (.scraft), les documents PhotoCraft (.psd) et les médias qu'ils
# utilisent : on peut les rouvrir dans les apps pour retoucher le film à la main.
# Prérequis : Chrome, ffmpeg, photocraft-cli, soundcraft-cli, filmcraft-cli (voir store/README.md).
set -euo pipefail
cd "$(dirname "$0")/../.."
export PATH="$HOME/.cargo/bin:/usr/local/bin:$PATH"
for t in ffmpeg photocraft-cli soundcraft-cli filmcraft-cli; do
  command -v $t > /dev/null || { echo "$t requis" >&2; exit 1; }
done
work="$PWD/store/promo/video/projet"
rm -rf "$work" && mkdir -p "$work"
[ -d scripts/e2e/node_modules ] || (cd scripts/e2e && npm install --silent)
export NODE_PATH="$PWD/scripts/e2e/node_modules"

# Rushes : interface servie localement avec les vues du moteur.
cargo run -q -p youliar-core --example store_views -- "$work/views"
cp -R ui "$work/site"
cp scripts/store/mock.js "$work/site/mock.js"
sed -i '' 's#<script type="module" src="app.js">#<script src="mock.js"></script><script type="module" src="app.js">#' "$work/site/index.html"
port=18765
if lsof -nP -iTCP:$port -sTCP:LISTEN > /dev/null; then
  echo "Port $port déjà pris (ancien aperçu ?) : lsof -iTCP:$port" >&2
  exit 1
fi
python3 -m http.server $port --bind 127.0.0.1 --directory "$work/site" > /dev/null 2>&1 &
server=$!
trap 'kill $server 2> /dev/null || true' EXIT
sleep 1
node scripts/ad/footage.js http://127.0.0.1:$port "$work/views" "$work/footage"
kill $server 2> /dev/null || true

node scripts/ad/backgrounds.js "$PWD/scripts/store/promo.html" "$work"
python3 scripts/ad/frame.py "$work" 2>&1 | grep -v '^warning' || true
python3 scripts/ad/music.py "$work/music" "$work/music.wav"
mkdir -p docs/promo/video
for f in vertical horizontal; do
  (cd scripts/ad && python3 edit.py "$work" $f "$work/youliar-$f.mp4")
  cp "$work/youliar-$f.mp4" docs/promo/video/
done
# Vignettes du README : la révélation (22,6 s) avec un bouton lecture.
play() {
  ffmpeg -loglevel error -y -ss 22.6 -i "docs/promo/video/youliar-$1.mp4" -frames:v 1 -vf "scale=$2:-1" "$work/poster-$1.png"
  magick "$work/poster-$1.png" \( -size "$3x$3" xc:none -fill '#ff5fa2e0' -draw "circle $(( $3 / 2 )),$(( $3 / 2 )) $(( $3 / 2 )),2" \
    -fill '#ffffff' -draw "polygon $(( $3 * 40 / 100 )),$(( $3 * 30 / 100 )) $(( $3 * 40 / 100 )),$(( $3 * 70 / 100 )) $(( $3 * 72 / 100 )),$(( $3 / 2 ))" \) \
    -gravity center -composite -quality 88 "docs/promo/video/poster-$1.jpg"
}
play vertical 360 96
play horizontal 640 110
ls -la docs/promo/video
