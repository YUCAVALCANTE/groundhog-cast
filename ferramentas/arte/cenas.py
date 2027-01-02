"""As doze cenas do livro pop-up, cada uma em três estados: dobrada (fechado), meio erguida (aberto) e de pé (pronto).
O livro aberto embaixo é sempre o mesmo; o que levanta é recorte de papel. Uso: python3 ferramentas/arte/cenas.py [1 5 12]"""
import sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, str(Path(__file__).parent))
from bichos import *
import contourpy
IMG = Path(__file__).resolve().parents[2]/'img'
W, H, CHAO = 620, 446, 352  # CHAO: a linha da dobra, onde as peças são coladas
COR = [(NEVE, NEVE2, AZ2, '#a9c8da'), ('#cfe3a8', '#b4d48c', VERDE2, '#bfe0d8'), ('#f7e0a0', '#f0cb6c', '#c98a2c', '#f7d988'), ('#f3cfa6', '#e2a56c', '#a8512a', '#efb58a')]  # página, morro da frente, morro de trás, céu

class Peca:
    """Guarda as folhas da cena para repetir em pé, meio erguida ou só no contorno do corte."""
    def __init__(s): s.ops = []
    def camada(s, m, cor, alt=5, **k): s.ops.append(('c', m, cor, alt, k)); return s
    def tinta(s, m): s.ops.append(('t', m)); return s

def folhagem(R, x, y, e=1., cor=VERDE, cor2=VERDE2, seed=1):
    """Árvore de papel: a copa é uma folha grande recortada, com serrilha e nervuras, e não uma bola."""
    c = Cx(R, x, y, e); c(F([(-7,4,1),(-5,-60),(-2,-120,1),(4,-120,1),(6,-60),(8,4,1)], '#000'), MA3, 2, 1.2)
    for k, (dx, r_, co, h, w) in enumerate(((-15,-20,cor2,112,30),(16,18,cor2,108,29),(0,0,cor,138,36))):
        lado = [(w*math.sin(math.pi*t)**.8*(1-.28*t), -t*h) for t in [i/9 for i in range(1, 9)]]; dente = [p for i, (a, b) in enumerate(lado) for p in ((a, b), (a*.84, b-h*.035))]
        p = [(0, 0)]+dente+[(0, -h)]+[(-a, b) for a, b in dente[::-1]]; c(g(Z(p), dx, -34, 1, r_), co, 4 if k == 2 else 3, 1.5)
        R.tinta(g(g(tr([(0,-h*.1,1),(0,-h*.86,1)], 2.2, n=2, c='#fff')+''.join(tr([(0,-h*q,1),(sg*w*.5,-h*(q+.14),1)], 1.5, n=2, c='#fff') for q in (.2,.38,.55) for sg in (-1,1)), dx, -34, 1, r_), x, y, e).replace('stroke="#fff"', 'stroke="#fff" opacity=".4"'))

def serra(R, pts, cor, alt=4, n=2): corta(R, Z(pts, n) if n == 2 else F(pts, '#000', n=n), cor, alt, 2.2)
def casa(R, x, y, w, h, cor, telha, neve=False, porta=None):
    corta(R, ret(x-w/2, y-h, w, h), cor, 4, 2); t_ = [(x-w/2-9, y-h+3), (x, y-h-w*.52), (x+w/2+9, y-h+3)]; corta(R, Z(t_), telha, 4, 2)
    if neve: corta(R, Z([(x-w*.33, y-h-w*.18), (x, y-h-w*.52-2), (x+w*.33, y-h-w*.18), (x+w*.16, y-h-w*.20), (x+w*.02, y-h-w*.10), (x-w*.14, y-h-w*.21)]), NEVE, 2, 0)
    R.tinta(''.join(ret(x+a, y-h*.72, w*.17, h*.24, 1, AMA)+tr([(x+a+w*.085, y-h*.72, 1), (x+a+w*.085, y-h*.48, 1)], 1.4, n=2, c=MA3) for a in (-w*.36, w*.19)))
    corta(R, ret(x-w*.11, y-h*.5, w*.22, h*.5), porta or AZ, 2, 1)

