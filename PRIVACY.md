# Politique de confidentialité de YouLiar

*En vigueur depuis le 30 novembre 2026.* [English version below](#youliar-privacy-policy).

YouLiar est un jeu de soirée édité par **barracudapps** (contact :
[barracudapps@gmail.com](mailto:barracudapps@gmail.com)). Ce document explique quelles
données l'application utilise, où elles restent et comment les effacer. Il s'applique à
l'application Android (Google Play), aux applications pour ordinateur (macOS, Windows,
Linux) et à la page web servie par l'application aux joueurs qui rejoignent une partie
depuis un navigateur.

## En bref

* **Aucune donnée n'est envoyée à l'éditeur ni à un tiers.** YouLiar n'a ni compte, ni
  serveur, ni publicité, ni outil de mesure d'audience, ni rapport de plantage.
* La voix et l'image sont **analysées sur l'appareil, en mémoire, puis oubliées** : rien
  n'est enregistré sous forme de son, de photo ou de vidéo.
* Les profils de joueurs restent **sur l'appareil** et s'effacent depuis l'application.
* En partie à plusieurs appareils, les échanges restent **sur le réseau local** et sont
  **chiffrés**.

## Données utilisées

| Donnée | Pourquoi | Où elle reste | Durée |
|---|---|---|---|
| Son du micro pendant une réponse ou un calibrage | Mesurer des indices de voix (hauteur, débit, tremblements, temps de réponse) | Mémoire de l'appareil, le temps de l'analyse | Effacé aussitôt l'analyse finie |
| Image de la caméra (facultative) | Estimer le pouls et l'agitation | Mémoire de l'appareil ; seules des moyennes de couleur et de mouvement sont calculées | Effacée image par image |
| Profil de joueur : prénom ou pseudo, avatar, mesures de référence de la voix et du pouls, réglages appris pendant les parties | Reconnaître le joueur et comparer ses réponses à ses habitudes | Stockage privé de l'application sur l'appareil (stockage local du navigateur pour les joueurs web) | Jusqu'à ce que le joueur le supprime ou désinstalle l'application |
| Questions déjà posées | Éviter de reposer les mêmes questions | Stockage privé de l'application | Idem |
| Réglages (taille du texte, son, voix, caméra) | Confort d'utilisation | Stockage local de l'application | Idem |

YouLiar ne collecte ni localisation, ni contacts, ni identifiant publicitaire, ni adresse
e-mail, ni numéro de téléphone.

### Le pouls et la voix sont-ils des données de santé ?

L'estimation du pouls et les indices de stress servent uniquement au jeu. Ce ne sont pas
des mesures médicales et elles ne doivent pas être utilisées comme telles. Elles ne
quittent pas l'appareil, sauf le résultat affiché aux autres joueurs pendant une partie
(voir ci-dessous).

## Parties à plusieurs appareils

Quand un joueur héberge ou rejoint une partie réseau :

* l'appareil hôte annonce la partie sur le réseau local (nom de la partie, nom de
  l'appareil hôte, nombre de joueurs) pour qu'elle apparaisse chez les autres ;
* les appareils échangent, **chiffrés** (code de partie, SPAKE2 et ChaCha20-Poly1305), les
  prénoms et avatars des joueurs, les questions, les votes, les scores et le verdict de la
  machine (indice de mensonge, principaux indices, pouls estimé). **Ni son ni image ne
  sont transmis** ;
* les joueurs qui rejoignent depuis un navigateur reçoivent l'interface du jeu directement
  de l'appareil hôte, en HTTPS, sans passer par Internet.

Ces informations sont partagées avec les joueurs présents, à l'initiative des joueurs, et
disparaissent à la fin de la partie.

## Autorisations

* **Micro** : indispensable pour analyser les réponses.
* **Caméra** : facultative, pour l'estimation du pouls et de l'agitation ; le jeu
  fonctionne sans.
* **Réseau / Wi-Fi** : trouver et rejoindre les parties sur le réseau local.

## Services tiers

