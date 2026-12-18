# O ROCHEDO · ESTILO PAPEL (pedido do Teus, 18/12/2026, a partir do ícone novo da página: olho vermelho, porta dourada).
# Papel com textura, 3 famílias de cor (azul quase preto · vermelho-laranja · creme/dourado), silhueta com contraluz,
# traço de pincel afinando nas pontas. Tudo desenhado em código (pycairo + numpy), sem gerador de imagem.
import math, random, os
import numpy as np
import cairo

W, H = 1080, 1920
D = os.path.dirname(os.path.abspath(__file__))

def hexc(h, a=1.0):
    h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (a,)

# ---------------------------------------------------------------- paleta (só estas cores)
INK = '#07090f'      # preto azulado (silhueta, sombra)
NAVY = '#0f1522'     # noite
NAVY2 = '#182235'    # noite com luz
SLATE = '#2a3448'    # névoa, mar sob lua
STEEL = '#46506a'    # brilho frio fraco
RUST = '#4a160f'     # vermelho no escuro
CRIM = '#8f1d16'     # carmim
RED = '#c0321b'      # vermelho
ORANGE = '#e0672a'   # laranja (camisa da expedição na luz)
AMBER = '#f0a04a'    # âmbar (luz de lanterna)
CREAM = '#efd9a8'    # creme (papel aceso, lua)
CREAM2 = '#d8b47c'   # creme na meia-luz
GOLD = '#ffe2a0'     # luz da porta / janela
LIGHT = '#fff4d8'    # o ponto mais claro

def src(c, h, a=1.0):
    c.set_source_rgba(*hexc(h, a)) if isinstance(h, str) else c.set_source_rgba(*(tuple(h[:3]) + ((h[3] * a) if len(h) > 3 else a,)))

def mix(h1, h2, k):
    a, b = hexc(h1), hexc(h2); return tuple(a[i] + (b[i] - a[i]) * k for i in range(3)) + (1.0,)

def lin(c, x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for o, col in stops: g.add_color_stop_rgba(o, *(hexc(col) if isinstance(col, str) else col))
    return g

def rad(c, x, y, r0, r1, stops):
    g = cairo.RadialGradient(x, y, r0, x, y, r1)
    for o, col in stops: g.add_color_stop_rgba(o, *(hexc(col) if isinstance(col, str) else col))
    return g

def glow(c, x, y, r, col=GOLD, a=0.6):
    k = hexc(col) if isinstance(col, str) else col
    c.set_source(rad(c, x, y, 0, r, [(0, k[:3] + (a,)), (0.35, k[:3] + (a * 0.45,)), (1, k[:3] + (0,))]))
    c.arc(x, y, r, 0, 2 * math.pi); c.fill()

# ---------------------------------------------------------------- traço de pincel
def _catmull(pts, step=6.0):
    if len(pts) < 2: return list(pts)
    P = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        L = math.hypot(p2[0] - p1[0], p2[1] - p1[1]); n = max(2, int(L / step))
        for k in range(n):
            u = k / n; u2 = u * u; u3 = u2 * u
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * u + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * u2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * u3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * u + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * u2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * u3)
            out.append((x, y))
    out.append(pts[-1]); return out

def brush(c, pts, w, col=INK, a=1.0, taper=(0.05, 1.0, 0.0), rough=0.18, seed=0, dry=0.0, step=6.0):
    """pincelada: fita que engrossa e afina (taper = largura no começo, no meio e no fim, em fração de w),
    borda um pouco irregular (rough) e, com dry > 0, a ponta abre em fios (pincel seco)."""
    R = random.Random(seed)
    P = _catmull(pts, step)
    n = len(P)
    if n < 2: return
    t0, tm, t1 = taper
    L, Rr = [], []
    for i, (x, y) in enumerate(P):
        u = i / (n - 1)
        prof = (t0 + (tm - t0) * math.sin(min(1, u / 0.35) * math.pi / 2)) if u < 0.35 else (tm + (t1 - tm) * (1 - math.cos(min(1, (u - 0.35) / 0.65) * math.pi / 2)))
        ww = max(0.3, w * prof * 0.5 * (1 + rough * (R.random() - 0.5)))
        xa, ya = P[max(0, i - 1)]; xb, yb = P[min(n - 1, i + 1)]
        dx, dy = xb - xa, yb - ya; dl = math.hypot(dx, dy) or 1; nx, ny = -dy / dl, dx / dl
        L.append((x + nx * ww, y + ny * ww)); Rr.append((x - nx * ww, y - ny * ww))
    c.move_to(*L[0])
    for p in L[1:]: c.line_to(*p)
    for p in reversed(Rr): c.line_to(*p)
    c.close_path(); src(c, col, a); c.fill()
    if dry > 0:     # fios do pincel seco na segunda metade
        k0 = int(n * 0.45)
        for f in range(int(3 + 6 * dry)):
            off = R.uniform(-0.5, 0.5) * w * tm; cut = R.uniform(0.55, 1.0)
            c.set_line_width(max(0.6, w * R.uniform(0.03, 0.08)))
            pts2 = []
            for i in range(k0, int(n * cut)):
                x, y = P[i]; xa, ya = P[max(0, i - 1)]; xb, yb = P[min(n - 1, i + 1)]
                dx, dy = xb - xa, yb - ya; dl = math.hypot(dx, dy) or 1
                pts2.append((x - dy / dl * off * 1.15, y + dx / dl * off * 1.15))
            if len(pts2) > 1:
                c.move_to(*pts2[0])
                for p in pts2[1:]: c.line_to(*p)
                src(c, col, a * R.uniform(0.5, 0.95)); c.stroke()

