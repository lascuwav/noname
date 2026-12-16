from lib import *
P={}
def corner_row(items, color, top=None, bottom=None, pad=48):
    pos = f'top: {top}px' if top is not None else f'bottom: {bottom}px'
    cells=''.join(f'<p class="mi" style="color: {color}; white-space: pre-line; text-align: {al}">{t}</p>' for t,al in items)
    return f'<div style="position: absolute; left: {pad}px; right: {pad}px; {pos}; display: flex; justify-content: space-between; align-items: flex-end">{cells}</div>'

# A — Marca (landscape)
A=f'''<div style="position: relative; width: 1600px; height: 900px; background: {PAPER}; overflow: hidden; color: {INK}">
<div style="position: absolute; left: 48px; right: 48px; top: 44px; display: flex; justify-content: space-between; align-items: flex-start">
<div style="display: flex; flex-direction: column; gap: 10px">{wordmark(30, RED)}<p class="mi" style="color: {INK}">Floristería 24 h</p></div>
{emblem(62, RED)}
<div style="width: 62px; height: 62px; box-sizing: border-box; border: 2px solid {RED}; border-radius: 50%; display: flex; align-items: center; justify-content: center"><p style="margin: 0; font-family: Archivo, sans-serif; font-variation-settings: 'wdth' 125; font-weight: 900; font-size: 17px; letter-spacing: -0.02em; color: {RED}">24 H</p></div>
<p class="mi" style="white-space: pre-line">Floristería de guardia
Madrid, España</p>
<p class="mo" style="white-space: pre-line">40°25′01″N
3°42′13″O</p>
<div style="position: relative"><p class="mo" style="white-space: pre-line">Nº 000.347
03:47 h CET</p>{pen_loop(3,-11)}<div style="position: absolute; left: 30px; top: 50px">{pen_text("esta noche.", 28, -7)}</div></div>
<div style="display: flex; flex-direction: column; gap: 4px">{barcode(132, 34, INK)}<p class="mo" style="font-size: 10px">8 437000 347 001</p></div>
</div>
<div style="position: absolute; left: 48px; right: 48px; top: 150px; height: 1.5px; background: {RED}"></div>
<p class="mi" style="position: absolute; left: 1060px; top: 196px; width: 380px; font-size: 16px; line-height: 1.35; color: {RED}">Un perdón no caduca a las diez de la noche. Abrimos todas las horas para que llegue cuando hace falta: escrito, con flores y en mano. Cada uno sale numerado, con su hora y su sello.</p>
<p class="mo" style="position: absolute; left: 48px; top: 196px; color: {RED}; white-space: pre-line">Servicio
(01)  Rosas rojas
(02)  Tarjeta escrita a mano
(03)  Entrega en mano</p>
<h1 style="position: absolute; left: 38px; bottom: 96px; margin: 0; filter: url(#arough)">{wordmark(266, RED)}</h1>
{rough_filter("arough", 3, 0.6)}
{corner_dots(INK)}
{corner_row([("Perdón registrado.","left"),("Floristería 24 h","left"),("Madrid","left"),("Abierto todas las horas","right")], INK, bottom=44)}
{grain("paper","a")}
</div>'''
P['Main']=('PERDÓN® — Marca',1600,900,A)