# ---------- as cenas: (fundo, meio, frente), desenhadas com a dobra em CHAO ----------
def c1(R):
    for q in ((92,CHAO+4,1.05),(540,CHAO+2,1.15),(140,CHAO+10,.72)): pinheiro(R, *q)
    casa(R, 236, CHAO+8, 176, 138, '#f2dcae', VM, True); corta(R, ''.join(Z([(150+i*29, CHAO-104), (179+i*29, CHAO-104), (179+i*29, CHAO-84), (164.5+i*29, CHAO-76), (150+i*29, CHAO-84)]) for i in range(0, 6, 2)), VM, 4, 1.2); corta(R, ''.join(Z([(150+i*29, CHAO-104), (179+i*29, CHAO-104), (179+i*29, CHAO-84), (164.5+i*29, CHAO-76), (150+i*29, CHAO-84)]) for i in range(1, 6, 2)), BR, 4, 1.2)
    corta(R, F([(196,CHAO-142),(214,CHAO-158),(262,CHAO-158),(278,CHAO-142),(262,CHAO-130),(212,CHAO-130)], '#000'), '#c98a4a', 4, 1.6); R.tinta(''.join(tr([(214+i*16, CHAO-152), (222+i*16, CHAO-136)], 3, c='#8a5526') for i in range(4)))
    # o varal de dias: um está em branco
    corta(R, ret(325, CHAO-274, 9, 280, 3)+ret(562, CHAO-280, 9, 286, 3), MA3, 3, 1.4)
    R.camada(tr([(330,CHAO-262,1),(446,CHAO-244),(566,CHAO-270,1)], 3), TI, 2, borda=.3)
    for i in range(6):
        x = 346+i*36; y = CHAO-256+14*math.sin(i/5*math.pi); va = i == 3
        corta(R, g(ret(0, 0, 28, 38, 2), x, y, 1, (-3, 2, -2, 3, -1, 2)[i]), '#e7ece9' if va else BR, 3, 1)
        if va: R.tinta(g(f'<rect x="2" y="2" width="24" height="34" fill="none" stroke="{VM}" stroke-width="2" stroke-dasharray="4 4"/>', x, y, 1, 3))
        else: R.tinta(g(ret(0, 0, 28, 9, 2, VM)+ret(6, 15, 16, 4, 1, AZ)+ret(6, 24, 11, 4, 1, AZ), x, y, 1, (-3, 2, -2, 3, -1, 2)[i]))
    marmota(R, 440, CHAO+44, .52)
def c2(R):
    cx, cy = 300, 190; tons = ((AZ2, CEU), (VERDE2, VERDE), ('#d99a2a', AMA), ('#a8512a', LAR))
    for i, (co, cl) in enumerate(tons):
        a = math.radians(180+i*90+4); b = a+math.radians(82); arcp = lambda r0, r1: Z([(cx+r1*math.cos(a+(b-a)*k/12), cy+r1*math.sin(a+(b-a)*k/12)) for k in range(13)]+[(cx+r0*math.cos(b-(b-a)*k/12), cy+r0*math.sin(b-(b-a)*k/12)) for k in range(13)])
        corta(R, arcp(40, 158), co, 5, 2.4); R.camada(arcp(58, 142), cl, 2)
    pinheiro(R, 232, 166, .62); florzinha(R, 352, 158, 1.5, VM, 44); florzinha(R, 384, 168, 1.2, AMA, 40); corta(R, estrela(366, 250, 34, 22, 12), AMA, 4, 1.6); R.camada(el(366, 250, 17), LAR, 2)
    folha_o(R, 226, 246, 1.35, -24, LAR); folha_o(R, 256, 262, 1.15, 40, VM); corta(R, el(cx, cy, 30), BR, 5, 2); corta(R, Z([(cx-7, cy+5), (cx+2, cy-112), (cx+9, cy+4)]), VM, 4, 1.2); corta(R, el(cx, cy, 9), AZ, 3, 1)
    for x, a, b in ((96, VM, BR), (512, AZ2, AMA)):
        corta(R, ret(x-44, CHAO-50, 88, 58), '#b98a58', 4, 1.6); corta(R, Z([(x-54, CHAO-48), (x-38, CHAO-106), (x+38, CHAO-106), (x+54, CHAO-48)]), a, 5, 2); corta(R, ''.join(Z([(x-54+u*108, CHAO-48), (x-38+u*76, CHAO-106), (x-38+(u+.14)*76, CHAO-106), (x-54+(u+.14)*108, CHAO-48)]) for u in (.16, .46, .76)), b, 1, 0)
        corta(R, ''.join(el(x-28+i*19, CHAO-56, 9) for i in range(4)), LAR if a == VM else VERDE, 3, 1)
    marmota(R, 300, CHAO+56, .34)
