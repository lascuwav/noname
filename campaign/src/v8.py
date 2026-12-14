"""v8 "créditos": v7's photo, line and layout, told like the opening credits of a music video (out/html/V8_<fmt>.html).
The still pushes in slowly with film grain, a little gate weave and flicker; credit cards dissolve in and out in small,
widely tracked caps (CODERHOUSE PRESENTA, then the tools as the cast), then the title card resolves:
the headline un-blurs and its tracking closes, and the logo, the credit line and the CTA settle in.
Cards change on bars of 120 bpm. The photo stays local in out/img/race.webp; logo and fonts come from the B pages.
"""
import re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
H = R/'out'/'html'
IMG_W, IMG_H = 1333, 2000
SUBJ = (675, 1120)                 # horse + rider centre in the source photo

FMT = {
    # m: side margin, oy: photo offset, lt/lw: logo top/width, ct: copy top, hmax: headline cap,
    # cfs: credit size, kfs: card size, bh/bfs: bubble, veil: where the top darkening ends (%)
    '9x16': dict(W=1080, H=1920, m=66, oy=0, lt=300, lw=280, ct=440, hmax=104, cfs=30, kfs=34, bh=74, bfs=31, veil=56),
    '1x1':  dict(W=1200, H=1200, m=72, oy=-168, lt=74, lw=260, ct=200, hmax=104, cfs=26, kfs=29, bh=66, bfs=28, veil=64),
    '4x5':  dict(W=960, H=1200, m=48, oy=0, lt=66, lw=230, ct=180, hmax=100, cfs=23, kfs=26, bh=60, bfs=25, veil=60),
}
HEAD = 'Esta carrera<br>se corre después<br>del laburo.'
CREDIT = 'Data Analytics<br>En vivo, después del trabajo'
CARDS = [('', 'Coderhouse presenta'), ('con', 'SQL, Python y Power BI')]

src = (H/'B_9x16.html').read_text()
FONTS = re.search(r'@font-face.*?\n:root\{[^}]*\}', src, re.S)[0]
LOGO = re.search(r'<svg class="logo".*?</svg>', src, re.S)[0]

CSS = """<style>
%(fonts)s
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:%(W)spx;height:%(H)spx;overflow:hidden;background:#0e0904}
body{font-family:Jakarta;font-feature-settings:"ss02";-webkit-font-smoothing:antialiased;position:relative;color:var(--cream)}
.ht{font-family:Hightide;text-transform:uppercase;line-height:.8;font-weight:400}
.photo{position:absolute;left:%(ix)spx;top:%(oy)spx;width:%(iw)spx;height:%(ih)spx;background:url(../img/race.webp) center/cover;
 transform-origin:%(sx)spx %(sy)spx;will-change:transform,filter}
.glow{position:absolute;inset:0;background:radial-gradient(150%% 46%% at 50%% 100%%,rgba(253,171,46,.9) 0%%,rgba(255,99,43,.55) 40%%,rgba(255,99,43,0) 100%%);
 mix-blend-mode:soft-light;opacity:.75;transform-origin:50%% 100%%;will-change:transform}
.veil{position:absolute;inset:0;background:linear-gradient(to bottom,rgba(14,9,4,.62) 0%%,rgba(14,9,4,.46) %(v1)s%%,rgba(14,9,4,0) %(veil)s%%)}
.vig{position:absolute;inset:0;background:radial-gradient(120%% 90%% at 50%% 48%%,rgba(0,0,0,0) 55%%,rgba(8,5,2,.5) 100%%)}
.grain{position:absolute;inset:0;width:100%%;height:100%%;mix-blend-mode:overlay;opacity:.16}
.black{position:absolute;inset:0;background:#000}
.logo{position:absolute;left:50%%;top:%(lt)spx;width:%(lw)spx;height:auto;margin-left:-%(lh)spx;color:var(--cream)}
.cap{text-transform:uppercase;font-weight:600;letter-spacing:.3em;text-align:center;line-height:1.55}
.card{position:absolute;left:%(m)spx;right:%(m)spx;font-size:%(kfs)spx;transform:translateY(-50%%)}
.card small{display:block;font-size:.72em;font-weight:500;opacity:.8;letter-spacing:.34em}
.copy{position:absolute;left:%(m)spx;right:%(m)spx;top:%(ct)spx;text-align:center}
.head{white-space:nowrap;letter-spacing:.02em}
.credit{margin-top:%(cmt)spx;font-size:%(cfs)spx}
.cta{margin-top:%(bmt)spx;display:flex;justify-content:center}
.bubble{position:relative;height:%(bh)spx;padding:0 %(bp)spx;border-radius:%(br)spx;display:flex;align-items:center;background:var(--naranja);color:var(--cream);
 font:600 %(bfs)spx/1 Jakarta;font-feature-settings:"ss02";letter-spacing:-.02em;transform-origin:50%% 100%%}
.bubble:after{content:"";position:absolute;right:%(br)spx;bottom:-18px;border-top:20px solid var(--naranja);border-left:22px solid transparent}
.card,.head,.credit,.bubble,.logo{opacity:0}
</style>"""

