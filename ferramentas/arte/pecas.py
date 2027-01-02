"""Os bichos soltos, a vila da abertura, a marca, os selos, a prateleira e as molduras de papel cortado do jogo.
Uso: python3 ferramentas/arte/pecas.py [nome ...]"""
import sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, str(Path(__file__).parent))
from cenas import *
def sai(R, nome, q=86, tam=None, alfa=True): r, al = R.fim(); return grava(r, str(IMG/nome), al if alfa else None, q, tam)
def solta(w, h, esc=1.5, vb=None, seed=1): return Relevo(w, h, '#fff', esc, vb, seed, True)

def marmotas(h):
    R = solta(440, 480, 1.5, (-208, -414, 400, 436)); marmota(R, 0, 0, 1, humor=h); sai(R, f'groundhog{"-"+h if h else ""}.webp')
def outros(_):
    R = solta(360, 480, 1.3, (-142, -452, 345, 460)); raposa(R, 0, 0, 1); sai(R, 'raposa.webp')
    R = solta(460, 480, 1.3, (-214, -384, 428, 446)); alce(R, 0, 0, 1); corta(R, ret(-196, -6, 392, 46, 5), '#a5744c', 7, 2.4); sai(R, 'alce.webp')
def retrato(k):
    """Retrato: o bicho saindo de uma janela de papel com as bordas recortadas."""
    quem, h = k; R = solta(200, 200, 2, (-110, -110, 220, 220)); ceu, chao = {'groundhog': ('#a9c8da', NEVE), 'raposa': ('#b9d79a', VERDE), 'alce': ('#f2cf8d', '#dfae5c')}[quem]
    corta(R, engrenagem(0, 0, 104, 18, .05, 0), AZ, 4, 2); R.camada(el(0, 0, 90), ceu, 2); corte = lambda m: f'<clipPath id="c"><path d="M-110 -110H110V30A90 90 0 0 1 -110 30Z"/></clipPath><g clip-path="url(#c)">{m}</g>'
    class J:  # o corpo fica atrás do círculo de baixo; a cabeça pode sair por cima
        def camada(s, m, cor, alt=5, **kw): R.camada(f'<clipPath id="c"><path d="M-110 -112H110V8L90 8A90 90 0 0 1 -90 8L-110 8Z"/></clipPath><g clip-path="url(#c)">{m}</g>', cor, alt, **kw)
        def tinta(s, m): R.tinta(f'<clipPath id="c"><path d="M-110 -112H110V8L90 8A90 90 0 0 1 -90 8L-110 8Z"/></clipPath><g clip-path="url(#c)">{m}</g>')
    if quem == 'groundhog': marmota(J(), 0, 246, .78, humor=h)
    if quem == 'raposa': raposa(J(), 0, 236, .72)
    if quem == 'alce': alce(J(), 0, 122, .47)
    sai(R, f'retrato-{quem}{"-"+h if h else ""}.webp')
def logo(_):
    """Groundhog.cast em letras de papel, com a faixa do cachecol embaixo. O tamanho sai da largura de cada palavra."""
    from fontTools.ttLib import TTFont
    f = TTFont(Path(__file__).resolve().parents[2]/'fontes/fraunces-latin-800-normal.woff2'); cm = f.getBestCmap(); gs = f.getGlyphSet()
    lg = lambda t, tam: sum(gs[cm[ord(c)]].width for c in t)*tam/f['head'].unitsPerEm
    tam = 1036/(lg('Groundhog', 1)+.72*lg('.cast', 1)); R = solta(1100, 260, 1.2); x = 28+lg('Groundhog', tam)+6
    corta(R, letras('Groundhog', 28, 150, tam, '#000', 800, False), AZ, 7, 5); corta(R, letras('.cast', x, 150, tam*.72, '#000', 800, False), '#c04a1c', 6, 4)
    R.camada(F([(40,214),(300,203),(560,212),(820,202),(1070,211),(1068,221),(820,213),(560,223),(300,214),(42,224)], '#000'), VM, 3)
    for x in range(70, 1070, 62): R.tinta(tr([(x, 208, 1), (x+4, 218, 1)], 7, n=2, c=AMA))
    sai(R, 'logo.webp', 90)
