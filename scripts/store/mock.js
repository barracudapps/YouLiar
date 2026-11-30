// Remplace window.__TAURI__ pour les captures : vues produites par le vrai moteur
// (examples/store_views.rs), injectées par shots.js via window.__STORE__.
(() => {
  const { view, themes, profiles, settings, live } = window.__STORE__;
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
    event: {
      listen: async (name, cb) => {
        // Polygraphe en direct (README) : niveau de voix synthétique du sujet observé.
        if (name === 'live-level' && live) {
          const t0 = performance.now();
          const id = setInterval(() => {
            const t = (performance.now() - t0) / 1000;
            const syllables = Math.max(0, Math.sin(t * 9) * Math.sin(t * 2.3 + 1));
            const pause = (t % 3.2) > 2.6 ? 0.1 : 1;
            cb({ payload: { player: live, level: 0.08 + 0.75 * syllables * pause + Math.random() * 0.08 } });
          }, 50);
          return () => clearInterval(id);
        }
        return () => {};
      },
    },
  };
  try { localStorage.setItem('yl.camera', 'false'); Object.entries(settings ?? {}).forEach(([k, v]) => localStorage.setItem('yl.' + k, v)); } catch { /* ignoré */ }
})();
