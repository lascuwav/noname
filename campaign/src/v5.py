"""v5 "one move": v4 with no horizon lines and no tickers; the sunrise under the headline is the only motion.
The gradient rises from 0.2 to 4.6 s (ease-out) and then keeps swelling very slowly from its bottom edge, so the held frame stays alive.
Below: the v4 notes this was derived from.
v4 "sun gradient": v3's motion system on B's full-frame sunrise gradient (out/html/V4_<fmt>.html).
The gradient is the sun: it rises through thin brasa horizon lines. No sun disc, no dark ground.
Below: the v3 notes this was derived from.

The final frame (render(9)) is the static; the timeline is the motion.
- No full-frame gradient: cream down to the horizon, the sun is the only gradient (radial from its bottom).
- The sun sits behind brasa horizon bars that thicken into a dark base (the brand's "El Horizonte").
- Tickers carry "AFTER OFFICE · DATA ANALYTICS · EN VIVO · ONLINE ·" in the 9:16's Reels zones (decoration only).
- Tool pills are outlined, matching the tag; the orange CTA bubble is the only filled button.
Timeline (120 bpm, 9 s): bars wipe in 0-0.8 s, tickers start, headline on half-beats 1.0-3.5 s, the sun rises
through the bars 1.2-4.0 s, copy, pills and CTA by 5.1 s, then the message holds; only the tickers keep moving.
"""
import re, json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
H = R/'out'/'html'
TEXT = 'AFTER OFFICE · DATA ANALYTICS · EN VIVO · ONLINE · '

FMT = {
    # W, H, pills, gradient ellipse, horizon top, thin bars and gaps (no solid ground), tickers
    '9x16': dict(W=1080, H=1920, ph=72, pfs=24, pmt=56, ell='170% 62%', hz=1150, extra='',
                 bars=[], gaps=[],
                 ticks=[]),
    '1x1': dict(W=1200, H=1200, ph=72, pfs=24, pmt=40, ell='150% 56%', hz=910, extra='.copy{top:204px}',
                bars=[], gaps=[], ticks=[]),
    '4x5': dict(W=960, H=1200, ph=66, pfs=21, pmt=36, ell='160% 56%', hz=850, extra='',
                bars=[], gaps=[], ticks=[]),
}

CSS = """<style>
.sky{background:radial-gradient(%(ell)s at 50%% 100%%,#F9F3EA 4%%,#FDAB2E 26%%,#FF632B 48%%,#FE64A3 70%%,rgba(248,242,232,0) 100%%);will-change:transform}
.pills{position:static;margin-top:%(pmt)spx;display:flex;gap:14px}
.pill{background:transparent;color:var(--brasa);border:2.5px solid var(--brasa);height:%(ph)spx;
 font:700 %(pfs)spx/1 Jakarta;letter-spacing:.12em;text-transform:uppercase}
.stage{position:absolute;left:0;right:0;top:0;bottom:0;overflow:hidden;pointer-events:none}
.hz{position:absolute;left:0;right:0;top:%(hz)spx;display:flex;flex-direction:column}
.hz i{display:block;background:var(--brasa);transform-origin:0 50%%;will-change:transform}
.hz b{display:block}
.tick{position:absolute;left:0;right:0;display:flex;align-items:center;overflow:hidden;border-top:1.5px solid;border-bottom:1.5px solid;border-color:currentColor}
.tick span{white-space:nowrap;font-weight:700;font-family:Jakarta;letter-spacing:.16em;will-change:transform}
.tag,.sub,.pill,.bubble,.w,.logo,.tick{opacity:0}
.w{display:inline-block;will-change:transform}
.bubble{transform-origin:85%% 100%%}
</style>"""

