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
def A(name, W, H, f):
    css = """
body{background:var(--brasa);color:var(--cream)}
.sky{position:absolute;inset:0;background:radial-gradient(%(ell)s at 50%% 100%%,#F9F3EA 0%%,#FDAB2E 24%%,#FF632B 44%%,#FE64A3 60%%,rgba(254,100,163,.22) 65%%,rgba(38,7,0,0) 70%%)}
.logo{color:var(--cream);left:%(m)spx;top:%(top)spx;width:%(logo)spx}
.bubble{background:var(--naranja);color:var(--cream);right:%(m)spx;top:%(btop)spx;height:%(bh)spx;border-radius:%(bh2)spx;padding:0 %(bpad)spx;font-size:%(bfs)spx}
.bubble:after{border-top-color:var(--naranja)}
.kick{position:absolute;left:%(m)spx;top:%(ktop)spx;font:500 %(kfs)spx/1.2 Jakarta;font-feature-settings:"ss02";letter-spacing:-.02em;opacity:.75}
.head{position:absolute;left:%(hl)spx;top:%(htop)spx;font-size:%(hfs)spx}
.lu{position:absolute;left:%(m)spx;right:%(m)spx;top:%(lutop)spx}
.row{display:grid;grid-template-columns:%(lcol)spx 1fr;align-items:end;padding:%(rpad)spx 0 %(rpadb)spx}
.lab{font:700 %(lfs)spx/1 Jakarta;letter-spacing:.14em;padding-bottom:%(lpb)spx;opacity:.8}
.act{font-size:%(afs)spx}
.rule{height:var(--t);background:currentColor;opacity:.9}
.close{color:var(--brasa)} .close .lab{opacity:.85}
.foot{position:absolute;left:%(m)spx;right:%(m)spx;bottom:%(fb)spx;display:flex;justify-content:space-between;font:600 %(ffs)spx/1 Jakarta;font-feature-settings:"ss02";color:var(--brasa);letter-spacing:-.01em}
""" % f
    head = 'After<br>office' if f.get('stack') else 'After office'
    foot = '' if f.get('nofoot') else '<div class="foot"><span>En vivo y online</span><span>Después del trabajo</span></div>'
    body = f"""<div class="sky"></div>{svg(logo,'logo')}<div class="bubble">Sacá tu lugar</div>
<div class="kick">{f['kick']}</div>
<div class="head ht" data-fit="head">{head}</div>
<div class="lu">
 <div class="rule" style="--t:2px"></div>
 <div class="row"><span class="lab">SET 01</span><span class="act ht">SQL</span></div>
 <div class="rule" style="--t:3px"></div>
 <div class="row"><span class="lab">SET 02</span><span class="act ht">Python</span></div>
 <div class="rule" style="--t:5px"></div>
 <div class="row"><span class="lab">SET 03</span><span class="act ht">Power BI</span></div>
 <div class="rule" style="--t:7px;color:var(--brasa)"></div>
 <div class="row close"><span class="lab">CLOSING</span><span class="act ht" data-fit="closing">Tu próximo laburo</span></div>
</div>{foot}"""
    page(name, css, body, W, H)

base = dict(m=72, top=84, logo=300, btop=70, bh=76, bh2=38, bpad=38, bfs=32, kfs=30, lfs=22, lpb=6, afs=100,
            rpad=22, rpadb=20, lcol=170, ffs=26, fb=56, kick='Carrera de Data Analytics')
A('A_1x1', 1200, 1200, dict(base, ell='125% 46%', ktop=222, hl=64, htop=286, hfs=184, lutop=484))
A('A_4x5', 960, 1200, dict(base, m=58, top=76, logo=250, btop=62, bh=66, bh2=33, bpad=30, bfs=27, kfs=26, lfs=19, afs=100, lcol=140,
            ffs=23, fb=52, ell='140% 49%', ktop=214, hl=52, htop=262, hfs=146, lutop=440, rpad=26, rpadb=24))
# 9:16 · built to the strictest Reels safe zone (top 14%, bottom 35%, sides 6%): every message sits in y 270–1248; the bottom is pure sunrise
A('A_9x16', 1080, 1920, dict(base, m=66, top=272, logo=300, btop=258, bh=78, bh2=39, bpad=36, bfs=33, kfs=32, lfs=24, lpb=7, afs=100,
            lcol=160, rpad=22, rpadb=20, ell='160% 79%', ktop=398, hl=60, htop=448, hfs=164, lutop=612, nofoot=True,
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
print('built')
