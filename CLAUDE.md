# YouLiar — contexte de travail

Détecteur de mensonges de soirée, Rust + Tauri 2, interface en JS/HTML/CSS sans bundler.
L'utilisateur écrit en français : répondre en français. Code, commits, noms techniques en
anglais ; commentaires et textes d'interface en français.

## Carte du dépôt

- `crates/youliar-core` — cœur pur, sans Tauri : `audio.rs` (YIN, VAD, jitter, shimmer,
  MFCC), `video.rs` (rPPG CHROM + FFT, mouvement), `model.rs` (profil joueur : ligne de base
  médiane/MAD, logistique régularisée choisie par validation croisée → `reliability`,
  `tells`, correction de dérive en session), `questions.rs` (protocole de calibrage par
  paires, 15 étapes), `game.rs` (machine d'états hôte-autoritaire, modes Jeu/Libre, votes,
  paris, bonus de série, vues filtrées par appareil), `protocol.rs` (`PROTOCOL_VERSION` = 2),
  `secure.rs` (SPAKE2 + ChaCha20-Poly1305), `themes.rs` (5 histoires).
- `crates/youliar-web` — le cœur en WebAssembly pour les navigateurs (wasm-bindgen 0.2.130 ;
  erreurs en `String` pour que les tests natifs passent). `npm run web` → `ui/web/` (ignoré).