# B — Campo (red, small object in the middle)
B=f'''<div style="position: relative; width: 900px; height: 1200px; background: {RED}; overflow: hidden; color: #fff">
<div style="position: absolute; left: 40px; right: 40px; top: 40px; display: flex; justify-content: space-between; align-items: flex-start">
{wordmark(30, '#FFFFFF')}
<p class="mi" style="color: #fff; text-align: right; white-space: pre-line">Floristería 24 h
Madrid</p></div>
<div style="position: absolute; left: 300px; top: 470px; width: 300px; height: 190px; transform: rotate(-3deg); background: #F7F5F0; box-shadow: 0 1px 0 rgba(0,0,0,0.12), 0 18px 30px rgba(60,0,0,0.28); box-sizing: border-box; padding: 18px 20px 16px 44px; display: flex; flex-direction: column; justify-content: space-between; color: {INK}">
<div style="position: absolute; left: 14px; top: 84px; width: 12px; height: 12px; border-radius: 50%; background: {RED}; box-shadow: inset 0 1px 2px rgba(0,0,0,0.4)"></div>
<div style="display: flex; justify-content: space-between; align-items: flex-start">{wordmark(17, RED)}<p class="mo" style="font-size: 10px">Nº 000347</p></div>
<div style="display: flex; flex-direction: column; gap: 8px">
<p class="mo" style="font-size: 11px; display: flex; gap: 10px"><span style="width: 36px">PARA</span><span style="flex: 1; border-bottom: 1px solid {INK}; position: relative; height: 13px"><span style="position: absolute; left: 14px; bottom: -2px">{pen_text("Marta", 26, -4)}</span></span></p>
<p class="mo" style="font-size: 11px; display: flex; gap: 10px"><span style="width: 36px">DE</span><span style="flex: 1; border-bottom: 1px solid {INK}; position: relative; height: 13px"><span style="position: absolute; left: 20px; bottom: -2px">{pen_text("Dani. Lo siento.", 22, -3)}</span></span></p></div>
<div style="display: flex; justify-content: space-between; align-items: flex-end"><p class="mo" style="font-size: 10px; white-space: pre-line">03:47 h
Rosas rojas ×12</p>{emblem(30, RED, 6)}</div>
</div>
<p class="mi" style="position: absolute; left: 0; right: 0; top: 700px; text-align: center; color: #fff">Perdón registrado.</p>
{corner_row([("Abierto 24 h.\nLos perdones no tienen horario.","left"),("40°25′N 3°42′O\nNº 000347","right")], '#FFFFFF', bottom=40, pad=40)}
{corner_dots("#FFFFFF")}
{grain("red","b")}
</div>'''
P['Campo']=('PERDÓN® — Campo',900,1200,B)

# C — Ticket (black, receipt)
zig=' '.join(f'{x}% {100 if i%2==0 else 98.6}%' for i,x in enumerate([round(100-i*100/38,2) for i in range(39)]))
def line(a,b='',bold=False):
    w='700' if bold else '500'
    return f'<p class="mo" style="font-size: 15px; font-weight: {w}; display: flex; justify-content: space-between; white-space: pre"><span>{a}</span><span>{b}</span></p>'
