// One PDF page per section, each as tall as its section, 1280 px wide.
// Usage: node pdf.cjs <url> <out.pdf>   (needs pdfunite)
(async()=>{
const {chromium}=require('playwright');const fs=require('fs'),os=require('os'),path=require('path'),{execFileSync}=require('child_process');
const [url,out]=process.argv.slice(2);const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'d420pdf-'));
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:900}});
await p.goto(url);await p.evaluate(()=>document.querySelectorAll('img[loading]').forEach(i=>i.removeAttribute('loading')));
await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);
await p.emulateMedia({media:'print'});await p.setViewportSize({width:1280,height:100});
await p.addStyleTag({content:'section{padding-bottom:110px!important}main>section{padding-top:110px!important}.end{margin-top:0}@page{margin:0}html,body{-webkit-print-color-adjust:exact;print-color-adjust:exact}'});
const blocks=await p.evaluate(()=>{const L=[document.querySelector('header'),...document.querySelectorAll('main>section'),document.querySelector('.end')];L.forEach((e,i)=>e.dataset.pg=i);return L.length});
const files=[];
for(let i=0;i<blocks;i++){
  const h=await p.evaluate(i=>{document.querySelectorAll('[data-pg]').forEach(e=>e.style.display=e.dataset.pg==i?'':'none');const f=document.querySelector('footer');f.style.display=i==document.querySelectorAll('[data-pg]').length-1?'':'none';return Math.ceil(document.documentElement.scrollHeight)},i);
  const f=path.join(tmp,`p${String(i).padStart(2,'0')}.pdf`);await p.pdf({path:f,width:'1280px',height:(h+2)+'px',printBackground:true,pageRanges:'1'});files.push(f);console.log('page',i,h)}
await b.close();execFileSync('pdfunite',[...files,out]);console.log('wrote',out);
})();
