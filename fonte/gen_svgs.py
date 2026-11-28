import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build import (wordmark, TOP, BASE, OV, S, DOT_H, DOT_GAP, GAP, CY, RY, fmt)

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
LOGO = os.path.join(ROOT, "logo")
GUIA = os.path.join(ROOT, "guia")
OUT = GUIA
for d in (LOGO, GUIA):
    os.makedirs(d, exist_ok=True)
LOGO_FILES = {"mini-wordmark-claro.svg", "mini-wordmark-escuro.svg", "mini-16x9-preto.svg"}

BLACK, WHITE = "#000000", "#F2F2F2"
parts, WIDTH = wordmark()
D = " ".join(p for *_, p in parts)
HEIGHT = BASE - TOP  # 224
FONT = "Inter, 'Helvetica Neue', Arial, sans-serif"


def path_el(fill, extra=""):
    return f'<path fill="{fill}" fill-rule="nonzero" d="{D}"{extra}/>'


def write(name, svg):
    with open(os.path.join(LOGO if name in LOGO_FILES else GUIA, name), "w") as f:
        f.write(svg)


# 1. master wordmarks: tight viewBox, transparent background
for name, fill in (("mini-wordmark-claro.svg", WHITE), ("mini-wordmark-escuro.svg", BLACK)):
    write(name, f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {TOP} {WIDTH} {HEIGHT}" '
                f'width="{WIDTH}" height="{HEIGHT}" role="img" aria-label="mini">'
                f'<title>mini</title>{path_el(fill)}</svg>\n')

# 2. 16:9 composition (as the reference image)
W169, H169 = 1792, 1008
tx, ty = (W169 - WIDTH) / 2, (H169 - HEIGHT) / 2 - TOP
write("mini-16x9-preto.svg",
      f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W169} {H169}" width="{W169}" height="{H169}" '
      f'role="img" aria-label="mini"><title>mini</title><rect width="{W169}" height="{H169}" fill="{BLACK}"/>'
      f'<g transform="translate({fmt(tx)} {fmt(ty)})">{path_el(WHITE)}</g></svg>\n')

# 3. construction drawing
ACC = "#4DA3FF"     # technical accent, not a brand colour
GUIDE = "#3A3A3A"
DIM = "#8A8A8A"
LBL = "#C8C8C8"

VB_X, VB_Y, VB_W, VB_H = -230, -200, 1130, 520
o = []
a = o.append
a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{VB_X} {VB_Y} {VB_W} {VB_H}" width="{VB_W*2}" height="{VB_H*2}" '
  f'role="img" aria-label="mini, construção do wordmark" font-family="{FONT}">')
a('<title>mini, construção do wordmark</title>')
a(f'<rect x="{VB_X}" y="{VB_Y}" width="{VB_W}" height="{VB_H}" fill="{BLACK}"/>')
a(f'<defs><marker id="t" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
  f'<path d="M5 0V10" stroke="{DIM}" stroke-width="1.6"/></marker></defs>')

# title
a(f'<text x="{VB_X+30}" y="{VB_Y+40}" font-size="17" font-weight="700" fill="{WHITE}">mini · construção do wordmark</text>')
a(f'<text x="{VB_X+30}" y="{VB_Y+62}" font-size="11.5" fill="{DIM}">Medidas em px na escala de referência (arte 1792 × 1008). '
  f'Módulo M = espessura da haste = {S} px.</text>')

# horizontal guide lines
L0, L1 = -40, WIDTH + 40
lines = [
    (TOP, "topo do pingo", "start"),
    (TOP + DOT_H, "base do pingo", "start"),
    (OV, "altura-x", "start"),
    (BASE, "linha de base", "start"),
]
for y, label, side in lines:
    a(f'<line x1="{L0}" x2="{L1}" y1="{y}" y2="{y}" stroke="{GUIDE}" stroke-width="1"/>')
for y, label, side in lines:
    if side == "start":
        a(f'<text x="{L0-10}" y="{y+4 if y != 0 else y+12}" text-anchor="end" font-size="11.5" fill="{LBL}">{label}</text>')
    else:
        a(f'<text x="{L0-10}" y="{y-4}" text-anchor="end" font-size="11.5" fill="{DIM}">{label}</text>')

