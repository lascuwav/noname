# Mantra symbol kit — every glyph is built from one module taken from the hamsa:
# the finger "pill" (11 units wide, round ends) on a 120-unit tile.
import math, json
M = 11  # module width
R = M / 2

def pill(x, y, h, w=M):
    r = w / 2
    return (f"M{x},{y+r} A{r},{r} 0 0 1 {x+w},{y+r} V{y+h} H{x} Z")

def pill_full(x, y, h, w=M):
    r = w / 2
    return (f"M{x},{y+r} A{r},{r} 0 0 1 {x+w},{y+r} V{y+h-r} A{r},{r} 0 0 1 {x},{y+h-r} Z")

def circle(cx, cy, r, ccw=False):
    s = 0 if ccw else 1
    return f"M{cx-r},{cy} A{r},{r} 0 1 {s} {cx+r},{cy} A{r},{r} 0 1 {s} {cx-r},{cy} Z"

def stroke(d):  # marker: drawn as stroke with module width
    return {"stroke": d}

S = {}

# 1 HAMSA — the master: five pills + shield palm + eye
xs = [22 + i * (M + 5.25) for i in range(5)]
tops = [40, 25, 18, 25, 40]
fingers = [pill(x, t, 64 - t) for x, t in zip(xs, tops)]
palm = "M22,58 H98 V74 C98,96 80,110 60,114 C40,110 22,96 22,74 Z"
almond = "M38,82 Q60,64 82,82 Q60,100 38,82 Z"
S["hamsa"] = {"fill": fingers + [palm + " " + almond], "evenodd": [5], "extra": [circle(60, 82, 6.5)]}

# 2 EYE
S["eye"] = {"fill": ["M8,60 Q60,6 112,60 Q60,114 8,60 Z " + circle(60, 60, 25)], "evenodd": [0], "extra": [circle(60, 60, 13)]}

# 3 SUN — Madrid (Puerta del Sol): disc + 12 pill rays
rays = []
for i in range(12):
    a = i * 30
    rays.append({"pill_rot": a})
S["sun"] = {"fill": [circle(60, 60, 24)], "rays": True}

# 4 MOON — night / after party
def crescent():
    c1, r1 = (60, 60), 46
    c2, r2 = (80, 48), 40
    d = math.dist(c1, c2)
    a = (r1**2 - r2**2 + d**2) / (2 * d)
    h = math.sqrt(r1**2 - a**2)
    ux, uy = (c2[0]-c1[0])/d, (c2[1]-c1[1])/d
    px, py = c1[0] + a*ux, c1[1] + a*uy
    p1 = (px + h*uy, py - h*ux); p2 = (px - h*uy, py + h*ux)
    return f"M{p1[0]:.2f},{p1[1]:.2f} A{r1},{r1} 0 1 0 {p2[0]:.2f},{p2[1]:.2f} A{r2},{r2} 0 1 1 {p1[0]:.2f},{p1[1]:.2f} Z"
S["moon"] = {"fill": [crescent()]}

# 5 STAR — Paris (l'Étoile): two squares, centre knocked out
def sq(rot, s=74):
    pts = []
    for k in range(4):
        a = math.radians(rot + 45 + 90*k)
        r = s / math.sqrt(2)
        pts.append((60 + r*math.cos(a), 60 + r*math.sin(a)))
    return "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts) + " Z"
def octagram(ro=52, ri=40):
    pts=[]
    for k in range(16):
        r = ro if k%2==0 else ri
        a = math.radians(-90 + k*22.5)
        pts.append((60+r*math.cos(a), 60+r*math.sin(a)))
    return "M" + " L".join(f"{x:.2f},{y:.2f}" for x,y in pts) + " Z"
S["star"] = {"fill": [octagram() + " " + circle(60, 60, 14)], "evenodd": [0]}

# 6 FLAME — .crudo, "burn slowly"
S["flame"] = {"fill": ["M60,8 C66,34 94,48 94,80 C94,100 79,114 60,114 C41,114 26,100 26,80 C26,62 37,50 45,40 C46,56 51,64 58,67 C55,46 56,26 60,8 Z " +
                       "M60,78 C66,86 73,92 73,100 C73,107 67,112 60,112 C53,112 47,107 47,100 C47,92 54,86 60,78 Z"], "evenodd": [0]}

# 7 WAVE — frecuencia / marea: three module-width waves
def wave(y):
    return f"M17,{y} C30,{y-14} 43,{y-14} 60,{y} C77,{y+14} 90,{y+14} 103,{y}"
