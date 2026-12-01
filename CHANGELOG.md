# Journal des versions

Format inspiré de [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/), versions
[SemVer](https://semver.org/lang/fr/) (voir `CONTRIBUTING.md`).

Les versions 0.1.0 à 0.3.0 sont des étapes de développement antérieures à l'historique git,
qui commence à 0.4.0. Elles sont décrites ici pour garder la trace des choix, sans tag.

## [0.12.2] — 2026-12-01

### Ajouté
- **Android sans Google Play** : l'APK (et l'AAB) sont joints à la release GitHub.

### Corrigé
- **Android** : l'icône de YouLiar s'affiche enfin sur l'écran d'accueil (c'était l'icône
  par défaut de Tauri) ; icône adaptative, compatible avec les icônes à thème.

## [0.12.1] — 2026-11-30

### Ajouté
- Lien vers la **politique de confidentialité** dans les réglages.

## [0.12.0] — 2026-11-30

### Ajouté
- **Google Play** : l'application Android est publiée sur le Play Store, qui installe aussi
  ses mises à jour.
- **Politique de confidentialité** (PRIVACY.md) : aucune donnée n'est envoyée à l'éditeur
  ni à un tiers ; voix et image sont analysées sur l'appareil puis oubliées.

### Corrigé
- Écran « Joueurs » sur les téléphones étroits : les boutons ne sortent plus de l'écran.

## [0.11.0] — 2026-11-22

### Ajouté
- **Mises à jour automatiques** : chaque version publiée est compilée par GitHub (macOS
  universel, Windows, Linux, Android). L'application vérifie au démarrage puis toutes les
  6 heures et propose d'installer la nouvelle version en un clic ; elle redémarre toute
  seule. Paquets signés, refusés si la signature ne correspond pas. Bouton « Rechercher une
  mise à jour » dans les réglages.
- **Android** : APK signé publié avec chaque version ; l'application signale les nouvelles
  versions et ouvre le téléchargement.

## [0.10.0] — 2026-11-11

### Ajouté
- **Partager les résultats** en fin de partie : classement, scores, précision de la machine
  et trophées en texte, via le partage du téléphone ou le presse-papiers.
- **Taille du texte** réglable (Normal, Grand, Très grand) pour lire de loin.

### Sécurité
- Page web de l'hôte : au plus 12 connexions simultanées par appareil, et les appareils
  bannis pour codes erronés sont refusés avant même la connexion chiffrée.

## [0.9.0] — 2026-11-10

### Ajouté
- **Bonus de série ⚡** : 3 votes justes d'affilée rapportent +1 (puis à 6, 9…) ; un vote
  raté remet le compteur à zéro. La série en cours s'affiche dans les scores.

### Amélioré
- **Navigateur** : recharger la page (fréquent sur téléphone) reprend sa place dans la
  partie au lieu de renvoyer à l'accueil. Icône et couleur d'application sur l'écran
  d'accueil du téléphone.
- **Performances** : l'interface et le moteur sont envoyés compressés aux navigateurs
  (environ 3 fois moins de données) et ne sont plus retéléchargés à chaque visite.

## [0.8.0] — 2026-11-09

### Ajouté
- **Rejoindre depuis un navigateur, sans installer l'application** : l'hôte sert l'interface
  en HTTPS sur le réseau local ; le QR code du salon s'ouvre avec l'appareil photo d'un
  téléphone. Analyse, profils et calibrage tournent dans le navigateur (WebAssembly) ;
  connexion chiffrée identique à celle de l'application.

### Amélioré
- **Détection des mensonges** : calibrage par paires (chaque question posée une fois en
  vérité, une fois en mensonge, ordre contrebalancé), ligne de base robuste (médiane, écart
  absolu médian), réglage du modèle par validation croisée, correction de la dérive des
  conditions pendant la partie.
- Fiabilité mesurée affichée après le calibrage, avec les indices qui trahissent le joueur.

### À savoir
- Les profils existants restent valables, mais **un nouveau calibrage est recommandé** pour
  profiter du protocole par paires et obtenir une fiabilité mesurée.

## [0.7.0] — 2026-11-09

