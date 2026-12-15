// Export proposal artwork at 2x. Usage: node prop-shoot.cjs <outdir> [id]
(async()=>{
const { chromium } = require('playwright');
const path = require('node:path');
const out=path.resolve(process.argv[2]||path.join(__dirname,'../site/img'));const only=process.argv[3];
const PHOTO=new Set(['posterRoom','posterSmoke','knollPrint','knollObj','wall']);const ALPHA=new Set(['mono','monoW','wordmark']);
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1700,height:1200},deviceScaleFactor:2});
p.on('console',m=>{if(m.type()==='error')console.log('console:',m.text())});
p.on('pageerror',e=>console.log('pageerror:',e.message));
await p.goto('file://'+path.join(__dirname,'prop-render.html')+(only?'?only='+only:''));
await p.waitForSelector('html[data-ready]',{timeout:120000});
const ids=await p.$$eval('.a',els=>els.map(e=>e.id.slice(2)));
await p.evaluate(()=>{document.body.style.background='transparent'});
for(const id of ids){const jpg=PHOTO.has(id)||id==='cover';
  await p.locator('#a-'+id).screenshot({path:path.join(out,'p-'+id+(jpg?'.jpg':'.png')),type:jpg?'jpeg':'png',quality:jpg?88:undefined,omitBackground:ALPHA.has(id)});
  console.log('wrote',id)}
await b.close();
})();
