// Visuels promotionnels : 8 captures légendées 1080 × 1920 pour le Play Store, bannière
// 1024 × 500 (JPEG, sans transparence) et bandeau du README 1280 × 640.
// Chrome rend les fonds (promo.html), PhotoCraft compose les calques (promo_craft.py).
//   node promo.js <promo.html> <captures du README> <dossier store> <dossier docs> <travail>
const puppeteer = require('puppeteer-core');
const path = require('path');
const fs = require('fs');
const { execFileSync } = require('child_process');
const [,, html, shots, store, docs, work] = process.argv;
const shot = (n) => path.resolve(shots, n + '.png');
const icon = path.resolve(store, 'graphics/icon-512.png');

// [fichier, capture, titre (*accent*), sous-titre, pastille, [x (<0 : depuis la droite), y, rotation]]
const PHONE = [
  ['1-revelation', 'reveal', 'Mensonge ou vérité ?\n*La machine tranche.*', 'Elle compare ta voix et ton pouls à tes habitudes.', '🤖 Indice 81 / 100', [-36, 438, -6]],
  ['2-polygraphe', 'answering', 'Le *polygraphe*\nen direct', 'Tous les écrans suivent la voix de celui qui répond.', '🔴 En direct', [36, 1320, 5]],
  ['3-vote', 'voting', 'Votez, pariez,\n*marquez des points*', '« Sûr de moi » : +2 si tu as vu juste… −1 sinon.', '🔥 Sûr de moi', [-36, 1320, -6]],
  ['4-indices', 'factors', 'Elle sait *ce qui\nt\'a trahi*', 'Temps de réponse, hauteur de voix, pouls, silences…', null],
  ['5-histoires', 'story', '*5 histoires*\nà jouer entre amis', 'Agent du KGB, espion de la CIA, meurtre au manoir…', '🪆 KGB, 1962', [36, 438, 5]],
  ['6-calibrage', 'profiles', 'Une machine\n*calibrée sur ta voix*', 'Et elle apprend tes tics à chaque partie.', '🎙️ 4 min', [-48, 438, -6]],
  ['7-libre', 'free', 'Mode libre :\n*pose ta question*', 'À qui tu veux, sans manches ni points.', null],
  ['8-podium', 'finished', 'Podium, trophées\n*et revanche*', 'Maître menteur, Détecteur humain, Sang-froid…', '🏆 Hugo gagne !', [-36, 438, -6]],
];
const TAGS = {
  feature: [['🎙️ Voix', '❤️ Pouls', '🎉 Entre amis']],
  banner: [['🎙️ Voix analysée sur l\'appareil', '🕵️ 5 histoires'], ['👥 2 à 12 joueurs', '📶 Sans internet']],
};

(async () => {
  fs.mkdirSync(path.join(work, 'bg'), { recursive: true });
  const browser = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true });
  const background = async (scene, size, scale, name) => {
    const page = await browser.newPage();
    await page.setViewport({ ...size, deviceScaleFactor: scale });
    await page.goto('file://' + html + '#' + encodeURIComponent(JSON.stringify({ ...scene, bgOnly: true })), { waitUntil: 'networkidle0' });
    const out = path.join(work, 'bg', name + '.png');
    await page.screenshot({ path: out });
    await page.close();
    return out;
  };
  const spec = [];
  const phoneDir = path.join(store, 'screenshots/phone');
  fs.rmSync(phoneDir, { recursive: true, force: true });
  fs.mkdirSync(phoneDir, { recursive: true });
  for (const [i, [file, src, title, sub, sticker, stickerAt]] of PHONE.entries()) {
    spec.push({ kind: 'phone', background: await background({ kind: 'phone', seed: i + 2 }, { width: 360, height: 640 }, 3, file),
      out: path.resolve(phoneDir, file + '.png'), psd: path.resolve(work, 'psd', file + '.psd'), shot: shot(src), title, sub, sticker, stickerAt });
  }
  spec.push({ kind: 'feature', background: await background({ kind: 'feature' }, { width: 1024, height: 500 }, 1, 'feature'),
    out: path.resolve(store, 'graphics/feature-1024x500.jpg'), psd: path.resolve(work, 'psd', 'feature.psd'), icon, tags: TAGS.feature,
    shots: [shot('reveal'), shot('voting')] });
  fs.mkdirSync(path.join(docs, 'promo'), { recursive: true });
  spec.push({ kind: 'banner', background: await background({ kind: 'banner' }, { width: 1280, height: 640 }, 1, 'banner'),
    out: path.resolve(docs, 'promo/banner.png'), psd: path.resolve(work, 'psd', 'banner.psd'), icon, tags: TAGS.banner,
    shots: [shot('answering'), shot('reveal'), shot('finished')] });
  // Emojis des pastilles en images 160 × 160 transparentes (Apple Color Emoji).
  fs.mkdirSync(path.join(work, 'emoji'), { recursive: true });
  const labels = [...PHONE.map((p) => p[4]).filter(Boolean), ...Object.values(TAGS).flat(2)];
  for (const label of labels) {
    const head = label.split(' ')[0];
    if (/[\p{L}\p{N}]/u.test(head)) continue;
    const page = await browser.newPage();
    await page.setViewport({ width: 160, height: 160 });
    await page.setContent(`<body style="margin:0;background:transparent"><div style="width:160px;height:160px;display:flex;align-items:center;justify-content:center;font:128px/1 'Apple Color Emoji'">${head}</div></body>`);
    const name = [...head].map((ch) => ch.codePointAt(0).toString(16)).join('-');
    await page.screenshot({ path: path.join(work, 'emoji', name + '.png'), omitBackground: true });
    await page.close();
  }
  await browser.close();
  fs.mkdirSync(path.join(work, 'psd'), { recursive: true });
  fs.writeFileSync(path.join(work, 'spec.json'), JSON.stringify(spec, null, 1));
  execFileSync('python3', [path.join(__dirname, 'promo_craft.py'), path.join(work, 'spec.json'), work], { stdio: 'inherit' });
})();
