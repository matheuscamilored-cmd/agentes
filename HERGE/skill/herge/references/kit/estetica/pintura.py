# ESTILO PINTURA SOMBREADA (pedido do Teus 18/12/2026 11h46, referências: ícone do olho, porta entreaberta, telefone,
# rochedo com farol, câmera com flash, lanterna; e a abertura do Resident Evil Village, da Platige Image).
# Fundo quase preto azulado, UMA luz dourada forte por cena, toque de vermelho, pincelada seca raspada nas partes
# acesas, brilho granulado, formas em facetas (como papel dobrado), papel/tela suja por cima.
import math, random, os
import numpy as np, cairo
W, H = 1080, 1920
D = os.path.dirname(os.path.abspath(__file__))
# rampa de luz: do breu ao dourado estourado
BLACK = '#04060b'; NIGHT = '#0a0e17'; NIGHT2 = '#121826'; SHADE = '#1a120d'; UMBER = '#3d2312'; BRONZE = '#7a4318'
COPPER = '#b8631f'; AMBER = '#e8932f'; GOLD = '#ffc45a'; HOT = '#ffe7a8'; RED = '#d8261a'; RED2 = '#8f140e'
TEAL = '#6fd6bf'; TEAL2 = '#1d5a5a'; CREAM = '#efd9a8'
RAMP = [(0.0, BLACK), (0.18, SHADE), (0.36, UMBER), (0.55, BRONZE), (0.7, COPPER), (0.82, AMBER), (0.92, GOLD), (1.0, HOT)]

def hexc(h, a=1.0):
    h = h.lstrip('#'); return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a)
def src(c, h, a=1.0): c.set_source_rgba(*hexc(h, a))
def mix(a, b, k):
    A, B = hexc(a), hexc(b); return '#%02x%02x%02x' % tuple(int(255 * (A[i] * (1 - k) + B[i] * k)) for i in range(3))
def ramp(v):
    v = min(1.0, max(0.0, v))
    for (a, ca), (b, cb) in zip(RAMP, RAMP[1:]):
        if v <= b: return mix(ca, cb, (v - a) / (b - a))
    return RAMP[-1][1]
def rad(c, x, y, r0, r1, stops):
    g = cairo.RadialGradient(x, y, r0, x, y, r1)
    for o, col in stops: g.add_color_stop_rgba(o, *(hexc(col[0], col[1]) if isinstance(col, tuple) and isinstance(col[0], str) else col))
    return g
def lin(c, x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for o, col in stops: g.add_color_stop_rgba(o, *(hexc(col[0], col[1]) if isinstance(col, tuple) else hexc(col)))
    return g
def glow(c, x, y, r, col=GOLD, a=0.8, op=cairo.OPERATOR_ADD):
    c.save(); c.set_operator(op)
    g = cairo.RadialGradient(x, y, 0, x, y, r); cc = hexc(col)
    for o, k in ((0, 1), (0.15, 0.55), (0.4, 0.2), (0.7, 0.06), (1, 0)): g.add_color_stop_rgba(o, cc[0], cc[1], cc[2], a * k)
    c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill(); c.restore()
def rays(c, x, y, ang, spread, L, n, col=GOLD, a=0.25, seed=0):
    """feixes de luz (o facho do farol, o raio do flash), somados"""
    R = random.Random(seed); c.save(); c.set_operator(cairo.OPERATOR_ADD); cc = hexc(col)
    for i in range(n):
        an = ang + (i / max(1, n - 1) - 0.5) * spread + R.uniform(-0.02, 0.02); w = R.uniform(0.01, 0.045)
        g = cairo.LinearGradient(x, y, x + math.cos(an) * L, y + math.sin(an) * L)
        g.add_color_stop_rgba(0, cc[0], cc[1], cc[2], a * R.uniform(0.5, 1)); g.add_color_stop_rgba(1, cc[0], cc[1], cc[2], 0)
        c.move_to(x, y); c.line_to(x + math.cos(an - w) * L, y + math.sin(an - w) * L); c.line_to(x + math.cos(an + w) * L, y + math.sin(an + w) * L)
        c.close_path(); c.set_source(g); c.fill()
    c.restore()
def star(c, x, y, L, n=12, col=GOLD, a=0.9, seed=1):
    """estrela do flash: raios finos e compridos"""
    R = random.Random(seed); c.save(); c.set_operator(cairo.OPERATOR_ADD); cc = hexc(col)
    for i in range(n):
        an = i / n * 2 * math.pi + R.uniform(-0.12, 0.12); l = L * R.uniform(0.45, 1.0); w = R.uniform(4, 9)
        g = cairo.LinearGradient(x, y, x + math.cos(an) * l, y + math.sin(an) * l)
        g.add_color_stop_rgba(0, cc[0], cc[1], cc[2], a); g.add_color_stop_rgba(1, cc[0], cc[1], cc[2], 0)
        px, py = -math.sin(an) * w, math.cos(an) * w
        c.move_to(x + px, y + py); c.line_to(x + math.cos(an) * l, y + math.sin(an) * l); c.line_to(x - px, y - py); c.close_path(); c.set_source(g); c.fill()
    c.restore()

def poly(c, pts):
    c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.close_path()

def facets(c, pts_list, L=(-0.7, -0.7), base=0.55, spread=0.5, seed=0, rim=None):
    """forma em facetas (papel dobrado / pedra lascada): cada faceta pega um tom da rampa conforme vira pra luz.
    pts_list: lista de polígonos; o 'virar' de cada um vem da direção da maior aresta + sorte"""
    R = random.Random(seed)
    for pts in pts_list:
        # normal aproximada: perpendicular da aresta mais comprida, apontando pra fora do centro
        cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts)
        best = max(range(len(pts)), key=lambda i: math.dist(pts[i], pts[(i + 1) % len(pts)]))
        a, b = pts[best], pts[(best + 1) % len(pts)]
        nx, ny = -(b[1] - a[1]), b[0] - a[0]; n = math.hypot(nx, ny) or 1; nx /= n; ny /= n
        mx, my = (a[0] + b[0]) / 2 - cx, (a[1] + b[1]) / 2 - cy
        if nx * mx + ny * my < 0: nx, ny = -nx, -ny
        d = nx * L[0] + ny * L[1]
        v = base + spread * d + R.uniform(-0.12, 0.12)
        poly(c, pts); src(c, ramp(v)); c.fill()