def c3(R):
    corta(R, ret(112, CHAO-232, 396, 240, 6), AZ, 5, 2.4); R.camada(ret(126, CHAO-186, 368, 186), '#14233a', 2, borda=.4)
    V = [150, 118, 132, 74, 140, 110, 126, 66, 132, 100]; P_ = [(146+i*36, CHAO-184+v) for i, v in enumerate(V)]
    R.tinta(Lx([p+(1,) for p in P_[:7]], AMA, 6, n=2)+''.join(el(a, b, 6, c=BR) for a, b in P_[:7])+f'<path d="M{P_[6][0]} {P_[6][1]}L'+'L'.join(f'{a} {b}' for a, b in P_[7:])+f'" fill="none" stroke="{CEU}" stroke-width="5" stroke-dasharray="3 11" stroke-linecap="round"/>')
    for sg, x0, x1, n in ((-1, 104, 176, 4), (1, 372, 516, 7)):
        w = (x1-x0)/n
        for i in range(n): a = x0+i*w; corta(R, F([(a,CHAO-184,1),(a+w+3,CHAO-184,1),(a+w*1.02,CHAO-90),(a+w+4,CHAO+14,1),(a+w*.5,CHAO+20),(a-2,CHAO+14,1),(a+w*.06,CHAO-90)], '#000', n=5), VM if i % 2 else '#a2331f', 4, .9, tom=(0, 1.12, .86))
    corta(R, ''.join(F([(a,CHAO-236,1),(a+58,CHAO-236,1),(a+56,CHAO-204),(a+29,CHAO-186),(a+2,CHAO-204)], '#000') for a in range(104, 500, 59)), VM, 5, 2); corta(R, ret(98, CHAO-250, 424, 20, 8), AMA, 5, 1.8); corta(R, estrela(310, CHAO-242, 22, 10), AMA, 4, 1.6)
    corta(R, ret(88, CHAO+2, 444, 18, 4), '#a5744c', 5, 1.8); marmota(R, 150, CHAO+54, .44)
def c4(R):
    folhagem(R, 104, CHAO+6, .66, VERDE, VERDE2); folhagem(R, 196, CHAO+2, .5, '#9cc272', VERDE2); [florzinha(R, a, CHAO+b, 1.1, k, 30) for a, b, k in ((148,18,VM),(232,22,AMA),(76,22,AMA))]
    corta(R, Z([(246,CHAO+14),(374,CHAO+14),(346,CHAO-10),(274,CHAO-10)]), AZ, 5, 2); corta(R, Z([(301,CHAO-4),(319,CHAO-4),(315,70),(305,70)]), AZ2, 5, 2)
    corta(R, g(Z([(-176,-7),(0,-14),(176,-7),(176,5),(0,12),(-176,5)]), 310, 96, 1, -7), AMA, 6, 2); corta(R, el(310, 92, 19), VM, 4, 2); corta(R, estrela(310, 54, 20, 9), AMA, 3, 1.5)
    for x, y, co in ((136, 118, LAR), (484, 75, VERDE2)):
        R.camada(''.join(tr([(x, y, 1), (x+a, y+112, 1)], 3, n=2) for a in (-54, 54)), TI, 2, borda=.3); corta(R, F([(x-66,y+110,1),(x+66,y+110,1),(x+46,y+140),(x,y+150),(x-46,y+140)], '#000'), co, 5, 2)
    for i, (a, b) in enumerate(((106,212),(136,208),(166,212),(120,192),(152,190))): corta(R, F([(a-22,b+6),(a-16,b-9),(a+16,b-9),(a+22,b+6),(a,b+13)], '#000'), '#c98a4a', 3, 1.2); R.tinta(tr([(a-7,b-5),(a-3,b+5)], 2.4, c='#8a5526')+tr([(a+4,b-5),(a+8,b+5)], 2.4, c='#8a5526'))
    corta(R, ret(456, 146, 56, 36, 3), '#f4e3c2', 4, 1.4); R.tinta(tx_('?', 484, 176, 32, VM))
    alce(R, 462, CHAO+46, .44); corta(R, ret(382, CHAO+44, 160, 20, 3), '#a5744c', 4, 1.6)