dash=f'<div style="border-top: 1.5px dashed {INK}; margin: 16px 0; opacity: 0.8"></div>'
C=f'''<div style="position: relative; width: 900px; height: 1200px; background: #0E0E0E; overflow: hidden; color: #fff">
<div style="position: absolute; left: 40px; right: 40px; top: 40px; display: flex; justify-content: space-between; align-items: flex-start">
{wordmark(30, '#FFFFFF')}
<p class="mi" style="color: #fff; text-align: right; white-space: pre-line">Cada perdón
sale con su ticket.</p></div>
<div style="position: absolute; left: 225px; top: 250px; width: 450px; transform: rotate(1.6deg); filter: drop-shadow(0 30px 40px rgba(0,0,0,0.6))">
<div style="background: #F3F1EA; color: {INK}; padding: 40px 36px 64px; clip-path: polygon(0 0, 100% 0, {zig}); position: relative">
<div style="display: flex; flex-direction: column; align-items: center; gap: 10px">{wordmark(48, INK)}
<p class="mo" style="font-size: 12px; text-align: center; white-space: pre-line">FLORISTERÍA 24 H · MADRID
ABIERTO TODAS LAS HORAS</p></div>
{dash}
{line('TICKET','Nº 000347')}{line('HORA','03:47')}{line('CAJA','01')}
{dash}
{line('12  ROSAS ROJAS','')}{line(' 1  TARJETA, A MANO','')}{line(' 1  ENTREGA EN MANO','')}<p class="mo" style="font-size: 15px; font-weight: 500; display: flex; justify-content: space-between; align-items: center; white-space: pre"><span style="position: relative"> 0  EXCUSAS{pen_loop(5,-9)}</span><span>{pen_text("ni una.", 26, -8)}</span></p>
{dash}
<p class="mo" style="font-size: 23px; font-weight: 700; display: flex; justify-content: space-between"><span>TOTAL</span><span>1 PERDÓN®</span></p>
{dash}
<p class="mo" style="font-size: 14px; text-align: center; white-space: pre-line">GRACIAS.
QUE SALGA BIEN.</p>
<div style="display: flex; flex-direction: column; align-items: center; gap: 6px; margin-top: 18px">{barcode(280, 54, INK, 5)}<p class="mo" style="font-size: 10px">8 437000 347 001</p></div>
<div style="position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,0) 0%, rgba(0,0,0,0.05) 38%, rgba(255,255,255,0.25) 39%, rgba(0,0,0,0) 46%, rgba(0,0,0,0.06) 100%); pointer-events: none"></div>
</div>
<div style="position: absolute; left: 236px; top: 392px; width: 168px; height: 168px; transform: rotate(-14deg); mix-blend-mode: multiply; opacity: 0.88; filter: url(#crough)">
{ring_text(168, RED, 'REGISTRADO · 03:47 H · Nº 000347 · MADRID · ', 12)}
<div style="position: absolute; left: 34px; top: 34px">{emblem(100, RED, 5)}</div></div>
</div>
<svg aria-hidden="true" width="0" height="0" style="position: absolute"><filter id="crough"><feTurbulence type="fractalNoise" baseFrequency="0.7" numOctaves="2" seed="4"></feTurbulence><feDisplacementMap in="SourceGraphic" scale="3"></feDisplacementMap></filter></svg>
{corner_row([("Floristería 24 h","left"),("Nº 000347","left"),("Madrid","right")], '#BDBDBD', bottom=40, pad=40)}
{corner_dots("#8A8A8A")}
{grain("black","c")}
</div>'''
P['Ticket']=('PERDÓN® — Ticket',900,1200,C)

# D — Sello (paper, laurels)
D=f'''<div style="position: relative; width: 900px; height: 1200px; background: {PAPER}; overflow: hidden; color: {INK}">
<div style="position: absolute; left: 40px; right: 40px; top: 40px; display: flex; justify-content: space-between; align-items: flex-start">
{wordmark(30, RED)}
<p class="mi" style="text-align: right; white-space: pre-line">Floristería 24 h
Madrid, España</p></div>
<div style="position: absolute; left: 0; right: 0; top: 330px; display: flex; justify-content: center; align-items: center; gap: 6px">
{laurel(330, RED)}
<div style="position: relative; width: 300px; height: 300px">{ring_text(300, RED, 'PERDÓN REGISTRADO · FLORISTERÍA DE GUARDIA · MADRID · ABIERTO 24 H · ', 14)}
<div style="position: absolute; left: 60px; top: 60px">{emblem(180, RED, 4.2)}</div></div>
{laurel(330, RED, True)}</div>
<div style="position: absolute; left: 0; right: 0; top: 720px; display: flex; flex-direction: column; align-items: center; gap: 14px; text-align: center">
<p class="mi" style="color: {RED}; font-weight: 600; letter-spacing: 0.14em; text-transform: uppercase; font-size: 12px">Selección oficial</p>
<h1 style="margin: 0; font-family: Archivo, sans-serif; font-variation-settings: 'wdth' 125; font-weight: 800; font-size: 34px; line-height: 1; letter-spacing: -0.02em; white-space: pre-line">Mejor perdón
de madrugada</h1>
<p class="mi">Madrid, 03:47 h</p>
<div style="margin-top: 18px">{pen_text("aceptado.", 52, -7)}</div></div>
{corner_row([("Nº 000347","left"),("Perdón registrado.","right")], INK, bottom=40, pad=40)}
{corner_dots(INK)}
{grain("paper","d")}
</div>'''
P['Sello']=('PERDÓN® — Sello',900,1200,D)