def vila(_):
    """A abertura: a cidade de Seis Semanas inteira de pé no livro, do inverno (à esquerda) ao outono."""
    R = solta(1500, 900, 1); cx = 1000
    c_ = lambda *q: corta(R, *q)
    corta(R, el(1180, 212, 108), AMA, 8, 4); R.camada(el(1180, 212, 82), '#f7d472', 3)
    corta(R, Z([(560,640),(560,420),(690,250),(790,390),(930,160),(1070,400),(1080,640)]), AZ2, 8, 3.4)
    for a, b, w in ((690,250,1.5),(930,160,2)): corta(R, g(Z([(-44,62),(0,0),(46,60),(24,48),(6,68),(-16,50)]), a, b+2, w), NEVE, 3, 0)
    corta(R, Z([(1040,640),(1120,430),(1210,520),(1330,330),(1462,500),(1462,640)]), '#c8562a', 7, 3.4)
    corta(R, F([(540,700,1),(545,520),(700,470),(880,520),(1000,500),(1000,700,1)], '#000'), NEVE2, 7, 3.4); corta(R, F([(990,700,1),(990,500),(1150,530),(1320,480),(1476,540),(1476,700,1)], '#000'), '#dd8a45', 7, 3.4)
    for q in ((600,566,1.35),(668,540,1.),(560,620,1.1)): pinheiro(R, *q)
    casa(R, 776, 612, 150, 130, '#f2dcae', VM, True); corta(R, ret(862, 372, 84, 250), BR, 6, 2.6); corta(R, Z([(848,376),(904,268),(960,376)]), AZ, 7, 2.6); corta(R, el(904, 424, 28), AMA, 3, 1.6); R.tinta(tr([(904,424,1),(904,404,1)], 4, n=2, c=TI)+tr([(904,424,1),(919,430,1)], 4, n=2, c=TI)+ret(890, 480, 28, 42, 12, AZ)); casa(R, 1046, 616, 130, 120, '#b8402a', AMA, porta=BR); casa(R, 1210, 606, 150, 120, '#cfe3a8', AZ2)
    folhagem(R, 1330, 620, 1.4, LAR, AMA); folhagem(R, 1430, 640, 1.25, VM, LAR); folhagem(R, 1128, 640, .8, AMA, LAR)
    R.camada(tr([(776,404,1),(840,420),(904,300,1)], 3)+tr([(904,300,1),(980,420),(1046,424,1)], 3)+tr([(1046,424,1),(1130,452),(1210,408,1)], 3), TI, 2, borda=.2)
    for i, (a, b) in enumerate(((800,412),(830,418),(866,380),(888,336),(924,344),(952,390),(986,414),(1022,426),(1074,436),(1104,446),(1136,446),(1168,432),(1194,416))): corta(R, Z([(a-12,b),(a+12,b),(a,b+28)]), (VM, AMA, VERDE, AZ2, LAR)[i % 5], 3, 1.2)
    # o livro, grande
    corta(R, Z([(430,880),(1494,880),(1470,606+30),(520,636)]), AZ, 9, 3.4); 
    for k in (2, 1): R.camada(Z([(452-k*4,866+k*3),(cx-10,876+k*2),(1480,866+k*3),(1452,644),(542,644)]), '#e4dfd0' if k == 2 else BR, 2, borda=.6)
    R.camada(F([(452,864,1),(720,846),(cx-12,872,1),(cx-12,650,1),(760,640),(544,646,1)], '#000'), NEVE, 3, tom=(0, 1.02, .86)); R.camada(F([(1480,864,1),(1230,846),(cx-8,872,1),(cx-8,650,1),(1230,640),(1450,646,1)], '#000'), '#f3cfa6', 3, tom=(0, .86, 1.02))
    R.tinta(f'<path d="M{cx-10} 650V872" stroke="#1b2536" stroke-width="2.4" opacity=".5"/>'+Lx([(560,812),(700,770),(860,800),(1000,760),(1160,800),(1310,770),(1400,800)], BR, 30)+Lx([(560,812),(700,770),(860,800),(1000,760),(1160,800),(1310,770),(1400,800)], '#8fb0c2', 4, 'stroke-dasharray="14 13"'))
    pinheiro(R, 560, 760, 1.25); pinheiro(R, 500, 812, 1.); florzinha(R, 1426, 830, 1.5, VM); florzinha(R, 1390, 846, 1.2, AMA); raposa(R, 760, 830, .62); alce(R, 1290, 812, .62); corta(R, ret(1168, 808, 244, 32, 5), '#a5744c', 6, 2)
    r = random.Random(5); R.camada(''.join(el(r.uniform(556, 930), r.uniform(60, 520), r.uniform(3.4, 6.5)) for _ in range(34)), '#ffffff', 4)
    for q in ((1310,190,1.1,30,LAR),(1400,120,1.0,120,VM),(1430,260,1.1,200,AMA),(1360,290,.9,80,VM),(1060,90,.9,-30,AMA)): folha_o(R, *q)
    sai(R, 'vila.webp', 82)
