"""v10 "videoclip, en movimiento": v9's graphic (photo + music-video credit) with motion taken from the references.
- MTV Infographica / concept 1 / v6: type on the beat. Hard cuts at 120 bpm between duotone close-ups of the photo
  (horse, then rider) with one giant word each ("Esta, carrera), then CARRERA flies into its slot in the credit.
- Travis Scott badge: the photo treated graphically, as a brasa-to-sol duotone, for the opening.
- Nike AMD: a reveal by light. A soft band of light sweeps across in the direction of the race and turns the duotone into the colour photo.
- Concept 1: the credit builds word by word through masks on eighth notes; lines rise out of their own mask.
Smooth throughout: easing only, no shake, no flicker, no widely tracked caps.
The photo stays local in out/img/race.webp; logo and fonts come from the B pages built by build.py.
"""
import re, json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
H = R/'out'/'html'
IMG_W, IMG_H = 1333, 2000
SUBJ = (675, 1120)                 # horse + rider centre in the source photo
HORSE, RIDER = (560, 1060), (1010, 1120)   # close-up points in the source photo

FMT = {
    '9x16': dict(W=1080, H=1920, m=66, oy=0, lt=300, lw=250, bt=284, bh=72, bfs=30, cb=900, tfs=68, mfs=40),
    '1x1':  dict(W=1200, H=1200, m=72, oy=-168, lt=80, lw=240, bt=64, bh=68, bfs=29, cb=670, tfs=64, mfs=37),
    '4x5':  dict(W=960, H=1200, m=56, oy=0, lt=72, lw=210, bt=58, bh=60, bfs=26, cb=650, tfs=54, mfs=31),
}
SONG = '“Esta carrera se corre<br>después del laburo”'

src = (H/'B_9x16.html').read_text()
FONTS = re.search(r'@font-face.*?\n:root\{[^}]*\}', src, re.S)[0]
LOGO = re.search(r'<svg class="logo".*?</svg>', src, re.S)[0]

DUO = ('<svg width="0" height="0" style="position:absolute"><filter id="duo" color-interpolation-filters="sRGB">'
       '<feColorMatrix type="matrix" values=".3 .59 .11 0 0  .3 .59 .11 0 0  .3 .59 .11 0 0  0 0 0 1 0"/>'
       '<feComponentTransfer><feFuncR type="table" tableValues=".149 1 .992"/><feFuncG type="table" tableValues=".027 .388 .671"/>'
       '<feFuncB type="table" tableValues="0 .169 .18"/></feComponentTransfer></filter></svg>')

CSS = """<style>
%(fonts)s
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:%(W)spx;height:%(H)spx;overflow:hidden;background:#260700}
body{font-family:Jakarta;font-feature-settings:"ss02";-webkit-font-smoothing:antialiased;position:relative;color:var(--cream)}
.cam{position:absolute;left:%(ix)spx;top:%(oy)spx;width:%(iw)spx;height:%(ih)spx;transform-origin:0 0;will-change:transform}
.cam i{position:absolute;inset:0;background:url(../img/race.webp) center/cover}
.cam i.duo{filter:url(#duo)}
.light{position:absolute;inset:0;mix-blend-mode:screen;pointer-events:none}
.glow{position:absolute;inset:0;background:radial-gradient(150%% 46%% at 50%% 100%%,rgba(253,171,46,.9) 0%%,rgba(255,99,43,.55) 40%%,rgba(255,99,43,0) 100%%);
 mix-blend-mode:soft-light;transform-origin:50%% 100%%;will-change:transform}
.veil{position:absolute;inset:0;background:linear-gradient(to bottom,rgba(14,9,4,.42) 0%%,rgba(14,9,4,.34) %(v1)s%%,rgba(14,9,4,0) %(v2)s%%)}
.logo{position:absolute;left:%(m)spx;top:%(lt)spx;width:%(lw)spx;height:auto;color:var(--cream)}
.bubble{position:absolute;right:%(m)spx;top:%(bt)spx;height:%(bh)spx;padding:0 %(bp)spx;border-radius:%(br)spx;display:flex;align-items:center;
 background:var(--naranja);color:var(--cream);font:600 %(bfs)spx/1 Jakarta;font-feature-settings:"ss02";letter-spacing:-.02em;transform-origin:85%% 100%%}
.bubble:after{content:"";position:absolute;right:%(br)spx;bottom:-18px;border-top:20px solid var(--naranja);border-left:22px solid transparent}
.credit{position:absolute;left:%(m)spx;right:%(m)spx;bottom:%(cbb)spx;text-shadow:0 1px 3px rgba(0,0,0,.35),0 0 28px rgba(0,0,0,.28)}
.artist,.meta{font-weight:500;font-size:%(mfs)spx;line-height:1.25;letter-spacing:-.01em}
.song{font-weight:700;font-size:%(tfs)spx;line-height:1.08;letter-spacing:-.02em;margin:.12em 0 .3em -.06em}
.mk{display:inline-block;overflow:hidden;vertical-align:top;padding:0 .04em .08em;margin:0 -.04em -.08em}
.mk>span{display:inline-block;will-change:transform}
.big{position:absolute;left:0;top:0;font:700 100px/1 Jakarta;font-feature-settings:"ss02";letter-spacing:-.035em;white-space:nowrap;
 transform-origin:0 0;color:var(--cream);will-change:transform;text-shadow:0 0 40px rgba(38,7,0,.25)}
.logo,.bubble{opacity:0}
</style>"""

