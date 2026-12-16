import math, random
from lib import emblem, barcode, ROSE
from night import night
RED='#D0241B'; INK='#0B0B0B'; PAPER='#ECEAE5'; WHITE='#F4F2ED'
FONTS2='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Climate+Crisis&amp;family=Mr+Dafoe&amp;family=Inter+Tight:wght@500;600;700&amp;family=JetBrains+Mono:wght@500;700&amp;display=block">'
CSS2='''body{margin:0}
.hv{font-family:'Climate Crisis',sans-serif;font-weight:400;line-height:0.78;letter-spacing:-0.01em;white-space:nowrap;display:inline-block}
.sc{font-family:'Mr Dafoe',cursive;font-weight:400;line-height:0.9;white-space:nowrap;display:inline-block}
.mf{font:600 12px/1.13 'Inter Tight',sans-serif;text-transform:uppercase;text-align:justify;text-align-last:left;letter-spacing:-0.005em;margin:0}
.hd{font:700 72px/0.96 'Inter Tight',sans-serif;text-transform:uppercase;letter-spacing:-0.035em;text-align:center;margin:0}
.mi{font:600 11px/1.25 'Inter Tight',sans-serif;text-transform:uppercase;letter-spacing:0.01em;margin:0}
.mo{font:500 12px/1.4 'JetBrains Mono',monospace;margin:0}
h1,h2,p{margin:0}'''

MANIFIESTO=('PERDÓN® EXISTE DONDE LA NOCHE SE ALARGA Y LAS PALABRAS NO LLEGAN. NACIÓ EN MADRID, ENTRE UNA DISCUSIÓN Y UN SILENCIO, '
 'PARA LAS HORAS EN LAS QUE TODO ESTÁ CERRADO MENOS NOSOTROS. CADA RAMO SE PREPARA COMO UNA HERRAMIENTA: DOCE ROSAS ROJAS, '
 'UNA TARJETA ESCRITA A MANO, UNA ENTREGA EN MANO. NADA SOBRA. NADA DECORA. EL PERDÓN NO SE EXPLICA; SE ENTREGA. CADA PEDIDO '
 'QUEDA REGISTRADO CON SU NÚMERO, SU HORA Y SU SELLO, PORQUE UN PERDÓN QUE NO SE DICE A TIEMPO SE OLVIDA, Y UNO QUE SE DICE A LAS '
 '03:47 SE RECUERDA. ABRIMOS LAS VEINTICUATRO HORAS, LOS TRESCIENTOS SESENTA Y CINCO DÍAS. NO JUZGAMOS. NO PREGUNTAMOS. ATENDEMOS. '
 'LA EXCUSA CADUCA; EL PERDÓN FLORECE.')

def heavy(size, color, reg=True, text='perdón'):
    r=f'<sup style="font: 600 {size*0.16:.0f}px/1 \'Inter Tight\', sans-serif; vertical-align: top; position: relative; top: {size*0.02:.0f}px; margin-left: {size*0.04:.0f}px">®</sup>' if reg else ''
    return f'<span class="hv" style="font-size: {size}px; color: {color}">{text}{r}</span>'

def script(size, color, text='perdón', extra=''):
    return f'<span class="sc" style="font-size: {size}px; color: {color}; {extra}">{text}</span>'

def circled(text, d, color, fw=600, sw=1.5, fill='none', gap=2):
    items=text if isinstance(text,list) else list(text)
    cells=''.join(f'<span style="width: {d}px; height: {d}px; box-sizing: border-box; border: {sw}px solid {color}; border-radius: 50%; display: inline-flex; align-items: center; justify-content: center; font: {fw} {d*(0.5 if len(ch)==1 else 0.34):.1f}px/1 \'Inter Tight\', sans-serif; letter-spacing: -0.03em; color: {color}; flex: none">{ch}</span>' for ch in items)
    return f'<span style="display: inline-flex; gap: {gap}px">{cells}</span>'

def badge(text, h, color, sw=2):
    return f'<span style="display: inline-flex; align-items: center; justify-content: center; height: {h}px; padding: 0 {h*0.32:.0f}px; box-sizing: border-box; border: {sw}px solid {color}; border-radius: {h}px; font: 700 {h*0.5:.0f}px/1 \'Inter Tight\', sans-serif; letter-spacing: -0.02em; color: {color}">{text}</span>'

def grain(kind, fid):
    col={'red':'0.2 0 0','paper':'0 0 0','black':'1 1 1'}[kind]
    blend='screen' if kind=='black' else 'multiply'
    op={'red':'0.30','paper':'0.22','black':'0.13'}[kind]
    r,g,b=col.split()
    return (f'<svg aria-hidden="true" style="position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; mix-blend-mode: {blend}; opacity: {op}">'
            f'<filter id="{fid}"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" stitchTiles="stitch"></feTurbulence>'
            f'<feColorMatrix values="0 0 0 0 {r} 0 0 0 0 {g} 0 0 0 0 {b} 0 0 0 0.6 0"></feColorMatrix></filter>'
            f'<filter id="{fid}m"><feTurbulence type="fractalNoise" baseFrequency="0.004" numOctaves="2" seed="3"></feTurbulence>'
            f'<feColorMatrix values="0 0 0 0 {r} 0 0 0 0 {g} 0 0 0 0 {b} 0 0 0 0.8 -0.3"></feColorMatrix></filter>'
            f'<rect width="100%" height="100%" filter="url(#{fid})"></rect><rect width="100%" height="100%" filter="url(#{fid}m)" opacity="0.25"></rect></svg>')

def stat(label, value, unit=''):
    u=f'<sup style="font-size: 0.42em; vertical-align: top; position: relative; top: 0.15em; margin-left: 2px">{unit}</sup>' if unit else ''
    return (f'<div style="display: flex; flex-direction: column; gap: 3px"><p class="mi" style="color: {WHITE}; font-size: 10px">{label}</p>'
            f'<p style="font: 600 30px/0.9 \'Inter Tight\', sans-serif; letter-spacing: -0.03em; color: {WHITE}">{value}{u}</p></div>')
