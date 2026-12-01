# Google Play : fiche et configuration

Application **YouLiar : jeu de mensonges**, paquet `com.barracudapps.youliar`, compte
développeur organisation « Pierre Lamotte - Barracud'Apps » (Play Console, compte Google
barracudapps@gmail.com, `/u/1/` dans les URL quand plusieurs comptes sont connectés).

Prérequis des visuels : l'app PhotoCraft (https://github.com/storytold/photocraft, ou via
ArtCraft Launcher) dans /Applications ; son CLI `photocraft-cli` (dans
`PhotoCraft.app/Contents/MacOS`) doit être dans le PATH (lien dans `/usr/local/bin`).

## Contenu de ce dossier

| Chemin | Usage | Régénérer |
|---|---|---|
| `listing/fr-FR/title.txt` | nom (≤ 30 caractères) | à la main |
| `listing/fr-FR/short_description.txt` | description courte (≤ 80) | à la main |
| `listing/fr-FR/full_description.txt` | description complète (≤ 4000) | à la main |
| `graphics/icon-512.png` | icône 512 × 512 | `scripts/store/promo.sh` |
| `graphics/feature-1024x500.jpg` | bannière (sans transparence) | `scripts/store/promo.sh` |
| `screenshots/phone/*.png` | 8 visuels promo 1080 × 1920 (capture légendée dans un téléphone), dans l'ordre de la fiche | `scripts/store/promo.sh` |

Les captures viennent de la vraie interface (`ui/`) et de vraies vues de partie produites par
le moteur (`crates/youliar-core/examples/store_views.rs`), composées dans
**PhotoCraft** (ArtCraft, CLI sans interface) par `scripts/store/promo_craft.py` : fond rendu
par Chrome (`promo.html`), téléphone vectoriel avec ombre et lueur, capture en objet
dynamique détourée par l'écran, titres et pastilles en calques modifiables. Les documents à
calques sont copiés dans `store/promo/*.psd` (non versionnés) pour retoucher à la main. Après
un changement visible de l'interface : `scripts/docs/readme.sh`, `scripts/store/promo.sh`,
puis `scripts/store/play_listing.py` remplace icône, bannière et captures de la fiche fr-FR
(le compte de service doit avoir le droit « Gérer la présence sur le Play Store »).

## Film publicitaire

`docs/promo/video/youliar-horizontal.mp4` (16:9) et `youliar-vertical.mp4` (9:16), 32 s,
régénérés par `scripts/ad/build.sh`. La fiche Play n'accepte qu'une **URL YouTube** pour la
vidéo promotionnelle : publier d'abord le format horizontal sur YouTube (chaîne de l'éditeur),
puis renseigner l'URL dans la fiche (Play Console → Fiche Play Store → Vidéo) ou par l'API
(`listings.update`, champ `video`).

## Réponses données dans la Play Console (30 novembre 2026)

Ces réponses doivent rester vraies : les revoir si l'application change (réseau, données,
publicité, contenu des histoires et questions).

* **Politique de confidentialité** : `https://github.com/barracudapps/YouLiar/blob/master/PRIVACY.md`,
  aussi liée dans l'app (Réglages → Politique de confidentialité).
* **Publicités** : non.
* **Accès à l'application** : « oui, restreint » uniquement pour préciser aux testeurs de
  Google qu'il n'y a pas de compte et que le multijoueur demande un second appareil et un
  code à 6 chiffres généré à chaque partie (instructions en anglais, ≤ 500 caractères).
* **Classification (IARC)** : catégorie Jeu. Violence : références seulement (« Meurtre au
  manoir », empoisonnement évoqué), cadre réaliste, ni sang ni images. Alcool et tabac :
  références rares (rhum des pirates, porto, boîte de cigares). Pas de peur, sexualité,
  jeux d'argent, grossièretés, humour grossier, achats. Interactions entre utilisateurs :
  oui (prénoms et questions personnalisées vus des autres joueurs), limitées aux invités,
  l'hôte peut retirer un joueur. Résultat : PEGI 3, ESRB Everyone 10+, USK 6.
* **Public cible** : 13-15, 16-17, 18+ (pas d'enfants de moins de 13 ans).
* **Sécurité des données** : aucune donnée collectée ni partagée (analyse sur l'appareil ;
  échanges entre joueurs chiffrés de bout en bout sur le réseau local, sans serveur).
* **Identifiant publicitaire** : non utilisé.
* **Application gouvernementale / fonctions financières / santé** : non.
* **Catégorie** : Jeu → Casual. Contact : barracudapps@gmail.com, site : le dépôt GitHub.
* **Étiquetage IA des éléments** : non (captures réelles de l'app, visuels composés dans
  PhotoCraft par `scripts/store/promo.sh`, sans génération).

## Publication automatique

* Projet Google Cloud `youliar-play`, API « Google Play Android Developer » activée.
* Compte de service `youliar-publisher@youliar-play.iam.gserviceaccount.com`, sans rôle
  Cloud, invité dans la Play Console avec, pour YouLiar seulement : publication en
  production et sur les canaux de test (plus la lecture, par défaut).
* Clé JSON : `~/.tauri/youliar-play-publisher.json` (0600), copiée dans le secret GitHub
  `PLAY_SERVICE_ACCOUNT_JSON`. Révocable depuis Google Cloud (IAM → Comptes de service →
  Clés) si elle fuit ; en créer une nouvelle et remplacer le secret.
* Chaque tag `vx.y.z` envoie l'AAB en production (variable `PLAY_TRACK` pour un autre
  canal) avec les « Nouveautés » tirées du CHANGELOG. Google examine chaque version avant
  diffusion (quelques heures à quelques jours).
* Signature : Play App Signing. Le keystore `~/.tauri/youliar-android.jks` est la clé
  d'importation ; Google détient la clé de signature de l'application. L'APK jointe aux
  releases GitHub (`scripts/release/android_github.sh`) est signée par la clé
  d'importation : elle ne peut pas mettre à jour l'app installée par Play, ni l'inverse.
* Icône du lanceur : adaptative, produite par `scripts/release/android_icon.sh` (lancé par
  `npm run icons`). L'icône de la fiche (`graphics/icon-512.png`) est envoyée à part
  (`scripts/store/play_listing.py`).
