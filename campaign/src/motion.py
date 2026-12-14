"""Turn the static B pages into animated pages for the motion version.

Reads out/html/B_*.html (made by build.py) and writes out/html/M_*.html, which expose
window.render(t) so render_motion.js can step through the timeline frame by frame.
Timeline: 9 s on a 120 bpm grid (one beat = 0.5 s); the full ad holds from 5.8 s to 9 s.
"""
import re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
H = R/'out'/'html'

CSS = """<style>
.tag,.sub,.pill,.bubble,.w{opacity:0}
.w{display:inline-block;will-change:transform}
.sky{transform:translateY(100%)}
.bubble{transform-origin:85% 100%}
</style>"""

JS = """<script>
const B=0.5;                                   // one beat at 120 bpm
const clamp=x=>Math.max(0,Math.min(1,x));
const out3=x=>1-Math.pow(1-x,3);
const inout=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const back=x=>{const c=1.70158;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const $=s=>[...document.querySelectorAll(s)];
// word cues: line 1 on the beat, line 2-3 as the sun comes up
const WORDS=[1,2,3, 4,5,5.5,6,7].map(b=>b*B);   // ESTE AFTER OFFICE / TERMINA EN UN / LABURO NUEVO.
const PILLS=[9,9.5,10].map(b=>b*B);
window.render=t=>{
  const tag=document.querySelector('.tag'),p=out3(clamp((t-.15)/.35));
  tag.style.opacity=p; tag.style.transform=`translateY(${(1-p)*12}px)`;
  $('.w').forEach((w,i)=>{const p=out3(clamp((t-WORDS[i])/.24));
    w.style.opacity=p; w.style.transform=`translateY(${(1-p)*0.28}em) scale(${1+(1-p)*.08})`;});
  const s=inout(clamp((t-2.0)/2.6));
  document.querySelector('.sky').style.transform=`translateY(${(1-s)*100}%)`;
  const sub=document.querySelector('.sub'),q=out3(clamp((t-8*B)/.4));
  sub.style.opacity=q; sub.style.transform=`translateY(${(1-q)*16}px)`;
  $('.pill').forEach((e,i)=>{const p=clamp((t-PILLS[i])/.3);
    e.style.opacity=clamp(p*2); e.style.transform=`scale(${.7+.3*back(p)})`;});
  const bb=document.querySelector('.bubble'),r=clamp((t-11*B)/.32);
  bb.style.opacity=clamp(r*2); bb.style.transform=`scale(${.6+.4*back(r)})`;
};
document.fonts.ready.then(()=>{render(0);document.body.dataset.ready=1});
</script>"""

def words(html):
    return re.sub(r'([^\s<>]+)(?![^<]*>)', r'<span class="w">\1</span>', html)

for src in sorted(H.glob('B_*.html')):
    if src.stem not in ('B_1x1', 'B_9x16'):
        continue
    s = src.read_text()
    s = re.sub(r'(<div class="head ht"[^>]*>)(.*?)(</div>)', lambda m: m[1] + words(m[2]) + m[3], s, count=1)
    s = s.replace('</head>', CSS + '</head>', 1).replace('</body>', JS + '</body>', 1)
    (H/f'M_{src.stem[2:]}.html').write_text(s)
    print('wrote', f'M_{src.stem[2:]}.html')