# E — Etiquetas (red, sticker sheet)
sh='box-shadow: 0 1px 0 rgba(0,0,0,0.12), 0 8px 16px rgba(70,0,0,0.25)'
def st(x,y,w,h,inner,extra='',rot=0):
    return f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; transform: rotate({rot}deg); box-sizing: border-box; {sh}; display: flex; flex-direction: column; align-items: center; justify-content: center; {extra}">{inner}</div>'
AR="font-family: Archivo, sans-serif; font-variation-settings: 'wdth' 125; font-weight: 900; letter-spacing: -0.02em; line-height: 0.9; margin: 0"
E=f'''<div style="position: relative; width: 900px; height: 1200px; background: {RED}; overflow: hidden; color: {INK}">
<div style="position: absolute; left: 40px; right: 40px; top: 40px; display: flex; justify-content: space-between; align-items: flex-start">
{wordmark(30, '#FFFFFF')}
<p class="mi" style="color: #fff; text-align: right; white-space: pre-line">Todo perdón
lleva su etiqueta.</p></div>
<div style="position: absolute; left: 70px; top: 170px; width: 760px; height: 860px">
{st(0,10,430,160, wordmark(70, RED), f'background: #F7F5F0; border-radius: 6px', -2)}
{st(480,0,210,210, emblem(150, RED, 5), 'background: #F7F5F0; border-radius: 50%', 0)}
{st(0,226,350,104, f'<p style="{AR}; font-size: 40px; color: {INK}">FRÁGIL</p><p class="mi" style="margin-top: 8px">Contiene un perdón.</p><div style="position: absolute; right: 2px; top: 24px">{pen_text("mucho.", 23, -12)}</div>', 'background: #F7F5F0; border-radius: 10px', 1.5)}
{st(350,262,370,74, f'<p style="{AR}; font-size: 26px; color: #fff">ENTREGAR EN MANO</p>', f'background: {INK}; border-radius: 37px', -3)}
{st(0,376,170,170, f'<p style="{AR}; font-size: 44px; color: {RED}">24 H</p>', f'background: #F7F5F0; border-radius: 50%; border: 5px solid {RED}', 0)}
{st(200,402,180,96, f'<p class="mi" style="font-weight: 600; letter-spacing: 0.18em">MADRID</p>', 'background: #F7F5F0; border-radius: 50%', -6)}
{st(420,372,300,140, f'<div style="display: flex; flex-direction: column; gap: 8px; align-items: flex-start; width: 100%; padding: 0 22px; box-sizing: border-box"><p class="mo" style="white-space: pre-line; font-size: 12px">Nº 000348 · 04:12 h\nRosas rojas ×12</p>{barcode(250, 34, INK, 9)}</div>', 'background: #F7F5F0; border-radius: 4px', 2)}
{st(20,590,360,160, f'<p style="{AR}; font-size: 46px; color: #fff">LO SIENTO.</p><p class="mi" style="color: #fff; margin-top: 10px">(De verdad.)</p>', f'background: {INK}; border-radius: 4px', -1.5)}
{st(420,560,300,130, f'<p style="{AR}; font-size: 40px; color: {RED}">URGENTE</p><p class="mo" style="margin-top: 8px">Salida 03:47 h</p>', f'background: #F7F5F0; border: 3px solid {RED}; border-radius: 4px', 3)}
{st(410,730,330,96, f'<p class="mi" style="font-weight: 600; white-space: pre-line; text-align: center">Perdón registrado.\nNo se aceptan devoluciones.</p>', 'background: #F7F5F0; border-radius: 48px', -2)}
</div>
{corner_row([("Floristería 24 h · Madrid","left"),("Nº 000348","right")], '#FFFFFF', bottom=40, pad=40)}
{corner_dots("#FFFFFF")}
{grain("red","e")}
</div>'''
P['Etiquetas']=('PERDÓN® — Etiquetas',900,1200,E)