def mesa(n):
    R = solta(240, 240, 1.4, (-60, -60, 120, 120), seed=3); c = lambda m, co, a=3, b=1.4, **k: corta(R, m, co, a, b, **k)
    if n == 'oficina':
        c(Z([(-46,18),(46,18),(46,28),(-46,28)]), '#a5744c'); c(ret(-38,26,9,26)+ret(29,26,9,26), '#8a5a38'); c(g(ret(-32,-40,54,52,3), 0, 0, 1, -4), BR); R.tinta(g(Lx([(-26,2),(-14,-12),(-4,-2),(8,-26),(16,-20)], VM, 4)+tr([(-27,8,1),(17,8,1)], 2, n=2, c=AZ), 0, 0, 1, -4)); c(g(Z([(-4,-34),(4,-34),(4,22),(0,32),(-4,22)]), 36, -12, 1, 24), AMA); c(g(Z([(-4,22),(4,22),(0,32)]), 36, -12, 1, 24), TI, 1, 0)
    if n == 'revisao':
        for i, (co, r_) in enumerate(((AZ2, -14), (VERDE2, 2), (BR, 14))): c(g(ret(-22,-34,46,62,4), -6+i*6, 4, 1, r_), co)
        R.tinta(g(arc(0,-2,13,-60,220,5,c=VM)+Z([(4,-20),(16,-12),(2,-6)]).replace('#000', VM), 6, 2, 1, 14))
    if n == 'diario':
        c(Z([(-46,-26),(0,-16),(46,-26),(46,30),(0,40),(-46,30)]), AZ); c(Z([(-41,-30),(-1,-20),(-1,33),(-41,24)]), BR, 2, 0, tom=(0, 1.02, .86)); c(Z([(41,-30),(1,-20),(1,33),(41,24)]), BR, 2, 0, tom=(0, .88, 1.02)); R.tinta(''.join(tr([(-34,-14+i*10,1),(-9,-8+i*10,1)], 2.6, n=2, c='#7f93ab') for i in range(4))+''.join(tr([(34,-14+i*10,1),(9,-8+i*10,1)], 2.6, n=2, c='#7f93ab') for i in range(2))+Lx([(10,20),(18,8),(25,14),(34,-2)], VM, 3.6)); c(Z([(22,-29),(30,-31),(30,-4),(26,-9),(22,-3)]), VM, 2, .8)
    if n == 'conquistas': c(Z([(-20,10),(-30,48),(-16,40),(-6,50),(0,16)])+Z([(20,10),(30,48),(16,40),(6,50),(0,16)]), VM); c(engrenagem(0,-8,38,14,.10,0), AMA, 4); c(el(0,-8,25), '#f7d472', 2, 0); c(estrela(0,-8,18,8), VM, 2, 1)
    if n == 'diagnostico':
        for a, b, r_ in ((-22,26,-16),(14,10,14),(-14,-20,-10)): c(g(el(0,6,15,12)+''.join(el(-16+j*10.8,-12-(4 if j in (1,2) else 0),5,7) for j in range(4)), a, b, .92, r_), AZ2)
    if n == 'certificado': c(ret(-46,-32,92,62,3), BR); R.tinta(f'<rect x="-40" y="-26" width="80" height="50" fill="none" stroke="{AZ2}" stroke-width="2"/>'+tr([(-22,-14,1),(22,-14,1)], 4.6, n=2, c=AZ)+tr([(-28,-2,1),(28,-2,1)], 2.4, n=2, c='#7f93ab')+tr([(-28,6,1),(4,6,1)], 2.4, n=2, c='#7f93ab')); c(Z([(18,18),(14,48),(24,40),(32,49),(36,18)]), VM); c(engrenagem(26,16,16,12,.12,0), AMA); c(estrela(26,16,8,3.6), VM, 1, 0)
    sai(R, f'mesa/{n}.webp')