JS = """<script>
const W=@W, Hh=@H, M=@M, IX=@IX, OY=@OY, K=@K;
const SH=@SHOTS;            // close-ups: source point, scale
const clamp=x=>Math.max(0,Math.min(1,x));
const expo=x=>x>=1?1:1-Math.pow(2,-10*x);
const inout=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const sine=x=>-(Math.cos(Math.PI*x)-1)/2;
const back=x=>{const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const q=s=>document.querySelector(s), $=s=>[...document.querySelectorAll(s)];
const BIGW=['“Esta','carrera'], LAND=1.0, FLIP=.42, TI=1;
let MK=[], BIG=[], TGT=null;
// camera: put source point p at frame point f with scale s (transform-origin 0 0 on the photo box)
const cam=(px,py,s,fx,fy)=>`translate(${fx-IX-s*px*K}px,${fy-OY-s*py*K}px) scale(${s})`;
window.render=t=>{
  const c=q('.cam'), duo=q('.cam .duo');
  if(t<.5){const d=sine(clamp(t/.5)); c.style.transform=cam(SH[0][0],SH[0][1],SH[0][2]+.08*d,W/2-40+80*d,Hh*.56);}      // horse close-up, drifting with the race
  else if(t<LAND){const d=sine(clamp((t-.5)/.5)); c.style.transform=cam(SH[1][0],SH[1][1],SH[1][2]+.08*d,W/2-40+80*d,Hh*.56);}   // hard cut: rider
  else{const p=1-Math.pow(1-clamp((t-LAND)/5),3); const s=1.12-.12*p;                                                          // hard cut: wide, pulling out
    c.style.transform=`translate(${(1-p)*28-(s-1)*@SX}px,${-(s-1)*@SY}px) scale(${s})`;}
  // reveal by light: a soft band sweeps left to right with the race and turns the duotone into colour
  const X=-20+150*inout(clamp((t-LAND)/1.0));
  duo.style.webkitMaskImage=duo.style.maskImage=`linear-gradient(90deg,transparent ${X-22}%,#000 ${X+4}%)`;
  q('.light').style.background=t>=LAND&&t<LAND+1.1?`linear-gradient(90deg,rgba(253,171,46,0) ${X-34}%,rgba(253,171,46,.22) ${X-14}%,rgba(248,242,232,.34) ${X-6}%,rgba(248,242,232,0) ${X+6}%)`:'none';
  const g=1-Math.pow(1-clamp((t-1.5)/4),2.4);
  q('.glow').style.transform=`translateY(${(1-g)*100}%) scale(${1+.05*clamp((t-5.5)/3.5)})`;
  // giant words on the beat, hard cuts, a slight settle; then CARRERA flies into the credit
  const big=q('.big'), k=Math.min(1,Math.floor(t/.5));
  if(t<LAND+FLIP){
    if(big.textContent!==BIGW[k]) big.textContent=BIGW[k];
    const w0=BIG[k]||1, kf=(W-2*M)/w0, settle=1+.05*(1-expo(clamp((t-k*.5)/.45)));
    let x=M+(W-2*M)*(1-settle)/2, y=(Hh-100*kf*settle)/2-Hh*.04, sc=kf*settle;
    if(t>=LAND){const p=inout(clamp((t-LAND)/FLIP)),kt=TGT.w/w0; x+=(TGT.x-x)*p; y+=(TGT.y-y)*p; sc+=(kt-sc)*p;}
    big.style.opacity=1; big.style.transform=`translate(${x}px,${y}px) scale(${sc})`;
  } else big.style.opacity=0;
  q('.logo').style.opacity=expo(clamp((t-1.1)/.4));
  // the credit: every piece rises out of its own mask (expo-out) on its cue
  MK.forEach(([el,cue])=>{if(cue<0){el.style.transform=t>=LAND+FLIP?'none':'translateY(110%)';return}
    el.style.transform=`translateY(${(1-expo(clamp((t-cue)/.5)))*110}%)`});
  const b=q('.bubble'),r=clamp((t-3.4)/.34); b.style.opacity=clamp(r*2); b.style.transform=`scale(${.6+.4*back(r)})`;
};
function setup(){
  const big=q('.big'); BIG=BIGW.map(x=>{big.textContent=x;return big.scrollWidth});
  const words=$('.song .mk>span');
  const r=words[TI].getBoundingClientRect(); TGT={x:r.left,y:r.top-(100*(r.width/BIG[TI])-r.height)/2,w:r.width};
  // cues: “Esta as CARRERA lands, then eighth notes; artist on the and of beat 3, details after the title, CTA last
  const songCues=[LAND+FLIP-.06,-1,1.5,1.75,2.0,2.25,2.5];
  MK=[[q('.artist .mk>span'),1.25]].concat(words.map((w,i)=>[w,songCues[i]]),$('.meta .mk>span').map((w,i)=>[w,2.85+.25*i]));
}
document.fonts.ready.then(()=>{setup();render(0);document.body.dataset.ready=1});
</script>"""