def c5(R):
    serra(R, [(60,CHAO+10),(60,120),(120,84),(210,150),(330,222),(450,290),(560,CHAO-6),(560,CHAO+10)], NEVE2, 5); corta(R, F([(60,CHAO+12,1),(60,186),(190,210),(330,272),(470,318),(566,CHAO+2),(566,CHAO+12,1)], '#000'), NEVE, 5, 2.4)
    for q in ((110,142,.62),(172,176,.5),(516,CHAO+12,.8)): pinheiro(R, *q)
    R.tinta(f'<path d="M150 188C260 214 320 250 400 272" fill="none" stroke="{AZ2}" stroke-width="4" stroke-dasharray="2 12" stroke-linecap="round"/>')
    for x, y, r_ in ((196, 186, 15), (270, 204, 26), (388, 218, 58)):
        corta(R, F([(x+r_*(1+.06*((k*7) % 3-1))*math.cos(k*math.pi/8), y+r_*(1+.06*((k*5) % 3-1))*math.sin(k*math.pi/8)) for k in range(16)], '#000'), BR, 6 if r_ > 40 else 4, 2)
        R.tinta(f'<path d="'+d([(x+r_*.84*(1-k/46)*math.cos(k*.36+1), y+r_*.84*(1-k/46)*math.sin(k*.36+1)) for k in range(46)])+f'" fill="none" stroke="#8fb0c2" stroke-width="{max(2, r_*.055):.1f}" stroke-linecap="round"/>')
    florzinha(R, 92, CHAO+10, 1.1, '#e58fa5', 34); florzinha(R, 232, CHAO+14, 1.2, AMA, 34); florzinha(R, 262, CHAO+18, 1., VM, 30); marmota(R, 500, CHAO+52, .44, False)
def c6(R):
    serra(R, [(56,CHAO+8),(56,210),(130,138),(196,196),(290,96),(390,206),(462,150),(566,232),(566,CHAO+8)], AZ2, 5)
    for a, b, w in ((130,138,.8),(290,96,1.1),(462,150,.75)): corta(R, g(Z([(-44,62),(0,0),(46,60),(24,48),(6,68),(-16,50)]), a, b+2, w), NEVE, 2, 0)
    corta(R, F([(50,CHAO+12,1),(54,262),(190,244),(330,266),(480,240),(570,260),(570,CHAO+12,1)], '#000'), NEVE, 5, 2.4); pinheiro(R, 102, 300, .9); pinheiro(R, 530, 292, 1.); pinheiro(R, 152, 276, .6)
    for i in range(7):
        u = i/6; x, y = 446-u*250, 332-u*54+((i % 2)*14); e = .95-u*.5; co = ['#23395d', '#33507c', '#4a6a96', '#6b8ab0', '#8ba6c4', '#a9bfd4', '#c3d2e0'][i]
        corta(R, g(el(0,5,12,10)+''.join(el(-14+j*9.4,-11-(3.4 if j in (1,2) else 0),4.4,6) for j in range(4)), x, y, e*1.35, -62), co, 2.2*e, 1)
    R.camada(''.join(tr([(x, CHAO-6-h, 1), (x, CHAO-6, 1)], 9, n=2, ponta='butt') for x, h in ()), AZ, 2) if 0 else None; marmota(R, 494, CHAO+52, .46)
def c7(R):
    for q in ((84,CHAO+6,.95),(548,CHAO+6,1.)): folhagem(R, *q, '#9cc272', VERDE2) if q[0] < 300 else pinheiro(R, *q, neve=False)
    x, w = 318, 250; corta(R, ''.join(ret(x-w/2-(8 if i % 2 else 0), CHAO-16-i*24, w+(16 if i % 2 else 0), 22, 10) for i in range(6)), '#a5744c', 4, 1.6)
    R.tinta(''.join(tr([(x-w/2+10+j*52, CHAO-6-i*24, 1), (x-w/2+44+j*52, CHAO-6-i*24, 1)], 2, n=2, c='#7a5230') for i in range(6) for j in range(5)))
    corta(R, Z([(x-w/2-30, CHAO-138), (x, 76), (x+w/2+30, CHAO-138), (x+w/2+4, CHAO-130), (x, 108), (x-w/2-4, CHAO-130)]), VM, 6, 2.4); corta(R, Z([(x-98, CHAO-140), (x, 112), (x+98, CHAO-140)]), '#8a5a38', 2, 1); corta(R, ret(x+58, 78, 28, 64), '#8d8f96', 3, 1.6); corta(R, ret(x+52, 70, 40, 12, 2), AZ, 3, 1.2)
    for i, (t_, co) in enumerate((('p', AMA), ('d', CEU), ('q', '#e58fa5'))): a = x-92+i*72; corta(R, ret(a, CHAO-112, 42, 44, 4), co, 4, 1.6); R.tinta(tx_(t_, a+21, CHAO-80, 34, TI))
    corta(R, F([(x-30,CHAO+10,1),(x-30,CHAO-44),(x,CHAO-60),(x+30,CHAO-44),(x+30,CHAO+10,1)], '#000'), AZ, 4, 1.8); R.tinta(el(x+17, CHAO-18, 4, c=AMA))
    for i in range(3):
        for j in range(3-i): a, b = 122+j*26+i*13, CHAO+22-i*23; corta(R, el(a, b, 13.5), '#d9ab74', 3, 1.4); R.tinta(el(a, b, 7.5, c='none', extra='stroke="#8a5a38" stroke-width="2"')+el(a, b, 2.6, c='#8a5a38'))
    marmota(R, 512, CHAO+50, .44)