def strokes_fill(c, x0, y0, x1, y1, col, a=0.5, ang=0.0, n=40, w=(4, 14), L=(60, 220), seed=0, dry=0.3):
    """mancha feita de pinceladas paralelas (sombra hachurada, nuvem, mar)"""
    R = random.Random(seed)
    ca, sa = math.cos(ang), math.sin(ang)
    for i in range(n):
        x = R.uniform(x0, x1); y = R.uniform(y0, y1); l = R.uniform(*L); ww = R.uniform(*w)
        bend = R.uniform(-0.08, 0.08) * l
        p = [(x - ca * l / 2, y - sa * l / 2), (x - sa * bend, y + ca * bend), (x + ca * l / 2, y + sa * l / 2)]
        brush(c, p, ww, col, a * R.uniform(0.5, 1.0), taper=(0.1, 1.0, 0.0), seed=R.randrange(1 << 30), dry=dry, step=10)

def fan(c, x, y, a0, a1, r0, r1, n, col, a=0.5, w=(6, 18), seed=0):
    """raios de pincel saindo de um centro (íris, facho, luz da porta)"""
    R = random.Random(seed)
    for i in range(n):
        th = R.uniform(a0, a1); ra = r0 * R.uniform(0.95, 1.1); rb = r1 * R.uniform(0.7, 1.05)
        p = [(x + math.cos(th) * ra, y + math.sin(th) * ra), (x + math.cos(th) * (ra + rb) / 2, y + math.sin(th) * (ra + rb) / 2), (x + math.cos(th) * rb, y + math.sin(th) * rb)]
        brush(c, p, R.uniform(*w), col, a * R.uniform(0.5, 1.0), taper=(0.9, 1.0, 0.0), seed=R.randrange(1 << 30), step=10)

def rays(c, x, y, ang, spread, L, n=5, col=GOLD, a=0.35, seed=0, width=0.05):
    """feixes de luz retos (como a luz saindo da porta no ícone)"""
    R = random.Random(seed)
    for i in range(n):
        th = ang + spread * (i / max(1, n - 1) - 0.5) + R.uniform(-0.02, 0.02)
        hw = width * R.uniform(0.6, 1.4)
        c.save(); c.translate(x, y); c.rotate(th)
        c.move_to(0, -L * 0.004); c.line_to(L, -L * hw); c.line_to(L, L * hw); c.line_to(0, L * 0.004); c.close_path()
        k = hexc(col)
        c.set_source(lin(c, 0, 0, L, 0, [(0, k[:3] + (a,)), (0.6, k[:3] + (a * 0.35,)), (1, k[:3] + (0,))])); c.fill(); c.restore()

# ---------------------------------------------------------------- duas cores por peça (luz e sombra de quadrinho)
def toned(c, path, lit, shade, L=(-1, 0), d=8.0, rim=None, rim_d=3.0):
    """pinta a forma com a cor acesa, depois cobre com a sombra deslocada pra longe da luz:
    sobra uma lua crescente acesa do lado da luz. path(c) só monta o caminho."""
    path(c); src(c, lit); c.fill()
    c.save(); path(c); c.clip()
    c.translate(-L[0] * d, -L[1] * d); path(c); src(c, shade); c.fill()
    c.restore()
    if rim:
        c.save(); path(c); c.clip(); path(c); src(c, rim); c.fill()
        c.translate(-L[0] * rim_d, -L[1] * rim_d); path(c); src(c, lit if d > rim_d * 2 else shade); c.fill()
        c.restore()

