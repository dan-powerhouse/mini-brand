import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import letter_m, letter_i, letter_n, TOP, BASE, OV, S, DOT_H, DOT_GAP, fmt
from gen_svgs import D, WIDTH, HEIGHT, BLACK, WHITE, FONT, OUT
RED="#FF5A4E"; DIM="#8A8A8A"

def compose(gap, round_dots=False):
    out=[]; x=0
    for fn in (letter_m, letter_i, letter_n, letter_i):
        p,w=fn(x)
        if round_dots and fn is letter_i:
            p=p.split(' M')[0]
            r=S/2; cy=OV-DOT_GAP-r
            p+=f" M{fmt(x)} {fmt(cy)} a{r} {r} 0 1 0 {S} 0 a{r} {r} 0 1 0 {-S} 0 Z"
        out.append(p); x+=w+gap
    return ' '.join(out), x-gap

# versions
PW,PH=900,500
def panel(x0,bg,fg,label,lc):
    s=WIDTH*0.9/WIDTH*0.9
    sc=0.9; tx=x0+(PW-WIDTH*sc)/2; ty=(PH-HEIGHT*sc)/2-TOP*sc
    return (f'<rect x="{x0}" width="{PW}" height="{PH}" fill="{bg}"/>'
            f'<g transform="translate({fmt(tx)} {fmt(ty)}) scale({sc})"><path fill="{fg}" d="{D}"/></g>'
            f'<text x="{x0+32}" y="{PH-32}" font-size="20" fill="{lc}" font-family="{FONT}">{label}</text>')
svg=(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {PW*2+24} {PH}" width="{PW*2+24}" height="{PH}">'
     f'<rect width="{PW*2+24}" height="{PH}" fill="#FFFFFF"/>'
     + panel(0,BLACK,WHITE,"Negativa · #F2F2F2 sobre #000000","#8A8A8A")
     + panel(PW+24,WHITE,BLACK,"Positiva · #000000 sobre #F2F2F2","#6A6A6A") + '</svg>\n')
open(os.path.join(OUT,'mini-versoes.svg'),'w').write(svg)

# misuse grid
CW,CH,G=600,340,20
cells=[]
def cell(i,inner,label,bg=BLACK):
    cx=(i%3)*(CW+G); cy=(i//3)*(CH+G)
    return (f'<g transform="translate({cx} {cy})"><rect width="{CW}" height="{CH}" fill="{bg}"/>{inner}'
            f'<path d="M{CW-56} 24l24 24m0 -24l-24 24" stroke="{RED}" stroke-width="4"/>'
            f'<text x="28" y="{CH-26}" font-size="20" fill="#B8B8B8" font-family="{FONT}">{label}</text></g>')
def place(d,w,sc=0.62,extra='',fill=WHITE,attrs=''):
    tx=(CW-w*sc)/2; ty=(CH-40-HEIGHT*sc)/2-TOP*sc
    return f'<g transform="translate({fmt(tx)} {fmt(ty)}) scale({sc}) {extra}"><path fill="{fill}" {attrs} d="{d}"/></g>'
d_round,w_round=compose(25,True)
d_wide,w_wide=compose(70)
items=[
 (place(D,WIDTH*1.45,sc=0.5,extra=f'scale(1.45 1)'), "Não distorcer"),
 (place(D,WIDTH,extra=f'rotate(-12 {WIDTH/2} {(TOP+BASE)/2})'), "Não girar"),
 (place(d_round,w_round), "Não arredondar os pingos"),
 (place(d_wide,w_wide,sc=0.5), "Não alterar o espaçamento"),
 (place(D,WIDTH,fill='none',attrs=f'stroke="{WHITE}" stroke-width="5"'), "Não usar só o contorno"),
 (place(D,WIDTH,fill='#3A3A3A'), "Não usar com pouco contraste"),
]
svg=(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {3*CW+2*G} {2*CH+G}" width="{3*CW+2*G}" height="{2*CH+G}">'
     f'<rect width="{3*CW+2*G}" height="{2*CH+G}" fill="#FFFFFF"/>'
     + ''.join(cell(i,inn,lab) for i,(inn,lab) in enumerate(items)) + '</svg>\n')
open(os.path.join(OUT,'mini-usos-incorretos.svg'),'w').write(svg)
print('ok: guia/mini-versoes.svg e guia/mini-usos-incorretos.svg')
