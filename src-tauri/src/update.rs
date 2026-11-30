//! Mises à jour : chaque tag `vx.y.z` poussé sur GitHub produit une release (voir
//! `.github/workflows/release.yml`).
//!
//! - Bureau : le greffon updater de Tauri lit `latest.json` dans la dernière release,
//!   vérifie la signature minisign avec la clé publique de `tauri.conf.json`, installe et
//!   relance l'application.
//! - Android : l'application est distribuée par Google Play, qui installe lui-même les
//!   nouvelles versions. Rien à vérifier ici : un lien vers GitHub proposerait une version
//!   pas encore validée par Google, et signée autrement que celle du Play Store.
//!
//! L'interface est prévenue par l'événement `update-available` ; rien n'est installé sans
//! que le joueur le demande, pour ne jamais couper une partie.

use serde::Serialize;
use std::sync::Mutex;
use std::time::Duration;
use tauri::{AppHandle, Emitter, State};

/// Délai entre deux vérifications pendant que l'application reste ouverte.
const CHECK_EVERY: Duration = Duration::from_secs(6 * 3600);

#[derive(Clone, Debug, Serialize, PartialEq)]
pub struct UpdateInfo {
    pub version: String,
    pub notes: Option<String>,
    /// `true` : installation dans l'application ; `false` : téléchargement à ouvrir.
    pub in_app: bool,
}

#[derive(Default)]
pub struct UpdateState {
    #[cfg(desktop)]
    pending: Mutex<Option<tauri_plugin_updater::Update>>,
    /// Empêche deux installations simultanées (double clic).
    installing: Mutex<bool>,
}

/// Lance la vérification au démarrage puis périodiquement. Les versions de développement
/// ne vérifient pas : elles se croiraient toujours en retard ou en avance.
pub fn spawn_checks(app: AppHandle) {
    if cfg!(debug_assertions) || cfg!(mobile) {
        return;
    }
    tauri::async_runtime::spawn(async move {
        // Laisser l'interface s'abonner aux événements avant d'annoncer quoi que ce soit.
        tokio::time::sleep(Duration::from_secs(5)).await;
        loop {
            match check(&app).await {
                Ok(Some(info)) => {
                    let _ = app.emit("update-available", info);
                }
                Ok(None) => {}
                Err(e) => eprintln!("vérification des mises à jour impossible : {e}"),
            }
            tokio::time::sleep(CHECK_EVERY).await;
        }
    });
}

#[cfg(desktop)]
async fn check(app: &AppHandle) -> Result<Option<UpdateInfo>, String> {
    use tauri::Manager;
    use tauri_plugin_updater::UpdaterExt;
    let update = app.updater().map_err(|e| e.to_string())?.check().await.map_err(|e| e.to_string())?;
    let info = update.as_ref().map(|u| UpdateInfo { version: u.version.clone(), notes: u.body.clone(), in_app: true });
    *app.state::<UpdateState>().pending.lock().unwrap() = update;
    Ok(info)
}

#[cfg(mobile)]
async fn check(_app: &AppHandle) -> Result<Option<UpdateInfo>, String> {
    Ok(None)
}

/// Vérification à la demande (bouton des réglages).
#[tauri::command]
pub async fn update_check(app: AppHandle) -> Result<Option<UpdateInfo>, String> {
    if cfg!(debug_assertions) {
        return Ok(None);
    }
    check(&app).await
}

/// Installe la mise à jour trouvée puis relance (bureau), ou ouvre l'APK (Android).
#[tauri::command]
pub async fn update_install(app: AppHandle, state: State<'_, UpdateState>) -> Result<(), String> {
    {
        let mut busy = state.installing.lock().unwrap();
        if *busy {
            return Err("Mise à jour déjà en cours.".into());
        }
        *busy = true;
    }
    let result = install(&app, &state).await;
    *state.installing.lock().unwrap() = false;
    result
}

#[cfg(desktop)]
async fn install(app: &AppHandle, state: &UpdateState) -> Result<(), String> {
    let update = state.pending.lock().unwrap().take().ok_or("Aucune mise à jour à installer.")?;
    let mut done = 0usize;
    let progress = app.clone();
    update
        .download_and_install(
            move |chunk, total| {
                done += chunk;
                if let Some(total) = total.filter(|t| *t > 0) {
                    let _ = progress.emit("update-progress", (done as f64 / total as f64).min(1.0));
                }
            },
            || {},
        )
        .await
        .map_err(|e| e.to_string())?;
    // Les halos sont des fenêtres à part : on les ferme avant de relancer.
    crate::edge::off(app);
    app.restart();
}

#[cfg(mobile)]
async fn install(_app: &AppHandle, _state: &UpdateState) -> Result<(), String> {
    Err("Les mises à jour arrivent par Google Play.".into())
}