# ---------------------------------------------------------------- papel (textura feita uma vez e guardada)
def _noise(h, w, sh, sw, seed):
    from PIL import Image
    R = np.random.default_rng(seed)
    a = (R.random((sh, sw)) * 255).astype(np.uint8)
    return np.asarray(Image.fromarray(a).resize((w, h), Image.BICUBIC), dtype=np.float32) / 255.0

def paper_tex(w=W, h=H, seed=11):
    fn = os.path.join(D, f'_papel_{w}x{h}_{seed}.npy')
    if os.path.exists(fn): return np.load(fn)
    from PIL import Image, ImageDraw
    n1 = _noise(h, w, 24, 14, seed); n2 = _noise(h, w, 120, 68, seed + 1); n3 = _noise(h, w, 480, 270, seed + 2)
    t = 0.55 * n1 + 0.3 * n2 + 0.15 * n3
    # rachadinhas: curvas de nível do ruído (parece craquelado no creme)
    m = _noise(h, w, 70, 40, seed + 3) * 0.6 + _noise(h, w, 200, 112, seed + 4) * 0.4
    crack = np.clip(1 - np.abs(((m * 9) % 1.0) - 0.5) / 0.035, 0, 1)
    # fibras
    fib = Image.new('L', (w, h), 128); dr = ImageDraw.Draw(fib); R = random.Random(seed)
    for i in range(2600):
        x, y = R.uniform(0, w), R.uniform(0, h); L = R.uniform(8, 40); a = R.uniform(0, math.pi)
        v = 128 + int(R.choice((-1, 1)) * R.uniform(10, 34))
        dr.line([(x, y), (x + math.cos(a) * L, y + math.sin(a) * L)], fill=v, width=1)
    fib = np.asarray(fib, dtype=np.float32) / 255.0 - 0.5
    grain = np.random.default_rng(seed + 5).normal(0, 1, (h, w)).astype(np.float32)
    tex = 1.0 + (t - 0.5) * 0.22 - crack * 0.09 + fib * 0.10 + grain * 0.025
    tex = np.clip(tex, 0.6, 1.15).astype(np.float32)
    np.save(fn, tex); return tex

_TEX = {}
def post(img_bgra, t=0.0, vig=0.55, tex_k=1.0, grain=6):
    """papel por cima: multiplica (aparece mais no claro, como o craquelado do creme do ícone) e clareia de leve
    o escuro com as fibras (o escuro nunca é preto chapado); vinheta azul-escura e grão andando"""
    hh, ww = img_bgra.shape[:2]
    key = (ww, hh)
    if key not in _TEX:
        tex = paper_tex(ww, hh)
        yy, xx = np.mgrid[0:hh, 0:ww].astype(np.float32)
        r = np.sqrt(((xx - ww / 2) / (ww * 0.62)) ** 2 + ((yy - hh / 2) / (hh * 0.6)) ** 2)
        v = np.clip(1 - vig * np.clip(r - 0.55, 0, 1) ** 1.4, 0, 1)
        m = np.clip(1 + (tex - 1) * 1.6 * tex_k, 0.5, 1.25) * v
        lift = np.clip((tex - 0.97) * 200, -4, 12) * v                   # fibras claras no escuro
        R = np.random.default_rng(3)
        g = [R.integers(-grain, grain + 1, (hh, ww), dtype=np.int16) for _ in range(4)] if grain else None
        _TEX[key] = ((m * 128).astype(np.uint16), lift.astype(np.int16), g)
    m, lift, g = _TEX[key]
    px = img_bgra[..., :3]
    out = (px.astype(np.uint16) * m[..., None]) >> 7
    dark = (255 - px).astype(np.int16)
    out = out.astype(np.int16)
    for ch, k in ((0, 8), (1, 6), (2, 4)):                              # fibras do escuro puxam pro azul-marinho, não pro cinza
        out[..., ch] += (lift * dark[..., ch] * k) >> 11
    if g is not None: out += g[int(t * 12) % 4][..., None]
    np.clip(out, 0, 255, out=out)
    img_bgra[..., :3] = out.astype(np.uint8)
    return img_bgra