def c8(R):
    corta(R, Z([(108,128),(310,50),(512,128)]), AMA, 6, 2.6); corta(R, Z([(160,120),(310,64),(460,120)]), '#e0a93a', 2, 0); corta(R, el(310,98,19), VM, 3, 1.6); R.tinta(estrela(310, 98, 12, 5.4, c=AMA)); corta(R, ret(98, 126, 424, 20, 3), AMA, 5, 2); corta(R, ret(112, 146, 396, CHAO-146), '#fbe7b2', 2, 1.6)
    # dentro do salão, a tendência com uma quebra
    R.tinta(Lx([(150,300,1),(250,262,1),(318,206,1),(390,196,1),(470,190,1)], VM, 6, n=2)+''.join(el(150+i*16, 300-.38*i*16+6*math.sin(i*1.7) if i < 6.3 else 262-.82*(i*16-100)+6*math.sin(i*1.7) if i*16 < 168 else 206-.09*(i*16-168)+6*math.sin(i*1.7), 3.2, c=AZ) for i in range(21))+f'<path d="M250 156V{CHAO-6}M318 156V{CHAO-6}" stroke="{AZ2}" stroke-width="2.5" stroke-dasharray="6 7"/>')
    for a in (116, 212, 378, 474): corta(R, ret(a, 158, 30, CHAO-156), BR, 5, 1.8, tom=(0, 1.04, .84)); corta(R, ret(a-6, 146, 42, 14, 3), BR, 4, 1.4); corta(R, ret(a-6, CHAO-10, 42, 14, 3), BR, 4, 1.4); R.tinta(''.join(tr([(a+8+i*7, 166, 1), (a+8+i*7, CHAO-16, 1)], 1.6, n=2, c='#c9bfa4') for i in range(3)))
    corta(R, ret(84, CHAO+2, 452, 14, 3)+ret(70, CHAO+14, 480, 14, 3), '#e0c27e', 4, 1.6)
    for x, co in ((66, LAR), (554, VERDE2)): corta(R, ret(x-3, 168, 6, CHAO-160), MA3, 3, 1); corta(R, F([(x+3,170,1),(x+38,178),(x+56,172,1),(x+50,196),(x+56,214,1),(x+34,212),(x+3,218,1)] if x < 300 else [(x-3,170,1),(x-38,178),(x-56,172,1),(x-50,196),(x-56,214,1),(x-34,212),(x-3,218,1)], '#000'), co, 4, 1.6)
    raposa(R, 434, CHAO+52, .46)
def c9(R):
    corta(R, ret(92, 56, 436, CHAO-46, 5), '#8a5a38', 6, 2.6)
    r = random.Random(4); tons = (VM, AZ, VERDE2, AMA, LAR, AZ2, '#e58fa5', CEU)
    for j in range(3):
        y = 146+j*74; corta(R, ret(106, y-72, 408, 66), ('#f4e3c2', '#efd8ae', '#f4e3c2')[j], 1, 0); x = 114
        while x < 492:
            w = r.choice((22, 28, 34)); h = r.randint(26, 54); co = r.choice(tons); k = r.random(); vaz = (j, int(x+w > 308 and x < 370)) == (1, 1)
            if vaz: x += w; continue
            if k < .45: corta(R, ret(x, y-6-h, w, h, 3), co, 3, 1.2); R.tinta(ret(x+4, y-6-h*.62, w-8, h*.28, 1, BR))
            elif k < .75: corta(R, F([(x+w*.34,y-6-h,1),(x+w*.66,y-6-h,1),(x+w*.66,y-6-h*.7),(x+w,y-6-h*.5),(x+w,y-6,1),(x,y-6,1),(x,y-6-h*.5),(x+w*.34,y-6-h*.7)], '#000'), co, 3, 1.2); R.tinta(ret(x+4, y-6-h*.36, w-8, h*.2, 1, BR))
            else: corta(R, Z([(x, y-6), (x+2, y-6-h*.7), (x+w-2, y-6-h*.7), (x+w, y-6)]), co, 3, 1.2); corta(R, F([(x-2,y-4-h*.7),(x+w*.5,y-16-h*.7),(x+w+2,y-4-h*.7)], '#000'), BR, 2, 1)
            x += w+r.randint(5, 9)
        corta(R, ret(92, y-7, 436, 13, 2), '#a5744c', 5, 1.6)
    R.tinta(f'<rect x="312" y="164" width="56" height="42" rx="4" fill="none" stroke="{VM}" stroke-width="3" stroke-dasharray="7 6"/>'+tx_('0', 340, 196, 30, VM))
    for a in (104, 500): corta(R, ret(a, CHAO-4, 20, 22, 2), '#6f4a26', 3, 1.4)
    alce(R, 224, CHAO+50, .44); corta(R, ret(130, CHAO+48, 188, 20, 3), '#a5744c', 4, 1.6)
