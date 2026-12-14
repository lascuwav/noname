"""v3 "sunrise": one animated page per format (out/html/V3_<fmt>.html) built from the B pages.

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
    # W, H, pill size, gap above pills, sun top, horizon, sun diameter, bars and gaps below the horizon, tickers
    '9x16': dict(W=1080, H=1920, ph=72, pfs=24, pmt=56, stop=1120, hz=1300, d=900, extra='',
                 bars=[6, 10, 16, 24, 34, 46], gaps=[24, 20, 16, 12, 9, 6],
                 ticks=[dict(top=128, h=64, fs=22, ink='var(--brasa)', dir=-1),
                        dict(top=1690, h=84, fs=28, ink='var(--cream)', dir=1)]),
    '1x1': dict(W=1200, H=1200, ph=72, pfs=24, pmt=40, stop=884, hz=1040, d=820, extra='.copy{top:204px}',
                bars=[5, 8, 12, 18, 26], gaps=[16, 13, 10, 7, 5], ticks=[]),
    '4x5': dict(W=960, H=1200, ph=66, pfs=21, pmt=36, stop=850, hz=1012, d=740, extra='',
                bars=[5, 8, 12, 18, 26], gaps=[16, 13, 10, 7, 5], ticks=[]),
}

CSS = """<style>
.sky{display:none}
.pills{position:static;margin-top:%(pmt)spx;display:flex;gap:14px}
.pill{background:transparent;color:var(--brasa);border:2.5px solid var(--brasa);height:%(ph)spx;
 font:700 %(pfs)spx/1 Jakarta;letter-spacing:.12em;text-transform:uppercase}
.stage{position:absolute;left:0;right:0;top:0;bottom:0;overflow:hidden;pointer-events:none}
.sun{position:absolute;left:50%%;width:%(d)spx;height:%(d)spx;margin-left:-%(r)spx;top:%(stop)spx;border-radius:50%%;
 background:radial-gradient(circle %(d)spx at 50%% 100%%,#F9F3EA 0px,#FDAB2E %(g1)spx,#FF632B %(g2)spx,#FE64A3 %(d)spx);will-change:transform}
.hz{position:absolute;left:0;right:0;top:%(hz)spx;bottom:0;display:flex;flex-direction:column}
.hz i{display:block;background:var(--brasa);transform-origin:0 50%%;will-change:transform}
.hz b{display:block}
.tick{position:absolute;left:0;right:0;display:flex;align-items:center;overflow:hidden;border-top:1.5px solid;border-bottom:1.5px solid;border-color:currentColor}
.tick.dark{border-color:rgba(248,242,232,.35)}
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
const PILLS=[4.0,4.25,4.5];
let t=0, period=[];
const fade=(el,t0,d,dy)=>{const p=expo(clamp((t-t0)/d));el.style.opacity=p;el.style.transform=dy?`translateY(${(1-p)*dy}px)`:''};
window.render=T=>{t=T;
  // horizon bars wipe in from the left, top bar first, then the base
  $('.hz i').forEach((b,i)=>{b.style.transform=`scaleX(${expo(clamp((t-i*.06)/.55))})`});
  // the sun starts hidden behind the base and rises through the gaps to its place
  const s=inout(clamp((t-1.2)/2.8));
  const sun=document.querySelector('.sun'),covered=($('.hz i').length-1)*.06+.6;   // wait until the base has wiped in
  sun.style.visibility=t<covered?'hidden':'visible';
  sun.style.transform=`translateY(${(1-s)*F.rise}px)`;
  // tickers: constant speed, opposite directions, one text repeat per period so the loop is seamless
  $('.tick').forEach((k,i)=>{k.style.opacity=clamp((t-.3)/.5);const sp=k.firstElementChild,P=period[i]||1,v=60*F.dirs[i];
    const x=((v*t)%P+P)%P; sp.style.transform=`translateX(${-x}px)`});
  fade(document.querySelector('.logo'),.6,.5,0); fade(document.querySelector('.tag'),.7,.5,12);
  $('.w').forEach((w,i)=>{const r=clamp((t-WORDS[i])/(EMPH.includes(i)?.34:.28));const p=EMPH.includes(i)?back(r):expo(r);
    w.style.opacity=clamp(r*2.2); w.style.transform=`translateY(${(1-p)*0.3}em) scale(${1+(1-p)*.06})`;});
  fade(document.querySelector('.sub'),3.75,.5,16);
  $('.pill').forEach((e,i)=>{const p=clamp((t-PILLS[i])/.32);e.style.opacity=clamp(p*2);e.style.transform=`scale(${.72+.28*back(p)})`;});
  const bb=document.querySelector('.bubble'),r=clamp((t-4.75)/.34);
  bb.style.opacity=clamp(r*2); bb.style.transform=`scale(${.6+.4*back(r)})`;
};
function cues(){const ws=$('.w'),tops=[...new Set(ws.map(w=>Math.round(w.offsetTop)))].sort((a,b)=>a-b);
  const line=ws.map(w=>tops.indexOf(Math.round(w.offsetTop))),last=tops.length-1,seen={};
  WORDS=ws.map((w,i)=>{const n=seen[line[i]]=(seen[line[i]]??-1)+1;return 1+line[i]+.25*n+(i===ws.length-1&&n>0?.25:0)});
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
    stage = f'<div class="stage"><div class="sun"></div><div class="hz">{rows}<i style="flex:1"></i></div>'
    stage += ''.join(f'<div class="tick{' dark' if 'cream' in k['ink'] else ''}" style="top:{k["top"]}px;height:{k["h"]}px;color:{k["ink"]}"><span style="font-size:{k["fs"]}px">{TEXT*6}</span></div>' for k in f['ticks'])
    stage += '</div>'
    s = s.replace('<div class="copy">', stage + '\n<div class="copy">', 1)
    dh = f['stop'] + f['d'] - f['hz']                       # distance from the sun's bottom to the horizon
    g1, g2 = round(dh * .9), dh + round((f['d'] - dh) * .4)
    s = s.replace('</head>', CSS % dict(f, r=f['d']//2, g1=g1, g2=g2) + '<style>' + f['extra'] + '</style></head>', 1)
    base_top = f['hz'] + sum(f['bars']) + sum(f['gaps'])
    cfg = dict(rise=base_top - f['stop'] + 40, dirs=[k['dir'] for k in f['ticks']])
    s = s.replace('</body>', JS.replace('@F', json.dumps(cfg)) + '</body>', 1)
    (H/f'V3_{key}.html').write_text(s)
    print('wrote', f'V3_{key}.html', 'base starts at', base_top)
