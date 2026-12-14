import re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
OUT = R/'out'/'html'   # generated pages embed the logo: keep them out of git
logo = (R/'extract/logo.svg').read_text()
iso  = (R/'extract/iso.svg').read_text()
def svg(s, cls): return s.replace('<svg ', f'<svg class="{cls}" ', 1)

BASE = """<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>
@font-face{font-family:Hightide;src:url(../../fonts/BNHightide.otf)}
@font-face{font-family:Jakarta;src:url(../../fonts/PlusJakartaSans.ttf);font-weight:200 800}
:root{--cream:#F8F2E8;--brasa:#260700;--naranja:#FF632B;--rosa:#FE64A3;--amar:#FE872D;--sol:#FDAB2E}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:%(W)dpx;height:%(H)dpx;overflow:hidden}
body{font-family:Jakarta;font-feature-settings:"ss02";-webkit-font-smoothing:antialiased;position:relative}
.ht{font-family:Hightide;text-transform:uppercase;line-height:.8;letter-spacing:-.01em;font-weight:400}
.logo{position:absolute;left:72px;top:84px;width:300px;height:auto;display:block}
.bubble{position:absolute;right:72px;top:70px;height:76px;padding:0 38px;border-radius:38px;display:flex;align-items:center;
 font:600 32px/1 Jakarta;font-feature-settings:"ss02";letter-spacing:-.02em}
.bubble:after{content:"";position:absolute;right:34px;bottom:-18px;border:0 solid transparent;border-top:20px solid currentColor;border-left:22px solid transparent;color:inherit}
%(CSS)s
</style></head><body>%(BODY)s</body></html>"""

def page(name, css, body, W=1200, H=1200):
    OUT.mkdir(parents=True,exist_ok=True); (OUT/f'{name}.html').write_text(BASE % dict(W=W,H=H,CSS=css,BODY=body))

# ---------- A · LINE UP (night flyer), one layout per format ----------
def A(name, W, H, f, out=None):
    css = """
body{background:var(--brasa);color:var(--cream)}
.sky{position:absolute;inset:0;background:radial-gradient(%(ell)s at 50%% 100%%,#F9F3EA 0%%,#FDAB2E 24%%,#FF632B 44%%,#FE64A3 60%%,rgba(254,100,163,.22) 65%%,rgba(38,7,0,0) 70%%)}
.logo{color:var(--cream);left:%(m)spx;top:%(top)spx;width:%(logo)spx}
.bubble{background:var(--naranja);color:var(--cream);right:%(m)spx;top:%(btop)spx;height:%(bh)spx;border-radius:%(bh2)spx;padding:0 %(bpad)spx;font-size:%(bfs)spx}
.bubble:after{border-top-color:var(--naranja)}
.kick{position:absolute;left:%(m)spx;top:%(ktop)spx;font:500 %(kfs)spx/1.2 Jakarta;font-feature-settings:"ss02";letter-spacing:-.02em;opacity:.75}
.head{position:absolute;left:%(hl)spx;top:%(htop)spx;font-size:%(hfs)spx}
.lu{position:absolute;left:%(m)spx;right:%(m)spx;top:%(lutop)spx}
.row{display:grid;grid-template-columns:%(lcol)spx 1fr;align-items:last baseline;padding:%(rpad)spx 0 %(rpadb)spx}
.lab{font:700 %(lfs)spx/1 Jakarta;letter-spacing:.14em;opacity:.8}
.act{font-size:%(afs)spx}
.rule{height:var(--t);background:currentColor;opacity:.9}
.close{color:var(--brasa);padding-top:calc(%(rpad)spx + .2em)} .close .lab{opacity:.85}
.foot{position:absolute;left:%(m)spx;right:%(m)spx;bottom:%(fb)spx;display:grid;grid-template-columns:%(lcol)spx 1fr;align-items:last baseline;font:600 %(ffs)spx/1 Jakarta;font-feature-settings:"ss02";color:var(--brasa);letter-spacing:-.01em}
""" % f
    head = 'After<br>office' if f.get('stack') else 'After office'
    sets = f.get('sets', ['SQL','Python','Power BI'])
    rows = '\n'.join(f' <div class="rule" style="--t:{t}px"></div>\n <div class="row"><span class="lab">SET 0{i+1}</span><span class="act ht">{a}</span></div>' for i,(a,t) in enumerate(zip(sets,[2,3,5])))
    foot = '' if f.get('nofoot') else '<div class="foot"><span class="lab">CUÁNDO</span><span>Después del trabajo, en vivo y online</span></div>'
    body = f"""<div class="sky"></div>{svg(logo,'logo')}<div class="bubble">Sacá tu lugar</div>
<div class="kick">{f['kick']}</div>
<div class="head ht" data-fit="head">{head}</div>
<div class="lu">
 {rows}
 <div class="rule" style="--t:7px;color:var(--brasa)"></div>
 <div class="row close"><span class="lab">CLOSING</span><span class="act ht" data-fit="closing">{f.get('closing','Tu próximo laburo')}</span></div>
</div>{foot}"""
    page(name, css, body, W, H)