def c10(R):
    cx, cy = 156, 268; gomo = lambda a0, a1, r_: Z([(cx, cy), (cx+r_*math.cos(math.radians(a0)), cy+r_*math.sin(math.radians(a0))), (cx+r_*1.03*math.cos(math.radians((a0+a1)/2)), cy+r_*1.03*math.sin(math.radians((a0+a1)/2))), (cx+r_*math.cos(math.radians(a1)), cy+r_*math.sin(math.radians(a1)))])
    for amp, r_, co in ((28, 336, AMA), (17, 331, LAR), (7, 326, VM)):
        n = 8; 
        for i in range(n): a = -18-amp+i*2*amp/n; corta(R, gomo(a, a+2*amp/n, r_), co, 3, .9, tom=(90, 1.12, .84))
    R.tinta(Lx([(cx,cy,1),(cx+326*math.cos(math.radians(-18)), cy+326*math.sin(math.radians(-18)),1)], BR, 5, n=2)+Lx([(20+i*17, cy+v, 1) for i, v in enumerate((20,-10,14,-22,8,-14,16,-6,0))], AZ, 6, n=2)); corta(R, el(cx, cy, 13), AZ, 5, 2)
    folhagem(R, 74, CHAO+10, .74, LAR, AMA); folhagem(R, 548, CHAO+12, .9, VM, LAR); raposa(R, 402, CHAO+56, .44); marmota(R, 254, CHAO+54, .42)
def c11(R):
    for s_, x in ((1, 52), (-1, 568)):
        c = lambda m, co, a=4, b=1.6: corta(R, f'<g transform="translate({x} {CHAO+8}) scale({s_} 1)">{m}</g>', co, a, b)
        c(tr([(20,6),(26,-110),(52,-184),(96,-290)], 17)+tr([(30,-120),(80,-168),(120,-176)], 11)+tr([(44,-196),(20,-246),(26,-280)], 9)+tr([(66,-244),(118,-250),(150,-232)], 9), '#6f4a26'); c(tr([(34,-128),(80,-173),(118,-181)], 5)+tr([(70,-250),(116,-256),(146,-239)], 4.5)+tr([(38,-180),(58,-226),(92,-287)], 5), NEVE, 2, 0)
        for a, b, q in ((120,-178,20),(146,-234,160),(28,-282,-10),(98,-292,30)): folha_o(R, x+s_*a, CHAO+8+b, .85, s_*q, (LAR, AMA, VM)[abs(q) % 3])
    for a, b, q, co in ((232,66,27,CEU),(392,60,22,AZ2),(314,34,18,CEU)): corta(R, g(floco(0, 0, q, 6), a, b, 1, 10), co, 4, 1.3)
    corta(R, ret(238, 130, 12, CHAO-122)+ret(370, 130, 12, CHAO-122), MA3, 4, 1.6); corta(R, Z([(218,138),(310,92),(402,138),(394,148),(226,148)]), VM, 5, 2); corta(R, Z([(252,120),(310,92),(368,120),(344,118),(322,128),(300,116),(280,126)]), NEVE, 2, 0)
    corta(R, F([(310,154,1),(330,162),(338,196),(356,232,1),(264,232,1),(282,196),(290,162)], '#000'), AMA, 6, 2); corta(R, ret(306, 226, 8, 24, 3), MA3, 3, .8); corta(R, el(310, 252, 9), MA3, 3, 1.2); corta(R, ret(258, 226, 104, 10, 4), '#d99a2a', 3, 1); R.tinta(arc(310, 200, 70, -28, 28, 4, c=VM)+arc(310, 200, 70, 152, 208, 4, c=VM)+arc(310, 200, 84, -24, 24, 3.4, c=VM)+arc(310, 200, 84, 156, 204, 3.4, c=VM))
    marmota(R, 310, CHAO+54, .325, False)