SELOS = {'primeira': (1, CEU), 'ato-1': (11, AZ2), 'ato-2': (6, VERDE), 'ato-3': (8, '#d99a2a'), 'ato-4': (12, '#b84f22'), 'bancada': (4, AMA), 'provas': ('py', AZ2), 'transferir': (3, VERDE2), 'calibrado': ('alvo', LAR), 'revisao': (2, CEU), 'sequencia': ('3', VM), 'projeto': ('estrela', AZ), 'oficina': (10, VERDE2)}
def selo(k):
    """Selo: uma flor de papel dobrado, com fitas, e a figura no centro."""
    o, cor = SELOS[k]; R = solta(154, 160, 2, (-72, -66, 144, 150), seed=5)
    corta(R, Z([(-22,30),(-34,68),(-18,59),(-6,72),(2,30)])+Z([(22,30),(34,68),(18,59),(6,72),(-2,30)]), VM if cor != VM else AZ, 3, 1.6); n = 16
    for i in range(n): a, b, m = (2*math.pi*(i+j)/n for j in (0, 1, .5)); corta(R, Z([(0,0),(62*math.cos(a),62*math.sin(a)),(56*math.cos(m),56*math.sin(m)),(62*math.cos(b),62*math.sin(b))]), cor, 1.6, .8 if i % 2 else 0, tom=(math.degrees(m)+90, 1.14, .86))
    corta(R, el(0, 0, 46), '#f8f1de', 4, 2)
    if isinstance(o, int): ic(R, o)
    elif o == 'alvo': corta(R, el(0,0,34), VM, 2, 1); corta(R, el(0,0,23), BR, 2, 0); corta(R, el(0,0,12), VM, 2, 0); corta(R, g(Z([(-2.5,-46),(2.5,-46),(2.5,0),(0,6),(-2.5,0)]), 0, 0, 1, 38), AZ, 4, 1)
    elif o == 'estrela': corta(R, estrela(0, 2, 38, 17), AMA, 4, 2); corta(R, estrela(0, 2, 22, 10), LAR, 2, 0)
    elif o == 'py': corta(R, letras('{ }', 0, 15, 48, '#000'), AZ, 4, 1.4)
    else: corta(R, letras(o, 0, 21, 62, '#000'), AZ, 4, 1.6)
    sai(R, f'selos/{k}.webp')

# ---------- molduras: papel cortado à tesoura, com a beirada um pouco torta ----------
def torto(x0, y0, x1, y1, amp, seed, passo=17):
    r = random.Random(seed); p = []
    for (ax, ay), (bx, by) in (((x0,y0),(x1,y0)), ((x1,y0),(x1,y1)), ((x1,y1),(x0,y1)), ((x0,y1),(x0,y0))):
        n = max(2, round(math.hypot(bx-ax, by-ay)/passo))
        for i in range(n): u = i/n; j = r.uniform(-amp, amp) if 0 < i else 0; p.append((ax+(bx-ax)*u+(j if ax == bx else 0), ay+(by-ay)*u+(j if ay == by else 0)))
    return Z(p)
def caixa(nome, papel, beira, esp, alt=5, tracejo=None, seed=1, fio=None):
    """Folha 240×240 com 40 de fatia: serve de nove partes para qualquer tamanho."""
    R = solta(240, 240, 1, seed=seed)
    if beira: R.camada(torto(9, 8, 228, 226, 1.8, seed), beira, alt, borda=.7); R.camada(torto(9+esp, 8+esp, 228-esp, 226-esp, 1.2, seed+1), papel, 2, borda=.6, sombra=.3)
    else: R.camada(torto(9, 8, 228, 226, 1.8, seed), papel, alt, borda=.9)
    if tracejo: R.tinta(f'<rect x="{13+esp}" y="{12+esp}" width="{211-2*esp}" height="{210-2*esp}" rx="3" fill="none" stroke="{tracejo}" stroke-width="2.4" stroke-dasharray="9 7"/>')
    # o miolo fica liso: ele estica com a caixa, e o grão viraria risco
    r_, al = R.fim(); g_ = np.clip((np.minimum.reduce([*np.meshgrid(np.minimum(np.arange(240), 239-np.arange(240)), np.minimum(np.arange(240), 239-np.arange(240)))])-(14+esp))/8, 0, 1)[..., None]
    if tracejo: g_ = g_*(np.minimum.reduce([*np.meshgrid(np.minimum(np.arange(240), 239-np.arange(240)), np.minimum(np.arange(240), 239-np.arange(240)))]) > 24)[..., None]
    grava(r_*(1-g_)+hexa(papel)*g_, str(IMG/nome), al, 92)
