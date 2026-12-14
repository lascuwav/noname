"""v9 "videoclip": v7's photo, framing and motion, with the text set as a music-video credit (out/html/V9_<fmt>.html).
The classic credit block: left-aligned, sentence case, normal spacing, artist then "song title" in quotes then the details,
sitting quietly over the picture. The Coderhouse logo sits top-left like a channel logo, the "Sacá tu lugar" bubble top-right.
Motion: the photo slowly pulls out to its final framing (as v7) under the warm light; the credit lines fade in on half-beats.
Never: shake, gate weave, flicker, or widely tracked caps (client feedback on the deleted v8).
The photo stays local in out/img/race.webp; logo and fonts come from the B pages built by build.py.
"""
import re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
H = R/'out'/'html'
IMG_W, IMG_H = 1333, 2000
SUBJ = (675, 1120)                 # horse + rider centre in the source photo

FMT = {
    # m: margin, oy: photo offset, lt/lw: logo top/width, bt/bh/bfs: bubble, cb: credit block bottom (y), tfs/mfs: title/meta size
    '9x16': dict(W=1080, H=1920, m=66, oy=0, lt=300, lw=250, bt=284, bh=72, bfs=30, cb=900, tfs=68, mfs=40),
    '1x1':  dict(W=1200, H=1200, m=72, oy=-168, lt=80, lw=240, bt=64, bh=68, bfs=29, cb=670, tfs=64, mfs=37),
    '4x5':  dict(W=960, H=1200, m=56, oy=0, lt=72, lw=210, bt=58, bh=60, bfs=26, cb=650, tfs=54, mfs=31),
}
LINES = [('artist', 'Coderhouse'),
         ('song', '“Esta carrera se corre<br>después del laburo”'),
         ('meta', 'Data Analytics'),
         ('meta', 'Clases en vivo, después del trabajo')]
CUES = [.5, 1.0, 1.75, 2.0]        # half-beats at 120 bpm
CTA = 2.5

src = (H/'B_9x16.html').read_text()
FONTS = re.search(r'@font-face.*?\n:root\{[^}]*\}', src, re.S)[0]
LOGO = re.search(r'<svg class="logo".*?</svg>', src, re.S)[0]

CSS = """<style>
%(fonts)s
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:%(W)spx;height:%(H)spx;overflow:hidden;background:#1d2a12}
body{font-family:Jakarta;font-feature-settings:"ss02";-webkit-font-smoothing:antialiased;position:relative;color:var(--cream)}
.photo{position:absolute;left:%(ix)spx;top:%(oy)spx;width:%(iw)spx;height:%(ih)spx;background:url(../img/race.webp) center/cover;
 transform-origin:%(sx)spx %(sy)spx;will-change:transform}
.glow{position:absolute;inset:0;background:radial-gradient(150%% 46%% at 50%% 100%%,rgba(253,171,46,.9) 0%%,rgba(255,99,43,.55) 40%%,rgba(255,99,43,0) 100%%);
 mix-blend-mode:soft-light;transform-origin:50%% 100%%;will-change:transform}
.veil{position:absolute;inset:0;background:linear-gradient(to bottom,rgba(14,9,4,.42) 0%%,rgba(14,9,4,.34) %(v1)s%%,rgba(14,9,4,0) %(v2)s%%)}
.logo{position:absolute;left:%(m)spx;top:%(lt)spx;width:%(lw)spx;height:auto;color:var(--cream)}
.bubble{position:absolute;right:%(m)spx;top:%(bt)spx;height:%(bh)spx;padding:0 %(bp)spx;border-radius:%(br)spx;display:flex;align-items:center;
 background:var(--naranja);color:var(--cream);font:600 %(bfs)spx/1 Jakarta;font-feature-settings:"ss02";letter-spacing:-.02em;transform-origin:85%% 100%%}
.bubble:after{content:"";position:absolute;right:%(br)spx;bottom:-18px;border-top:20px solid var(--naranja);border-left:22px solid transparent}
.credit{position:absolute;left:%(m)spx;right:%(m)spx;bottom:%(cbb)spx;text-shadow:0 1px 3px rgba(0,0,0,.35),0 0 28px rgba(0,0,0,.28)}
.credit div{letter-spacing:-.01em}
.artist{font-weight:500;font-size:%(mfs)spx;line-height:1.25}
.song{font-weight:700;font-size:%(tfs)spx;line-height:1.08;letter-spacing:-.02em!important;margin:.12em 0 .3em -.06em}
.meta{font-weight:500;font-size:%(mfs)spx;line-height:1.25}
.logo,.bubble,.credit div{opacity:0}
</style>"""

JS = """<script>
const clamp=x=>Math.max(0,Math.min(1,x));
const ease=x=>x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2;
const back=x=>{const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const q=s=>document.querySelector(s), $=s=>[...document.querySelectorAll(s)];
const CUES=@CUES, CTA=@CTA;
window.render=t=>{
  const pp=1-Math.pow(1-clamp(t/5.5),3);                 // the photo pulls out to its final framing, drifting with the race
  q('.photo').style.transform=`translateX(${(1-pp)*28}px) scale(${1.12-.12*pp})`;
  const s=1-Math.pow(1-clamp((t-1.2)/3.8),2.4);          // warm light rises from the bottom edge
  q('.glow').style.transform=`translateY(${(1-s)*100}%) scale(${1+.05*clamp((t-5)/4)})`;
  q('.logo').style.opacity=ease(clamp((t-.2)/.4));
  $('.credit div').forEach((d,i)=>d.style.opacity=ease(clamp((t-CUES[i])/.35)));
  const b=q('.bubble'),r=clamp((t-CTA)/.34); b.style.opacity=clamp(r*2); b.style.transform=`scale(${.6+.4*back(r)})`;
};
document.fonts.ready.then(()=>{render(0);document.body.dataset.ready=1});
</script>"""

for key, f in FMT.items():
    W, Hh = f['W'], f['H']
    k = max(W/IMG_W, Hh/IMG_H)
    iw, ih = round(IMG_W*k), round(IMG_H*k)
    v = dict(f, fonts=FONTS, iw=iw, ih=ih, ix=round((W-iw)/2), sx=round(SUBJ[0]*k), sy=round(SUBJ[1]*k),
             cbb=Hh-f['cb'], v1=round(f['cb']/Hh*60), v2=round(f['cb']/Hh*100+6), bp=round(f['bh']*.47), br=f['bh']//2)
    credit = ''.join(f'<div class="{c}">{t}</div>' for c, t in LINES)
    body = (f'<div class="photo"></div><div class="glow"></div><div class="veil"></div>'
            f'{LOGO}<div class="bubble">Sacá tu lugar</div><div class="credit">{credit}</div>')
    js = JS.replace('@CUES', str(CUES)).replace('@CTA', str(CTA))
    html = f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">{CSS % v}</head><body>{body}{js}</body></html>'
    (H/f'V9_{key}.html').write_text(html)
    print('wrote', f'V9_{key}.html')
