(async()=>{
// Export every asset at native size. Usage: node shoot.mjs <outdir> [id]
const { chromium } = require('playwright');
const path = require('node:path');
const here=__dirname;
const out=path.resolve(process.argv[2]||path.join(here,'../out'));const only=process.argv[3];
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1100,height:2000},deviceScaleFactor:1});
p.on('console',m=>{if(m.type()==='error')console.log('console:',m.text())});
await p.goto('file://'+path.join(here,'render.html')+(only?'?only='+only:''));
await p.waitForSelector('html[data-ready]',{timeout:120000});
const ids=await p.$$eval('.a',els=>els.map(e=>e.id.slice(2)));
for(const id of ids){const sq=id==='avatar'||id.startsWith('hl-');
  await p.locator('#a-'+id).screenshot({path:path.join(out,id+(sq?'.png':'.jpg')),type:sq?'png':'jpeg',quality:sq?undefined:92});
  console.log('wrote',id)}
await b.close();
})();
