// Captures d'écran du Play Store : interface réelle (ui/) servie localement, vues de
// partie produites par le moteur, 1080 × 1920 (9:16). Lancer via shots.sh.
const puppeteer = require('puppeteer-core');
const fs = require('fs');
const path = require('path');
const [,, base, views, out] = process.argv;
const wait = (ms) => new Promise((r) => setTimeout(r, ms));
const read = (n) => JSON.parse(fs.readFileSync(path.join(views, n + '.json'), 'utf8'));

const profiles = require('./profiles.js');

// [fichier, vue de partie ou null, écran à ouvrir, défilement en px CSS]
const SHOTS = [
  ['1-accueil', null, null, 0],
  ['2-revelation', 'reveal', null, 0],
  ['3-indices', 'reveal', null, 300],
  ['4-vote', 'voting', null, 0],
  ['5-question', 'asking', null, 0],
  ['6-joueurs', null, 'profiles', 0],
  ['7-classement', 'finished', null, 0],
  ['8-salon', 'lobby', null, 0],
];

(async () => {
  const browser = await puppeteer.launch({
    executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    headless: true,
    args: ['--force-prefers-reduced-motion', '--hide-scrollbars', '--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream'],
    defaultViewport: { width: 360, height: 640, deviceScaleFactor: 3, isMobile: true, hasTouch: true },
  });
  const themes = read('themes');
  fs.mkdirSync(out, { recursive: true });
  for (const [file, viewName, screen, scroll] of SHOTS) {
    const page = await browser.newPage();
    page.on('pageerror', (e) => console.log(file, 'pageerror:', e.message));
    const view = viewName ? read(viewName) : null;
    await page.evaluateOnNewDocument((store) => { window.__STORE__ = store; }, { view, themes, profiles });
    await page.goto(base + '/index.html', { waitUntil: 'networkidle0' });
    await wait(800);
    if (screen) { await page.click(`[data-goto="${screen}"]`); await wait(500); }
    await wait(2500); // animations de révélation, aiguille de la jauge
    // Pas de micro dans le navigateur de capture : son message d'erreur n'a rien à faire ici.
    await page.addStyleTag({ content: '#toast { display: none !important; }' });
    if (scroll) { await page.evaluate((y) => window.scrollTo(0, y), scroll); await wait(300); }
    await page.screenshot({ path: path.join(out, file + '.png') });
    await page.close();
    console.log('✓', file);
  }
  await browser.close();
})();
