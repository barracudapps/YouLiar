// Remplace window.__TAURI__ pour les captures : vues produites par le vrai moteur
// (examples/store_views.rs), injectées par shots.js via window.__STORE__.
(() => {
  const { view, themes, profiles, settings } = window.__STORE__;
  window.__TAURI__ = {
    core: {
      invoke: async (cmd) => ({
        session_info: view ? { mode: 'local' } : { mode: 'none' },
        game_state: view,
        profiles_list: profiles,
        themes_list: themes,
        app_version: '1.0',
        player_infos: profiles.map(({ id, name, avatar, calibrated }) => ({ id, name, avatar, calibrated })),
        edge_light: false,
        update_check: null,
      })[cmd] ?? null,
    },
    event: { listen: async () => () => {} },
  };
  try { localStorage.setItem('yl.camera', 'false'); Object.entries(settings ?? {}).forEach(([k, v]) => localStorage.setItem('yl.' + k, v)); } catch { /* ignoré */ }
})();
