from lib2 import *
import random, math
P={}

def route(w,h,seed=5):
    r=random.Random(seed); x,y=w*0.12,h*0.9; pts=[(x,y)]
    dirs=[(0,-1),(1,0),(0,-1),(1,-1),(1,0),(0,-1),(-1,0),(0,-1),(1,0),(1,-1),(0,-1),(1,0)]
    for dx,dy in dirs:
        L=r.uniform(14,34)
        x=min(max(x+dx*L,6),w-6); y=min(max(y+dy*L,6),h-6); pts.append((x,y))
    d='M'+' L'.join(f'{px:.1f} {py:.1f}' for px,py in pts)
    sx,sy=pts[0]; ex,ey=pts[-1]
    return (f'<svg aria-hidden="true" width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="overflow: visible"><path d="{d}" fill="none" stroke="{WHITE}" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"></path>'
            f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="4" fill="none" stroke="{WHITE}" stroke-width="1.6"></circle><circle cx="{ex:.1f}" cy="{ey:.1f}" r="4.5" fill="{RED}"></circle></svg>')

# ---------- 01 Marca (Altar spread) ----------
stats=''.join([stat('Hora','03:47'),stat('Distancia','2,4','km'),stat('Rosas','12'),stat('Pulso','128','lpm'),stat('Temp.','+4','°C'),stat('Entrega','00:22:08')])
M=f'''<div style="position: relative; width: 1600px; height: 1000px; background: {RED}; overflow: hidden; color: {INK}">
<p class="mf" style="position: absolute; left: 18px; top: 18px; width: 770px; font-size: 12.5px">{MANIFIESTO}</p>
<h2 class="hd" style="position: absolute; left: 812px; right: 18px; top: 30px; font-size: 74px; line-height: 1.04; white-space: pre-line">Abierto
todas las horas.
{{También}} esa.</h2>
<div style="position: absolute; left: 18px; top: 318px; width: 770px; height: 330px; overflow: hidden">
{night(770, 330, 4, 'ma')}
<div style="position: absolute; left: 22px; top: 22px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); column-gap: 34px; row-gap: 22px">{stats}</div>
<div style="position: absolute; right: 26px; top: 26px">{route(190, 200, 9)}</div>
<p class="mi" style="position: absolute; right: 22px; bottom: 18px; color: {WHITE}; font-size: 9px; text-align: right">Ruta Nº 000347<br>Madrid, 03:47 h</p>
</div>
<div style="position: absolute; left: 812px; right: 18px; top: 470px; display: flex; justify-content: center">{circled('PERDÓN', 28, INK, 600, 1.4, gap=3)}</div>
<h1 style="position: absolute; left: 14px; bottom: 26px">{heavy(148, INK)}</h1>
<div style="position: absolute; right: 70px; bottom: 10px">{script(236, INK)}</div>
{grain('red','gm')}
</div>'''
P['Main']=('PERDÓN® — Marca',1600,1000,M)

# ---------- 02 Campo (Altar poster + hang tags) ----------
def hangtag(x, y, w, h, bg, fg, inner, rot, string_len, fid):
    return (f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; transform: rotate({rot}deg); transform-origin: {w/2}px -{string_len}px">'
            f'<svg aria-hidden="true" width="80" height="{string_len+24}" style="position: absolute; left: {w/2-40}px; top: -{string_len}px; overflow: visible"><path d="M40 0 C 18 {string_len*0.5:.0f}, 22 {string_len*0.85:.0f}, 40 {string_len+16} C 58 {string_len*0.85:.0f}, 62 {string_len*0.5:.0f}, 40 0" fill="none" stroke="#E9E4DA" stroke-width="1.6"></path></svg>'
            f'<div style="position: absolute; inset: 0; background: {bg}; box-shadow: 0 30px 50px rgba(0,0,0,0.55), inset 0 0 0 1px rgba(0,0,0,0.06); clip-path: polygon(14% 0, 86% 0, 100% 7%, 100% 100%, 0 100%, 0 7%); color: {fg}">'
            f'<div style="position: absolute; left: {w/2-6}px; top: 14px; width: 12px; height: 12px; border-radius: 50%; background: #0A0A0A; box-shadow: inset 0 0 0 2px rgba(255,255,255,0.35)"></div>{inner}</div></div>')
red_inner=(f'<div style="position: absolute; left: {66-150}px; top: {196-40}px; width: 300px; height: 80px; display: flex; align-items: center; justify-content: center; transform: rotate(90deg)">{heavy(52, INK, False)}</div>'
           f'<div style="position: absolute; left: 0; right: 0; bottom: 16px; display: flex; flex-direction: column; align-items: center; gap: 8px">'
           f'<p class="mi" style="font-size: 8px; text-align: center; color: {INK}; width: 104px">Hecho para las 03:47. Entregado en mano.</p>'
           f'<p class="mi" style="font-size: 8px; color: {INK}">Rosas</p>{circled(["12","24","101"], 24, INK, 700, 1.2, gap=4)}</div>')
white_inner=(f'<div style="position: absolute; left: 14px; right: 14px; top: 44px; bottom: 14px; display: flex; flex-direction: column; justify-content: space-between">'
             f'<div style="display: flex; justify-content: center">{emblem(44, RED, 6)}</div>'
             f'<p class="mo" style="font-size: 9.5px; line-height: 1.5; color: {INK}">Nº 000347<br>03:47 H<br>ROSAS ROJAS ×12<br>TARJETA A MANO<br>ENTREGA EN MANO</p>'
             f'<p class="mo" style="font-size: 9.5px; line-height: 1.9; color: {INK}">PARA ________<br>DE&nbsp;&nbsp; ________</p>'
             f'<div style="display: flex; flex-direction: column; gap: 3px">{barcode(104, 26, INK, 7)}<p class="mo" style="font-size: 7.5px">8 437000 347 001</p></div></div>')
C=f'''<div style="position: relative; width: 1080px; height: 1350px; background: {RED}; overflow: hidden; color: {INK}">
<p class="mf" style="position: absolute; left: 18px; top: 18px; width: 1044px; font-size: 13px">{MANIFIESTO}</p>
<div style="position: absolute; left: 18px; top: 330px; width: 1044px; height: 560px; background: radial-gradient(120% 90% at 50% 30%, #1d1d1d 0%, #080808 70%); overflow: hidden">
{hangtag(360, 80, 132, 430, RED, INK, red_inner, 4, 80, 'ta')}
{hangtag(560, 120, 132, 400, '#F1EEE7', INK, white_inner, -5, 120, 'tb')}
<p class="mi" style="position: absolute; left: 18px; bottom: 16px; color: #8B8B8B; font-size: 9px">Etiqueta Nº 000347 — rosas rojas ×12</p>
<p class="mi" style="position: absolute; right: 18px; bottom: 16px; color: #8B8B8B; font-size: 9px">Floristería 24 h · Madrid</p>
</div>
<div style="position: absolute; right: 18px; top: 912px; display: flex; gap: 8px; align-items: center">{badge('MAD', 30, INK, 2)}</div>
<div style="position: absolute; left: 18px; top: 914px">{circled('PERDÓN', 26, INK, 600, 1.4, gap=3)}</div>
<h1 style="position: absolute; left: 12px; bottom: 24px">{heavy(196, INK)}</h1>
{grain('red','gc')}
</div>'''
P['Campo']=('PERDÓN® — Campo',1080,1350,C)

# ---------- 03 Ticket (Altar catalogue page in a sleeve) ----------
def line(a,b='',bold=False,fs=13):
    return f'<p class="mo" style="font-size: {fs}px; font-weight: {700 if bold else 500}; display: flex; justify-content: space-between; white-space: pre"><span>{a}</span><span>{b}</span></p>'
dash=f'<div style="border-top: 1.2px dashed {INK}; margin: 12px 0; opacity: 0.8"></div>'
zig=', '.join(f'{round(100-i*100/30,2)}% {100 if i%2==0 else 98.4}%' for i in range(31))
receipt=f'''<div style="width: 330px; transform: rotate(-1.2deg); filter: drop-shadow(0 14px 18px rgba(0,0,0,0.28))">
<div style="background: #FBFAF6; color: {INK}; padding: 26px 24px 40px; clip-path: polygon(0 0, 100% 0, {zig})">
<div style="display: flex; flex-direction: column; align-items: center; gap: 8px">{heavy(40, INK)}<p class="mo" style="font-size: 10px; text-align: center">FLORISTERÍA 24 H · MADRID<br>ABIERTO TODAS LAS HORAS</p></div>
{dash}{line('TICKET','Nº 000347')}{line('HORA','03:47')}{line('CAJA','01')}{dash}
{line('12  ROSAS ROJAS')}{line(' 1  TARJETA, A MANO')}{line(' 1  ENTREGA EN MANO')}{line(' 0  EXCUSAS')}{dash}
{line('TOTAL','1 PERDÓN®',True,18)}{dash}
<p class="mo" style="font-size: 11px; text-align: center">GRACIAS. QUE SALGA BIEN.</p>
<div style="display: flex; flex-direction: column; align-items: center; gap: 5px; margin-top: 14px">{barcode(220, 40, INK, 5)}<p class="mo" style="font-size: 9px">8 437000 347 001</p></div>
</div></div>'''
spec=('Ramo — PERDÓN® Nº 000347 (12 rosas rojas, tallo largo, sin espinas) / Tarjeta — escrita a mano '
      '(papel de algodón 300 g) / Lazo — rojo, sin nudo / Entrega — en mano (Madrid, 03:47 h) / Excusas — ninguna (no incluidas).')
T=f'''<div style="position: relative; width: 1080px; height: 1350px; background: #070707; overflow: hidden; color: {INK}">
<div style="position: absolute; left: 196px; top: 120px; width: 688px; height: 1060px; transform: rotate(-0.6deg)">
<div style="position: absolute; left: 14px; top: 16px; width: 660px; height: 1028px; background: #ECEAE4; box-shadow: 0 30px 60px rgba(0,0,0,0.7)">
<p style="position: absolute; left: 130px; right: 130px; top: 46px; font: 500 10.5px/1.3 'Inter Tight', sans-serif; text-align: center; color: {INK}">{spec}</p>
<div style="position: absolute; left: 165px; top: 140px; transform: scale(1.42); transform-origin: 165px 0">{receipt}</div>
<p style="position: absolute; left: 0; right: 0; bottom: 40px; text-align: center; font: 500 12px/1 'Inter Tight', sans-serif">347</p>
</div>
<div style="position: absolute; inset: 0; border: 1px solid rgba(255,255,255,0.22); background: linear-gradient(118deg, rgba(255,255,255,0) 18%, rgba(255,255,255,0.16) 24%, rgba(255,255,255,0) 31%, rgba(255,255,255,0) 58%, rgba(255,255,255,0.11) 63%, rgba(255,255,255,0) 70%), linear-gradient(180deg, rgba(255,255,255,0.06), rgba(255,255,255,0) 20%, rgba(0,0,0,0.04) 80%, rgba(255,255,255,0.05))"></div>
<svg aria-hidden="true" style="position: absolute; inset: 0; width: 100%; height: 100%; mix-blend-mode: screen; opacity: 0.55; pointer-events: none"><filter id="crinkle" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.004 0.011" numOctaves="3" seed="8" result="n"></feTurbulence><feSpecularLighting in="n" surfaceScale="9" specularConstant="0.9" specularExponent="28" lighting-color="#ffffff"><feDistantLight azimuth="235" elevation="38"></feDistantLight></feSpecularLighting><feComponentTransfer><feFuncA type="linear" slope="0.5"></feFuncA></feComponentTransfer></filter><rect width="100%" height="100%" filter="url(#crinkle)"></rect></svg>
<div style="position: absolute; left: -26px; top: 690px; width: 96px; height: 176px; transform: rotate(-7deg); background: #F7F6F2; border-radius: 6px; box-shadow: 0 6px 12px rgba(0,0,0,0.35); display: flex; align-items: center; justify-content: center; gap: 6px">
<div style="transform: rotate(90deg); display: flex; flex-direction: column; align-items: center; gap: 4px">{barcode(130, 34, INK, 12)}<p class="mo" style="font-size: 8px">00034712E</p></div>
<p style="position: absolute; bottom: 10px; left: 0; right: 0; text-align: center; font: 700 20px/1 'Inter Tight', sans-serif; letter-spacing: -0.03em">347R</p></div>
</div>
{grain('black','gt')}
</div>'''
P['Ticket']=('PERDÓN® — Ticket',1080,1350,T)

# ---------- 07 Excusas (Altar headline + circled letters) ----------
exc='Se me fue la hora. · No vi tu mensaje. · Me quedé sin batería. · No era para tanto. · Fue sin querer.'
E=f'''<div style="position: relative; width: 1080px; height: 1350px; background: {PAPER}; overflow: hidden; color: {INK}">
<div style="position: absolute; left: 18px; right: 18px; top: 18px; display: flex; justify-content: space-between">
<p class="mi">PERDÓN® — Floristería 24 h</p><p class="mi">Nº 000347</p><p class="mi">Madrid, ES</p></div>
<h1 class="hd" style="position: absolute; left: 0; right: 0; top: 250px; font-size: 112px; color: {RED}; white-space: pre-line">La hora
{{no}} define
el perdón.</h1>
<p class="mi" style="position: absolute; left: 160px; right: 160px; top: 604px; text-align: center; font-size: 12px; line-height: 1.6; text-decoration: line-through; text-decoration-color: {RED}; text-decoration-thickness: 1.5px">{exc}</p>
<div style="position: absolute; left: 0; right: 0; top: 720px; display: flex; justify-content: center; filter: url(#erough)">{emblem(150, INK, 7)}</div>
<svg aria-hidden="true" width="0" height="0" style="position: absolute"><filter id="erough"><feTurbulence type="fractalNoise" baseFrequency="0.6" numOctaves="2" seed="2"></feTurbulence><feDisplacementMap in="SourceGraphic" scale="4"></feDisplacementMap></filter></svg>
<div style="position: absolute; left: 12px; top: 1226px">{circled('PERDÓN', 176, RED, 500, 5, gap=0)}</div>
{grain('paper','ge')}
</div>'''
P['Excusas']=('PERDÓN® — Excusas',1080,1350,E)

# ---------- 08 Cien veces (Altar vertical) ----------
col=' '.join(['PERDÓN']*100)+' — LA 101, A LA CARA.'
V=f'''<div style="position: relative; width: 1080px; height: 1350px; background: #080808; overflow: hidden; color: {WHITE}">
<div style="position: absolute; left: 18px; top: 18px; width: 604px; height: 820px; overflow: hidden">{night(604, 820, 11, 'cv', 'Madrid de noche, luces en larga exposición')}</div>
<h2 style="position: absolute; left: 18px; top: 866px; font: 700 52px/0.92 'Inter Tight', sans-serif; letter-spacing: -0.035em; text-transform: uppercase; white-space: pre-line; color: {WHITE}">Cien veces
por escrito.
La 101,
a la cara.</h2>
<p class="mi" style="position: absolute; left: 18px; top: 1100px; color: #9A9A9A">Floristería 24 h · Madrid · Nº 000101</p>
<div style="position: absolute; left: 14px; bottom: 6px">{script(150, RED)}</div>
<div style="position: absolute; left: {741-657}px; top: {675-100}px; width: 1314px; height: 200px; transform: rotate(-90deg)">
<p class="mf" style="font-size: 21px; line-height: 1.1; color: {RED}">{col}</p></div>
<div style="position: absolute; left: {962-657}px; top: {675-105}px; width: 1314px; height: 210px; transform: rotate(-90deg); display: flex; align-items: center; justify-content: center">{heavy(246, WHITE, False)}</div>
{grain('black','gv')}
</div>'''
P['CienVeces']=('PERDÓN® — Cien veces',1080,1350,V)
