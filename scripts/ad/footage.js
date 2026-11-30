// Rushes du film publicitaire : la vraie interface (ui/) servie localement, avec les vues
// de partie du moteur (examples/store_views.rs), filmée par le flux d'images de Chrome
// (screencast) puis encodée à 30 i/s en 720 × 1280. Lancer via scripts/ad/build.sh.
//   node footage.js <url> <dossier des vues> <dossier de sortie>
const puppeteer = require('puppeteer-core');
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const profiles = require('../store/profiles.js');

const [,, base, views, out] = process.argv;
const wait = (ms) => new Promise((r) => setTimeout(r, ms));
const read = (n) => JSON.parse(fs.readFileSync(path.join(views, n + '.json'), 'utf8'));
const themes = read('themes');

/** Vue « vue par un autre joueur » : le sujet n'est pas sur cet appareil (polygraphe). */
function observed(name) {
  const v = read(name);
  v.players.forEach((p) => { if (p.id === v.round.subject) p.mine = false; });
  return v;
}

// [rush, vue, écran à ouvrir, durée en s, défilement [de, à] en px CSS, début du défilement en s, sujet observé]
const SHOTS = [
  ['home', null, null, 4, null],
  ['profiles', null, 'profiles', 4.5, [0, 260], 1.2],
  ['story', 'story_asking', null, 4.5, [0, 300], 1.5],
  ['polygraph', () => observed('answering'), null, 4.5, null, 0, 'lea'],
  ['voting', 'voting', null, 4, [0, 160], 1.5],
  ['reveal', 'reveal', null, 7, [0, 300], 5],
  ['finished', 'finished', null, 4.5, [0, 420], 1.5],
];

(async () => {
  fs.mkdirSync(out, { recursive: true });
  const browser = await puppeteer.launch({
    executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true, args: ['--hide-scrollbars'],
    defaultViewport: { width: 360, height: 640, deviceScaleFactor: 2, isMobile: true, hasTouch: true },
  });
  for (const [name, view, screen, secs, scroll, scrollAt = 0, live = null] of SHOTS) {
    const page = await browser.newPage();
    page.on('pageerror', (e) => console.log(name, 'pageerror:', e.message));
    const v = typeof view === 'function' ? view() : view ? read(view) : null;
    await page.evaluateOnNewDocument((store) => { window.__STORE__ = store; }, { view: v, themes, profiles, live });
    // La révélation démarre au rendu : on n'ouvre la page qu'une fois l'enregistrement prêt.
    const dir = path.join(out, name + '-frames');
    fs.rmSync(dir, { recursive: true, force: true });
    fs.mkdirSync(dir);
    const cdp = await page.createCDPSession();
    const frames = [];
    cdp.on('Page.screencastFrame', async (f) => {
      const file = path.join(dir, `${String(frames.length).padStart(5, '0')}.jpg`);
      fs.writeFileSync(file, Buffer.from(f.data, 'base64'));
      frames.push({ file, t: f.metadata.timestamp });
      await cdp.send('Page.screencastFrameAck', { sessionId: f.sessionId }).catch(() => {});
    });
    await page.goto(base + '/index.html', { waitUntil: 'networkidle0' });
    await page.addStyleTag({ content: '#toast { display: none !important; }' });
    if (screen) { await page.click(`[data-goto="${screen}"]`); await wait(300); }
    await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 92, everyNthFrame: 1 });
    const t0 = Date.now();
    while (Date.now() - t0 < secs * 1000) {
      const t = (Date.now() - t0) / 1000;
      if (scroll && t > scrollAt) {
        const k = Math.min(1, (t - scrollAt) / Math.max(0.5, secs - scrollAt - 0.6));
        const e = k < 0.5 ? 2 * k * k : 1 - (-2 * k + 2) ** 2 / 2;
        await page.evaluate((y) => window.scrollTo(0, y), scroll[0] + (scroll[1] - scroll[0]) * e);
      } else {
        // Sans changement à l'écran, Chrome n'envoie plus d'image : on en force une.
        await page.evaluate(() => { document.body.style.outline = document.body.style.outline ? '' : '0px solid transparent'; });
      }
      await wait(16);
    }
    await cdp.send('Page.stopScreencast');
    await page.close();
    // Durées réelles entre images → vidéo à cadence fixe.
    const list = path.join(out, name + '.txt');
    const lines = frames.flatMap((f, i) => [`file '${f.file}'`, `duration ${Math.max(0.001, (frames[i + 1]?.t ?? frames[0].t + secs) - f.t).toFixed(4)}`]);
    lines.push(`file '${frames.at(-1).file}'`);
    fs.writeFileSync(list, lines.join('\n') + '\n');
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', list,
      '-vf', 'fps=30,scale=720:1280:flags=lanczos,format=yuv420p', '-t', String(secs), '-c:v', 'libx264', '-crf', '14', '-preset', 'slow',
      path.join(out, name + '.mp4')]);
    fs.rmSync(dir, { recursive: true, force: true });
    fs.rmSync(list);
    console.log('✓', name + '.mp4', frames.length, 'images');
  }
  await browser.close();
})();
