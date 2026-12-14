"""v7 "la carrera": the cinematic variation (out/html/V7_<fmt>.html).
A 1970s-magazine photo of a white horse racing a motorcycle (generated in Midjourney, kept local in out/img/race.webp).
"Carrera" means both a race and a degree, so the line is: ESTA CARRERA / SE CORRE DESPUÉS / DEL LABURO.
Layout follows Coderhouse's current feed: logo and headline centred, cream type over the image, the CTA bubble as the only filled button.
Motion: ESTA and CARRERA fill the frame on the first two beats (hard cuts over a dimmed photo), CARRERA lands in the headline,
the rest lands on half-beats while the photo slowly pulls out to its final framing and the brand's sunrise glow rises from the bottom edge.
The logo and fonts come from the B pages built by build.py.
"""
import re, json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
H = R/'out'/'html'
IMG_W, IMG_H = 1333, 2000          # source photo
SUBJ = (675, 1120)                 # horse + rider centre in the source photo

FMT = {
    # m: side margin, oy: photo offset, logo top/width, copy top, max headline size, sub size, bubble height/size, veil end
    '9x16': dict(W=1080, H=1920, m=66, oy=0, lt=300, lw=300, ct=420, hmax=150, sfs=38, bh=78, bfs=33, veil=58),
    '1x1':  dict(W=1200, H=1200, m=72, oy=-168, lt=72, lw=280, ct=190, hmax=132, sfs=32, bh=70, bfs=30, veil=66),
    '4x5':  dict(W=960, H=1200, m=58, oy=0, lt=64, lw=250, ct=168, hmax=112, sfs=28, bh=64, bfs=27, veil=62),
}
HEAD = 'Esta carrera<br>se corre después<br>del laburo.'
SUB = 'Data Analytics: clases en vivo, después del trabajo.'

src = (H/'B_9x16.html').read_text()
FONTS = re.search(r'@font-face.*?\n:root\{[^}]*\}', src, re.S)[0]
LOGO = re.search(r'<svg class="logo".*?</svg>', src, re.S)[0]

CSS = """<style>
%(fonts)s
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:%(W)spx;height:%(H)spx;overflow:hidden;background:#1d2a12}
body{font-family:Jakarta;font-feature-settings:"ss02";-webkit-font-smoothing:antialiased;position:relative;color:var(--cream)}
.ht{font-family:Hightide;text-transform:uppercase;line-height:.8;letter-spacing:-.01em;font-weight:400}
.photo{position:absolute;left:%(ix)spx;top:%(oy)spx;width:%(iw)spx;height:%(ih)spx;background:url(../img/race.webp) center/cover;
 transform-origin:%(sx)spx %(sy)spx;will-change:transform}
.veil{position:absolute;inset:0;background:linear-gradient(to bottom,rgba(16,10,2,.58) 0%%,rgba(16,10,2,.42) %(v1)s%%,rgba(16,10,2,0) %(veil)s%%)}
.glow{position:absolute;inset:0;background:radial-gradient(150%% 46%% at 50%% 100%%,rgba(253,171,46,.9) 0%%,rgba(255,99,43,.55) 40%%,rgba(255,99,43,0) 100%%);
 mix-blend-mode:soft-light;transform-origin:50%% 100%%;will-change:transform}
.dim{position:absolute;inset:0;background:#0e0904}
.logo{position:absolute;left:50%%;top:%(lt)spx;width:%(lw)spx;height:auto;margin-left:-%(lh)spx;color:var(--cream)}
.copy{position:absolute;left:%(m)spx;right:%(m)spx;top:%(ct)spx;text-align:center}
.tag{display:inline-block;font:700 %(tfs)spx/1 Jakarta;letter-spacing:.14em;padding:12px 16px;border:2px solid var(--cream);border-radius:6px;margin-bottom:%(tmb)spx}
.head{white-space:nowrap}
.sub{margin:%(smt)spx auto 0;font:500 %(sfs)spx/1.3 Jakarta;font-feature-settings:"ss02";letter-spacing:-.02em}
.cta{margin-top:%(bmt)spx;display:flex;justify-content:center}
.bubble{position:relative;height:%(bh)spx;padding:0 %(bp)spx;border-radius:%(br)spx;display:flex;align-items:center;background:var(--naranja);color:var(--cream);
 font:600 %(bfs)spx/1 Jakarta;font-feature-settings:"ss02";letter-spacing:-.02em;transform-origin:85%% 100%%}
.bubble:after{content:"";position:absolute;right:%(br)spx;bottom:-18px;border-top:20px solid var(--naranja);border-left:22px solid transparent}
.big{position:absolute;left:0;top:0;font-size:100px;transform-origin:0 0;white-space:nowrap;color:var(--cream);will-change:transform}
.w{display:inline-block;will-change:transform}
.sub,.bubble,.w,.logo{opacity:0}
</style>"""

