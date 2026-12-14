"""v3 final-frame comps for the 9:16 (out/html/V3_*.html), built from the B page.

The Reels interface zones (top 14%, bottom 35%) carry no message, but they are designed:
1 STAGE   the seal's sun becomes a big sun rising behind the brand's horizon stripes
2 MARQUEE the seal's text becomes club-style tickers across both zones
3 BOTH    ticker on top, sun stage at the bottom
All three: the seal is gone, the copy is back to two lines, tool pills are outlined.
"""
import pathlib
R = pathlib.Path(__file__).resolve().parent.parent
H = R/'out'/'html'
TEXT = 'AFTER OFFICE · DATA ANALYTICS · EN VIVO · ONLINE · '

PILLS = """.pills{top:%(ptop)spx;gap:14px}
.pill{background:transparent;color:var(--brasa);border:2.5px solid var(--brasa);height:%(ph)spx;
 font:700 %(pfs)spx/1 Jakarta;letter-spacing:.12em;text-transform:uppercase}"""

STAGE_CSS = """.stage{position:absolute;left:0;right:0;top:%(hz0)spx;bottom:0;overflow:hidden}
.sun{position:absolute;left:50%%;width:%(d)spx;height:%(d)spx;margin-left:-%(r)spx;top:%(stop)spx;border-radius:50%%;
 background:radial-gradient(circle at 50%% 100%%,#F9F3EA 0%%,#FDAB2E 32%%,#FF632B 62%%,#FE64A3 100%%)}
.hz{position:absolute;left:0;right:0;top:%(hz)spx;bottom:0;display:flex;flex-direction:column}
.hz i{display:block;background:var(--brasa)}
.hz b{display:block}"""

def stage(hz0, hz, d, stop, gaps, bars):
    """Sun clipped by brasa horizon bars that thicken toward the bottom (gaps shrink)."""
    rows = ''.join(f'<i style="height:{b}px"></i><b style="height:{g}px"></b>' for b, g in zip(bars, gaps))
    css = STAGE_CSS % dict(hz0=hz0, hz=hz - hz0, d=d, r=d//2, stop=stop - hz0)
    return css, f'<div class="stage"><div class="sun"></div><div class="hz">{rows}<i style="flex:1"></i></div></div>'

TICK_CSS = """.tick{position:absolute;left:0;right:0;height:%(h)spx;background:var(--brasa);color:var(--cream);overflow:hidden;display:flex;align-items:center}
.tick span{white-space:nowrap;font:700 %(fs)spx/1 Jakarta;letter-spacing:.16em;will-change:transform}"""

def tick(top, h=78, fs=28, shift=0, ink=None, bg=None):
    st = f'top:{top}px;height:{h}px' + (f';color:{ink}' if ink else '') + (f';background:{bg}' if bg else '')
    return f'<div class="tick" style="{st}"><span style="transform:translateX({-shift}px);font-size:{fs}px">{TEXT * 6}</span></div>'

def comp(name, extra_css, extra_body, pills):
    s = (H/'B_9x16.html').read_text()
    s = s.replace('</head>', '<style>' + PILLS % pills + extra_css + '</style></head>', 1)
    s = s.replace('<div class="copy">', extra_body + '\n<div class="copy">', 1)
    (H/f'{name}.html').write_text(s)
    print('wrote', name)

P = dict(ptop=990, ph=72, pfs=24)
# cleaner pills: cream fill, no border, tracked caps (reads on any part of the gradient)
CREAM_PILLS = ".pill{background:var(--cream);border:0;box-shadow:0 1px 0 rgba(38,7,0,.08)}"
# softer sky: the gradient becomes a halo behind the sun so the sun disc can read as its own shape
SKY_SOFT = ".sky{background:radial-gradient(120% 42% at 50% 72%,#FDAB2E 0%,#FF632B 30%,#FE64A3 55%,rgba(248,242,232,0) 100%)}"

# sky: keep the B gradient, but let it end in the stage instead of filling the whole bottom
css1, body1 = stage(1080, 1310, 700, 1100, gaps=[26, 22, 18, 14, 10, 7], bars=[6, 10, 16, 24, 34, 46])
comp('V3_1_stage', css1, body1, P)
tcss = TICK_CSS % dict(h=78, fs=28)
comp('V3_2_marquee', tcss, tick(120) + tick(1560, shift=260) + tick(1660, shift=40), P)
comp('V3_3_both', css1 + tcss, tick(120) + body1, P)
css4, body4 = stage(1080, 1300, 860, 1096, gaps=[24, 20, 16, 12, 9, 6], bars=[6, 10, 16, 24, 34, 46])
comp('V3_4_stage_soft', css4 + SKY_SOFT + CREAM_PILLS, body4, P)
comp('V3_5_both_soft', css4 + SKY_SOFT + CREAM_PILLS + tcss, tick(120) + body4, P)
# no sky at all: cream down to the horizon, the sun is the only gradient (closest to the brand's sun-over-horizon)
NO_SKY = ".sky{display:none}"
css6, body6 = stage(1080, 1300, 900, 1096, gaps=[24, 20, 16, 12, 9, 6], bars=[6, 10, 16, 24, 34, 46])
comp('V3_6_sun_clean', css6 + NO_SKY + CREAM_PILLS.replace('var(--cream)','transparent;border:2.5px solid var(--brasa)').replace('border:0;',''), body6, P)
comp('V3_7_sun_ticker', css6 + NO_SKY + tcss, tick(120, ink='var(--brasa)', bg='transparent') + body6 + tick(1700, h=90, fs=30, shift=180, bg='transparent'), P)
