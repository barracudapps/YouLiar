// Bannière 1024 × 500 du Play Store (feature graphic), rendue depuis feature.html.
const puppeteer = require('puppeteer-core');
const [,, html, out] = process.argv;
(async () => {
  const b = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true,
    defaultViewport: { width: 1024, height: 500, deviceScaleFactor: 1 } });
  const p = await b.newPage();
  await p.goto('file://' + html, { waitUntil: 'networkidle0' });
  // JPEG : Google refuse la transparence pour cette image.
  await p.screenshot({ path: out, type: 'jpeg', quality: 92 });
  await b.close();
})();