JS = """<script>
const clamp=x=>Math.max(0,Math.min(1,x));
const ease=x=>x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2;     // quad in-out: dissolves
const outc=x=>1-Math.pow(1-x,3);
const q=s=>document.querySelector(s), $=s=>[...document.querySelectorAll(s)];
const hash=n=>{const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};
// credit cards: [in, out] on bars of 120 bpm; the title card resolves at 3.5 s and stays
const CARD=[[.5,1.85],[2.0,3.35]], TITLE=3.5, DIS=.45;
let t=0;
const dissolve=(t0,t1)=>t1==null?ease(clamp((t-t0)/DIS)):Math.min(ease(clamp((t-t0)/DIS)),1-ease(clamp((t-t1)/DIS)));
window.render=T=>{t=T;
  const n=Math.floor(t*24);                                  // film runs at 24: weave, flicker and grain step per frame
  const push=1+.065*ease(clamp(t/9));
  q('.photo').style.transform=`translate(${(hash(n)-.5)*2.4}px,${(hash(n+99)-.5)*2.4}px) scale(${push})`;
  q('.photo').style.filter=`brightness(${1+(hash(n+7)-.5)*.045})`;
  q('#turb').setAttribute('seed',n%97);
  q('.black').style.opacity=1-ease(clamp(t/.7));
  const s=1-Math.pow(1-clamp((t-2.4)/4.2),2.2);
  q('.glow').style.transform=`translateY(${(1-s)*100}%)`;
  $('.card').forEach((c,i)=>{const o=dissolve(...CARD[i]);c.style.opacity=o;c.style.letterSpacing=(.36-.06*clamp((t-CARD[i][0])/1.4))+'em'});
  const h=q('.head'),p=clamp((t-TITLE)/1.1);
  h.style.opacity=ease(clamp((t-TITLE)/.6)); h.style.filter=`blur(${(1-outc(p))*10}px)`; h.style.letterSpacing=(.02+.045*(1-outc(clamp((t-TITLE)/2.2))))+'em';
  q('.logo').style.opacity=ease(clamp((t-(TITLE+.5))/.6));
  const c=q('.credit'); c.style.opacity=ease(clamp((t-(TITLE+.75))/.5)); c.style.letterSpacing=(.3+.08*(1-outc(clamp((t-(TITLE+.75))/1.6))))+'em';
  const b=q('.bubble'),r=clamp((t-(TITLE+1.0))/.5); b.style.opacity=ease(r); b.style.transform=`translateY(${(1-outc(r))*10}px) scale(${.94+.06*outc(r)})`;
};
function setup(){
  const h=q('.head'),c=q('.copy');
  h.style.fontSize='100px'; h.style.display='inline-block'; const w=h.scrollWidth; h.style.display='';
  h.style.fontSize=Math.min(@HMAX,Math.floor(100*c.clientWidth/w))+'px';
  const r=h.getBoundingClientRect(),mid=r.top+r.height/2;     // cards sit where the title will resolve
  $('.card').forEach(k=>k.style.top=mid+'px');
}
document.fonts.ready.then(()=>{setup();render(0);document.body.dataset.ready=1});
</script>"""

GRAIN = ('<svg class="grain" xmlns="http://www.w3.org/2000/svg"><filter id="g"><feTurbulence id="turb" type="fractalNoise" '
         'baseFrequency=".85" numOctaves="2" seed="0" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter>'
         '<rect width="100%" height="100%" filter="url(#g)"/></svg>')

for key, f in FMT.items():
    W, Hh = f['W'], f['H']
    k = max(W/IMG_W, Hh/IMG_H)
    iw, ih = round(IMG_W*k), round(IMG_H*k)
    v = dict(f, fonts=FONTS, iw=iw, ih=ih, ix=round((W-iw)/2), sx=round(SUBJ[0]*k), sy=round(SUBJ[1]*k),
             lh=f['lw']//2, v1=round(f['veil']*.55), cmt=round(f['cfs']*1.5), bmt=round(f['cfs']*1.6),
             bp=round(f['bh']*.47), br=f['bh']//2)
    cards = ''.join(f'<div class="card cap">{"<small>"+a+"</small>" if a else ""}{b}</div>' for a, b in CARDS)
    body = (f'<div class="photo"></div><div class="glow"></div><div class="veil"></div><div class="vig"></div>{GRAIN}'
            f'{LOGO}{cards}'
            f'<div class="copy"><div class="head ht">{HEAD}</div><div class="credit cap">{CREDIT}</div>'
            f'<div class="cta"><div class="bubble">Sacá tu lugar</div></div></div><div class="black"></div>')
    js = JS.replace('@HMAX', str(f['hmax']))
    html = f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">{CSS % v}</head><body>{body}{js}</body></html>'
    (H/f'V8_{key}.html').write_text(html)
    print('wrote', f'V8_{key}.html')