def molduras(_):
    CL = '#fffdf6'
    caixa('cx-linha.webp', CL, '#a9bac2', 5, 4); caixa('cx-forte.webp', CL, AZ, 7, 5, seed=3); caixa('cx-certa.webp', '#f2f8e8', '#4f7a38', 7, 5, seed=5); caixa('cx-errada.webp', '#fdf1e9', '#b8402a', 5, 5, '#b8402a', seed=7); caixa('cx-pontos.webp', CL, None, 0, 4, AZ2, seed=9)
    caixa('btn-linha.webp', CL, AZ, 9, 4, seed=13)
    # botões: uma fita de papel com dobra na ponta; três partes, o meio repete
    for nome, cor, dob in (('btn', '#a8431b', '#7c2f11'), ('btz', AZ, '#14233a')):
        R = solta(360, 72, 1.5, seed=4); R.camada(Z([(10,14),(30,10),(30,62),(4,66),(14,40)]), dob, 3, borda=.7); R.camada(Z([(350,14),(330,10),(330,62),(356,66),(346,40)]), dob, 3, borda=.7); R.camada(torto(22, 5, 338, 60, 1.3, 11, 22), cor, 4, borda=.8); im = sai(R, '../ferramentas/arte/.bt.png')
        L, A = im.size; f = lambda a, b, n: im.crop((a, 0, b, A)).save(IMG/n, quality=92, method=5); f(0, 60, f'{nome}-ini.webp'); f(60, L-60, f'{nome}-meio.webp'); f(L-60, L, f'{nome}-fim.webp')
    (Path(__file__).parent/'.bt.png').unlink()
    R = solta(300, 300, 1, seed=6); R.camada(torto(8, 8, 290, 288, 2.2, 21, 20), '#fffdf6', 5, borda=1); sai(R, 'pagina.webp', 90)
    # etiqueta "você está aqui": um marcador de página
    R = solta(260, 64, 1.5, seed=8); corta(R, Z([(6,8),(252,6),(236,31),(254,57),(6,56)]), '#a8431b', 4, 1.6); sai(R, 'etiqueta.webp', 90)
    # o mesmo papel de fundo em toda a página, sem emenda
    t = 512; f = sum(nd.gaussian_filter(np.random.default_rng(s_).random((t, t)), sg, mode='wrap')*k for s_, sg, k in ((1, .8, 1.), (2, 2.4, 2.2), (3, 14, 9))); f = (f-f.mean())/f.std(); luz = 1+np.clip(nd.sobel(f, 0, mode='wrap')+nd.sobel(f, 1, mode='wrap'), -6, 6)*.0022+f*.004
    grava(hexa('#eef1ec')*luz[..., None], str(IMG/'papel.webp'), None, 80)
    # a fibra da folha: grão e fios curtos, só em sombra, para pousar sobre qualquer cor de papel
    r = random.Random(12); m = ''
    for i in range(190):
        x, y, a, L = r.uniform(0, t), r.uniform(0, t), r.uniform(0, 360), r.uniform(8, 30); p = [(0, 0), (L*.5, r.uniform(-4, 4)), (L, r.uniform(-3, 3))]
        for dx in (-t, 0, t):
            for dy in (-t, 0, t): m += g(Lx(p, '#000', r.choice((.7, .9, 1.2)), f'opacity="{(.35, .6, .85)[i % 3]}"'), x+dx, y+dy, 1, a)
    fio = raster(t, t, m, 1)[..., 3]; grao = np.clip(-nd.sobel(f, 0, mode='wrap')-nd.sobel(f, 1, mode='wrap'), 0, 6)
    grava(np.ones((t, t, 3))*hexa('#5a4a30'), str(IMG/'fibra.webp'), np.clip(grao*.0065+fio*.13, 0, .2), 70)