base = dict(m=72, top=84, logo=300, btop=70, bh=76, bh2=38, bpad=38, bfs=32, kfs=30, lfs=22, lpb=6, afs=100,
            rpad=22, rpadb=20, lcol=170, ffs=26, fb=56, kick='Carrera de Data Analytics')
A('A_1x1', 1200, 1200, dict(base, ell='125% 46%', ktop=222, hl=64, htop=286, hfs=184, lutop=484))
A('A_4x5', 960, 1200, dict(base, m=58, top=76, logo=250, btop=62, bh=66, bh2=33, bpad=30, bfs=27, kfs=26, lfs=19, afs=100, lcol=140,
            ffs=23, fb=52, ell='140% 49%', ktop=214, hl=52, htop=262, hfs=146, lutop=440, rpad=26, rpadb=24))
# 9:16 · built to the strictest Reels safe zone (top 14%, bottom 35%, sides 6%): every message sits in y 270–1248; the bottom is pure sunrise
A('A_9x16', 1080, 1920, dict(base, m=66, top=293, logo=300, btop=272, bh=78, bh2=39, bpad=36, bfs=33, kfs=32, lfs=24, lpb=7, afs=100,
            lcol=160, rpad=22, rpadb=20, ell='160% 79%', ktop=384, hl=60, htop=448, hfs=164, lutop=612, nofoot=True,
            kick='Carrera de Data Analytics · En vivo y online'))
# ---------- B · TERMINA EN LABURO (day, their ad system) ----------
page('B_laburo', """
body{background:var(--cream);color:var(--brasa)}
.sky{position:absolute;inset:0;background:radial-gradient(150% 62% at 50% 100%,#F9F3EA 6%,#FDAB2E 30%,#FF632B 52%,#FE64A3 74%,rgba(248,242,232,0) 100%)}
.logo{color:var(--brasa)} .bubble{background:var(--naranja);color:var(--cream)} .bubble:after{border-top-color:var(--naranja)}
.tag{position:absolute;left:72px;top:236px;font:700 22px/1 Jakarta;letter-spacing:.14em;padding:12px 16px;border:2px solid var(--brasa);border-radius:6px}
.head{position:absolute;left:68px;top:306px;font-size:128px}
.sub{position:absolute;left:72px;top:756px;width:820px;font:500 38px/1.3 Jakarta;letter-spacing:-.02em}
.pills{position:absolute;left:72px;right:72px;bottom:64px;display:flex;gap:22px}
.pill{flex:1;height:76px;border-radius:38px;background:var(--naranja);color:var(--cream);display:flex;align-items:center;justify-content:center;font:600 32px/1 Jakarta;letter-spacing:-.02em}
""", f"""<div class="sky"></div>{svg(logo,'logo')}<div class="bubble">Sacá tu lugar</div>
<div class="tag">AFTER OFFICE · DATA ANALYTICS</div>
<div class="head ht" data-fit="head">Este after<br>office termina<br>en un laburo<br>nuevo.</div>
<div class="sub">Clases en vivo, después del trabajo. Aprendé a leer datos y a decidir con ellos.</div>
<div class="pills"><span class="pill">SQL</span><span class="pill">Python</span><span class="pill">Power BI</span></div>""")