def c12(R):
    serra(R, [(64,CHAO+8),(64,214),(140,128),(214,202),(310,86),(420,206),(492,142),(560,220),(560,CHAO+8)], '#a8512a', 5); corta(R, el(226, 74, 36), AMA, 4, 2.2); 
    for a, b, w in ((140,128,.7),(492,142,.7)): corta(R, g(Z([(-44,62),(0,0),(46,60),(24,48),(6,68),(-16,50)]), a, b+2, w), NEVE, 2, 0)
    corta(R, F([(56,CHAO+12,1),(60,262),(200,240),(330,258),(470,236),(566,262),(566,CHAO+12,1)], '#000'), '#e2a56c', 5, 2.4)
    casa(R, 168, 318, 78, 70, '#f2dcae', AZ2); casa(R, 262, 300, 70, 88, VM, AMA, porta=BR); casa(R, 452, 318, 88, 72, '#cfe3a8', VM)
    corta(R, ret(340, 168, 44, 138), BR, 4, 1.8); corta(R, Z([(332,170),(362,118),(392,170)]), AZ, 5, 2); corta(R, el(362, 196, 15), AMA, 2, 1.2); R.tinta(tr([(362,196,1),(362,186,1)], 2.6, n=2, c=TI)+tr([(362,196,1),(370,199,1)], 2.6, n=2, c=TI)); pinheiro(R, 102, 324, .7, neve=False); folhagem(R, 536, CHAO+2, .95, LAR, AMA); folhagem(R, 394, CHAO+2, .5, VM, LAR)
    # bandeirolas
    R.camada(tr([(172,236,1),(262,246),(362,176,1)], 2)+tr([(362,176,1),(420,232),(452,232,1)], 2), TI, 2, borda=.2)
    for i, (a, b) in enumerate(((192,241),(216,245),(240,246),(286,240),(310,226),(334,203),(384,202),(408,224),(430,232))): corta(R, Z([(a-8,b),(a+8,b),(a,b+18)]), (VM, AMA, VERDE, AZ2)[i % 4], 2, .8)
    raposa(R, 196, CHAO+56, .42); marmota(R, 310, CHAO+58, .46); alce(R, 440, CHAO+54, .40); corta(R, ret(362, CHAO+52, 156, 18, 3), '#a5744c', 4, 1.6)
CENAS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12]

def tx_(t, x, y, tam, cor):
    """Uma letra impressa (Fraunces), em curvas: a imagem não depende de fonte instalada."""
    return letras(t, x, y, tam, cor)
_F = {}
def letras(t, x, y, tam, cor, peso=800, meio=True):
    from fontTools.ttLib import TTFont; from fontTools.pens.svgPathPen import SVGPathPen
    if peso not in _F: f = TTFont(Path(__file__).resolve().parents[2]/f'fontes/fraunces-latin-{peso}-normal.woff2'); _F[peso] = (f, f.getGlyphSet(), f.getBestCmap())
    f, gs, cm = _F[peso]; e = tam/f['head'].unitsPerEm; nomes = [cm[ord(c)] for c in t]; larg = sum(gs[n].width for n in nomes)*e; cx = x-larg/2 if meio else x; o = ''
    for n in nomes: pen = SVGPathPen(gs); gs[n].draw(pen); o += f'<path transform="translate({cx:.2f} {y}) scale({e:.5f} {-e:.5f})" d="{pen.getCommands()}" fill="{cor}"/>'; cx += gs[n].width*e
    return o

def livro(R, a):
    """O livro aberto: capa azul, miolo em camadas e duas páginas com o vinco."""
    pag, _, _, _ = COR[a]
    corta(R, Z([(6,438),(614,438),(572,CHAO-26),(48,CHAO-26)]), AZ, 5, 2)
    for k in (2, 1): R.camada(Z([(22-k*3,430-k*0+k*2),(310,436+k*2),(598+k*3,430+k*2),(560,CHAO-20),(60,CHAO-20)]), '#e4dfd0' if k == 2 else BR, 1.4, borda=.5)
    R.camada(F([(22,428,1),(160,420),(309,434,1),(309,CHAO-18,1),(180,CHAO-24),(62,CHAO-20,1)], '#000'), pag, 2, tom=(0, 1.02, .84)); R.camada(F([(598,428,1),(460,420),(311,434,1),(311,CHAO-18,1),(440,CHAO-24),(558,CHAO-20,1)], '#000'), pag, 2, tom=(0, .84, 1.02))
    R.tinta(f'<path d="M310 {CHAO-18}V434" stroke="#1b2536" stroke-width="1.6" opacity=".5"/>')

