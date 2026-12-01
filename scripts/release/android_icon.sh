#!/usr/bin/env bash
# Icône Android adaptative de YouLiar, tirée de src-tauri/app-icon.png.
#
# `tauri icon` ne produit qu'une icône posée sur fond blanc, et le projet Android (créé par
# `tauri android init`) gardait l'icône par défaut de Tauri. Ici :
#   - fond : le dégradé violet → rose du logo, en vecteur (drawable/ic_launcher_background) ;
#   - premier plan : l'onde blanche seule, réduite pour tenir dans la zone sûre de 66 dp
#     (le lanceur découpe le carré de 108 dp en cercle, squircle Samsung, etc.) ;
#   - monochrome : la même onde, pour les icônes à thème d'Android 13+ ;
#   - icônes classiques (Android < 8) : le rond du logo.
# Lancé par `npm run icons` après `tauri icon`. Demande ffmpeg.
set -euo pipefail
cd "$(dirname "$0")/../.."

SRC=src-tauri/app-icon.png
RES=src-tauri/gen/android/app/src/main/res
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

# Onde blanche isolée : l'alpha vient de l'écart du vert avec celui du dégradé (40 → 59).
ffmpeg -loglevel error -y -i "$SRC" -vf "format=rgba,geq=r=255:g=255:b=255:a='clip((g(X,Y)-(40+19*Y/H))/(255-(40+19*Y/H))*alpha(X,Y),0,255)'" "$TMP/wave.png"

# Densité → taille du canevas de 108 dp. L'onde fait 80 % du logo ; on lui donne 56 dp.
for d in mdpi:1 hdpi:1.5 xhdpi:2 xxhdpi:3 xxxhdpi:4; do
  name=${d%%:*} k=${d##*:}
  canvas=$(python3 -c "print(round(108*$k))")
  wave=$(python3 -c "print(round(56*$k*1024/818))")
  legacy=$(python3 -c "print(round(48*$k))")
  mkdir -p "$RES/mipmap-$name"
  ffmpeg -loglevel error -y -i "$TMP/wave.png" -vf "scale=$wave:$wave:flags=lanczos,pad=$canvas:$canvas:(ow-iw)/2:(oh-ih)/2:color=0x00000000" "$RES/mipmap-$name/ic_launcher_foreground.png"
  ffmpeg -loglevel error -y -i "$SRC" -vf "scale=$legacy:$legacy:flags=lanczos" "$RES/mipmap-$name/ic_launcher.png"
  cp "$RES/mipmap-$name/ic_launcher.png" "$RES/mipmap-$name/ic_launcher_round.png"
done

mkdir -p "$RES/mipmap-anydpi-v26" "$RES/drawable"
for f in ic_launcher ic_launcher_round; do
  cat > "$RES/mipmap-anydpi-v26/$f.xml" <<'EOF'
<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@drawable/ic_launcher_background" />
    <foreground android:drawable="@mipmap/ic_launcher_foreground" />
    <monochrome android:drawable="@mipmap/ic_launcher_foreground" />
</adaptive-icon>
EOF
done

# Dégradé du logo, étalé sur la partie visible (72 dp au centre du canevas de 108).
cat > "$RES/drawable/ic_launcher_background.xml" <<'EOF'
<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:aapt="http://schemas.android.com/aapt"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <path android:pathData="M0,0h108v108h-108z">
        <aapt:attr name="android:fillColor">
            <gradient
                android:type="linear"
                android:startX="54" android:startY="18"
                android:endX="54" android:endY="90"
                android:startColor="#FF5A28C8"
                android:endColor="#FFEF3B8C" />
        </aapt:attr>
    </path>
</vector>
EOF

# Restes du modèle Android Studio (robot vert) : inutiles.
rm -rf "$RES/drawable-v24"

# Même jeu dans src-tauri/icons/android, que `tauri icon` réécrit.
rm -rf src-tauri/icons/android
mkdir -p src-tauri/icons/android
cp -R "$RES"/mipmap-* "$RES/drawable" src-tauri/icons/android/
echo "✓ icône Android"
