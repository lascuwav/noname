import math, random
RED='#D7191F'; PAPER='#EEECE6'; INK='#121212'
ROSE='M57.0 50.0A7.0 7.0 0 1 1 43.9 46.5M40.7 58.5A14.0 14.0 0 1 1 64.1 44.2M51.6 31.9A21.0 21.0 0 1 1 42.9 72.6M64.5 68.9A28.0 28.0 0 1 1 32.8 22.8M21.0 44.9A35.0 35.0 0 0 1 90.2 55.8'

def emblem(size, color, sw=5, label='Emblema PERDÓN: rosa vista desde arriba dentro del círculo de ®'):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 100 100" fill="none" stroke="{color}" stroke-width="{sw}" '
            f'stroke-linecap="round" role="img" aria-label="{label}"><circle cx="50" cy="50" r="47" stroke-width="{sw*0.62:.2f}"></circle>'
            f'<path d="{ROSE}"></path></svg>')

def grain(kind, fid='g'):
    # kind: paper | red | black
    if kind=='paper':
        a,blend,op,col,mo='0.55','multiply','0.24','0 0 0','0.35'
    elif kind=='red':
        a,blend,op,col,mo='0.6','multiply','0.28','0.25 0.02 0.02','0.6'
    else:
        a,blend,op,col,mo='0.5','screen','0.16','1 1 1','0.5'
    r,g,b=col.split()
    return (f'<svg aria-hidden="true" style="position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; mix-blend-mode: {blend}; opacity: {op}">'
            f'<filter id="{fid}n"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" stitchTiles="stitch"></feTurbulence>'
            f'<feColorMatrix values="0 0 0 0 {r} 0 0 0 0 {g} 0 0 0 0 {b} 0 0 0 {a} 0"></feColorMatrix></filter>'
            f'<filter id="{fid}m"><feTurbulence type="fractalNoise" baseFrequency="0.006" numOctaves="3" seed="7"></feTurbulence>'
            f'<feColorMatrix values="0 0 0 0 {r} 0 0 0 0 {g} 0 0 0 0 {b} 0 0 0 0.9 -0.35"></feColorMatrix></filter>'
            f'<rect width="100%" height="100%" filter="url(#{fid}n)"></rect><rect width="100%" height="100%" filter="url(#{fid}m)" opacity="{mo}"></rect></svg>')

def laurel(h, color, mirror=False):
    R=h*0.46; w=R+h*0.16; cx=w-h*0.02; cy=h/2
    els=[]; n=10
    for i in range(n):
        t=math.radians(112+i*(136/(n-1)))
        x=cx+R*math.cos(t); y=cy+R*math.sin(t)
        tang=math.degrees(t)-90   # direction of travel (upwards along arc)
        L=h*(0.075-0.002*i); Wd=L*0.36
        for side in (-1,1):
            ang=tang+side*42
            ex=x+math.cos(math.radians(ang))*L*0.9; ey=y+math.sin(math.radians(ang))*L*0.9
            els.append(f'<ellipse cx="{ex:.1f}" cy="{ey:.1f}" rx="{L:.1f}" ry="{Wd:.1f}" transform="rotate({ang:.0f} {ex:.1f} {ey:.1f})"></ellipse>')
    tx=cx+R*math.cos(math.radians(248)); ty=cy+R*math.sin(math.radians(248))
    els.append(f'<ellipse cx="{tx+h*0.02:.1f}" cy="{ty-h*0.05:.1f}" rx="{h*0.022:.1f}" ry="{h*0.07:.1f}" transform="rotate(20 {tx+h*0.02:.1f} {ty-h*0.05:.1f})"></ellipse>')
    a0=math.radians(108); a1=math.radians(250)
    stem=f'<path d="M{cx+R*math.cos(a0):.1f} {cy+R*math.sin(a0):.1f}A{R:.1f} {R:.1f} 0 0 1 {cx+R*math.cos(a1):.1f} {cy+R*math.sin(a1):.1f}" fill="none" stroke="{color}" stroke-width="{max(1.2,h*0.008):.1f}"></path>'
    tr=f' transform="translate({w:.0f} 0) scale(-1 1)"' if mirror else ''
    return f'<svg aria-hidden="true" width="{w:.0f}" height="{h}" viewBox="0 0 {w:.0f} {h}" style="overflow: visible"><g fill="{color}"{tr}>{stem}{"".join(els)}</g></svg>'

def barcode(w, h, color, seed=3):
    random.seed(seed); x=0; bars=[]
    while x < w-4:
        bw=random.choice([1,1,1.5,2,3]); gap=random.choice([1,1.5,2,2.5])
        bars.append(f'<rect x="{x:.1f}" y="0" width="{bw}" height="{h}"></rect>'); x+=bw+gap
    return f'<svg aria-hidden="true" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><g fill="{color}">{"".join(bars)}</g></svg>'

def ring_text(size, color, text, fs):
    r=size/2-fs
    return (f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 {size} {size}" style="position: absolute; inset: 0">'
            f'<defs><path id="ring" d="M{size/2} {size/2} m-{r} 0 a{r} {r} 0 1 1 {2*r} 0 a{r} {r} 0 1 1 -{2*r} 0"></path></defs>'
            f'<text fill="{color}" style="font: 600 {fs}px \'Inter Tight\'; letter-spacing: 0.12em"><textPath href="#ring" textLength="{2*math.pi*r-4:.0f}" lengthAdjust="spacing">{text}</textPath></text></svg>')