def mask_words(html):
    return re.sub(r'([^\s<>]+)(?![^<]*>)', r'<span class="mk"><span>\1</span></span>', html)

for key, f in FMT.items():
    W, Hh = f['W'], f['H']
    k = max(W/IMG_W, Hh/IMG_H)
    iw, ih = round(IMG_W*k), round(IMG_H*k)
    ix = round((W-iw)/2)
    v = dict(f, fonts=FONTS, iw=iw, ih=ih, ix=ix, cbb=Hh-f['cb'], v1=round(f['cb']/Hh*60), v2=round(f['cb']/Hh*100+6),
             bp=round(f['bh']*.47), br=f['bh']//2)
    shots = [[HORSE[0], HORSE[1], 2.1], [RIDER[0], RIDER[1], 2.1]]
    credit = (f'<div class="artist"><span class="mk"><span>Coderhouse</span></span></div>'
              f'<div class="song">{mask_words(SONG)}</div>'
              f'<div class="meta"><span class="mk"><span>Data Analytics</span></span></div>'
              f'<div class="meta"><span class="mk"><span>Clases en vivo, después del trabajo</span></span></div>')
    body = (f'{DUO}<div class="cam"><i></i><i class="duo"></i></div><div class="light"></div><div class="glow"></div><div class="veil"></div>'
            f'{LOGO}<div class="bubble">Sacá tu lugar</div><div class="credit">{credit}</div><div class="big"></div>')
    js = (JS.replace('@SHOTS', json.dumps(shots)).replace('@IX', str(ix)).replace('@OY', str(f['oy'])).replace('@K', f'{k:.5f}')
            .replace('@SX', str(round(SUBJ[0]*k))).replace('@SY', str(round(SUBJ[1]*k)))
            .replace('@W', str(W)).replace('@H', str(Hh)).replace('@M', str(f['m'])))
    html = f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">{CSS % v}</head><body>{body}{js}</body></html>'
    (H/f'V10_{key}.html').write_text(html)
    print('wrote', f'V10_{key}.html')