* **Google Play** télécharge, installe et met à jour l'application Android ; ces
  opérations relèvent de la [politique de confidentialité de
  Google](https://policies.google.com/privacy).
* **GitHub** (applications pour ordinateur uniquement) : au démarrage puis toutes les
  6 heures, l'application demande à GitHub s'il existe une nouvelle version. GitHub reçoit
  alors, comme pour toute page web, l'adresse IP et la version demandée
  ([politique de GitHub](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement)).
  L'application Android ne fait pas cette demande.

## Vos droits et l'effacement

Les données ne quittant pas votre appareil, l'éditeur n'en détient aucune copie et ne peut
ni les consulter ni les transmettre. Vous en gardez la maîtrise :

* **Réglages → Effacer toutes mes données** supprime tous les profils, calibrages et
  préférences ;
* un profil se supprime individuellement depuis l'écran « Joueurs » ;
* désinstaller l'application efface son stockage.

Au sens du RGPD, l'éditeur ne réalise donc aucun traitement de vos données personnelles.
Pour toute question, ou pour exercer un droit que vous pensez applicable, écrivez à
[barracudapps@gmail.com](mailto:barracudapps@gmail.com). Vous pouvez aussi saisir
l'autorité de protection des données de votre pays (en France, la CNIL ; en Belgique,
l'Autorité de protection des données).

## Enfants

YouLiar s'adresse aux adolescents et aux adultes (13 ans et plus) et n'est pas conçu pour
les enfants. Il ne collecte sciemment aucune donnée d'enfant.

## Modifications

Toute modification de cette politique est publiée dans ce fichier, avec sa date ;
l'historique complet est visible sur
[GitHub](https://github.com/barracudapps/YouLiar/commits/master/PRIVACY.md).

---

# YouLiar privacy policy

*Effective November 30, 2026.*

YouLiar is a party game published by **barracudapps** (contact:
[barracudapps@gmail.com](mailto:barracudapps@gmail.com)). This policy covers the Android
app (Google Play), the desktop apps (macOS, Windows, Linux) and the web page the app serves
to players who join a game from a browser.

## Summary

* **No data is sent to the publisher or to any third party.** YouLiar has no account, no
  server, no ads, no analytics and no crash reporting.
* Voice and camera images are **analysed on the device, in memory, then discarded**. No
  audio, photo or video is ever stored.
* Player profiles stay **on the device** and can be deleted from the app.
* Multi-device games stay **on the local network** and are **encrypted**.

## Data used

| Data | Purpose | Where it stays | Retention |
|---|---|---|---|
| Microphone audio during an answer or calibration | Measure voice cues (pitch, pace, tremor, response time) | Device memory, during analysis | Discarded as soon as the analysis ends |
| Camera image (optional) | Estimate pulse and fidgeting | Device memory; only colour and motion averages are computed | Discarded frame by frame |
| Player profile: first name or nickname, avatar, baseline voice and pulse measurements, settings learned during games | Recognise the player and compare answers with their usual behaviour | App-private storage on the device (browser local storage for web players) | Until the player deletes it or uninstalls the app |
| Questions already asked | Avoid repeating questions | App-private storage | Same |
| Preferences (text size, sound, voice, camera) | Convenience | App local storage | Same |

YouLiar does not collect location, contacts, advertising ID, email address or phone number.
Pulse and stress estimates are for entertainment only and are not medical measurements.

## Multi-device games

The host device announces the game on the local network (game name, host device name,
player count). Devices exchange, **encrypted** (game code, SPAKE2 and ChaCha20-Poly1305),
player names and avatars, questions, votes, scores and the machine's verdict (lie index,
main cues, estimated pulse). **No audio or image is transmitted.** Browser players load the
game interface directly from the host device over HTTPS, without going through the
Internet. This information is shared with the players present, at their initiative, and is
gone when the game ends.

## Permissions

Microphone (required to analyse answers), camera (optional, pulse and fidgeting), network
and Wi-Fi (find and join games on the local network).

## Third-party services

Google Play downloads, installs and updates the Android app under
[Google's privacy policy](https://policies.google.com/privacy). The desktop apps ask
GitHub for a newer version at startup and every 6 hours; GitHub then sees the IP address
and the requested version, as for any web request. The Android app makes no such request.

## Your rights and deletion

As the data never leaves your device, the publisher holds no copy of it. Use
**Settings → Erase all my data** ("Effacer toutes mes données"), delete a profile from the
Players screen, or uninstall the app. Under the GDPR, the publisher therefore carries out no
processing of your personal data. For any question, write to
[barracudapps@gmail.com](mailto:barracudapps@gmail.com); you may also contact your local
data protection authority.

## Children

YouLiar is intended for teenagers and adults (13+) and is not designed for children. It
does not knowingly collect any data from children.

## Changes

Changes are published in this file with their date; the full history is on
[GitHub](https://github.com/barracudapps/YouLiar/commits/master/PRIVACY.md).