# F — 24 h (landscape, timeline)
L,Wd,Y=48,1504,660
ticks=[]
for q in range(24*4+1):
    x=L+q/96*Wd; major=q%4==0
    ticks.append(f'<div style="position: absolute; left: {x-0.75:.1f}px; top: {Y}px; width: 1.5px; height: {18 if major else 7}px; background: {INK}; opacity: {1 if major else 0.55}"></div>')
    if major:
        ticks.append(f'<p class="mo" style="position: absolute; left: {x-12:.1f}px; top: {Y+26}px; width: 24px; text-align: center; font-size: 11px">{q//4:02d}</p>')
marks=[('00:12','000339',90),('01:58','000343',160),('07:05','000351',90),('11:30','000356',200),('15:40','000360',120),('19:22','000366',170),('22:58','000372',90)]
mk=[]
for t,n,hgt in marks:
    hh,mm=map(int,t.split(':')); x=L+(hh+mm/60)/24*Wd
    mk.append(f'<div style="position: absolute; left: {x-0.5:.1f}px; top: {Y-hgt}px; width: 1px; height: {hgt}px; background: {INK}; opacity: 0.5"></div>'
              f'<p class="mo" style="position: absolute; left: {x+6:.1f}px; top: {Y-hgt-2}px; font-size: 10px; white-space: pre-line; opacity: 0.75">{t}\nNº {n}</p>')
x=L+(3+47/60)/24*Wd
mk.append(f'<div style="position: absolute; left: {x-1:.1f}px; top: {Y-340}px; width: 2px; height: 340px; background: {RED}"></div>'
          f'<div style="position: absolute; left: {x-6:.1f}px; top: {Y-6}px; width: 12px; height: 12px; border-radius: 50%; background: {RED}"></div>'
          f'<p class="mo" style="position: absolute; left: {x+10:.1f}px; top: {Y-344}px; font-size: 13px; color: {RED}; white-space: pre-line"><b>03:47</b>\nNº 000347\nRosas rojas ×12\nEntregado en mano</p>')
F=f'''<div style="position: relative; width: 1600px; height: 900px; background: {PAPER}; overflow: hidden; color: {INK}">
<h1 style="position: absolute; left: 44px; top: 40px; margin: 0; font-family: Archivo, sans-serif; font-variation-settings: 'wdth' 125; font-weight: 900; font-size: 96px; line-height: 0.88; letter-spacing: -0.035em; white-space: pre-line">Abierto
24 h.</h1>
<div style="position: absolute; right: 48px; top: 44px; display: flex; align-items: flex-start; gap: 18px">{emblem(46, RED)}{wordmark(34, RED)}</div>
<p class="mi" style="position: absolute; right: 48px; top: 112px; text-align: right; white-space: pre-line">Floristería 24 h
Madrid, España</p>
<div style="position: absolute; left: {L}px; top: {Y}px; width: {Wd}px; height: 1.5px; background: {INK}"></div>
{''.join(ticks)}{''.join(mk)}
<p class="mo" style="position: absolute; left: {L}px; top: {Y+70}px; font-size: 11px; opacity: 0.75">Registro de perdones · Madrid · horas CET</p>
<div style="position: absolute; left: 372px; top: 150px">{pen_text("también esa.", 46, -6)}</div>
{pen_arrow(420, 214, 300, 300, -40)}
{corner_dots(INK)}
{corner_row([("Perdón registrado.","left"),("Los perdones no tienen horario.","right")], INK, bottom=44)}
{grain("paper","f")}
</div>'''
P['Horas']=('PERDÓN® — 24 h',1600,900,F)

