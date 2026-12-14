import re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
logo = (R/'extract/logo.svg').read_text()
iso  = (R/'extract/iso.svg').read_text()
def svg(s, cls): return s.replace('<svg ', f'<svg class="{cls}" ', 1)

BASE = """<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>
@font-face{font-family:Hightide;src:url(../fonts/BNHightide.otf)}
@font-face{font-family:Jakarta;src:url(../fonts/PlusJakartaSans.ttf);font-weight:200 800}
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
    (R/'src'/f'{name}.html').write_text(BASE % dict(W=W,H=H,CSS=css,BODY=body))

# ---------- A · LINE UP (night flyer) ----------
page('A_lineup', """
body{background:var(--brasa);color:var(--cream)}
.sky{position:absolute;inset:0;background:radial-gradient(118% 50% at 50% 100%,#F9F3EA 0%,#FDAB2E 22%,#FF632B 44%,#FE64A3 66%,rgba(254,100,163,.35) 82%,rgba(38,7,0,0) 100%)}
.logo{color:var(--cream)} .bubble{background:var(--naranja);color:var(--cream)} .bubble:after{border-top-color:var(--naranja)}
.kick{position:absolute;left:72px;top:222px;font:500 30px/1.2 Jakarta;letter-spacing:-.02em;opacity:.75}
.head{position:absolute;left:64px;top:286px;font-size:184px}
.lu{position:absolute;left:72px;right:72px;top:484px}
.row{display:grid;grid-template-columns:170px 1fr;align-items:end;padding:22px 0 20px}
.lab{font:700 22px/1 Jakarta;letter-spacing:.14em;padding-bottom:6px;opacity:.8}
.act{font-size:100px}
.rule{height:var(--t);background:currentColor;opacity:.9}
.close{color:var(--brasa)} .close .lab{opacity:.85}
.foot{position:absolute;left:72px;right:72px;bottom:56px;display:flex;justify-content:space-between;font:600 26px/1 Jakarta;color:var(--brasa);letter-spacing:-.01em}
""", f"""<div class="sky"></div>{svg(logo,'logo')}<div class="bubble">Sacá tu lugar</div>
<div class="kick">Carrera de Data Analytics</div>
<div class="head ht" data-fit="head">After office</div>
<div class="lu">
 <div class="rule" style="--t:2px"></div>
 <div class="row"><span class="lab">SET 01</span><span class="act ht">SQL</span></div>
 <div class="rule" style="--t:3px"></div>
 <div class="row"><span class="lab">SET 02</span><span class="act ht">Python</span></div>
 <div class="rule" style="--t:5px"></div>
 <div class="row"><span class="lab">SET 03</span><span class="act ht">Power BI</span></div>
 <div class="rule" style="--t:7px;color:var(--brasa)"></div>
 <div class="row close"><span class="lab">CLOSING</span><span class="act ht" data-fit="closing">Tu próximo laburo</span></div>
</div>
<div class="foot"><span>En vivo y online</span><span>Después del trabajo</span></div>""")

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