# ---------- B · TERMINA EN LABURO, developed (chosen): their ad system, one idea in the headline ----------
def B(name, W, H, f):
    css = """
body{background:var(--cream);color:var(--brasa)}
.sky{position:absolute;inset:0;background:radial-gradient(%(ell)s at 50%% 100%%,#F9F3EA 4%%,#FDAB2E 26%%,#FF632B 48%%,#FE64A3 70%%,rgba(248,242,232,0) 100%%)}
.logo{color:var(--brasa);left:%(m)spx;top:%(top)spx;width:%(logo)spx}
.bubble{background:var(--naranja);color:var(--cream);right:%(m)spx;top:%(btop)spx;height:%(bh)spx;border-radius:%(bh2)spx;padding:0 %(bpad)spx;font-size:%(bfs)spx}
.bubble:after{border-top-color:var(--naranja)}
.copy{position:absolute;left:%(m)spx;right:%(m)spx;top:%(ctop)spx}
.tag{display:inline-block;font:700 %(tfs)spx/1 Jakarta;letter-spacing:.14em;padding:%(tpy)spx %(tpx)spx;border:2px solid var(--brasa);border-radius:%(tr)spx;margin-bottom:%(tmb)spx}
.head{font-size:%(hfs)spx;margin-left:-.04em;white-space:nowrap}
.sub{margin-top:%(smt)spx;max-width:%(sw)spx;font:500 %(sfs)spx/1.3 Jakarta;font-feature-settings:"ss02";letter-spacing:-.02em}
.pills{position:absolute;left:%(m)spx;right:%(m)spx;top:%(ptop)spx;display:flex;gap:%(pg)spx}
.pill{flex:1;height:%(ph)spx;border-radius:999px;background:var(--brasa);color:var(--cream);display:flex;align-items:center;justify-content:center;font:600 %(pfs)spx/1 Jakarta;font-feature-settings:"ss02";letter-spacing:-.02em}
""" % f
    body = f"""<div class="sky"></div>{svg(logo,'logo')}<div class="bubble">Sacá tu lugar</div>
<div class="copy"><div class="tag">AFTER OFFICE · {f.get('course','DATA ANALYTICS')}</div>
<div class="head ht" data-fit="head">{f.get('head','Este after office<br>termina en un<br>laburo nuevo.')}</div>
<div class="sub">{f.get('sub','Clases en vivo, después del trabajo. Aprendé a leer datos y a decidir con ellos.')}</div></div>
<div class="pills">{''.join(f'<span class="pill">{t}</span>' for t in f.get('pills',['SQL','Python','Power BI']))}</div>"""
    page(name, css, body, W, H)

bb = dict(m=72, top=84, logo=300, btop=70, bh=76, bh2=38, bpad=38, bfs=32, tfs=22, tpy=12, tpx=16, tr=6, tmb=26,
          smt=40, sfs=38, sw=820, pg=22, ph=80, pfs=32)
B('B_1x1', 1200, 1200, dict(bb, ell='150% 64%', ctop=236, hfs=132, ptop=1056))
B('B_4x5', 960, 1200, dict(bb, m=58, top=76, logo=250, btop=62, bh=66, bh2=33, bpad=30, bfs=27, tfs=19, tpy=10, tpx=14, tmb=24,
          ell='160% 62%', ctop=232, hfs=106, sfs=34, sw=760, pg=16, ph=74, pfs=29, ptop=1068))