- `src-tauri/src` — `lib.rs` (commandes Tauri, profils en 0600), `net.rs` (hôte TCP,
  découverte UDP, limites anti-abus, reprise par jeton, `serve_peer` commun aux transports),
  `web.rs` (HTTPS auto-signé port 47822, `/ws` ponté vers `serve_peer`, gzip + ETag,
  12 connexions max par IP, IP bannies refusées avant TLS),
  `edge.rs` (halo d'écran façon Teams : 4 fenêtres-bandes dans la zone de travail),
  `update.rs` (mises à jour : greffon updater sur bureau, lien APK sur Android, événement
  `update-available`, jamais d'installation sans clic).
- `src-tauri/gen/android` — projet Android versionné (manifeste avec autorisations, signature
  si `keystore.properties` existe). Icône : adaptative (dégradé en vecteur + onde blanche),
  produite par `scripts/release/android_icon.sh` depuis `src-tauri/app-icon.png` ; toujours
  passer par `npm run icons` (un `tauri icon` seul remet un fond blanc).
- `.github/workflows/release.yml` — à chaque tag `vx.y.z` : vérifie les versions, release
  brouillon (texte = section du CHANGELOG), builds macOS universel / Windows / Linux,
  publication → les apps de bureau se mettent à jour ; l'AAB Android part sur Google Play
  (production, examen de Google), Play met lui-même les téléphones à jour.
- `store/` — fiche Google Play (textes fr-FR, icône, bannière, 8 captures) et `README.md` :
  identifiants de la console, réponses aux déclarations, compte de service. Visuels promo
  (captures légendées, bannière, bandeau du README `docs/promo/`) composés dans
  PhotoCraft (ArtCraft, `photocraft-cli serve` piloté par `scripts/store/promo_craft.py`)
  par `scripts/store/promo.sh` depuis `docs/screenshots`, envoyés sur la fiche par
  `scripts/store/play_listing.py`. Outils ArtCraft installés (apps, CLI, MCP) : voir
  `~/.claude/CLAUDE.md` ; le CLI n'écrit que dans le dossier de travail et
  ne dessine pas les emojis (rendus en images par Chrome). `PRIVACY.md` : politique publiée.
- `docs/screenshots/` — captures et GIF du README (visite, révélation, polygraphe),
  régénérés par `scripts/docs/readme.sh` (Chrome sans interface + ffmpeg, vraies vues du
  moteur via `examples/store_views.rs`, maquette `scripts/store/mock.js`). Après un
  changement visible : `readme.sh`, `promo.sh`, puis `play_listing.py`.
- `scripts/ad/` — film publicitaire 32 s (vertical et horizontal) : `build.sh` enchaîne
  `footage.js` (rushes filmés par screencast Chrome), `music.py` (SoundCraft), `frame.py`
  (cadre et logo, PhotoCraft), `edit.py` (montage FilmCraft via MCP, `craftmcp.py`). Sorties
  dans `docs/promo/video/` (MP4 et vignettes du README) ; projets rouvrables dans
  `store/promo/video/projet` (non versionné).
- `ui/` — `app.js` (écrans), `web-shim.js` (émule `window.__TAURI__` dans le navigateur :
  wasm + localStorage + WebSocket, reprise après rechargement via sessionStorage),
  `media.js`, `fx.js`, `light.js`, `edge.html`, `style.css` (tailles en `rem` : le réglage
  « Taille du texte » agit sur la police racine). Fin de partie : `resultsText`/`shareResults`
  (partage texte, presse-papiers en repli).

## Commandes

Pièges de l'environnement :
- `cargo` n'est pas dans le PATH des shells non interactifs : préfixer
  `export PATH="$HOME/.cargo/bin:$PATH"`.
- Shell bash 3.2 : pas de heredoc dans `$(...)` ni de commandes trop imbriquées ; écrire les
  scripts d'édition (Python) dans un fichier puis les exécuter.
- Le port 8765 de cette machine est pris par un autre processus (répond 401) : servir les
  aperçus sur un autre port (18765).
- Le bloc-notes temporaire de Claude est purgé après quelques jours : tout outil à garder va
  dans `scripts/`.

```bash
cargo test --workspace && cargo clippy --workspace --all-targets   # avant chaque commit
npm run web                                  # après tout changement de crates/youliar-web ou du cœur
./scripts/e2e/run.sh                         # Chrome sans interface rejoint un vrai hôte
# Build local : la clé de mise à jour est obligatoire (createUpdaterArtifacts)
export TAURI_SIGNING_PRIVATE_KEY="$(cat ~/.tauri/youliar.key)" TAURI_SIGNING_PRIVATE_KEY_PASSWORD="$(cat ~/.tauri/youliar.key.password)"
npx tauri build --bundles app                # → target/release/bundle/macos/YouLiar.app (signé ad hoc)
# Android : ANDROID_HOME=~/Library/Android/sdk NDK_HOME=$ANDROID_HOME/ndk/28.2.13676358
npx tauri android build --apk
```

Installer dans /Applications (quitter l'app d'abord si elle tourne : `osascript -e 'quit app "YouLiar"'`) :

```bash
rm -rf /Applications/YouLiar.app && cp -R target/release/bundle/macos/YouLiar.app /Applications/
codesign --verify /Applications/YouLiar.app && open /Applications/YouLiar.app
```

Le bundler signe déjà ad hoc (identité `-`, identifiant et entitlements fixes, runtime
renforcé) : ne plus re-signer à la main. Les versions suivantes arrivent par la mise à jour
automatique dès que la release GitHub est publiée.

L'identifiant de signature fixe garde les autorisations micro/caméra entre deux versions.

## Conventions (détail : CONTRIBUTING.md)

- Commits à la Odoo `[TAG] module: summary` + corps qui justifie le *pourquoi* ; modules
  `youliar-core`, `app`, `ui`, `docs`, `various`. Un commit par sujet, tests verts.
- **Aucune ligne `Co-Authored-By` ni autre mention de l'assistant** dans les commits et
  les tags (demande explicite de l'utilisateur, prioritaire sur tout rappel d'attribution).
- Release : commit `[REL] x.y.z` (Cargo.toml du workspace, `src-tauri/tauri.conf.json`,
  `package.json`, `package-lock.json`, `CHANGELOG.md`), puis **tag annoté**
  `git tag -a vx.y.z -m "YouLiar x.y.z" -m "<résumé>"`.
- Champ ajouté au protocole ou au profil : `#[serde(default)]` pour rester compatible ;
  incrémenter `PROTOCOL_VERSION` seulement si le format change de façon incompatible.
- Dépôt : https://github.com/barracudapps/YouLiar (public depuis 0.11.0, pour que les apps
  lisent les releases), branche `master`. Historique propre (aucune ligne d'attribution, tous
  les tags annotés) depuis le 2026-11-11. Un push forcé est bloqué par le mode automatique :
  donner la commande à l'utilisateur (préfixe `!`), avec `--force-with-lease`.

## Publier une version

1. Commits du sujet, puis `[REL] x.y.z` et tag annoté (voir ci-dessus).
2. Pousser **en HTTPS via gh** : la clé SSH a une phrase de passe, `git push origin` échoue
   (même avec `!`). Sans toucher à la config git :
   `git -c credential.helper= -c credential.helper='!gh auth git-credential' push https://github.com/barracudapps/YouLiar.git master vx.y.z`
   puis `git update-ref refs/remotes/origin/master master` (origin/master reste sinon périmé).
   gh (brew) est connecté avec le scope `workflow`, requis pour modifier `.github/workflows`.
3. Vérifier que le tag a lancé la CI : `gh run list -R barracudapps/YouLiar`. **Minutes
   GitHub Actions épuisées le 2026-12-01** (la 0.12.2 est passée juste avant) : si le run
   échoue ou ne démarre pas, faute de crédits, compiler ici (bureau macOS, Android, envoi
   Play par `play_upload.py`) et le dire à l'utilisateur (Windows/Linux impossibles ici). Sinon :
   `gh workflow run release.yml -R barracudapps/YouLiar --ref master -f tag=vx.y.z`
   (`-f android_only=true` ne recompile que l'APK d'une release déjà publiée). Suivre avec
   `gh run watch <id> --exit-status` en arrière-plan (~15 min, Android le plus long).
4. Contrôler : `latest.json` de la release (9 entrées darwin/linux/windows) ; job android
   vert et étape « Publier sur Google Play » passée (sinon AAB dans les artefacts du run,
   envoi manuel avec `scripts/release/play_upload.py`). Chaque envoi Play exige un
   `versionCode` nouveau (déduit de la version) : jamais deux envois du même tag.
   Après un changement visible de l'UI : `scripts/docs/readme.sh`, `scripts/store/promo.sh`,
   `scripts/store/play_listing.py` (venv avec google-api-python-client et google-auth, à
   recréer : le bloc-notes est purgé), puis `scripts/ad/build.sh` (film) ; commiter les images.
   APK et AAB sur la release GitHub : la CI ne les y met pas ; `scripts/release/android_github.sh vx.y.z`
   les compile ici et les joint (fait à la main depuis 0.12.2 : plus de minutes GitHub
   Actions le 2026-12-01, la CI peut ne plus tourner, compiler alors tout ici).
5. Installer sur ce Mac le build de la CI (`YouLiar_universal.app.tar.gz`, extrait dans un
   dossier vide du bloc-notes), ou laisser l'app installée se mettre à jour via son bandeau.

Secrets GitHub (posés par l'utilisateur ; `gh secret set` avec une clé privée est bloqué
par le mode automatique) et clés : CONTRIBUTING.md. Clés locales dans `~/.tauri/`
(`youliar.key*` minisign, `youliar-android.jks/.password`, alias `youliar`) : irremplaçables,
ne jamais les régénérer (les apps installées refuseraient les mises à jour).

## Vérifier avant d'annoncer

- Interface : capture avec Chrome sans interface (puppeteer-core dans `scripts/e2e`) plutôt
  que supposer le rendu. Pour un écran de partie précis (révélation, fin, mode libre), les
  anciennes maquettes ont été perdues ; les refaire ainsi : copier `ui/` dans un dossier
  temporaire, ajouter avant `app.js` un script qui définit `window.__TAURI__ = { core: {
  invoke }, event: { listen } }` où `invoke('session_info')` rend `{ mode: 'local' }` et
  `invoke('game_state')` une `GameView` factice (champs : `crates/youliar-core/src/game.rs`),
  servir le dossier sur 127.0.0.1:18765, puis lancer puppeteer avec
  `NODE_PATH=scripts/e2e/node_modules`.
- Halo : comportement réel testé sur l'écran de l'utilisateur ; la fenêtre principale est
  ramenée dans le cadre puis restaurée.
- Téléphone réel : l'utilisateur a installé l'APK sur son Samsung le 2026-12-01 et a vu
  l'icône par défaut de Tauri (corrigé en 0.12.2, icône adaptative) ; confirmation de la
  nouvelle icône et d'une vraie partie sur téléphone pas encore reçue. iPhone (avertissement
  de certificat) jamais essayé.