excuses=['SE ME FUE LA HORA.','NO VI TU MENSAJE.','ME QUEDÉ SIN BATERÍA.','NO ERA PARA TANTO.','FUE SIN QUERER.']
ex=''.join(f'<p style="position: relative; display: inline-block; margin: 0; font: 700 54px/1.04 \'Inter Tight\', sans-serif; letter-spacing: -0.025em; color: {INK}">{t}{scribble(RED, seed=i*7+3)}</p>' for i,t in enumerate(excuses))
G=f'''<div style="position: relative; width: 900px; height: 1200px; background: {PAPER}; overflow: hidden; color: {INK}">
<div style="position: absolute; left: 48px; right: 48px; top: 48px; display: flex; justify-content: space-between; align-items: flex-start">
{wordmark(30, RED)}
<p class="mi" style="text-align: right; white-space: pre-line">Floristería 24 h
Madrid, España</p></div>
<div style="position: absolute; left: 0; right: 0; top: 230px; display: flex; flex-direction: column; align-items: center; gap: 6px; text-align: center">{ex}</div>
<div style="position: absolute; left: 0; right: 0; top: 720px; display: flex; flex-direction: column; align-items: center; gap: 22px">
<h1 style="margin: 0">{wordmark(124, RED)}</h1>
<p class="mi" style="font-size: 15px">Sin excusas. Con flores.</p></div>
<div style="position: absolute; left: 560px; top: 372px; transform: rotate(7deg); background: {RED}; color: #fff; padding: 12px 16px 11px; box-shadow: 0 1px 0 rgba(0,0,0,0.15), 0 10px 18px rgba(0,0,0,0.18); display: flex; flex-direction: column; gap: 6px">
<p style="margin: 0; font-family: Archivo, sans-serif; font-variation-settings: \'wdth\' 125; font-weight: 900; font-size: 24px; line-height: 0.9; letter-spacing: -0.02em">ABIERTO 24 H</p>
<p class="mo" style="font-size: 10px; color: #fff">FLORISTERÍA · MADRID · Nº 000347</p></div>
{corner_dots(INK)}
{corner_row([("Perdón registrado.","left"),("Abierto todas las horas. También esa.","right")], INK, bottom=48)}
{grain("paper","g")}
</div>'''
P['Excusas']=('PERDÓN® — Excusas',900,1200,G)

cells=''.join(f'<span class="wm" style="font-size: 34px; color: {INK}">PERDÓN</span>' for _ in range(100))
H=f'''<div style="position: relative; width: 900px; height: 1200px; background: {RED}; overflow: hidden; color: #fff">
<div style="position: absolute; left: 40px; right: 40px; top: 40px; display: flex; justify-content: space-between">
<p class="mi" style="color: #fff">Cien veces por escrito.</p><p class="mo" style="color: #fff">Nº 000101</p></div>
<div style="position: absolute; left: 40px; right: 40px; top: 92px; bottom: 92px; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-template-rows: repeat(25, minmax(0, 1fr)); align-items: center; justify-items: start; filter: url(#hrough)">{cells}</div>
{rough_filter("hrough", 2.4, 0.8)}
<div style="position: absolute; left: 230px; top: 470px; width: 440px; transform: rotate(-4deg); background: #F7F5F0; color: {INK}; box-sizing: border-box; padding: 22px 26px 22px; box-shadow: 0 1px 0 rgba(0,0,0,0.15), 0 22px 40px rgba(50,0,0,0.45); display: flex; flex-direction: column; gap: 14px">
<div style="display: flex; justify-content: space-between; align-items: center">{wordmark(20, RED)}<p class="mo" style="font-size: 11px">Nº 101</p></div>
<p style="margin: 0; font-family: Archivo, sans-serif; font-variation-settings: \'wdth\' 125; font-weight: 900; font-size: 58px; line-height: 0.88; letter-spacing: -0.035em; color: {RED}">A LA<br>CARA.</p>
<div style="display: flex; justify-content: space-between; align-items: flex-end"><p class="mi" style="white-space: pre-line">La 101, en persona.
Con rosas y sin excusas.</p>{emblem(40, RED, 6)}</div></div>
{corner_row([("Floristería 24 h · Madrid","left"),("La 101, a la cara.","right")], "#FFFFFF", bottom=40, pad=40)}
{grain("red","h")}
</div>'''
P['CienVeces']=('PERDÓN® — Cien veces',900,1200,H)