def scratch(c, x0, y0, x1, y1, ang, n, col, a=0.35, L=(20, 90), w=(1.2, 3.5), seed=0):
    """pincel seco raspado: traços curtos numa direção só (usar com clip na forma)"""
    R = random.Random(seed); cc = hexc(col)
    c.save(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        x = R.uniform(x0, x1); y = R.uniform(y0, y1); l = R.uniform(*L); an = ang + R.gauss(0, 0.08)
        c.set_line_width(R.uniform(*w)); c.set_source_rgba(cc[0], cc[1], cc[2], a * R.uniform(0.3, 1))
        c.move_to(x, y); c.line_to(x + math.cos(an) * l, y + math.sin(an) * l); c.stroke()
    c.restore()

def brushstroke(c, pts, w, col, a=1.0, seed=0, taper=True):
    """pincelada de ponta afinada (onda, espuma, contorno)"""
    R = random.Random(seed); cc = hexc(col)
    n = len(pts)
    left, right = [], []
    for i in range(n):
        p0 = pts[max(0, i - 1)]; p1 = pts[min(n - 1, i + 1)]
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]; l = math.hypot(dx, dy) or 1
        u = i / (n - 1); ww = w * (math.sin(math.pi * u) ** 0.6 if taper else 1) * R.uniform(0.85, 1.1)
        left.append((pts[i][0] - dy / l * ww / 2, pts[i][1] + dx / l * ww / 2)); right.append((pts[i][0] + dy / l * ww / 2, pts[i][1] - dx / l * ww / 2))
    c.move_to(*left[0])
    for p in left[1:]: c.line_to(*p)
    for p in reversed(right): c.line_to(*p)
    c.close_path(); c.set_source_rgba(cc[0], cc[1], cc[2], a); c.fill()

# ------------------------------------------------------------------ pós: pincel raspado + grão + tela suja
_T = {}
def _streaks(seed=5, ang=-1.05):
    fn = os.path.join(D, f'_risco2_{W}x{H}_{seed}.npy')
    if os.path.exists(fn): return np.load(fn)
    s = cairo.ImageSurface(cairo.FORMAT_A8, W, H); c = cairo.Context(s)
    R = random.Random(seed); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(26000):
        x = R.uniform(-60, W + 60); y = R.uniform(-60, H + 60); l = R.uniform(8, 60); an = ang + R.gauss(0, 0.16)
        c.set_line_width(R.uniform(0.8, 2.4)); c.set_source_rgba(0, 0, 0, R.uniform(0.1, 0.6))
        c.move_to(x, y); c.line_to(x + math.cos(an) * l, y + math.sin(an) * l); c.stroke()
    s.flush(); a = np.ndarray((H, s.get_stride()), np.uint8, s.get_data())[:, :W].astype(np.float32) / 255.0
    from PIL import Image, ImageFilter
    blur = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14)), np.float32) / 255
    t = (a - blur)                                   # risco claro/escuro em volta da média
    np.save(fn, t.astype(np.float32)); return t
def _speck(seed=6):
    fn = os.path.join(D, f'_grao_{W}x{H}_{seed}.npy')
    if os.path.exists(fn): return np.load(fn)
    from PIL import Image, ImageFilter
    R = np.random.default_rng(seed); n = R.normal(0, 1, (H, W)).astype(np.float32)
    big = np.asarray(Image.fromarray(((R.random((H // 6, W // 6)) * 255)).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32) / 255 - 0.5
    t = n * 0.6 + big * 1.4
    np.save(fn, t.astype(np.float32)); return t

def post(img, vig=0.75, k_scr=0.32, k_spk=0.1, seed=0):
    """img: array BGRA uint8 (1920x1080x4) do cairo; aplica no lugar"""
    import papel as PP
    if 'v' not in _T:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W / 2) / (W * 0.58)) ** 2 + ((yy - H / 2) / (H * 0.56)) ** 2)
        _T['v'] = np.clip(1 - vig * np.clip(r - 0.45, 0, 1) ** 1.3, 0, 1)
        _T['s'] = _streaks(); _T['k'] = _speck(); _T['p'] = PP.paper_tex()
    px = img[..., :3].astype(np.float32)
    lum = px.max(axis=2) / 255.0
    m = np.clip((lum - 0.06) / 0.45, 0, 1) * np.clip((1.08 - lum) / 0.35, 0.25, 1)   # risco forte no meio-tom aceso
    f = 1 + _T['s'] * k_scr * m * 2.2 + _T['k'] * k_spk * m
    f *= 1 + (_T['p'] - 1) * 0.9                                               # tela/papel sujo
    out = px * f[..., None] * _T['v'][..., None]
    img[..., :3] = np.clip(out, 0, 255).astype(np.uint8)
    return img