# 9:16 · Reels safe zone (top 14%, bottom 35%, sides 6%): logo to pills sit in y 272-1248, the sunrise runs under the interface
B('B_9x16', 1080, 1920, dict(bb, m=66, top=293, logo=300, btop=272, bh=78, bh2=39, bpad=36, bfs=33, tfs=22, tmb=26,
          ell='170% 70%', ctop=430, hfs=118, sfs=38, sw=900, pg=18, ph=84, pfs=32, ptop=1150))

# B as a system: same headline formula, the ending changes per course
B('B_ai_1x1', 1200, 1200, dict(bb, ell='150% 64%', ctop=236, hfs=130, ptop=1056, course='AI AUTOMATION',
  head='Este after office<br>termina con tu<br>tiempo de vuelta.', sub='Clases en vivo, después del trabajo. Automatizá lo repetitivo y recuperá tus horas.',
  pills=['Prompts','n8n','Agentes']))
B('B_ux_1x1', 1200, 1200, dict(bb, ell='150% 64%', ctop=236, hfs=124, ptop=1056, course='UX/UI DESIGN',
  head='Este after office<br>termina en tu<br>primer portfolio.', sub='Clases en vivo, después del trabajo. Diseñá productos que la gente entiende.',
  pills=['Research','Figma','Prototipos']))

# ---------- C · ENTRADA (ticket, Estúdio 017 vernacular) ----------
page('C_entrada', """
body{background:var(--cream);color:var(--brasa)}
.sky{position:absolute;inset:0;background:radial-gradient(150% 110% at 50% 100%,#F9F3EA 8%,#FDAB2E 34%,#FF632B 60%,#FE64A3 92%)}
.logo{color:var(--cream)} .bubble{background:var(--brasa);color:var(--cream)} .bubble:after{border-top-color:var(--brasa)}
.head{position:absolute;left:66px;top:250px;font-size:150px}
.tk{position:absolute;left:72px;right:72px;bottom:72px;height:480px;color:var(--brasa);display:grid;grid-template-columns:1fr 250px;
 filter:drop-shadow(0 18px 40px rgba(38,7,0,.18))}
.tk>div{background:var(--cream);position:relative}
.main{border-radius:28px 0 0 28px;padding:44px 48px;
 -webkit-mask:radial-gradient(circle 26px at 100% 0,#0000 98%,#000) top/100% 51% no-repeat,radial-gradient(circle 26px at 100% 100%,#0000 98%,#000) bottom/100% 51% no-repeat}
.stub{border-radius:0 28px 28px 0;border-left:4px dashed rgba(38,7,0,.35);padding:40px 34px;display:flex;flex-direction:column;justify-content:space-between;align-items:center;
 -webkit-mask:radial-gradient(circle 26px at 0 0,#0000 98%,#000) top/100% 51% no-repeat,radial-gradient(circle 26px at 0 100%,#0000 98%,#000) bottom/100% 51% no-repeat}
.lab{font:700 20px/1 Jakarta;letter-spacing:.14em;opacity:.6}
.top{display:flex;justify-content:space-between}
.title{font-size:124px;margin:24px 0 30px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:26px 30px}
.val{font:600 31px/1.15 Jakarta;letter-spacing:-.02em;margin-top:8px}
.val.o{color:var(--naranja)}
.iso{width:150px;height:auto;color:var(--naranja)}
.bars{width:100%;display:flex;flex-direction:column;gap:9px}
.bars i{display:block;height:var(--t);background:var(--brasa);border-radius:2px}
.no{font:700 20px/1 Jakarta;letter-spacing:.14em;opacity:.6}
""", f"""<div class="sky"></div>{svg(logo,'logo')}<div class="bubble">Sacá tu entrada</div>
<div class="head ht" data-fit="head">Tu noche ya<br>tiene plan.</div>
<div class="tk">
 <div class="main">
  <div class="top"><span class="lab">ENTRADA GENERAL</span><span class="lab">ADMITE 1</span></div>
  <div class="title ht" data-fit="title">After office</div>
  <div class="grid">
   <div><div class="lab">CARRERA</div><div class="val">Data Analytics</div></div>
   <div><div class="lab">LINE UP</div><div class="val">SQL, Python, Power BI</div></div>
   <div><div class="lab">HORARIO</div><div class="val">Después del laburo</div></div>
   <div><div class="lab">CLOSING</div><div class="val o">Tu próximo trabajo</div></div>
  </div>
 </div>
 <div class="stub">{svg(iso,'iso')}<div class="bars"><i style="--t:4px"></i><i style="--t:7px"></i><i style="--t:10px"></i><i style="--t:14px"></i><i style="--t:18px"></i></div><span class="no">EN VIVO</span></div>
</div>""")

