# Conventions

## Commits

Inspirées de l'historique d'Odoo : le diff dit *quoi*, le message dit *pourquoi*.

```
[TAG] module: short imperative summary in English

Body wrapped at 72 characters explaining WHY the change is needed:
the problem, the constraint, the alternatives rejected, the choices
made and their trade-offs.
```

| Tag | Usage |
|---|---|
| `[ADD]` | nouveau module ou composant |
| `[IMP]` | amélioration ou fonctionnalité dans un module existant |
| `[FIX]` | correctif |
| `[REF]` | refactoring sans changement de comportement |
| `[PERF]` | performance |
| `[SEC]` | durcissement de sécurité |
| `[REM]` | suppression |
| `[REV]` | revert |
| `[MOV]` | déplacement de fichiers |
| `[I18N]` | traductions |
| `[REL]` | version publiée (numéros de version, CHANGELOG, tag) |

Modules : `youliar-core` (crate d'analyse et de jeu), `app` (coque Tauri, `src-tauri/`),
`ui` (interface web), `docs`. Plusieurs modules : `[IMP] youliar-core, ui: …` ;
changement transverse : `[IMP] various: …`.

* Résumé ≤ 72 caractères, impératif, sans point final.
* Un commit = un sujet cohérent qui compile et dont les tests passent
  (`cargo test --workspace`, `cargo clippy --workspace --all-targets`).

## Versions (SemVer)

`MAJEUR.MINEUR.CORRECTIF`, une seule version pour tout le dépôt (crates Rust,
`tauri.conf.json`, `package.json`), publiée par un commit `[REL] x.y.z` et un tag annoté
`vx.y.z`.

Tant que la version est en `0.y.z` (pas encore éprouvée sur mobile en conditions réelles) :

* `0.MINEUR` : nouvelle fonctionnalité, ou changement incompatible (format des profils,
  protocole réseau) ;
* `0.y.CORRECTIF` : correctifs et améliorations compatibles.

À partir de `1.0.0` : MAJEUR pour toute incompatibilité (profils non relisibles, protocole),
MINEUR pour une fonctionnalité compatible, CORRECTIF pour un correctif.

`PROTOCOL_VERSION` (`crates/youliar-core/src/protocol.rs`) est indépendant : il augmente à
chaque changement du format échangé sur le réseau, pour que des versions incompatibles se
refusent proprement au lieu d'échouer en pleine partie.

## Publication automatique

Pousser le tag `vx.y.z` déclenche `.github/workflows/release.yml` : vérification que le tag
correspond aux numéros de version, release brouillon avec la section du CHANGELOG, builds
macOS universel / Windows / Linux, puis publication. Les apps installées voient la mise à
jour dès que la release est publique (`latest.json` de la dernière release). En parallèle,
l'App Bundle Android part en production sur Google Play (notes « Nouveautés » tirées du
CHANGELOG, 500 caractères) ; les téléphones le reçoivent après l'examen de Google. Chaque
envoi à Google Play exige un `versionCode` nouveau, déduit de la version : un tag déjà
envoyé ne peut pas être renvoyé, il faut une version corrective.
Un tag déjà poussé se recompile depuis l'onglet Actions (« Run workflow »).

La CI n'ajoute pas l'Android à la release GitHub. `scripts/release/android_github.sh vx.y.z`
compile ici l'APK universelle et l'AAB, signés avec le keystore, et les y joint
(`YouLiar_x.y.z_android.apk` / `.aab`). Sans minutes GitHub Actions, tout se fait aussi en
local : builds de bureau (voir plus bas), `play_upload.py` pour Google Play.

Secrets du dépôt (Settings → Secrets and variables → Actions) :

| Secret | Contenu |
|---|---|
| `TAURI_SIGNING_PRIVATE_KEY` | clé privée minisign (`~/.tauri/youliar.key`) |
| `TAURI_SIGNING_PRIVATE_KEY_PASSWORD` | son mot de passe |
| `ANDROID_KEYSTORE_BASE64` | `base64 -i ~/.tauri/youliar-android.jks` |
| `ANDROID_KEYSTORE_PASSWORD` | mot de passe du keystore (alias `youliar`) |
| `PLAY_SERVICE_ACCOUNT_JSON` | clé JSON du compte de service Google Cloud autorisé dans la Play Console (publication) |

Envoi manuel d'un AAB (première version, CI indisponible) : `scripts/release/play_upload.py`
(mode d'emploi en tête du fichier ; clé `~/.tauri/youliar-play-publisher.json`). Tant que
l'app n'a jamais été publiée, Google n'accepte par l'API qu'une release `--status draft`.
Configuration de la console et réponses aux déclarations : `store/README.md`.

Variable facultative `PLAY_TRACK` (Settings → Variables) : piste Google Play visée,
`production` par défaut (`internal`, `alpha`, `beta` pour tester).

**La clé minisign ne se remplace pas** : sans elle, les apps installées refusent toute
nouvelle version. Le keystore Android est la *clé d'importation* Google Play (Google signe
lui-même les APK livrés aux téléphones) : perdue, elle se réinitialise depuis la Play
Console, mais en plusieurs jours. Les sauvegarder hors de cette machine.

Build local avec les paquets de mise à jour :

```bash
export TAURI_SIGNING_PRIVATE_KEY="$(cat ~/.tauri/youliar.key)"
export TAURI_SIGNING_PRIVATE_KEY_PASSWORD="$(cat ~/.tauri/youliar.key.password)"
npx tauri build --bundles app
```