# vertical guides at every letter edge
edges = []
for name, x, w, _ in parts:
    edges += [x, x + w]
for x in edges:
    a(f'<line x1="{x}" x2="{x}" y1="{TOP-30}" y2="{BASE+30}" stroke="{GUIDE}" stroke-width="1"/>')

# wordmark: translucent fill + outline
a(f'<path d="{D}" fill="{WHITE}" fill-opacity="0.10" stroke="{WHITE}" stroke-width="1.25"/>')

# construction ellipses (each arch: two half-ellipses sharing a centre)
def egg(cx, cy, rxl, rxr, ry):
    return (f'M{fmt(cx)} {fmt(cy-ry)} A{fmt(rxr)} {fmt(ry)} 0 0 1 {fmt(cx)} {fmt(cy+ry)} '
            f'A{fmt(rxl)} {fmt(ry)} 0 0 1 {fmt(cx)} {fmt(cy-ry)} Z')

m_x = parts[0][1]; n_x = parts[2][1]
arches = [  # outer
    (m_x + 94, CY, 68, 159 - 94, RY),
    (m_x + 202.5, CY, 74, 270 - 202.5, RY),
    (n_x + 100, CY, 73, 169 - 100, RY),
]
counters = [
    (m_x + 82.5, 80, 82.5 - S, 110 - 82.5, 36),
    (m_x + 190.5, 80, 190.5 - 159, 221 - 190.5, 36),
    (n_x + 86.5, 85, 86.5 - S, 120 - 86.5, 41),
]
for cx, cy, rl, rr, ry in arches + counters:
    a(f'<path d="{egg(cx, cy, rl, rr, ry)}" fill="none" stroke="{ACC}" stroke-width="1" stroke-dasharray="4 4"/>')
for cx, cy, rl, rr, ry in arches + counters:
    a(f'<path d="M{fmt(cx-5)} {fmt(cy)}H{fmt(cx+5)}M{fmt(cx)} {fmt(cy-5)}V{fmt(cy+5)}" stroke="{ACC}" stroke-width="1.25"/>')

# dimension helper
def hdim(x1, x2, y, label, size=11.5, color=LBL):
    a(f'<line x1="{x1}" x2="{x2}" y1="{y}" y2="{y}" stroke="{DIM}" stroke-width="1" '
      f'marker-start="url(#t)" marker-end="url(#t)"/>')
    a(f'<text x="{(x1+x2)/2}" y="{y-6}" text-anchor="middle" font-size="{size}" fill="{color}">{label}</text>')

def vdim(x, y1, y2, label, color=LBL):
    a(f'<line x1="{x}" x2="{x}" y1="{y1}" y2="{y2}" stroke="{DIM}" stroke-width="1" '
      f'marker-start="url(#t)" marker-end="url(#t)"/>')
    a(f'<text x="{x+8}" y="{(y1+y2)/2+4}" font-size="11.5" fill="{color}">{label}</text>')

# top row: letter widths and gaps
yt = TOP - 44
for name, x, w, _ in parts:
    hdim(x, x + w, yt, f"{name} {w}")
for (n1, x1, w1, _), (n2, x2, w2, _) in zip(parts, parts[1:]):
    hdim(x1 + w1, x2, yt + 22, f"{x2-x1-w1}", color=ACC)

# bottom row: stems and counters
yb = BASE + 34
segs = [(0, 49), (49, 110), (110, 159), (159, 221), (221, 270),
        (295, 344),
        (369, 418), (418, 489), (489, 538),
        (563, 612)]
for x1, x2 in segs:
    is_stem = (x2 - x1) == S
    hdim(x1, x2, yb, f"{x2-x1}", color=LBL if is_stem else DIM)
hdim(0, WIDTH, yb + 40, f"largura total {WIDTH} = 12,5 M", size=12.5, color=WHITE)

