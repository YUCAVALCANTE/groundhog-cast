"""Formas que se repetem: polígono, faixa, arco, estrela, braço."""
from kit import *; from traco import *
def P(L, sg=1): return [(sg*a[0], a[1])+tuple(a[2:]) for a in L]
def braco(pts, w0, w1, wm=None):
    """Membro que afina, com as pontas redondas."""
    return afina(pts, w0, w1, '#000', wm)+el(pts[0][0], pts[0][1], w0*.5)+el(pts[-1][0], pts[-1][1], w1*.5)
def Z(L, n=2): return F([p[:2]+(1,) for p in L], '#000', n=n)
def ret(x, y, w, h, r=0, c='#000', extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {extra}/>'
def tr(pts, w, fechada=False, n=14, c='#000', ponta='round', extra=''): return f'<path d="{d(curva(pts, fechada, n), fechada)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="{ponta}" stroke-linejoin="round" {extra}/>'
def arc(x, y, r, a0, a1, w, c='#000', ponta='round'):
    a0, a1 = math.radians(a0), math.radians(a1); return f'<path d="M{x+r*math.cos(a0):.1f} {y+r*math.sin(a0):.1f}A{r} {r} 0 {int(abs(a1-a0) > math.pi)} {int(a1 > a0)} {x+r*math.cos(a1):.1f} {y+r*math.sin(a1):.1f}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="{ponta}"/>'
def estrela(x, y, R1, R2, n=5, c='#000', r=-90): return '<path d="M'+'L'.join(f'{x+(R1 if i%2==0 else R2)*math.cos(math.radians(r+i*180/n)):.1f} {y+(R1 if i%2==0 else R2)*math.sin(math.radians(r+i*180/n)):.1f}' for i in range(2*n))+f'Z" fill="{c}"/>'
def engrenagem(x, y, r, n=10, dente=.22, furo=.35, c='#000'):
    q = []
    for i in range(n): a = 2*math.pi*i/n; q += [(x+math.cos(a+b*2*math.pi/n)*R_, y+math.sin(a+b*2*math.pi/n)*R_) for b, R_ in ((-.30, r*(1-dente)), (-.20, r), (.20, r), (.30, r*(1-dente)))]
    f = r*furo; return f'<path fill-rule="evenodd" fill="{c}" d="{d(q, True)}M{x-f} {y}a{f} {f} 0 1 0 {2*f} 0a{f} {f} 0 1 0 {-2*f} 0Z"/>'
