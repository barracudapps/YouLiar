// Fonds du film (dégradés et tracé de polygraphe de promo.html) : 1080 × 1920 et 1920 × 1080.
//   node backgrounds.js <promo.html> <dossier de sortie>
const puppeteer = require('puppeteer-core');
const path = require('path');
const [,, html, out] = process.argv;
(async () => {
  const b = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true });
  for (const [name, scene, size, scale] of [
    ['bg-vertical', { kind: 'phone', seed: 4 }, { width: 360, height: 640 }, 3],
    ['bg-horizontal', { kind: 'wide' }, { width: 1280, height: 720 }, 1.5],
  ]) {
    const p = await b.newPage();
    await p.setViewport({ ...size, deviceScaleFactor: scale });
    await p.goto('file://' + html + '#' + encodeURIComponent(JSON.stringify({ ...scene, bgOnly: true })), { waitUntil: 'networkidle0' });
    await p.screenshot({ path: path.join(out, name + '.png') });
    await p.close();
  }
  await b.close();
})();
