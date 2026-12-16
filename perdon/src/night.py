import random
def night(w, h, seed=4, fid='nt', label='Calle de Madrid de noche, luces en larga exposición'):
    r=random.Random(seed)
    els=[]
    # sky / street base
    base=(f'<linearGradient id="{fid}g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05070c"></stop><stop offset="0.55" stop-color="#0d1018"></stop><stop offset="1" stop-color="#1a0d0b"></stop></linearGradient>')
    els.append(f'<rect width="{w}" height="{h}" fill="url(#{fid}g)"></rect>')
    # far building windows, softly blurred
    for i in range(70):
        x=r.uniform(0,w); y=r.uniform(h*0.05,h*0.45); s=r.uniform(2,5)
        c=r.choice(['#ffd9a0','#ffc070','#f2f0e8','#ffb060'])
        els.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{s*1.6:.1f}" height="{s:.1f}" fill="{c}" opacity="{r.uniform(.25,.7):.2f}" filter="url(#{fid}b1)"></rect>')
    # long exposure streaks: tail lights red, headlights white/amber
    for i in range(46):
        y=r.uniform(h*0.48,h*0.9); x=r.uniform(-w*0.2,w*0.8); L=r.uniform(w*0.25,w*0.9)
        c=r.choice(['#ff2a1a','#ff3b22','#ff5533','#ffe2b0','#fff4e0','#ffb347','#ff2a1a'])
        t=r.uniform(1.2,5)
        els.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{L:.0f}" height="{t:.1f}" rx="{t/2:.1f}" fill="{c}" opacity="{r.uniform(.45,1):.2f}" filter="url(#{fid}b2)"></rect>')
        if r.random()<0.5:
            els.append(f'<rect x="{x+L*0.1:.0f}" y="{y+t*0.3:.1f}" width="{L*0.8:.0f}" height="{max(0.8,t*0.35):.1f}" fill="#fff6ea" opacity="{r.uniform(.5,.95):.2f}" filter="url(#{fid}b4)"></rect>')
    # big glows
    for i in range(9):
        x=r.uniform(0,w); y=r.uniform(h*0.45,h*0.85); rr=r.uniform(30,90)
        c=r.choice(['#ff2a1a','#ff8a3a','#ffd2a0'])
        els.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rr*2.2:.0f}" ry="{rr*.6:.0f}" fill="{c}" opacity="{r.uniform(.12,.3):.2f}" filter="url(#{fid}b3)"></ellipse>')
    # bokeh
    for i in range(14):
        x=r.uniform(0,w); y=r.uniform(h*0.3,h*0.7); rr=r.uniform(8,26)
        els.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr:.0f}" fill="{r.choice(["#ffcf8a","#ff6a3a","#ffffff"])}" opacity="{r.uniform(.08,.22):.2f}" filter="url(#{fid}b1)"></circle>')
    defs=(f'<defs>{base}<filter id="{fid}b1" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.5"></feGaussianBlur></filter>'
          f'<filter id="{fid}b2" x="-20%" y="-400%" width="140%" height="900%"><feGaussianBlur stdDeviation="14 2.2"></feGaussianBlur></filter>'
          f'<filter id="{fid}b4" x="-20%" y="-400%" width="140%" height="900%"><feGaussianBlur stdDeviation="6 0.6"></feGaussianBlur></filter>'
          f'<filter id="{fid}b3" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="28"></feGaussianBlur></filter>'
          f'<filter id="{fid}gr"><feTurbulence type="fractalNoise" baseFrequency="0.95" numOctaves="2" seed="{seed}"></feTurbulence><feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0.5 0"></feColorMatrix></filter>'
          f'<radialGradient id="{fid}v" cx="0.5" cy="0.55" r="0.75"><stop offset="0.55" stop-color="#000" stop-opacity="0"></stop><stop offset="1" stop-color="#000" stop-opacity="0.7"></stop></radialGradient></defs>')
    over=(f'<rect width="{w}" height="{h}" fill="url(#{fid}v)"></rect>'
          f'<rect width="{w}" height="{h}" filter="url(#{fid}gr)" opacity="0.22" style="mix-blend-mode: screen"></rect>')
    els=els[:1]+[f'<g transform="rotate(-2.5 {w/2} {h*0.7})">']+els[1:]+['</g>']
    return (f'<svg role="img" aria-label="{label}" width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="display: block">{defs}{"".join(els)}{over}</svg>')