# ================= Campaign extensions =================
# Same 1:1 flyer, other courses (shows the system stretches)
A('X_ai_1x1', 1200, 1200, dict(base, ell='125% 46%', ktop=222, hl=64, htop=286, hfs=184, lutop=484,
   kick='Carrera de AI Automation', sets=['Prompts','n8n','Agentes'], closing='Tu tiempo de vuelta'))
A('X_ux_1x1', 1200, 1200, dict(base, ell='125% 46%', ktop=222, hl=64, htop=286, hfs=184, lutop=484,
   kick='Carrera de UX/UI Design', sets=['Research','Figma','Prototipos'], closing='Tu primer portfolio'))

# Shared sky: night above the horizon line, the sun (radial from the bottom, brandbook order) rising behind it.
SUN_CSS = """
body{background:var(--brasa);color:var(--cream)}
.logo{color:var(--cream)}
.sunclip{position:absolute;left:0;right:0;top:0;height:var(--hy);overflow:hidden}
.sun{position:absolute;left:50%;width:calc(var(--r)*2);height:calc(var(--r)*2);margin-left:calc(var(--r)*-1);border-radius:50%;
 top:calc(var(--hy) - var(--rise));background:radial-gradient(circle at 50% 100%,#F9F3EA 0%,#FDAB2E 38%,#FF632B 66%,#FE64A3 100%)}
.glow{position:absolute;left:0;right:0;top:0;height:var(--hy);background:radial-gradient(70% 60% at 50% 100%,rgba(255,99,43,var(--ga)) 0%,rgba(254,100,163,calc(var(--ga)*.45)) 45%,rgba(38,7,0,0) 100%)}
.hz{position:absolute;left:0;right:0;top:var(--hy);display:flex;flex-direction:column}
.hz i{display:block;height:var(--t);background:var(--cream);margin-bottom:var(--g)}
.auto{white-space:nowrap}
"""
FIT_JS = """<script>document.fonts.ready.then(()=>{document.querySelectorAll('[data-auto]').forEach(e=>{let s=+e.dataset.auto;e.style.fontSize=s+'px';
const w=+e.dataset.w;while(e.scrollWidth>w&&s>40){s-=2;e.style.fontSize=s+'px'}})})</script>"""

def stripes(gaps):
    return '<div class="hz">' + ''.join(f'<i style="--t:{t}px;--g:{g}px"></i>' for t,g in gaps) + '</div>'

# B2B: the DJ term, applied to the curriculum (LASCU register)
page('X_b2b_1x1', SUN_CSS + """
:root{--hy:820px;--r:260px;--rise:150px;--ga:.55}
.bubble{background:var(--naranja);color:var(--cream)} .bubble:after{border-top-color:var(--naranja)}
.kick{position:absolute;left:72px;top:226px;font:500 30px/1.2 Jakarta;font-feature-settings:"ss02";letter-spacing:-.02em;opacity:.75}
.head{position:absolute;left:64px;top:280px;font-size:212px}
.head .o{color:var(--naranja)}
.sub{position:absolute;left:72px;right:72px;top:1000px;font:600 34px/1.25 Jakarta;font-feature-settings:"ss02";letter-spacing:-.02em;color:var(--cream)}
.sub span{opacity:.7;font-weight:500}
""", f"""<div class="glow"></div><div class="sunclip"><div class="sun"></div></div>
{stripes([(3,22),(5,20),(8,18),(12,0)])}
{svg(logo,'logo')}<div class="bubble">Sacá tu lugar</div>
<div class="kick">Esta noche, back to back</div>
<div class="head ht">SQL <span class="o">b2b</span><br>Python</div>
<div class="sub">Dos herramientas, un mismo set.<br><span>Carrera de Data Analytics. En vivo, después del trabajo.</span></div>""")

