"""Papel em relevo: folhas recortadas e empilhadas, sombra suave de luz lateral, vinco, dobra e relevo seco."""
from kit import *; from traco import *
class Relevo:
    def __init__(s, w, h, cor='#efe7d6', esc=2, vb=None, seed=1, alfa=False):
        s.w, s.h, s.e, s.vb = w, h, esc, vb or (0, 0, w, h); s.k = w*esc/s.vb[2]; s.H, s.W = round(h*esc), round(w*esc); s.seed = seed; s.n = 0
        f = ruido((s.H, s.W), 2.6, seed+3, 2)-.5; g_ = ruido((s.H, s.W), 9, seed+4, 3)-.5; s.gr = 1+np.clip(nd.sobel(f, 0)+nd.sobel(f, 1), -1, 1)*.030+g_*.045
        s.A = np.zeros((s.H, s.W), np.float32) if alfa else np.ones((s.H, s.W), np.float32); s.c = np.ones((s.H, s.W, 3), np.float32)*hexa(cor)*(s.gr[..., None] if not alfa else 1)
    def _m(s, svg): return raster(s.w, s.h, svg, s.e, ' '.join(map(str, s.vb)))[..., 3]
    def _box(s, m, g_):
        ys, xs = np.where(m > .02)
        if not len(ys): return None
        g_ = int(g_); return slice(max(0, ys.min()-g_), min(s.H, ys.max()+g_+1)), slice(max(0, xs.min()-g_), min(s.W, xs.max()+g_+1))
    def _janela(s, svg, folga):
        """Região ocupada pela folha, achada numa versão pequena."""
        q = 8; W, H = -(-s.W//q), -(-s.H//q); m = raster(W, H, svg, 1, f'{s.vb[0]} {s.vb[1]} {W*q/s.k} {H*q/s.k}')[..., 3]; ys, xs = np.where(m > 0)
        if not len(ys): return None
        f = int(folga)+q; return slice(max(0, int(ys.min())*q-f), min(s.H, int(ys.max()+1)*q+f)), slice(max(0, int(xs.min())*q-f), min(s.W, int(xs.max()+1)*q+f))
    def camada(s, svg, cor, alt=5, borda=1., sombra=.42, tom=None):
        """Uma folha recortada. alt = altura (px): quanto mais alta, mais longa a sombra. tom=(ângulo, a, b): luz que muda ao longo da folha, como numa dobra."""
        k = s.k; b = s._janela(svg, alt*k*4+12)
        if b is None: return s
        y0, y1, x0, x1 = b[0].start, b[0].stop, b[1].start, b[1].stop; m = raster(x1-x0, y1-y0, svg, 1, f'{s.vb[0]+x0/k} {s.vb[1]+y0/k} {(x1-x0)/k} {(y1-y0)/k}')[..., 3]; s.n += 1; dx, dy = .55*alt*k, .85*alt*k
        for sg, f, d_ in ((alt*k*.75, sombra, 1), (alt*k*.2+.6, sombra*.55, .35)):
            sh = nd.shift(nd.gaussian_filter(m, sg), (dy*d_, dx*d_), order=1, mode='nearest'); t = 1-f*sh*(1-m); s.c[b] *= t[..., None]
            if s.A.min() < 1: s.A[b] = np.maximum(s.A[b], f*sh*.8*(1-m)*(s.A[b] < .99)+0) if False else s.A[b]
        D = np.clip(nd.distance_transform_edt(m > .5)/(1.5*k*borda+.8), 0, 1).astype(np.float32); hgt = nd.gaussian_filter(D, .7); gy, gx = np.gradient(hgt); lz = np.clip((gx*.55+gy*.85)*1.1, -.35, .4)
        r = np.random.default_rng(s.seed*100+s.n); of = tuple(int(v) for v in r.integers(-60, 60, 2)); gr = s.gr[np.ix_((np.arange(y0, y1)-of[0]) % s.H, (np.arange(x0, x1)-of[1]) % s.W)]; q = hexa(cor)*(gr*(1+lz))[..., None]
        if tom:
            a, t0, t1 = tom; yy, xx = np.mgrid[0:m.shape[0], 0:m.shape[1]]; p_ = xx*math.cos(math.radians(a))+yy*math.sin(math.radians(a)); on = m > .5; lo, hi = (p_[on].min(), p_[on].max()) if on.any() else (0, 1); q = q*(t0+(t1-t0)*np.clip((p_-lo)/(hi-lo+1e-6), 0, 1))[..., None]
        s.c[b] = mistura(s.c[b], q.astype(np.float32), m); s.A[b] = np.maximum(s.A[b], m); return s
    def seco(s, svg, f=1., larg=1.6, dentro=None):
        """Relevo seco: a forma sobe sem mudar de cor. f negativo afunda."""
        m = nd.gaussian_filter(s._m(svg), larg*s.k*.5); gy, gx = np.gradient(m); l = np.clip((gx*.55+gy*.85)*f*1.5*s.k*larg*.5, -.38, .38)
        if dentro is not None: l = l*s._m(dentro)
        s.c *= (1+l)[..., None]; return s
    def tinta(s, svg):
        """Tinta impressa, lisa e opaca: aqui mora a informação."""
        r = raster(s.w, s.h, svg, s.e, ' '.join(map(str, s.vb))); s.c = mistura(s.c, r[..., :3]*(.6+.4*s.gr)[..., None], r[..., 3]); s.A = np.maximum(s.A, r[..., 3]); return s
    def tom(s, svg, f, borra=6):
        m = nd.gaussian_filter(s._m(svg), borra*s.k); s.c *= (1+(f-1)*m)[..., None]; return s
    def fim(s): return np.clip(s.c, 0, 1), s.A
def buraco(w, h, furo): return f'<path fill-rule="evenodd" fill="#000" d="M-20 -20H{w+20}V{h+20}H-20Z{furo}"/>'
def dd(pts, n=14): return d(curva(pts, True, n), True)