def fazer(n, esc=1.5, q=82):
    a = (n-1)//3; P_ = Peca(); CENAS[n-1](P_); nn = f'{n:02d}'
    def toca(R, f=None):
        for o in P_.ops:
            m = f(o[1]) if f else o[1]
            if o[0] == 't': R.tinta(m)
            else: k = dict(o[4]); k.pop('borda', None) if 0 else None; R.camada(m, o[2], o[3], **k)
    def sombra(R, f=1.): R.tinta(f'<path d="M92 {CHAO+6}L528 {CHAO+6}L566 {CHAO+50}L150 {CHAO+50}Z" fill="#1b2536" opacity="{.13*f}"/>')
    def abas(R):  # as abas coladas na página, que seguram as peças de pé
        for x in (120, 250, 372, 500): corta(R, Z([(x-16, CHAO+2), (x+16, CHAO+2), (x+21, CHAO+15), (x-18, CHAO+15)]), COR[a][1], 1, 1)
    novo = lambda s: Relevo(W, H, '#fff', esc, None, s, True)
    # de pé
    R = novo(n); livro(R, a); sombra(R); abas(R); toca(R); r, al = R.fim(); grava(r, str(IMG/f'cena-{nn}-pronto.webp'), al, q)
    # meio erguida: as mesmas peças, inclinadas para trás, com a luz mais fraca perto da dobra
    R = novo(n); livro(R, a); sombra(R, 1.5); abas(R); f = lambda m: f'<g transform="translate(0 {CHAO+14}) matrix(1 0 -.13 .62 0 0) translate(0 {-CHAO-14})">{m}</g>'; toca(R, f); R.tom(f(ret(60, CHAO-130, 520, 150)), .84, 16); r, al = R.fim(); grava(r, str(IMG/f'cena-{nn}-aberto.webp'), al, q)
    # dobrada: a página em branco com o molde tracejado do que vai subir
    M = Relevo(W, H, '#fff', .5, None, n, True); toca(M); ma = nd.gaussian_filter(M.A, 1.6)[:int((CHAO+20)*.5)]; tra = ''
    for l in contourpy.contour_generator(z=ma).lines(.5):
        if len(l) > 50: l = l*2; z = nd.gaussian_filter1d(l, 1.6, axis=0, mode='nearest')[::3]; tra += f'<path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in z)+f'" fill="{COR[a][3]}" fill-opacity=".20" stroke="{AZ2}" stroke-width="3" stroke-dasharray="9 7" stroke-linejoin="round" stroke-linecap="round"/>'
    # por dentro, o contorno do que fica à vista de cada peça grande, mais leve
    buf = np.zeros((int(H*.5), int(W*.5)), int)
    for k, o in enumerate(P_.ops, 1):
        if o[0] != 't': q_ = raster(W, H, o[1], .5)[..., 3]; buf[q_[:buf.shape[0], :buf.shape[1]] > .5] = k
    for k in range(1, len(P_.ops)+1):
        mk = buf == k
        if 260 < mk.sum() < .8*(ma > .5).sum():
            for l in contourpy.contour_generator(z=nd.gaussian_filter(mk.astype(float), 1.2)[:ma.shape[0]]).lines(.5):
                if len(l) > 26: z = nd.gaussian_filter1d(l*2, 1.4, axis=0, mode='nearest')[::3]; tra += '<path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in z)+f'" fill="none" stroke="{AZ2}" stroke-width="1.5" stroke-opacity=".5" stroke-linejoin="round"/>'
    R = novo(n); livro(R, a); R.tinta(f'<path d="M92 {CHAO+10}H528" stroke="{AZ2}" stroke-width="2.4" stroke-dasharray="9 7"/>'); rr, al = R.fim(); tt = raster(W, H, tra, esc); al2 = tt[..., 3]+al*(1-tt[..., 3]); cc = (tt[..., :3]*tt[..., 3:]+rr*(al*(1-tt[..., 3]))[..., None])/np.maximum(al2, 1e-4)[..., None]; grava(cc, str(IMG/f'cena-{nn}-fechado.webp'), al2, q)
if __name__ == '__main__':
    ns = [int(x) for x in sys.argv[1:]] or list(range(1, 13))
    with ProcessPoolExecutor(4) as ex: list(ex.map(fazer, ns))
