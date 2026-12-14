// Capture film.html frame by frame and encode an MP4.
// Usage: node film.cjs <frames-dir> <out.mp4> [--stills t1,t2,...]
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');const {execFileSync}=require('child_process');
(async()=>{const [dir,out]=process.argv.slice(2);const si=process.argv.indexOf('--stills');const FPS=30;
fs.mkdirSync(dir,{recursive:true});
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:1});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://localhost:8765/film/film.html');const dur=await p.evaluate(()=>window.ready);
const times=si>0?process.argv[si+1].split(',').map(Number):[...Array(Math.round(dur*FPS)).keys()].map(f=>f/FPS);
for(let i=0;i<times.length;i++){await p.evaluate(t=>render(t),times[i]);await p.screenshot({path:path.join(dir,(si>0?'still-'+times[i]:String(i).padStart(5,'0'))+'.jpg'),type:'jpeg',quality:95});}
await b.close();
if(si<0)execFileSync('ffmpeg',['-y','-loglevel','error','-framerate',String(FPS),'-i',path.join(dir,'%05d.jpg'),'-c:v','libx264','-preset','slow','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',out]);
console.log('done',times.length,'frames');})();