def faixas(a):
    """O rodapé de cada parte: o chão da estação, de ponta a ponta do livro."""
    R = solta(1200, 170, 1, seed=20+a); ceu, chao = (('#c3d7e0', NEVE), ('#b4d48c', '#9cc272'), ('#f0cb6c', '#e2b956'), ('#dc9360', '#c8743f'))[a]; r = random.Random(a)
    corta(R, F([(-20,180,1),(-20,96),(180,70),(420,104),(660,72),(900,102),(1220,74),(1220,180,1)], '#000'), ceu, 5, 2)
    xs = [40+i*88+r.uniform(-22, 22) for i in range(13)]
    for i, x in enumerate(xs):
        e = r.uniform(.5, .78); y = 138+r.uniform(-8, 8)
        if a == 0: pinheiro(R, x, y, e)
        elif a == 1: florzinha(R, x, y+6, e*1.9, (VM, '#e58fa5', AMA)[i % 3]) if i % 3 else folhagem(R, x, y, e*.85, '#86ad5c', VERDE2)
        elif a == 2: florzinha(R, x, y+6, e*2, (AMA, BR)[i % 2], 46) if i % 3 else folhagem(R, x, y, e*.9, VERDE2, '#3f6b3a')
        else: folhagem(R, x, y, e*.95, (LAR, AMA, VM)[i % 3], (VM, LAR, AMA)[i % 3])
    corta(R, F([(-20,190,1),(-20,134),(200,146),(440,130),(700,148),(960,130),(1220,144),(1220,190,1)], '#000'), chao, 5, 2); sai(R, f'ato-{a+1}.webp', 80)
def social(_):
    R = Relevo(1200, 630, '#cfe0e8', 1, None, 3)
    class D:
        def camada(s, m, *a, **k): R.camada(g(m, -90, 10, .70), *a, **k)
    v = Image.open(IMG/'vila.webp').convert('RGBA').resize((1120, 672), Image.LANCZOS); r, _ = R.fim(); base = Image.fromarray((r*255).astype(np.uint8)).convert('RGBA'); base.alpha_composite(v.crop((300, 30, 1120, 660)), (390, 0))
    m = Image.open(IMG/'groundhog.webp').convert('RGBA'); m.thumbnail((400, 400)); base.alpha_composite(m, (646, 216)); l = Image.open(IMG/'logo.webp').convert('RGBA'); l = l.resize((560, int(560*l.height/l.width)), Image.LANCZOS)
    c = raster(1200, 630, letras('Séries temporais,', 60, 290, 50, TI, 800, False)+letras('jogando', 60, 346, 50, TI, 800, False)+letras('Holt-Winters, ARIMA e Prophet', 60, 404, 27, TI, 600, False)+letras('Code Fauna · grátis', 60, 560, 27, '#a8431b', 800, False), 1); c = Image.fromarray((c*255).astype(np.uint8))
    p = Relevo(660, 630, '#fff', 1, None, 8, True); p.camada(Z([(-20,-20),(560,-20),(540,90),(566,210),(538,330),(562,450),(536,560),(552,660),(-20,660)]), '#fffdf6', 7); pr, pa = p.fim(); pg = Image.fromarray((np.dstack([pr, pa])*255).astype(np.uint8)); base.alpha_composite(pg, (0, 0)); base.alpha_composite(c); base.alpha_composite(l, (24, 76)); base.convert('RGB').save(IMG/'og.jpg', quality=88)
def icones(_):
    R = Relevo(512, 512, AMA, 1, (-118, -424, 236, 236), 3); R.camada(f'<rect x="-106" y="-412" width="212" height="212" rx="40"/>', '#a9c8da', 4) if 0 else None; marmota(R, 0, 0, 1); im = Image.fromarray((R.fim()[0]*255).astype(np.uint8))
    im.save(IMG/'icone-512.png', optimize=True); [im.resize((t, t), Image.LANCZOS).save(IMG/n, optimize=True) for t, n in ((192, 'icone-192.png'), (180, 'apple-touch-icon.png'), (32, 'favicon-32.png'))]
TAREFAS = [(marmotas, h) for h in ('', 'pisca', 'feliz', 'preocupa')]+[(outros, 0), (logo, 0), (vila, 0), (molduras, 0), (icones, 0)]+[(retrato, k) for k in (('groundhog',''),('groundhog','feliz'),('groundhog','preocupa'),('raposa',''),('alce',''))]+[(mesa, n) for n in ('oficina','revisao','diario','conquistas','diagnostico','certificado')]+[(selo, k) for k in SELOS]+[(faixas, a) for a in range(4)]
def _um(t): t[0](t[1])
if __name__ == '__main__':
    so = sys.argv[1:]; ts = [t for t in TAREFAS if not so or t[0].__name__ in so]
    with ProcessPoolExecutor(4) as ex: list(ex.map(_um, ts))
    if not so or 'social' in so: social(0)