### Ajouté
- **Histoires** : agent du KGB, espion de la CIA, star de cinéma, meurtre au manoir,
  mutinerie à bord. Prologue et chapitres lus à voix haute, questions à jouer dans son rôle,
  consignes et verdicts dans le vocabulaire de l'histoire, épilogue et grades selon le
  classement, couleurs propres à chaque histoire.

## [0.6.0] — 2026-11-09

### Ajouté
- Temps de vote réglable (15, 30, 60 s ou illimité) avec compte à rebours et révélation
  automatique.
- Rejoindre une partie en scannant le QR code affiché par l'hôte ; essai de chacune de ses
  adresses.
- Écran Réglages : sons, vibrations, caméra, halo, voix et vitesse de lecture, effacement de
  toutes les données, version.
- Modification du nom et de l'avatar d'un profil ; raccourcis clavier pour voter (V, M, S).
- Les questions déjà posées ne reviennent plus d'une soirée à l'autre.

### Performance
- La caméra n'analyse plus que 5 images/s hors des mesures et s'arrête en arrière-plan.

### Sécurité
- CSP renforcée, prototypes JavaScript gelés, audit des dépendances (`SECURITY.md`).

## [0.5.1] — 2026-11-09

### Corrigé
- Le bouton retour du calibrage ramène bien à l'écran précédent, même pendant la lecture
  d'une question ou un enregistrement.
- Halo lumineux : un seul cadre, aligné sur la zone utile de l'écran (sans barre des menus ni
  Dock) ; la fenêtre de l'app est ramenée à l'intérieur pendant qu'il est allumé, puis remise
  en place ; plus de second halo dessiné dans la fenêtre sur ordinateur.

## [0.5.0] — 2026-11-09

### Ajouté
- **Halo lumineux** quand le visage est trop sombre pour la caméra : bandes blanches sur les
  bords de l'écran (ordinateur) ou cadre lumineux dans l'interface (mobile). Modes Auto,
  Toujours, Jamais, réglables dans le salon et au calibrage caméra.

## [0.4.0] — 2026-11-09

### Ajouté
- **Mode libre** : salle d'interrogatoire où chacun choisit un joueur et lui pose la question
  qu'il veut, depuis n'importe quel appareil ; verdict immédiat ; aveu facultatif qui entraîne
  la machine ; on peut rejoindre la salle en cours ; récapitulatif de toutes les questions.
- Choix du mode (🎮 Jeu / 🎤 Libre) dans le salon.

## [0.3.0] — 2026-11-09

### Ajouté
- Interrogateur : le joueur suivant choisit parmi 3 questions ou écrit la sienne.
- Polygraphe en direct sur tous les appareils (niveau vocal uniquement, jamais l'audio).
- Paris « sûr de moi » (+2 / −1), bonus « question piège », paquet de questions « Mélange ».
- Fin de partie : podium, trophées, récapitulatif des manches.
- Révélation en trois temps, sons synthétisés, vibrations, écran maintenu allumé.
- Carte d'identité vocale et bilan par joueur, écran « Comment jouer ».

## [0.2.0] — 2026-11-09

### Sécurité
- Échange SPAKE2 authentifié par un code à 6 chiffres puis chiffrement ChaCha20-Poly1305,
  une clé par connexion (protocole réseau v2, incompatible avec v1).
- Limitation des tentatives de code, des connexions, de la taille des trames et du débit.
- Validation de toutes les données reçues d'un pair ou de l'interface ; profils en 0600.

### Performance
- Analyse de la voix 4× plus rapide (hauteur estimée à 8 kHz).
- Capture audio en AudioWorklet, commandes lourdes hors du fil principal.

### Ajouté
- Reconnexion automatique avec reprise de sa place par jeton secret.

## [0.1.0] — 2026-11-09

### Ajouté
- Calibrage par joueur (voix, ton, temps de réponse, caméra facultative).
- Analyse vocale (latence, hauteur, jitter, shimmer, pauses, débit, MFCC) et caméra (rPPG,
  agitation) ; modèle logistique par joueur qui apprend de chaque manche.
- Partie sur un seul appareil avec attribution de la voix, ou en réseau local.
