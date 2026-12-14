"""Motion v2, "the seal": the B pages plus a rotating sun seal (out/html/M2_*.html).

Open: a small sun with its text ring tilted like an orbit (the ring reads as an ellipse).
The ring turns to face camera, becomes a seal, and travels to its place in the layout while
the headline lands on a 120 bpm grid and the sunrise comes up. Final frame holds from ~6.1 s
to 9 s; the seal keeps turning slowly, the message is still.
"""
import re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
H = R/'out'/'html'

TEXT = 'AFTER OFFICE · DATA ANALYTICS · EN VIVO · ONLINE · '
# seal diameter and final centre per format, measured to clear every line of copy
FMT = {'1x1': dict(D=296, cx=980, cy=888, extra=''), '9x16': dict(D=310, cx=859, cy=972, extra='.sub{max-width:600px}')}

CSS = """<style>
.tag,.sub,.pill,.bubble,.w,.logo{opacity:0}
.w{display:inline-block;will-change:transform}
.sky{transform:translateY(100%%)}
.bubble{transform-origin:85%% 100%%}
.seal{position:absolute;left:0;top:0;width:%(D)spx;height:%(D)spx;margin:-%(h)spx 0 0 -%(h)spx;perspective:900px;will-change:transform}
.ringwrap{position:absolute;inset:0;transform-style:preserve-3d}
.ring{width:100%%;height:100%%;display:block;overflow:visible}
.ring text{font:700 7.4px Jakarta;fill:var(--brasa)}
.disc{position:absolute;left:21%%;top:21%%;width:58%%;height:58%%;border-radius:50%%;
 background:radial-gradient(circle at 50%% 100%%,#F9F3EA 0%%,#FDAB2E 30%%,#FF632B 62%%,#FE64A3 100%%)}
</style>"""

SEAL = """<div class="seal"><div class="ringwrap"><svg class="ring" viewBox="0 0 100 100">
<defs><path id="c" d="M50,50 m-39,0 a39,39 0 1,1 78,0 a39,39 0 1,1 -78,0"/></defs>
<circle cx="50" cy="50" r="49.4" fill="var(--cream)" stroke="var(--brasa)" stroke-width=".6"/>
<text><textPath href="#c" textLength="245" lengthAdjust="spacing">%s</textPath></text></svg></div><div class="disc"></div></div>"""

JS = """<script>
const W=@W,Hh=@H,CX=@CX,CY=@CY;
const clamp=x=>Math.max(0,Math.min(1,x));
const expo=x=>x>=1?1:1-Math.pow(2,-10*x);
const inout=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const back=x=>{const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const $=s=>[...document.querySelectorAll(s)];
const WORDS=[2.0,2.25,2.5, 3.0,3.25,3.5, 4.0,4.5];      // half-beats; NUEVO. gets a full beat to itself
const EMPH=[6,7];                                          // LABURO NUEVO. land with a little overshoot
const PILLS=[5.0,5.25,5.5];
const fade=(el,t0,d,dy)=>{const p=expo(clamp((t-t0)/d));el.style.opacity=p;if(dy)el.style.transform=`translateY(${(1-p)*dy}px)`};
let t=0;
window.render=T=>{t=T;
  // seal: sun pops, orbit ring untilts, then travels to its place and keeps turning
  const seal=document.querySelector('.seal'),ring=document.querySelector('.ringwrap'),disc=document.querySelector('.disc');
  const pop=back(clamp(t/.45)), ringIn=clamp((t-.2)/.4);
  const tilt=74*(1-inout(clamp((t-.7)/.9)));
  const spin=-(28*t+220*(1-Math.exp(-t/.8)));            // fast at first, easing into a slow 28 deg/s
  const m=inout(clamp((t-1.5)/1.1));
  const x=W/2+(CX-W/2)*m, y=Hh/2+(CY-Hh/2)*m, s=.42+.58*m;
  seal.style.transform=`translate(${x}px,${y}px) scale(${s})`;
  disc.style.transform=`scale(${pop})`;
  ring.style.opacity=ringIn; ring.style.transform=`rotateX(${tilt}deg) rotateZ(${spin}deg) scale(${.85+.15*ringIn})`;
  // frame
  fade(document.querySelector('.logo'),1.6,.5,0); fade(document.querySelector('.tag'),1.7,.5,12);
  $('.w').forEach((w,i)=>{const r=clamp((t-WORDS[i])/(EMPH.includes(i)?.34:.28));
    const p=EMPH.includes(i)?back(r):expo(r);
    w.style.opacity=clamp(r*2.2); w.style.transform=`translateY(${(1-p)*0.3}em) scale(${1+(1-p)*.06})`;});
  const sky=inout(clamp((t-2.5)/2.3));
  document.querySelector('.sky').style.transform=`translateY(${(1-sky)*100}%)`;
  fade(document.querySelector('.sub'),4.75,.5,16);
  $('.pill').forEach((e,i)=>{const p=clamp((t-PILLS[i])/.32);e.style.opacity=clamp(p*2);e.style.transform=`scale(${.72+.28*back(p)})`;});
  const bb=document.querySelector('.bubble'),r=clamp((t-5.75)/.34);
  bb.style.opacity=clamp(r*2); bb.style.transform=`scale(${.6+.4*back(r)})`;
};
document.fonts.ready.then(()=>{render(0);document.body.dataset.ready=1});
</script>"""

def words(html):
    return re.sub(r'([^\s<>]+)(?![^<]*>)', r'<span class="w">\1</span>', html)

for key, f in FMT.items():
    src = H/f'B_{key}.html'
    W, Hh = (1200, 1200) if key == '1x1' else (1080, 1920)
    s = src.read_text()
    s = re.sub(r'(<div class="head ht"[^>]*>)(.*?)(</div>)', lambda m: m[1] + words(m[2]) + m[3], s, count=1)
    s = s.replace('<div class="copy">', SEAL % TEXT + '\n<div class="copy">', 1)
    s = s.replace('</head>', CSS % dict(D=f['D'], h=f['D']//2) + '<style>' + f['extra'] + '</style></head>', 1)
    s = s.replace('</body>', JS.replace('@W', str(W)).replace('@H', str(Hh)).replace('@CX', str(f['cx'])).replace('@CY', str(f['cy'])) + '</body>', 1)
    (H/f'M2_{key}.html').write_text(s)
    print('wrote', f'M2_{key}.html')