# Carousel 4:5 (960×1200): each swipe raises the sun; the last slide completes the isotipo (sun over horizon lines)
W, H, HY, R = 960, 1200, 900, 200
slides = [
  dict(rise=40,  ga=.25, lab='Carrera de Data Analytics', act='After office', desc='Line up completo →', cover=True),
  dict(rise=130, ga=.35, lab='SET 01', act='SQL',      desc='Preguntale a una base de datos y que te conteste en segundos.'),
  dict(rise=220, ga=.45, lab='SET 02', act='Python',   desc='Automatizá lo que hoy hacés a mano en el Excel.'),
  dict(rise=310, ga=.55, lab='SET 03', act='Power BI', desc='Convertí números en un tablero que tu jefe entiende.'),
  dict(rise=400, ga=.7,  lab='CLOSING', act='Tu próximo laburo', desc='Clases en vivo, después del trabajo.', last=True),
]
for i, sl in enumerate(slides, 1):
    css = SUN_CSS + f"""
:root{{--hy:{HY}px;--r:{R}px;--rise:{sl['rise']}px;--ga:{sl['ga']}}}
.logo{{left:58px;top:72px;width:230px}}
.count{{position:absolute;right:58px;top:76px;font:700 19px/1 Jakarta;letter-spacing:.14em;opacity:.7}}
.bubble{{right:58px;top:58px;height:64px;padding:0 30px;border-radius:32px;font-size:26px;background:var(--naranja);color:var(--cream)}}
.bubble:after{{border-top-color:var(--naranja)}}
.lab{{position:absolute;left:58px;top:200px;font:700 22px/1 Jakarta;letter-spacing:.14em;opacity:.8}}
.lab.k{{font:500 28px/1 Jakarta;font-feature-settings:"ss02";letter-spacing:-.02em;opacity:.75}}
.act{{position:absolute;left:54px;top:244px;line-height:.8}}
.desc{{position:absolute;left:58px;width:780px;top:var(--dt);font:500 36px/1.28 Jakarta;font-feature-settings:"ss02";letter-spacing:-.02em}}
.swipe{{position:absolute;left:58px;right:58px;bottom:44px;display:flex;justify-content:space-between;font:600 20px/1 Jakarta;letter-spacing:.12em;opacity:.55}}
"""
    two = sl.get('last')
    act = 'Tu próximo<br>laburo' if two else sl['act']
    size = 150 if two else (190 if sl.get('cover') else 240)
    dt = 1036 if two else 244 + 0.8*size*1.06 + 34
    top_right = '<div class="bubble">Sacá tu lugar</div>' if two else f'<div class="count">{i}/5</div>'
    body = f"""<div class="glow"></div><div class="sunclip"><div class="sun"></div></div>
{stripes([(3,16),(5,15),(8,14),(12,13),(17,0)])}
{svg(logo,'logo')}{top_right}
<div class="lab{' k' if sl.get('cover') else ''}">{sl['lab']}</div>
<div class="act ht {'' if two else 'auto'}" data-auto="{size}" data-w="852" style="font-size:{size}px">{act}</div>
<div class="desc" style="--dt:{dt:.0f}px">{sl['desc']}</div>
<div class="swipe"><span>AFTER OFFICE</span><span>{'CODERHOUSE' if two else 'DESLIZÁ →'}</span></div>{FIT_JS}"""
    page(f'X_car_{i}', css, body, W, H)

print('built')
