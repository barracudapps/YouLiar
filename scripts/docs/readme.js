// Captures et GIF animés du README : interface réelle (ui/) servie localement, vues de
// partie produites par le moteur (examples/store_views.rs). Lancer via readme.sh.
//   node readme.js <url> <dossier des vues> <dossier des images> <dossier de travail>
const puppeteer = require('puppeteer-core');
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const profiles = require('../store/profiles.js');

const [,, base, views, out, work] = process.argv;
const wait = (ms) => new Promise((r) => setTimeout(r, ms));
const read = (n) => JSON.parse(fs.readFileSync(path.join(views, n + '.json'), 'utf8'));
const themes = read('themes');
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
// Captures fixes en 3× (1080 × 1920, réutilisées par les visuels promo du Play Store),
// GIF enregistrés en 2× puis réduits.
const VIEWPORT = { width: 360, height: 640, deviceScaleFactor: 2, isMobile: true, hasTouch: true };
const STILLS = { ...VIEWPORT, deviceScaleFactor: 3 };

/** Vue « vue par un autre joueur » : le sujet n'est pas sur cet appareil (polygraphe). */
function observed(name) {
  const v = read(name);
  v.players.forEach((p) => { if (p.id === v.round.subject) p.mine = false; });
  return v;
}

const SCENES = {
  home: { view: null },
  profiles: { view: null, goto: 'profiles' },
  settings: { view: null, goto: 'settings' },
  lobby: { view: 'lobby' },
  story: { view: 'story_asking' },
  asking: { view: 'asking' },
  answering: { view: () => observed('answering'), live: 'lea' },
  voting: { view: 'voting' },
  reveal: { view: 'reveal' },
  finished: { view: 'finished' },
  free: { view: 'free' },
  free_reveal: { view: 'free_reveal' },
};

async function open(browser, name) {
  const scene = SCENES[name];
  const page = await browser.newPage();
  page.on('pageerror', (e) => console.log(name, 'pageerror:', e.message));
  const view = typeof scene.view === 'function' ? scene.view() : scene.view ? read(scene.view) : null;
  if (view?.round?.subject) scene.subject = view.round.subject;
  await page.evaluateOnNewDocument((store) => { window.__STORE__ = store; }, { view, themes, profiles, live: scene.live ?? null });
  await page.goto(base + '/index.html', { waitUntil: 'networkidle0' });
  // Pas de micro dans le navigateur de capture : son message d'erreur n'a rien à faire ici.
  await page.addStyleTag({ content: '#toast { display: none !important; }' });
  if (scene.goto) { await page.click(`[data-goto="${scene.goto}"]`); await wait(400); }
  return page;
}

// Captures fixes : [fichier, scène, défilement en px CSS].
const SHOTS = [
  ['home', 'home', 0], ['profiles', 'profiles', 0], ['lobby', 'lobby', 0], ['story', 'story', 0],
  ['asking', 'asking', 150], ['answering', 'answering', 0], ['voting', 'voting', 0], ['reveal', 'reveal', 0],
  ['factors', 'reveal', 352], ['finished', 'finished', 0], ['awards', 'finished', 420], ['free', 'free', 0],
  ['free-reveal', 'free_reveal', 0], ['settings', 'settings', 0],
];

/** Enregistre une scène : images horodatées, avec défilement progressif éventuel. */
async function record(browser, name, { ms, scrollFrom = 0, scrollTo = 0, scrollStart = 0, before = 600 }) {
  const page = await open(browser, name);
  if (scrollFrom) await page.evaluate((y) => window.scrollTo(0, y), scrollFrom);
  await wait(before);
  const frames = [];
  const t0 = Date.now();
  for (;;) {
    const t = Date.now() - t0;
    if (t > ms) break;
    if (scrollTo !== scrollFrom) {
      const k = Math.min(1, Math.max(0, (t - scrollStart) / (ms - scrollStart - 600)));
      const ease = k < 0.5 ? 2 * k * k : 1 - (-2 * k + 2) ** 2 / 2;
      await page.evaluate((y) => window.scrollTo(0, y), scrollFrom + (scrollTo - scrollFrom) * ease);
    }
    const file = path.join(work, 'frames', `${name}-${frames.length}.png`);
    await page.screenshot({ path: file });
    frames.push({ file, at: Date.now() - t0 });
  }
  await page.close();
  return frames.map((f, i) => ({ file: f.file, dur: ((frames[i + 1]?.at ?? ms) - f.at) / 1000 }));
}

/** Assemble des images horodatées en GIF (palette commune, largeur 360 px). */
function gif(file, frames) {
  const list = path.join(work, path.basename(file) + '.txt');
  const lines = frames.flatMap((f) => [`file '${f.file}'`, `duration ${Math.max(0.04, f.dur).toFixed(3)}`]);
  lines.push(`file '${frames.at(-1).file}'`);
  fs.writeFileSync(list, lines.join('\n') + '\n');
  const filter = 'fps=12,scale=360:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128:stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle';
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', list, '-vf', filter, '-loop', '0', file]);
  console.log('✓', path.basename(file), Math.round(fs.statSync(file).size / 1024), 'Ko');
}

(async () => {
  fs.mkdirSync(out, { recursive: true });
  fs.mkdirSync(path.join(work, 'frames'), { recursive: true });

  // 1. Captures fixes, animations coupées pour un rendu final stable.
  let browser = await puppeteer.launch({
    executablePath: CHROME, headless: true, defaultViewport: STILLS,
    args: ['--force-prefers-reduced-motion', '--hide-scrollbars'],
  });
  for (const [file, scene, scroll] of SHOTS) {
    const page = await open(browser, scene);
    await wait(1500);
    if (scroll) { await page.evaluate((y) => window.scrollTo(0, y), scroll); await wait(300); }
    await page.screenshot({ path: path.join(out, file + '.png') });
    await page.close();
    console.log('✓', file + '.png');
  }
  await browser.close();

  // 2. GIF animés : vraie révélation en trois temps, polygraphe en direct, visite.
  browser = await puppeteer.launch({ executablePath: CHROME, headless: true, defaultViewport: VIEWPORT, args: ['--hide-scrollbars'] });
  const reveal = await record(browser, 'reveal', { ms: 9000, scrollTo: 420, scrollStart: 6200, before: 100 });
  const polygraph = await record(browser, 'answering', { ms: 4500, before: 800 });
  const home = await record(browser, 'home', { ms: 1800 });
  const lobby = await record(browser, 'lobby', { ms: 3200, scrollTo: 380, scrollStart: 900 });
  const story = await record(browser, 'story', { ms: 3800, scrollTo: 520, scrollStart: 1400 });
  const voting = await record(browser, 'voting', { ms: 2200 });
  const finished = await record(browser, 'finished', { ms: 4200, scrollTo: 560, scrollStart: 1500 });
  await browser.close();

  gif(path.join(out, 'reveal.gif'), reveal);
  gif(path.join(out, 'polygraph.gif'), polygraph);
  gif(path.join(out, 'tour.gif'), [...home, ...lobby, ...story, ...polygraph.slice(0, Math.ceil(polygraph.length * 0.6)), ...voting, ...reveal, ...finished]);
})();