JS = """<script>
const F=@F;
const clamp=x=>Math.max(0,Math.min(1,x));
const expo=x=>x>=1?1:1-Math.pow(2,-10*x);
const inout=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const back=x=>{const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const $=s=>[...document.querySelectorAll(s)];
let WORDS=[], EMPH=[];   // set on load: line n starts at 1+n s, words on half-beats, the last word gets a full beat
const PILLS=[3.5,3.75,4.0];
let t=0, period=[];
const fade=(el,t0,d,dy)=>{const p=expo(clamp((t-t0)/d));el.style.opacity=p;el.style.transform=dy?`translateY(${(1-p)*dy}px)`:''};
window.render=T=>{t=T;
  // horizon bars wipe in from the left, top bar first, then the base
  $('.hz i').forEach((b,i)=>{b.style.transform=`scaleX(${expo(clamp((t-i*.06)/.55))})`});
  // the sunrise: the whole gradient rises from below the frame, up through the horizon lines
  const s=1-Math.pow(1-clamp((t-.2)/4.4),2.4),   // ease-out: the glow shows from the first second, then settles
         drift=.06*(1-Math.pow(1-clamp((t-4.5)/4.5),2));   // after the rise, the sun keeps swelling from its bottom edge
  const sky=document.querySelector('.sky'); sky.style.transformOrigin='50% 100%';
  sky.style.transform=`translateY(${(1-s)*100}%) scale(${1+drift})`;
  // tickers: constant speed, opposite directions, one text repeat per period so the loop is seamless
  $('.tick').forEach((k,i)=>{k.style.opacity=clamp((t-.3)/.5);const sp=k.firstElementChild,P=period[i]||1,v=60*F.dirs[i];
    const x=((v*t)%P+P)%P; sp.style.transform=`translateX(${-x}px)`});
  fade(document.querySelector('.logo'),.1,.5,0); fade(document.querySelector('.tag'),.25,.5,12);
  $('.w').forEach((w,i)=>{const r=clamp((t-WORDS[i])/(EMPH.includes(i)?.34:.28));const p=EMPH.includes(i)?back(r):expo(r);
    w.style.opacity=clamp(r*2.2); w.style.transform=`translateY(${(1-p)*0.3}em) scale(${1+(1-p)*.06})`;});
  fade(document.querySelector('.sub'),3.25,.5,16);
  $('.pill').forEach((e,i)=>{const p=clamp((t-PILLS[i])/.32);e.style.opacity=clamp(p*2);e.style.transform=`scale(${.72+.28*back(p)})`;});
  const bb=document.querySelector('.bubble'),r=clamp((t-4.25)/.34);
  bb.style.opacity=clamp(r*2); bb.style.transform=`scale(${.6+.4*back(r)})`;
};
function cues(){const ws=$('.w'),tops=[...new Set(ws.map(w=>Math.round(w.offsetTop)))].sort((a,b)=>a-b);
  const line=ws.map(w=>tops.indexOf(Math.round(w.offsetTop))),last=tops.length-1,seen={};
  WORDS=ws.map((w,i)=>{const n=seen[line[i]]=(seen[line[i]]??-1)+1;return .5+line[i]+.25*n+(i===ws.length-1&&n>0?.25:0)});
  EMPH=ws.map((w,i)=>line[i]===last?i:-1).filter(i=>i>=0);}
document.fonts.ready.then(()=>{cues();period=$('.tick span').map(s=>s.scrollWidth/6);render(0);document.body.dataset.ready=1});
</script>"""

def words(html):
    return re.sub(r'([^\s<>]+)(?![^<]*>)', r'<span class="w">\1</span>', html)

JOBS = [(k, k) for k in FMT] + [('ai_1x1', '1x1'), ('ux_1x1', '1x1')]   # (page, geometry)
for key, g in JOBS:
    f = FMT[g]
    s = (H/f'B_{key}.html').read_text()
    s = re.sub(r'(<div class="head ht"[^>]*>)(.*?)(</div>)', lambda m: m[1] + words(m[2]) + m[3], s, count=1)
    pills = re.search(r'<div class="pills">.*?</div>', s)[0]
    s = s.replace('\n' + pills, '', 1)
    s = re.sub(r'(<div class="sub">.*?</div>)(</div>)', lambda m: m[1] + pills + m[2], s, count=1)
    rows = ''.join(f'<i style="height:{b}px"></i><b style="height:{g}px"></b>' for b, g in zip(f['bars'], f['gaps']))
    stage = f'<div class="stage"><div class="hz">{rows}</div>'
    stage += ''.join(f'<div class="tick{' dark' if 'cream' in k['ink'] else ''}" style="top:{k["top"]}px;height:{k["h"]}px;color:{k["ink"]}"><span style="font-size:{k["fs"]}px">{TEXT*6}</span></div>' for k in f['ticks'])
    stage += '</div>'
    s = s.replace('<div class="copy">', stage + '\n<div class="copy">', 1)
    s = s.replace('</head>', CSS % f + '<style>' + f['extra'] + '</style></head>', 1)
    cfg = dict(dirs=[k['dir'] for k in f['ticks']])
    s = s.replace('</body>', JS.replace('@F', json.dumps(cfg)) + '</body>', 1)
    (H/f'V5_{key}.html').write_text(s)
    print('wrote', f'V5_{key}.html')
