// Visuels promotionnels rendus depuis promo.html : 8 captures légendées 1080 × 1920 pour le
// Play Store, bannière 1024 × 500 (JPEG, sans transparence) et bandeau du README.
//   node promo.js <promo.html> <captures du README> <dossier store> <dossier docs>
const puppeteer = require('puppeteer-core');
const path = require('path');
const fs = require('fs');
const [,, html, shots, store, docs] = process.argv;
const shot = (n) => 'file://' + path.resolve(shots, n + '.png');
const icon = 'file://' + path.resolve(store, 'graphics/icon-512.png');

// [fichier, capture, titre, sous-titre, pastille, position de la pastille]
const PHONE = [
  ['1-revelation', 'reveal', 'Mensonge ou vérité ?<br><em>La machine tranche.</em>', 'Elle compare ta voix et ton pouls à tes habitudes.', '🤖 Indice 81 / 100', 'right:12px;top:146px'],
  ['2-polygraphe', 'answering', 'Le <em>polygraphe</em><br>en direct', 'Tous les écrans suivent la voix de celui qui répond.', '🔴 En direct', 'left:12px;top:440px;transform:rotate(5deg)'],
  ['3-vote', 'voting', 'Votez, pariez,<br><em>marquez des points</em>', '« Sûr de moi » : +2 si tu as vu juste… −1 sinon.', '🔥 Sûr de moi', 'right:12px;top:440px'],
  ['4-indices', 'factors', 'Elle sait <em>ce qui<br>t\'a trahi</em>', 'Temps de réponse, hauteur de voix, pouls, silences…', null],
  ['5-histoires', 'story', '<em>5 histoires</em><br>à jouer entre amis', 'Agent du KGB, espion de la CIA, meurtre au manoir…', '🪆 KGB, 1962', 'left:14px;top:150px;transform:rotate(5deg)'],
  ['6-calibrage', 'profiles', 'Une machine<br><em>calibrée sur ta voix</em>', 'Et elle apprend tes tics à chaque partie.', '🎙️ 4 min', 'right:16px;top:160px'],
  ['7-libre', 'free', 'Mode libre :<br><em>pose ta question</em>', 'À qui tu veux, sans manches ni points.', null],
  ['8-podium', 'finished', 'Podium, trophées<br><em>et revanche</em>', 'Maître menteur, Détecteur humain, Sang-froid…', '🏆 Hugo gagne !', 'right:14px;top:330px'],
];

(async () => {
  const browser = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true, args: ['--allow-file-access-from-files'] });
  const render = async (scene, size, scale, out, type = 'png') => {
    const page = await browser.newPage();
    await page.setViewport({ ...size, deviceScaleFactor: scale });
    await page.goto('file://' + html + '#' + encodeURIComponent(JSON.stringify(scene)), { waitUntil: 'networkidle0' });
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: out, type, ...(type === 'jpeg' ? { quality: 92 } : {}) });
    await page.close();
    console.log('✓', path.relative(process.cwd(), out));
  };
  const phoneDir = path.join(store, 'screenshots/phone');
  fs.rmSync(phoneDir, { recursive: true, force: true });
  fs.mkdirSync(phoneDir, { recursive: true });
  for (const [i, [file, src, title, sub, sticker, stickerAt]] of PHONE.entries()) {
    await render({ kind: 'phone', shot: shot(src), title, sub, sticker, stickerAt, seed: i + 2 }, { width: 360, height: 640 }, 3, path.join(phoneDir, file + '.png'));
  }
  await render({ kind: 'feature', icon, shots: [shot('reveal'), shot('voting')] }, { width: 1024, height: 500 }, 1, path.join(store, 'graphics/feature-1024x500.jpg'), 'jpeg');
  fs.mkdirSync(path.join(docs, 'promo'), { recursive: true });
  await render({ kind: 'banner', icon, shots: [shot('answering'), shot('reveal'), shot('finished')] }, { width: 1280, height: 640 }, 1, path.join(docs, 'promo/banner.png'));
  await browser.close();
})();
