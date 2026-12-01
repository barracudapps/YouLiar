#!/usr/bin/env bash
# Compile ici l'APK universel et l'AAB signés, puis les joint à la release GitHub du tag.
# Sert quand la CI ne tourne pas (plus de minutes GitHub Actions) ou pour une release dont
# la CI n'a envoyé l'AAB qu'à Google Play.
#
#     scripts/release/android_github.sh v0.12.2
#
# Demande keystore.properties dans src-tauri/gen/android (clé ~/.tauri/youliar-android.jks).
set -euo pipefail
cd "$(dirname "$0")/../.."
TAG=${1:?usage: android_github.sh vX.Y.Z}
V=${TAG#v}
grep -q "\"version\": \"$V\"" src-tauri/tauri.conf.json || { echo "tauri.conf.json n'est pas en $V" >&2; exit 1; }

export PATH="$HOME/.cargo/bin:$PATH" ANDROID_HOME=${ANDROID_HOME:-$HOME/Library/Android/sdk}
export NDK_HOME=${NDK_HOME:-$ANDROID_HOME/ndk/28.2.13676358}
npx tauri android build --apk --aab

OUT=src-tauri/gen/android/app/build/outputs
DIR=$(mktemp -d)
trap 'rm -rf "$DIR"' EXIT
cp "$OUT/apk/universal/release/app-universal-release.apk" "$DIR/YouLiar_${V}_android.apk"
cp "$OUT/bundle/universalRelease/app-universal-release.aab" "$DIR/YouLiar_${V}_android.aab"
BT=$(ls -d "$ANDROID_HOME"/build-tools/*/ | tail -1)
"${BT}apksigner" verify "$DIR/YouLiar_${V}_android.apk"
gh release upload "$TAG" -R barracudapps/YouLiar --clobber "$DIR"/YouLiar_"${V}"_android.*
echo "✓ APK et AAB joints à $TAG"
