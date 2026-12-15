const { chromium } = require('playwright');
// usage: node shot.js file.html out.png width height [scale]
(async () => {
  const [f, out, w, h, s] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: +(s || 1) });
  await p.goto('file://' + require('path').resolve(f), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(500);
  await p.screenshot({ path: out, fullPage: false });
  await b.close();
})();
