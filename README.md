<p align="center"><img src="docs/promo/banner.png" alt="YouLiar, le détecteur de mensonges de soirée"></p>

# YouLiar 🕵️

**Le détecteur de mensonges de soirée** : chacun calibre sa voix (et sa caméra s'il le veut),
répond aux questions des autres en mentant ou non, et la machine rend son verdict. Les amis
votent, parient, et on compte les points. Voix et image restent sur l'appareil.

[![Release](https://github.com/barracudapps/YouLiar/actions/workflows/release.yml/badge.svg)](https://github.com/barracudapps/YouLiar/actions/workflows/release.yml)
[![Dernière version](https://img.shields.io/github/v/release/barracudapps/YouLiar)](https://github.com/barracudapps/YouLiar/releases/latest)
[![Google Play](https://img.shields.io/badge/Google_Play-YouLiar-34A853?logo=googleplay&logoColor=white)](https://play.google.com/store/apps/details?id=com.barracudapps.youliar)
![Plateformes](https://img.shields.io/badge/macOS%20%C2%B7%20Windows%20%C2%B7%20Linux%20%C2%B7%20Android-Rust%20%2B%20Tauri%202-ff5fa2)

<p align="center"><img src="docs/screenshots/tour.gif" width="320" alt="Visite de YouLiar : accueil, salon, histoire, polygraphe, vote, révélation, podium"></p>

> ⚠️ C'est un **jeu**. La machine mesure des signes de stress et des écarts aux habitudes
> de chaque joueur. Aucun algorithme ne détecte réellement le mensonge (les polygraphes non
> plus) : c'est ce qui rend la partie drôle.

---

## Le film

<p align="center">
<a href="https://github.com/barracudapps/YouLiar/blob/master/docs/promo/video/youliar-horizontal.mp4"><img src="docs/promo/video/poster-horizontal.jpg" width="560" alt="Film publicitaire YouLiar, format horizontal (32 s)"></a>
<a href="https://github.com/barracudapps/YouLiar/blob/master/docs/promo/video/youliar-vertical.mp4"><img src="docs/promo/video/poster-vertical.jpg" width="176" alt="Film publicitaire YouLiar, format vertical (32 s)"></a>
</p>

<p align="center">
▶️ <a href="https://github.com/barracudapps/YouLiar/blob/master/docs/promo/video/youliar-horizontal.mp4">Format horizontal 16:9</a> (YouTube, site) ·
▶️ <a href="https://github.com/barracudapps/YouLiar/blob/master/docs/promo/video/youliar-vertical.mp4">Format vertical 9:16</a> (Reels, TikTok, Shorts, Stories) — 32 s, avec son
</p>

Le film entier est fait avec les [Craft Apps d'ArtCraft](https://getartcraft.com/apps), en
open source : rushes de la vraie interface, musique composée note par note dans
**SoundCraft**, cadre du téléphone et logo dans **PhotoCraft**, montage, titres animés et
export dans **FilmCraft** (`./scripts/ad/build.sh`).

---

## Sommaire

1. [Le film](#le-film)
2. [Pourquoi YouLiar ?](#pourquoi-youliar-)
3. [Galerie](#galerie)
4. [Installation](#installation)
5. [Une manche en images](#une-manche-en-images)
6. [Deux modes : Jeu et Libre](#deux-modes--jeu-et-libre)
7. [Histoires](#histoires)
8. [Jouer à plusieurs](#jouer-à-plusieurs)
9. [Ce que mesure la machine](#ce-que-mesure-la-machine)
10. [Sécurité et vie privée](#sécurité-et-vie-privée)
11. [Mises à jour](#mises-à-jour)
12. [Développement](#développement)

---

## Pourquoi YouLiar ?

| Ce qu'on attend d'un jeu de soirée | Ce que fait YouLiar |
|---|---|
| Des règles qui s'expliquent en 30 secondes | Une consigne secrète (*mens* ou *dis la vérité*), une question, un vote. |
| Que tout le monde joue, pas seulement celui qui répond | Le joueur suivant devient **interrogateur**, les autres votent et parient, et tous regardent le **polygraphe en direct**. |
| Du suspense | **Révélation en trois temps** : l'aiguille hésite, se fige sur l'indice, puis la vérité éclate. |
| Une machine qui ne se fait pas berner par le premier venu | Un **profil par joueur** : sa voix habituelle, son temps de réponse, son pouls de repos. La machine compare chacun à lui-même et **apprend** à chaque réponse révélée. |
| Jouer à 2 comme à 10, avec ce qu'on a sous la main | Sur **un seul appareil** qu'on se passe, ou **chacun le sien** sur le même Wi-Fi, même sans installer (navigateur + QR code). |
| Ne pas confier sa voix à un serveur | Tout est analysé **sur l'appareil**, puis oublié. Aucun compte, aucune publicité, aucun envoi à l'éditeur. |

---

## Galerie

Les visuels de la fiche [Google Play](https://play.google.com/store/apps/details?id=com.barracudapps.youliar) :

<p>
<img src="docs/promo/phone/1-revelation.png" width="190" alt="Mensonge ou vérité ? La machine tranche">
<img src="docs/promo/phone/2-polygraphe.png" width="190" alt="Le polygraphe en direct">
<img src="docs/promo/phone/3-vote.png" width="190" alt="Votez, pariez, marquez des points">
<img src="docs/promo/phone/4-indices.png" width="190" alt="Elle sait ce qui t'a trahi">
<img src="docs/promo/phone/5-histoires.png" width="190" alt="5 histoires à jouer entre amis">
<img src="docs/promo/phone/6-calibrage.png" width="190" alt="Une machine calibrée sur ta voix">
<img src="docs/promo/phone/7-libre.png" width="190" alt="Mode libre : pose ta question">
<img src="docs/promo/phone/8-podium.png" width="190" alt="Podium, trophées et revanche">
</p>

---

## Installation

| Plateforme | Où | Mises à jour |
|---|---|---|
| **Android** | [Google Play](https://play.google.com/store/apps/details?id=com.barracudapps.youliar) | par Google Play |
| **Android** (sans Play) | [Releases](https://github.com/barracudapps/YouLiar/releases/latest) : `YouLiar_x.y.z_android.apk` | à la main (télécharger la nouvelle APK) |
| **macOS** (Apple Silicon et Intel) | [Releases](https://github.com/barracudapps/YouLiar/releases/latest) : `YouLiar_x.y.z_universal.dmg` | automatiques, dans l'app |
| **Windows** | [Releases](https://github.com/barracudapps/YouLiar/releases/latest) : `YouLiar_x.y.z_x64-setup.exe` | automatiques, dans l'app |
| **Linux** | [Releases](https://github.com/barracudapps/YouLiar/releases/latest) : `.AppImage` ou `.deb` | automatiques avec l'AppImage |
| **iPhone / iPad** | sans installation : rejoindre une partie depuis Safari (voir [Jouer à plusieurs](#jouer-à-plusieurs)) | — |

**À savoir**

- L'app de bureau n'est pas encore notariée par Apple ni signée pour Windows. Au premier
  lancement : sur macOS, clic droit sur YouLiar → *Ouvrir* (ou Réglages → Confidentialité
  et sécurité → *Ouvrir quand même*) ; sur Windows, SmartScreen → *Informations
  complémentaires* → *Exécuter*. Les mises à jour suivantes ne redemandent rien.
- L'APK des releases et l'app de Google Play ne sont pas signées par la même clé (Google
  signe lui-même ce qu'il distribue) : l'une ne met pas l'autre à jour. Pour passer de
  l'une à l'autre, désinstaller d'abord (les profils de joueurs sont alors perdus).
  Android demande d'autoriser l'installation depuis le navigateur ou le gestionnaire de
  fichiers au premier essai.
- iOS n'est pas publié : distribuer une app iPhone demande un compte Apple Developer.

---

## Une manche en images

### 1. Calibrage (une fois par joueur)

<img src="docs/screenshots/profiles.png" width="240" align="right" alt="Carte d'identité vocale d'un joueur">

Environ 4 minutes, conservées d'une partie à l'autre :

1. test du micro ;
2. caméra facultative : 15 s immobile pour le **pouls de repos** et la lumière ;
3. deux lectures (empreinte vocale, ton habituel) puis un comptage (ligne de base) ;
4. **4 vérités et 4 mensonges imposés**, lus à voix haute par la machine, pour qu'elle
   apprenne à quoi ressemblent *tes* mensonges.

Chaque profil affiche sa **carte d'identité vocale** (hauteur de voix, temps de réponse,
débit, silences, pouls de repos), la fiabilité de la machine sur ce joueur et ses
« tics » les plus révélateurs.

<br clear="right">

### 2. Le salon

<img src="docs/screenshots/lobby.png" width="240" align="right" alt="Salon : mode, histoire, joueurs">

L'hôte choisit le mode (Jeu ou Libre), une [histoire](#histoires), le paquet de questions,
le nombre de manches, la durée du vote et si les consignes sont imposées ou choisies par
chacun. Les joueurs calibrés s'ajoutent d'un toucher.

<br clear="right">

### 3. La question

<p>
<img src="docs/screenshots/story.png" width="240" alt="Prologue et premier chapitre de l'histoire du KGB">
<img src="docs/screenshots/asking.png" width="240" alt="L'interrogateur choisit une question">
</p>

Un joueur passe **sur la sellette** et reçoit une consigne secrète (*MENS* ou *DIS LA
VÉRITÉ*), visible seulement en maintenant le doigt dessus. Le joueur suivant devient
**interrogateur** : il choisit parmi 3 questions, en redemande, ou écrit la sienne. Les
questions déjà posées sont mémorisées pour ne pas revenir d'une soirée à l'autre.

### 4. Le polygraphe en direct

<p>
<img src="docs/screenshots/polygraph.gif" width="240" alt="Polygraphe en direct pendant la réponse">
<img src="docs/screenshots/voting.png" width="240" alt="Vote : vérité ou mensonge, avec pari">
</p>

Pendant la réponse, tous les appareils affichent le tracé de la voix (seule son amplitude
circule, jamais l'audio). Puis chacun vote **Vérité** ou **Mensonge**, avec un pari
facultatif « 🔥 sûr de moi ». Le verdict de la machine reste **sous scellés** jusqu'à la fin
du vote, limité à 15, 30 ou 60 s (ou illimité).

### 5. La révélation

<p>
<img src="docs/screenshots/reveal.gif" width="240" alt="Révélation : l'aiguille hésite, se fige, puis la vérité éclate">
<img src="docs/screenshots/factors.png" width="240" alt="Facteurs qui ont trahi le joueur">
</p>

L'aiguille hésite, se fige sur l'**indice de mensonge** (0-100), puis la vérité éclate. La
machine explique ce qui a trahi le joueur (« voix plus aiguë +1,6σ », « pouls plus
rapide »…). Points :

| Qui | Gain |
|---|---|
| Votant | +1 si juste, +2 s'il avait parié ; −1 s'il avait parié à tort ; ⚡ bonus de série |
| Sujet | +1 par votant trompé, +2 s'il a berné la machine |
| Interrogateur | +1 si la machine démasque le menteur (« question piège ») |

La machine **apprend** de chaque réponse révélée : les poids du joueur sont réajustés.

### 6. Fin de partie

<p>
<img src="docs/screenshots/finished.png" width="240" alt="Podium">
<img src="docs/screenshots/awards.png" width="240" alt="Trophées">
</p>

Podium, épilogue de l'histoire avec un grade pour chacun, **trophées** (Maître menteur,
Détecteur humain, Sang-froid, Trop transparent, Flambeur, Question piège), score de la
machine et récapitulatif des manches, à partager d'un bouton.

---

## Deux modes : Jeu et Libre

<p>
<img src="docs/screenshots/free.png" width="240" alt="Mode libre : choisir qui interroger">
<img src="docs/screenshots/free-reveal.png" width="240" alt="Mode libre : verdict et aveu">
</p>

- **🎮 Jeu** : manches structurées, consignes secrètes, interrogateur, votes, paris et
  points (ci-dessus).
- **🎤 Libre** : une salle d'interrogatoire ouverte, sans manches ni points. N'importe qui
  choisit un joueur et lui pose **la question qu'il veut** (ou pioche une idée), depuis
  n'importe quel appareil. La personne interrogée ment ou dit vrai à sa guise, la machine
  rend son verdict aussitôt, puis elle peut **avouer** (ce qui entraîne la machine) ou
  garder le secret. On peut rejoindre la salle en cours de route ; « Terminer » affiche
  toutes les questions posées.

---

## Histoires

En mode Jeu comme en mode Libre, une histoire peut habiller la partie : 🪆 agent du KGB,
🕶️ espion de la CIA, 🎬 star de cinéma, 🔎 meurtre au manoir, 🏴‍☠️ mutinerie à bord.

Un **prologue** lu à voix haute ouvre la partie, des **chapitres** font avancer l'intrigue au
fil des manches (dénouement à la dernière), les questions se jouent dans la peau de son
personnage, les consignes et verdicts prennent le vocabulaire de l'histoire, et
l'**épilogue** attribue un grade à chacun selon le classement.

---

## Jouer à plusieurs

| Façon de jouer | Comment |
|---|---|
| **Un seul appareil** | On se le passe. La consigne secrète ne s'affiche qu'en la maintenant appuyée, et l'**attribution de la voix** vérifie que c'est bien la bonne personne qui répond (empreinte vocale MFCC + hauteur). |
| **Chacun son appareil** | Un appareil héberge et affiche un code à 6 chiffres, son adresse IP et un QR code. Les autres trouvent la partie automatiquement, scannent le QR code ou saisissent l'adresse. Plusieurs joueurs peuvent partager un appareil invité. |
| **Sans installer** | Un téléphone scanne le QR code de l'hôte et joue dans Safari ou Chrome (HTTPS local, port 47822 ; accepter une fois l'avertissement de certificat). Le moteur Rust y tourne en **WebAssembly** : analyse, profils et calibrage restent sur le téléphone. |

Réseau : même Wi-Fi, ou **partage de connexion** d'un des téléphones, qui fonctionne sans
internet. Une coupure (veille, Wi-Fi instable) déclenche une **reconnexion automatique**
pendant ~35 s ; le joueur retrouve sa place.

<img src="docs/screenshots/settings.png" width="240" align="right" alt="Réglages">

**Réglages** : taille du texte, sons, vibrations, caméra par défaut, **halo lumineux**
(l'écran éclaire le visage quand la pièce est trop sombre), voix et vitesse de lecture des
questions, effacement de toutes les données. Animations coupées si le système demande de
les réduire.

<br clear="right">

---

## Ce que mesure la machine

| Signal | Source | Méthode |
|---|---|---|
| Temps de réponse, silences, débit | micro | détection d'activité vocale |
| Hauteur de voix, jitter, shimmer | micro | YIN |
| Empreinte vocale (qui parle ?) | micro | MFCC |
| Pouls | caméra (facultative) | rPPG, méthode CHROM + FFT |
| Agitation | caméra (facultative) | différence d'images |

Chaque mesure est comparée à la **ligne de base du joueur** (médiane et écart absolu
médian), puis combinée par une **régression logistique régularisée** propre à ce joueur,
choisie par validation croisée sur son calibrage et affinée à chaque réponse révélée. Une
correction de dérive compense la fatigue ou l'excitation qui montent au fil de la soirée.

---

## Sécurité et vie privée

**Rien ne quitte l'appareil** : l'audio et l'image sont analysés localement puis oubliés.
Seuls le verdict, l'amplitude de la voix et les scores transitent sur le réseau local. Les
profils sont stockés dans un fichier lisible par l'utilisateur seul (0600). Voir la
[politique de confidentialité](PRIVACY.md) et [SECURITY.md](SECURITY.md).

| Menace | Protection |
|---|---|
| Écoute du Wi-Fi (même par un joueur qui connaît le code) | Échange de clés **SPAKE2** authentifié par le code, puis **ChaCha20-Poly1305** avec une clé par connexion et par sens : la consigne secrète reste illisible. |
| Vol du code par écoute | Le code n'est jamais transmis ; une capture ne permet pas de le retrouver hors ligne. |
| Deviner le code | 5 échecs ⇒ IP bloquée 5 min ; 20 échecs au total ⇒ nouveau code. |
| Fausse partie annoncée | Un faux hôte qui ignore le code ne peut pas établir la session. |
| Messages modifiés, rejoués, réordonnés | Rejetés (authentification + compteur de nonce strict). |
| Saturation | Trames ≤ 256 Kio, 16 connexions max (12 par IP côté navigateur), poignée de main ≤ 10 s, 30 messages/s, files bornées. |
| Données hostiles d'un pair | Bornées et validées par l'hôte, échappées à l'affichage, CSP stricte. |
| Prise de place d'un joueur déconnecté | Reprise uniquement avec le jeton secret remis à l'appareil d'origine. |

Limite assumée : l'analyse se fait sur l'appareil du sujet, pour que sa voix et son image
ne le quittent pas. Un joueur qui modifierait l'application pourrait donc falsifier son
propre verdict ; pour un jeu de soirée, la confidentialité passe avant.

---

## Mises à jour

- **Android** : Google Play installe les nouvelles versions. L'APK des releases ne se met
  pas à jour seule : installer la nouvelle APK par-dessus garde les profils.
- **Bureau** : l'application vérifie au démarrage puis toutes les 6 heures ; un bandeau
  propose d'installer la nouvelle version, qui redémarre l'app. Rien ne s'installe sans un
  clic, pour ne jamais couper une partie. Les paquets sont signés (minisign) et refusés si
  la signature ne correspond pas à la clé publique de `tauri.conf.json`.

Le détail de chaque version est dans le [CHANGELOG](CHANGELOG.md).

---

## Développement

```bash
# Rust (si absent) : https://rustup.rs
npm install
npm run dev                 # application de bureau en mode développement
npm run build               # paquet installable (.app/.dmg, .exe, .deb/.AppImage)
cargo test --workspace && cargo clippy --workspace --all-targets
```

**Moteur web** : `npm run web` compile `crates/youliar-web` en WebAssembly dans `ui/web/`
(fait automatiquement avant `tauri dev` et `tauri build`). Prérequis, une fois :
`rustup target add wasm32-unknown-unknown` et
`cargo install wasm-bindgen-cli --version 0.2.130 --locked`.

**Tests de bout en bout** : `./scripts/e2e/run.sh` démarre un vrai hôte ; Chrome sans
interface crée un joueur, rejoint, recharge la page et analyse une voix de synthèse.

**Mobile** : `npx tauri android dev` (Android Studio + NDK). Le projet Android est versionné
dans `src-tauri/gen/android` ; fiche et réponses de la console Google Play dans
[store/README.md](store/README.md). iOS : `npx tauri ios init && npx tauri ios dev` (Xcode),
textes d'autorisation dans `src-tauri/Info.plist`.

**Film publicitaire** : `./scripts/ad/build.sh` filme l'interface, compose la musique
(SoundCraft), dessine le cadre et le logo (PhotoCraft), monte et exporte les deux formats
(FilmCraft) dans `docs/promo/video/`. Les projets restent dans `store/promo/video/projet`
(non versionné) pour retoucher le film dans les apps.

**Captures** : `./scripts/docs/readme.sh` régénère les images et GIF de ce README, puis
`./scripts/store/promo.sh` compose les visuels promotionnels (captures légendées et bannière
du Play Store, bandeau ci-dessus) en documents à calques dans
[PhotoCraft](https://github.com/storytold/photocraft) (ArtCraft), et
`scripts/store/play_listing.py` les envoie sur la fiche. Les écrans sont la vraie interface,
alimentée par des vues produites par le moteur (`examples/store_views.rs`), pas des
maquettes dessinées à la main.

### Architecture

```
crates/youliar-core/   Rust pur, testé, sans interface
  audio.rs     VAD, latence, hauteur (YIN), jitter, shimmer, pauses, débit, MFCC
  video.rs     pouls par rPPG (CHROM + FFT), agitation
  model.rs     ligne de base par joueur, logistique régularisée, apprentissage, locuteur
  questions.rs protocole de calibrage
  game.rs      machine à états de la partie, droits par appareil, vues filtrées (secrets)
  protocol.rs  messages réseau (trames bornées sur TCP, balise UDP)
  secure.rs    SPAKE2 + ChaCha20-Poly1305
  themes.rs    les cinq histoires
crates/youliar-web/    le même cœur en WebAssembly pour les navigateurs
src-tauri/             application Tauri : commandes, profils, réseau (tokio), HTTPS, halo, mises à jour
ui/                    interface HTML/CSS/JS sans framework ni bundler
```

L'hôte détient l'unique état de partie qui fait foi ; une partie sur un seul appareil est
un hôte sans réseau. Ports : TCP 47820 (partie), UDP 47821 (découverte), TCP 47822 (page
HTTPS et WebSocket pour les navigateurs).

Conventions de commit, publication d'une version et clés : [CONTRIBUTING.md](CONTRIBUTING.md).

### Pistes

- Bluetooth LE pour jouer sans réseau.
- Détection du visage (suivi au lieu d'une zone ovale fixe, clignements).
- Traductions.
- App iOS (compte Apple Developer requis).

---

Licence MIT.
