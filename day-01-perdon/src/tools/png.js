// node png.js file.svg out.png width  -> transparent PNG
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
(async () => {
  const [f, out, w] = process.argv.slice(2);
  const tmp = path.join(__dirname, '_png.html');
  fs.writeFileSync(tmp, `<html><body style="margin:0;background:transparent"><img id=i src="file://${path.resolve(f)}" style="width:${w}px;display:block"></body></html>`);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: +w, height: 100 } });
  await p.goto('file://' + tmp, { waitUntil: 'networkidle' }); await p.waitForTimeout(300);
  const h = await p.evaluate(() => document.getElementById('i').offsetHeight);
  await p.setViewportSize({ width: +w, height: h }); await p.waitForTimeout(200);
  await p.screenshot({ path: out, omitBackground: true }); await b.close(); console.log(w, h);
})();