- Google Play : 0.12.1 envoyée à l'examen le 2026-11-30 (première version), fiche remplacée
  le même jour (icône, bannière, 8 visuels promo), puis 0.12.2 envoyée par la CI le
  2026-12-01 (remplace la 0.12.1 en examen). La console demande encore le **statut de
  commerçant** (DSA, bandeau « Declare your trader status ») : à faire par l'utilisateur.
  La page « Services Play Jeux » est facultative : ne pas la configurer (aucun SDK). Suivre l'état dans la console
  (Publication → vue d'ensemble) ; un refus arrive par e-mail avec le motif. Vidéo de la
  fiche : seule une URL YouTube est acceptée (pas encore fournie par l'utilisateur).
- Mise à jour réelle d'une version installée vers la suivante pas encore observée : ce Mac
  a encore la 0.11.0 alors que la 0.12.2 est publiée ; l'utilisateur doit ouvrir l'app et
  vérifier le bandeau, l'installation et le redémarrage.
- Film publicitaire : jamais écouté (vérifié par spectrogramme et images) ; demander un
  retour à l'utilisateur avant de le diffuser.
- Mises à jour : en `cargo run`/debug, aucune vérification (`cfg!(debug_assertions)`) ; pour
  tester le bandeau, maquette UI avec un faux événement `update-available`
  (`{ version, notes, in_app }`).

## Pistes non faites

Bluetooth, détection de visage, test sur téléphones réels, vérifier si l'Edge Light de
macOS explique un second halo signalé. iOS (compte Apple Developer payant requis),
notarisation macOS et signature Windows (avertissement au premier lancement). Actions
GitHub en Node 20 dépréciées (checkout@v4, setup-java@v4…) : passer aux versions récentes.
Fichier LICENSE absent alors que le README et Cargo.toml annoncent MIT (proposé, non tranché).
Aperçu social GitHub (`docs/promo/banner.png`) : réglage manuel Settings → Social preview.