S["wave"] = {"stroke": [wave(34), wave(60), wave(86)]}

# 8 SPIRAL — the mantra, repeated
pts = []
for i in range(0, 700):
    t = i / 700 * 3.2 * 2 * math.pi
    r = 4 + 44 * (t / (3.2 * 2 * math.pi))
    pts.append((60 + r*math.cos(t), 60 + r*math.sin(t)))
S["spiral"] = {"stroke": ["M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts[::6])], "sw": 9}

# 9 PALM — Marbella (Playa Padre)
def leaf(angle, length=46, width=15):
    # lens-shaped frond from crown (60,44), rotated
    a = math.radians(angle); ca, sa = math.cos(a), math.sin(a)
    def T(x, y): return (60 + x*ca - y*sa, 44 + x*sa + y*ca)
    p0 = T(0,0); p1 = T(length,0); c1 = T(length*0.45, -width); c2 = T(length*0.45, width*0.35)
    return f"M{p0[0]:.1f},{p0[1]:.1f} Q{c1[0]:.1f},{c1[1]:.1f} {p1[0]:.1f},{p1[1]:.1f} Q{c2[0]:.1f},{c2[1]:.1f} {p0[0]:.1f},{p0[1]:.1f} Z"
S["palm"] = {"fill": [leaf(-160), leaf(-125), leaf(-90+0.01, 40), leaf(-55), leaf(-20)], "stroke": ["M58,114 C62,96 64,72 60,46"]}

# 10 DROP — London
S["drop"] = {"fill": ["M60,8 C70,34 94,56 94,80 C94,99 79,114 60,114 C41,114 26,99 26,80 C26,56 50,34 60,8 Z " +
                      "M42,82 C42,94 50,102 60,103 C52,98 48,90 48,82 Z"], "evenodd": [0]}

# 11 ARCH — Milano (Galleria): nested arches of module width
def arch(x0, x1, ytop, ybot):
    r = (x1 - x0) / 2
    return f"M{x0},{ybot} V{ytop+r} A{r},{r} 0 0 1 {x1},{ytop+r} V{ybot}"
S["arch"] = {"stroke": [arch(16, 104, 10, 112), arch(38, 82, 34, 112)]}

# 12 DISCO — nostalgia: a ball cut by the module
S["disco"] = {"fill": [circle(60, 70, 42)], "stroke": [], "extra": [pill_full(57.5, 4, 26, 5)], "cuts": [
    "M10,52 H110", "M10,70 H110", "M10,88 H110", "M60,31 V120"]}

ORDER = ["hamsa", "eye", "sun", "moon", "star", "flame", "wave", "spiral", "palm", "drop", "arch", "disco"]

def svg_inner(name):
    s = S[name]; out = []
    for i, d in enumerate(s.get("fill", [])):
        rule = ' fill-rule="evenodd"' if i in s.get("evenodd", []) else ''
        out.append(f'<path d="{d}"{rule}/>')
    for d in s.get("extra", []):
        out.append(f'<path d="{d}"/>')
    if s.get("rays"):
        for i in range(12):
            out.append(f'<rect x="{60-M/2}" y="6" width="{M}" height="20" rx="{M/2}" transform="rotate({i*30} 60 60)"/>')
    if s.get("cuts"):
        mid = "m" + name
        cuts = "".join(f'<path d="{d}" stroke="#000" stroke-width="5.5" fill="none"/>' for d in s["cuts"])
        body = "".join(out); out = [f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="0" y="0" width="120" height="120"><rect width="120" height="120" fill="#fff"/>{cuts}</mask><g mask="url(#{mid})">{body}</g>']
    sw = s.get("sw", M)
    for d in s.get("stroke", []):
        out.append(f'<path d="{d}" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>')
    return "".join(out)

if __name__ == "__main__":
    data = {n: svg_inner(n) for n in ORDER}
    json.dump(data, open("/home/user/noname/mantra/v3/symbols.json", "w"))
    js = "window.MANTRA_SYMBOLS=" + json.dumps(data) + ";\n" + """
window.sym=function(name,cls,style){return '<svg viewBox="0 0 120 120" class="'+(cls||'')+'" style="'+(style||'')+'" fill="currentColor" aria-hidden="true">'+window.MANTRA_SYMBOLS[name]+'</svg>';};
document.querySelectorAll('[data-sym]').forEach(function(el){el.innerHTML=window.sym(el.dataset.sym,'',el.dataset.symStyle||'');});
"""
    open("/home/user/noname/mantra/v3/symbols.js", "w").write(js)
    print("ok", len(json.dumps(data)))