# right column: vertical metrics
xr = WIDTH + 60
vdim(xr, TOP, TOP + DOT_H, f"pingo {DOT_H}")
vdim(xr, TOP + DOT_H, OV, f"respiro {DOT_GAP}")
vdim(xr, OV, BASE, f"altura-x {BASE-OV}")
vdim(xr + 110, TOP, BASE, f"altura total {HEIGHT}")

# legend
ly = BASE + 112
a(f'<line x1="{L0}" x2="{L0+28}" y1="{ly}" y2="{ly}" stroke="{ACC}" stroke-dasharray="4 4"/>')
a(f'<text x="{L0+36}" y="{ly+4}" font-size="11.5" fill="{LBL}">elipses de construção dos arcos e das contraformas (centro marcado com +)</text>')
a(f'<text x="{L0+460}" y="{ly+4}" font-size="11.5" fill="{ACC}">25</text>')
a(f'<text x="{L0+482}" y="{ly+4}" font-size="11.5" fill="{LBL}">espaço entre letras</text>')
a(f'<text x="{L0+36}" y="{ly+24}" font-size="11.5" fill="{LBL}">overshoot: o topo dos arcos sobe {OV} px acima da altura-x, para compensar a curva opticamente</text>')
a('</svg>\n')
write("mini-construcao.svg", "".join(o))

# 4. clear space drawing
CS = 2 * S  # proposed clear space = 2M
pad = 70
cw, ch = WIDTH + 2 * CS, HEIGHT + 2 * CS
o = []; a = o.append
VBX, VBY = -CS - pad, TOP - CS - pad - 20
VBW, VBH = cw + 2 * pad, ch + 2 * pad + 20
a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{VBX} {VBY} {VBW} {VBH}" width="{VBW*2}" height="{VBH*2}" '
  f'role="img" aria-label="mini, área de proteção" font-family="{FONT}">')
a('<title>mini, área de proteção</title>')
a(f'<rect x="{VBX}" y="{VBY}" width="{VBW}" height="{VBH}" fill="{BLACK}"/>')
a(f'<defs><marker id="t" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
  f'<path d="M5 0V10" stroke="{DIM}" stroke-width="1.6"/></marker></defs>')
a(f'<rect x="{-CS}" y="{TOP-CS}" width="{cw}" height="{ch}" fill="{ACC}" fill-opacity="0.10" stroke="{ACC}" stroke-dasharray="4 4"/>')
a(f'<rect x="0" y="{TOP}" width="{WIDTH}" height="{HEIGHT}" fill="{BLACK}" stroke="{GUIDE}"/>')
a(path_el(WHITE))
# 2M squares made of stems in each corner region
for (sx, sy) in ((-CS, TOP - CS), (WIDTH, TOP - CS), (-CS, BASE), (WIDTH, BASE)):
    a(f'<rect x="{sx}" y="{sy}" width="{CS}" height="{CS}" fill="none" stroke="{ACC}" stroke-width="1"/>')
    a(f'<text x="{sx+CS/2}" y="{sy+CS/2+5}" text-anchor="middle" font-size="14" font-weight="600" fill="{ACC}">2M</text>')
# dims
def hd(x1, x2, y, label):
    a(f'<line x1="{x1}" x2="{x2}" y1="{y}" y2="{y}" stroke="{DIM}" marker-start="url(#t)" marker-end="url(#t)"/>')
    a(f'<text x="{(x1+x2)/2}" y="{y-7}" text-anchor="middle" font-size="12" fill="{LBL}">{label}</text>')
hd(-CS, 0, TOP - CS - 24, f"2M = {CS}")
hd(0, S, TOP - CS - 24, f"M")
a(f'<text x="{VBX+24}" y="{VBY+30}" font-size="15" font-weight="700" fill="{WHITE}">mini · área de proteção (proposta)</text>')
a(f'<text x="{VBX+24}" y="{VBY+VBH-18}" font-size="11.5" fill="{DIM}">Nenhum outro elemento entra na área tracejada. M = espessura da haste.</text>')
a('</svg>\n')
write("mini-area-de-protecao.svg", "".join(o))
print("ok: logo/ e guia/ atualizados")