WM='<span class="wm" style="{style}">PERDÓN<sup>®</sup></span>'
def wordmark(size, color, extra=''):
    return f'<span class="wm" style="font-size: {size}px; color: {color}; {extra}">PERDÓN<sup>®</sup></span>'

FONTS='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&amp;family=Inter+Tight:wght@400;500;600&amp;family=JetBrains+Mono:wght@400;500;700&amp;family=Cedarville+Cursive&amp;display=block">'
CSS='''body{margin:0}
.wm{font-family:Archivo,sans-serif;font-variation-settings:'wdth' 125;font-weight:900;letter-spacing:-0.035em;line-height:0.8;white-space:nowrap;display:inline-block}
.wm sup{font:500 0.3em/1 'Inter Tight',sans-serif;letter-spacing:0;vertical-align:top;position:relative;top:0.02em;margin-left:0.08em}
.mi{font:500 13px/1.3 'Inter Tight',sans-serif;letter-spacing:0.005em;margin:0}
.mo{font:500 12px/1.4 'JetBrains Mono',monospace;letter-spacing:0;margin:0}
h1,h2,p{margin:0}'''

PEN='#1F3BC4'
def _jit(r, a): return (r.random()-0.5)*2*a

def scribble(color=RED, seed=1, sw=9, passes=2, step=0.075):
    # loose marker cross-out: a few wide zig-zags back and forth, stretched to its parent
    r=random.Random(seed); pts=[]; up=True
    for p in range(passes):
        k=int(1/step)
        xs=[i*100/k for i in range(k+1)]
        if p%2: xs=xs[::-1]
        for xv in xs:
            y=(30 if up else 72)+_jit(r,9); up=not up
            pts.append(f'{xv+_jit(r,2.5):.1f} {y:.1f}')
    d='M'+' L'.join(pts)
    return (f'<svg aria-hidden="true" viewBox="0 0 100 100" preserveAspectRatio="none" style="position: absolute; left: -3%; top: 0; width: 106%; height: 100%; overflow: visible; pointer-events: none; mix-blend-mode: multiply">'
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" vector-effect="non-scaling-stroke" opacity="0.9"></path></svg>')

def pen_loop(seed=2, inset=-12, color=PEN, sw=1.8):
    # hand-drawn loop around its parent (parent: position relative)
    r=random.Random(seed); pts=[]
    a0=r.uniform(0,6.28); n=46
    for i in range(n+1):
        a=a0+i/n*(2*math.pi*1.12)
        rr=1+_jit(r,0.035)+i*0.0012
        pts.append(f'{50+48*rr*math.cos(a):.1f} {50+46*rr*math.sin(a):.1f}')
    d='M'+' L'.join(pts)
    return (f'<svg aria-hidden="true" viewBox="0 0 100 100" preserveAspectRatio="none" style="position: absolute; inset: {inset}px; width: calc(100% - {2*inset}px); height: calc(100% - {2*inset}px); overflow: visible; pointer-events: none">'
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" vector-effect="non-scaling-stroke" opacity="0.9"></path></svg>')

def pen_text(text, size, rot=-4, color=PEN, extra=''):
    return f'<span style="font-family: \'Cedarville Cursive\', cursive; font-size: {size}px; line-height: 1; color: {color}; display: inline-block; transform: rotate({rot}deg); white-space: nowrap; {extra}">{text}</span>'

def pen_arrow(x1,y1,x2,y2,bend=30,color=PEN,sw=1.8):
    # absolute svg arrow in poster coordinates
    mx=(x1+x2)/2; my=(y1+y2)/2
    dx=x2-x1; dy=y2-y1; L=math.hypot(dx,dy) or 1
    cx=mx-dy/L*bend; cy=my+dx/L*bend
    ang=math.atan2(y2-cy, x2-cx)
    h1=(x2-12*math.cos(ang-0.45), y2-12*math.sin(ang-0.45)); h2=(x2-12*math.cos(ang+0.45), y2-12*math.sin(ang+0.45))
    minx=min(x1,x2,cx)-20; miny=min(y1,y2,cy)-20; maxx=max(x1,x2,cx)+20; maxy=max(y1,y2,cy)+20
    W=maxx-minx; H=maxy-miny
    f=lambda x,y:f'{x-minx:.1f} {y-miny:.1f}'
    return (f'<svg aria-hidden="true" width="{W:.0f}" height="{H:.0f}" style="position: absolute; left: {minx:.0f}px; top: {miny:.0f}px; overflow: visible; pointer-events: none">'
            f'<path d="M{f(x1,y1)} Q{f(cx,cy)} {f(x2,y2)} M{f(*h1)} L{f(x2,y2)} L{f(*h2)}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" opacity="0.9"></path></svg>')

def corner_dots(color, inset=22, size=6):
    s=''
    for v in ('top','bottom'):
        for h in ('left','right'):
            s+=f'<div style="position: absolute; {v}: {inset}px; {h}: {inset}px; width: {size}px; height: {size}px; border-radius: 50%; background: {color}"></div>'
    return s

def rough_filter(fid, scale=2.2, freq=0.9):
    return (f'<svg aria-hidden="true" width="0" height="0" style="position: absolute"><filter id="{fid}"><feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="2" seed="11"></feTurbulence>'
            f'<feDisplacementMap in="SourceGraphic" scale="{scale}"></feDisplacementMap></filter></svg>')