JS = """<script>
const W=@W, Hh=@H, M=@M;
const clamp=x=>Math.max(0,Math.min(1,x));
const expo=x=>x>=1?1:1-Math.pow(2,-10*x);
const inout=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const back=x=>{const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const $=s=>[...document.querySelectorAll(s)], q=s=>document.querySelector(s);
const BIGW=['Esta','carrera'], OPEN=[0,.5], LAND=1.0, FLIP=.42, TI=1;   // full-frame words on beats 1-2, then CARRERA lands
let WORDS=[], EMPH=[], TGT=[], BIG=[], t=0;
const fade=(el,t0,d,dy)=>{const p=expo(clamp((t-t0)/d));el.style.opacity=p;el.style.transform=dy?`translateY(${(1-p)*dy}px)`:''};
window.render=T=>{t=T;
  // the photo pulls out to its final framing and drifts with the race
  const pp=1-Math.pow(1-clamp(t/5.5),3);
  q('.photo').style.transform=`translateX(${(1-pp)*28}px) scale(${1.12-.12*pp})`;
  q('.dim').style.opacity=.55*(1-inout(clamp((t-LAND)/FLIP)));
  // the brand's sunrise glow rises from the bottom edge
  const s=1-Math.pow(1-clamp((t-1.2)/3.8),2.4);
  q('.glow').style.transform=`translateY(${(1-s)*100}%) scale(${1+.05*clamp((t-5)/4)})`;
  // full-frame words, hard cuts on the beat, a slight settle on each
  const big=q('.big'), k=Math.min(BIGW.length-1,Math.floor(t/.5));
  if(t<LAND+FLIP){
    if(big.textContent!==BIGW[k]) big.textContent=BIGW[k];
    const w0=BIG[k]||1, kf=(W-2*M)/w0, settle=1+.04*(1-expo(clamp((t-OPEN[k])/.45)));
    let x=M+(W-2*M)*(1-settle)/2, y=(Hh-80*kf*settle)/2, sc=kf*settle;
    if(t>=LAND){const p=inout(clamp((t-LAND)/FLIP)),g=TGT[TI],kt=g.w/w0; x+=(g.x-x)*p; y+=(g.y-y)*p; sc+=(kt-sc)*p;}
    big.style.opacity=1; big.style.transform=`translate(${x}px,${y}px) scale(${sc})`;
  } else big.style.opacity=0;
  fade(q('.logo'),LAND+.1,.4,0);
  $('.w').forEach((w,i)=>{if(i===TI){w.style.opacity=t>=LAND+FLIP?1:0;w.style.transform='';return}
    const r=clamp((t-WORDS[i])/(EMPH.includes(i)?.34:.28));const p=EMPH.includes(i)?back(r):expo(r);
    w.style.opacity=clamp(r*2.2); w.style.transform=`translateY(${(1-p)*0.3}em) scale(${1+(1-p)*.06})`;});
  fade(q('.sub'),3.1,.5,16);
  const bb=q('.bubble'),r=clamp((t-3.45)/.34); bb.style.opacity=clamp(r*2); bb.style.transform=`scale(${.6+.4*back(r)})`;
};
function setup(){
  const h=q('.head'),c=q('.copy');
  h.style.fontSize='100px'; h.style.display='inline-block'; const w=h.scrollWidth; h.style.display='';
  h.style.fontSize=Math.min(@HMAX,Math.floor(100*c.clientWidth/w))+'px';
  const big=q('.big'); BIG=BIGW.map(x=>{big.textContent=x;return big.scrollWidth});
  const ws=$('.w'),tops=[...new Set(ws.map(w=>Math.round(w.offsetTop)))].sort((a,b)=>a-b);
  const line=ws.map(w=>tops.indexOf(Math.round(w.offsetTop))),last=tops.length-1,seen={};
  WORDS=ws.map((w,i)=>{const n=seen[line[i]]=(seen[line[i]]??-1)+1;
    if(i<BIGW.length) return LAND+.05;
    return 1.5+(line[i]-1)*.75+.25*n+(i===ws.length-1&&n>0?.25:0)});
  TGT=ws.map(w=>{const r=w.getBoundingClientRect();return {x:r.left,y:r.top,w:r.width}});
  EMPH=ws.map((w,i)=>line[i]===last?i:-1).filter(i=>i>=0);
}
document.fonts.ready.then(()=>{setup();render(0);document.body.dataset.ready=1});
</script>"""

def words(html):
    return re.sub(r'([^\s<>]+)(?![^<]*>)', r'<span class="w">\1</span>', html)

for key, f in FMT.items():
    W, Hh = f['W'], f['H']
    k = max(W/IMG_W, Hh/IMG_H)
    iw, ih = round(IMG_W*k), round(IMG_H*k)
    u = W/1080 if key == '9x16' else W/1200 if key == '1x1' else W/960
    v = dict(f, fonts=FONTS, iw=iw, ih=ih, ix=round((W-iw)/2), sx=round(SUBJ[0]*k), sy=round(SUBJ[1]*k),
             lh=f['lw']//2, v1=round(f['veil']*.55), tfs=round(f['sfs']*.6), tmb=round(f['sfs']*.8),
             smt=round(f['sfs']*1.1), bmt=round(f['sfs']*1.1), bp=round(f['bh']*.47), br=f['bh']//2)
    body = (f'<div class="photo"></div><div class="glow"></div><div class="veil"></div><div class="dim"></div>'
            f'{LOGO}<div class="big ht"></div>'
            f'<div class="copy">'
            f'<div class="head ht">{words(HEAD)}</div><div class="sub">{SUB}</div>'
            f'<div class="cta"><div class="bubble">Sacá tu lugar</div></div></div>')
    js = JS.replace('@HMAX', str(f['hmax'])).replace('@W', str(W)).replace('@H', str(Hh)).replace('@M', str(f['m']))
    html = f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">{CSS % v}</head><body>{body}{js}</body></html>'
    (H/f'V7_{key}.html').write_text(html)
    print('wrote', f'V7_{key}.html')
