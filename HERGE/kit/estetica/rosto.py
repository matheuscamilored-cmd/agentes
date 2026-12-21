# rosto.py: RETRATO PINTADO do estilo "pintura sombreada" do O Rochedo (pedido do Teus 18/12/2026 11h44-11h46).
# O rosto vira um RELEVO (testa, arco das sobrancelhas, órbita, nariz, maçã do rosto, boca, queixo, rugas), cada peça
# (cabelo, orelha, pescoço, roupa, boné, gorro, bandana) vira um VOLUME, e uma luz de verdade (lanterna, farol, flash)
# pinta tudo: faixas de luz de pincel + brilho molhado nos olhos e lábios + contraluz colorido + sombra de contato.
# A expressão é por números (sobrancelha, abertura do olho, boca, canto da boca, olhar), então dá pra animar.
# uso: img, ox, oy = retrato(B.HELENA, U=420, ex='firme', luz=dict(pos=(0.9, 1.0, 0.9)))
#      colar(c, img, ox, oy, x, y)   # põe o centro da linha dos olhos em (x, y)
import math
import numpy as np, cairo
import scipy.ndimage as nd

EXPR = {
    'neutro':      dict(brow=0.0,    frown=0.0, open=1.0,  mouth=0.0,  corner=0.0,  look=(0, 0)),
    'firme':       dict(brow=0.012,  frown=0.3, open=0.92, mouth=0.1,  corner=0.05, look=(0, 0)),
    'calma':       dict(brow=0.0,    frown=0.0, open=0.86, mouth=0.0,  corner=0.25, look=(0, 0)),
    'medo':        dict(brow=-0.045, frown=0.0, open=1.3,  mouth=0.3,  corner=-0.3, look=(0.35, 0)),
    'grito':       dict(brow=-0.055, frown=0.0, open=1.38, mouth=0.75, corner=-0.2, look=(0, 0)),
    'desconfiado': dict(brow=0.03,   frown=1.0, open=0.7,  mouth=0.0,  corner=-0.4, look=(-0.45, 0)),
    'tenso':       dict(brow=-0.025, frown=0.5, open=1.1,  mouth=0.06, corner=-0.3, look=(0.5, 0.1)),
    'pasmo':       dict(brow=-0.035, frown=0.0, open=1.22, mouth=0.25, corner=-0.1, look=(0, 0), asym=0.022),
    'triste':      dict(brow=-0.03,  frown=0.2, open=0.85, mouth=0.0,  corner=-0.6, look=(0, 0.4)),
}
LUZ = dict(pos=(-0.9, -0.7, 1.1), fall=2.6, key='#ffc45a', key_k=1.9, amb='#1a2236', amb_k=0.42,
           rim=(1.0, -0.15), rim_col='#ff3a1a', rim_k=0.85, bands=(0.12, 0.3, 0.5, 0.72), band_mix=0.55,
           fill=(0.8, 0.2, 0.6), fill_col='#3a6a78', fill_k=0.22, catch=True)

def hx(h):
    h = h.lstrip('#'); return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32) / 255
def mixc(a, b, t):
    a = hx(a) if isinstance(a, str) else a; b = hx(b) if isinstance(b, str) else b; return a * (1 - t) + b * t
def setc(c, col, a=1.0):
    col = hx(col) if isinstance(col, str) else col; c.set_source_rgba(float(col[0]), float(col[1]), float(col[2]), a)

def catmull(c, pts, closed=True):
    n = len(pts); P = [np.array(p, float) for p in pts]
    c.move_to(*P[0])
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0, p1, p2, p3 = P[i - 1] if (closed or i > 0) else P[0], P[i], P[(i + 1) % n], P[(i + 2) % n] if (closed or i + 2 < n) else P[-1]
        c1 = p1 + (p2 - p0) / 6; c2 = p2 - (p3 - p1) / 6
        c.curve_to(c1[0], c1[1], c2[0], c2[1], p2[0], p2[1])
    if closed: c.close_path()

def sstep(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)

class Tela:
    def __init__(s, U, wf=2.4, hf=3.1, oyf=1.1, seed=0):
        s.U = float(U); s.W = int(wf * U) // 2 * 2; s.H = int(hf * U); s.ox = s.W / 2; s.oy = oyf * U
        s.X = ((np.arange(s.W, dtype=np.float32) - s.ox) / s.U)[None, :].repeat(s.H, 0)
        s.Y = ((np.arange(s.H, dtype=np.float32) - s.oy) / s.U)[:, None].repeat(s.W, 1)
        s.rng = np.random.default_rng(seed)
    def ctx(s, fmt):
        sf = cairo.ImageSurface(fmt, s.W, s.H); c = cairo.Context(sf); c.translate(s.ox, s.oy); c.scale(s.U, s.U); return sf, c
    def mask(s, draw, rule=cairo.FILL_RULE_WINDING):
        sf, c = s.ctx(cairo.FORMAT_A8); c.set_fill_rule(rule); draw(c); c.set_source_rgba(0, 0, 0, 1); c.fill(); sf.flush()
        return np.ndarray((s.H, sf.get_stride()), np.uint8, sf.get_data())[:, :s.W].astype(np.float32) / 255
    def paint(s, base, draw=None):
        sf, c = s.ctx(cairo.FORMAT_RGB24); setc(c, base); c.paint()
        if draw: draw(c)
        sf.flush(); a = np.ndarray((s.H, sf.get_stride() // 4, 4), np.uint8, sf.get_data())[:, :s.W]
        return a[..., 2::-1].astype(np.float32) / 255
    def scal(s, base, draw=None):
        sf, c = s.ctx(cairo.FORMAT_A8); c.set_operator(cairo.OPERATOR_SOURCE); c.set_source_rgba(0, 0, 0, base); c.paint()
        if draw: draw(c)
        sf.flush(); return np.ndarray((s.H, sf.get_stride()), np.uint8, sf.get_data())[:, :s.W].astype(np.float32) / 255
    def dome(s, a, depth=0.9, smooth=0.22):
        b = a > 0.5
        if not b.any(): return np.zeros_like(a)
        ys, xs = np.nonzero(b)
        y0, y1, x0, x1 = max(0, ys.min() - 6), min(s.H, ys.max() + 7), max(0, xs.min() - 6), min(s.W, xs.max() + 7)
        d = nd.distance_transform_edt(b[y0:y1, x0:x1]); R = max(3.0, float(d.max()))
        u = np.clip(d / R, 0, 1); h = np.sqrt(1 - (1 - u) ** 2) * R * depth
        h = nd.gaussian_filter(h, R * smooth)
        out = np.zeros_like(a); out[y0:y1, x0:x1] = h; return out * a
    def g(s, Hm, amp, cx, cy, sx, sy, rot=0.0, sy2=None):
        U = s.U; px, py = s.ox + cx * U, s.oy + cy * U; r = 3.2 * max(sx, sy, sy2 or 0) * U
        j0, j1 = int(max(0, px - r)), int(min(s.W, px + r + 1)); i0, i1 = int(max(0, py - r)), int(min(s.H, py + r + 1))
        if j0 >= j1 or i0 >= i1: return
        X = s.X[i0:i1, j0:j1] - cx; Y = s.Y[i0:i1, j0:j1] - cy
        if rot: X, Y = X * math.cos(rot) + Y * math.sin(rot), -X * math.sin(rot) + Y * math.cos(rot)
        SY = sy if sy2 is None else np.where(Y > 0, sy2, sy)
        Hm[i0:i1, j0:j1] += amp * U * np.exp(-(X * X / (2 * sx * sx) + Y * Y / (2 * SY * SY)))
    def gline(s, Hm, amp, p0, p1, sig):
        U = s.U; r = 3.2 * sig
        x0, x1 = min(p0[0], p1[0]) - r, max(p0[0], p1[0]) + r; y0, y1 = min(p0[1], p1[1]) - r, max(p0[1], p1[1]) + r
        j0, j1 = int(max(0, s.ox + x0 * U)), int(min(s.W, s.ox + x1 * U + 1)); i0, i1 = int(max(0, s.oy + y0 * U)), int(min(s.H, s.oy + y1 * U + 1))
        if j0 >= j1 or i0 >= i1: return
        X = s.X[i0:i1, j0:j1]; Y = s.Y[i0:i1, j0:j1]
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L2 = dx * dx + dy * dy + 1e-9
        t = np.clip(((X - p0[0]) * dx + (Y - p0[1]) * dy) / L2, 0, 1)
        d2 = (X - p0[0] - t * dx) ** 2 + (Y - p0[1] - t * dy) ** 2
        Hm[i0:i1, j0:j1] += amp * U * np.exp(-d2 / (2 * sig * sig)) * np.clip(np.sin(np.pi * t), 0, 1) ** 0.5
    def noise(s, sig_px, aniso=None, ang=0.0):
        n = s.rng.normal(0, 1, (s.H, s.W)).astype(np.float32)
        n = nd.gaussian_filter(n, aniso if aniso else sig_px)
        if ang: n = nd.rotate(n, math.degrees(ang), reshape=False, mode='reflect', order=1)
        return n / (n.std() + 1e-6)

# ------------------------------------------------------------------ formas (unidades do rosto; 0,0 = meio da linha dos olhos)
def face_path(c, f):
    top, ch, jaw, cheek, lg, drop = f['top'], f['chin'], f['jaw'], f['cheek'], f['long'], f['drop']
    R = [(0.33, top + 0.06), (0.465, -0.45), (cheek, -0.1), (cheek - 0.008, 0.13), (jaw, 0.46 * lg + drop * 0.4),
         (ch + 0.12, 0.68 * lg + drop), (ch, 0.765 * lg + drop)]
    pts = [(0, top)] + R + [(0, 0.79 * lg + drop)] + [(-x, y) for x, y in reversed(R)]
    catmull(c, pts)

def cap_path(c, top=-0.92, hl=-0.46, vol=0.04, side=-0.02, sw=0.47, part=0.0, jag=None):
    c.move_to(-sw - vol * 0.4, side)
    if jag:
        for x, y in jag: c.line_to(x, y)
        c.line_to(sw + vol * 0.4, side)
    else:
        c.curve_to(-sw - vol * 1.3, -0.42, -0.40 - vol, top + 0.1, 0, top)
        c.curve_to(0.40 + vol, top + 0.1, sw + vol * 1.3, -0.42, sw + vol * 0.4, side)
    c.line_to(sw - 0.05, side)
    c.curve_to(sw - 0.03, -0.30, 0.30 + part, hl - 0.03 - part * 0.3, part, hl)
    c.curve_to(-0.30 + part, hl - 0.03 + part * 0.3, -(sw - 0.03), -0.30, -(sw - 0.05), side)
    c.close_path()

def ell(c, x, y, rx, ry, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()

# ------------------------------------------------------------------ o retrato
class _Pilha:
    def __init__(s, T):
        z = np.zeros((T.H, T.W), np.float32); s.T = T
        s.A = z.copy(); s.N = np.zeros((T.H, T.W, 3), np.float32); s.N[..., 2] = 1
        s.ALB = np.zeros((T.H, T.W, 3), np.float32); s.OCC = z.copy(); s.KS = z.copy(); s.EYE = z.copy(); s.HP = z.copy()
    def add(s, a, h, alb, ks=0.08, eye=None, occ=0.035):
        T = s.T
        gy, gx = np.gradient(h)
        n = np.dstack([-gx, -gy, np.ones_like(gx)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
        sh = nd.gaussian_filter(a, occ * T.U) * (1 - a)
        s.OCC = np.maximum(s.OCC * (1 - a), sh)
        a3 = a[..., None]
        s.N = s.N * (1 - a3) + n * a3; s.ALB = s.ALB * (1 - a3) + alb * a3
        s.KS = s.KS * (1 - a) + (ks if np.isscalar(ks) else ks) * a
        s.EYE = s.EYE * (1 - a) + (eye * a if eye is not None else 0)
        s.HP = s.HP * (1 - a) + h * a; s.A = s.A + a * (1 - s.A)

def retrato(ch, U=300, ex='neutro', luz=None, turn=0.0, seed=1, wf=2.4, hf=3.1, oyf=1.1, extra=None, cloth_dark=0.0):
    e = dict(EXPR['neutro']); e.update(EXPR[ex] if isinstance(ex, str) else ex)
    L = dict(LUZ); L.update(luz or {})
    T = Tela(U, wf, hf, oyf, seed); P = _Pilha(T)
    name = ch['name']; age = ch.get('age', 30); ak = np.clip((age - 25) / 35, 0, 1)
    skin = hx(ch['skin']); hc = hx(ch['hair_c'])
    fem = ch.get('build') == 'f'
    fx = turn * 0.06; mo = e['mouth']
    F = dict(top=-0.86 if ch['hair'] == 'buzz' else -0.8, chin=0.12 if fem else 0.15, jaw=0.37 if fem else 0.41,
             cheek=0.465 if fem else 0.48, long=1.0, drop=mo * 0.1)
    if name == 'josue': F.update(jaw=0.44, chin=0.17, cheek=0.49)
    if name == 'tonho': F.update(jaw=0.38, long=1.03)
    if name == 'caio': F.update(jaw=0.45, chin=0.17)
    if name == 'helena': F.update(jaw=0.385, long=1.02)
    sw = {'heavy': 1.14, 'broad': 1.1, 'thin': 0.9, 'f': 0.88}.get(ch.get('build'), 1.0)
    streak = T.noise(1, aniso=(9, 0.9))
    curls = np.abs(T.noise(0.012 * U)) if ch['hair'] == 'curly' else None
    fine = T.noise(0.6)
    soft = T.noise(1.3)

    def hair_layer(draw, depth=0.55, col=hc, curl=False, st=None, ks=0.16, rule=cairo.FILL_RULE_WINDING, occ=0.03):
        a = T.mask(draw, rule)
        h = T.dome(a, depth)
        tex = curls if curl else (st if st is not None else streak)
        h = h + tex * 0.006 * U * a * (2.5 if curl else 1.0)
        alb = np.broadcast_to(np.asarray(col, np.float32), (T.H, T.W, 3)) * np.clip(0.78 + 0.22 * tex, 0.45, 1.3)[..., None]
        P.add(a, h, alb, ks=ks, occ=occ)

    # 1) cabelo de trás
    if ch['hair'] == 'bun':
        hair_layer(lambda c: ell(c, 0.02, -0.98, 0.2, 0.17), depth=0.8, st=T.noise(1, aniso=(2, 9), ang=0.6))
    if ch['hair'] == 'pony':
        def tail(c):
            c.move_to(0.3, -0.62); c.curve_to(0.64, -0.5, 0.68, 0.05, 0.6, 0.5); c.curve_to(0.55, 0.6, 0.5, 0.5, 0.52, 0.3)
            c.curve_to(0.5, 0.0, 0.42, -0.3, 0.2, -0.5); c.close_path()
        hair_layer(tail, depth=0.7)
    if ch['hair'] == 'curly':
        def cloud(c):
            for k in range(15):
                a_ = math.radians(150 + k * 17); r = 0.2 + 0.04 * math.sin(k * 2.3)
                c.new_sub_path(); c.arc(0.66 * math.cos(a_) * 0.95, -0.3 + 0.78 * math.sin(a_) * 0.95 + (0.25 if k in (0, 14) else 0), r, 0, 2 * math.pi)
            ell(c, 0, -0.32, 0.62, 0.7)
        hair_layer(cloud, depth=0.45, curl=True)

    # 2) pescoço
    a = T.mask(lambda c: (c.move_to(-0.21, 0.3), c.line_to(-0.235, 1.25), c.line_to(0.235, 1.25), c.line_to(0.21, 0.3), c.close_path()))
    P.add(a, T.dome(a, 0.7), np.broadcast_to(mixc(skin, '#000000', 0.12), (T.H, T.W, 3)).copy(), ks=0.06)

    # 3) roupa (com o decote cortado pra mostrar o pescoço)
    top = ch['top']; vest = ch.get('vest'); wet = ch.get('wetsuit')
    cloth = mixc(mixc(top['lit'], top['mid'], 0.25), '#000000', cloth_dark)
    def torso(c):
        k = sw
        c.move_to(-1.3 * k, 4.5); c.line_to(-1.25 * k, 1.5)
        c.curve_to(-1.18 * k, 1.16, -0.75 * k, 1.03, -0.3, 0.97)
        if wet: c.curve_to(-0.15, 1.02, 0.15, 1.02, 0.3, 0.97)
        else: c.curve_to(-0.2, 1.1, 0.2, 1.1, 0.3, 0.97)
        c.curve_to(0.75 * k, 1.03, 1.18 * k, 1.16, 1.25 * k, 1.5); c.line_to(1.3 * k, 4.5); c.close_path()
    a = T.mask(torso)
    def cloth_det(c):
        k = sw
        if wet:
            setc(c, '#2fb3a0', 0.9); c.set_line_width(0.018)
            c.move_to(-0.24, 1.0); c.curve_to(-0.5 * k, 1.1, -0.85 * k, 1.2, -1.15 * k, 1.5); c.stroke()
            c.move_to(0.24, 1.0); c.curve_to(0.5 * k, 1.1, 0.85 * k, 1.2, 1.15 * k, 1.5); c.stroke()
            setc(c, '#0b0f18'); c.set_line_width(0.03); c.move_to(0, 1.02); c.line_to(0, 2.4); c.stroke()
            setc(c, '#c9d2dc', 0.9); c.rectangle(-0.025, 1.03, 0.05, 0.07); c.fill()
            return
        # gola de camisa de campo
        setc(c, mixc(cloth, '#000000', 0.35)); c.set_line_width(0.02)
        for sd in (-1, 1):
            c.move_to(sd * 0.2, 0.92); c.line_to(sd * 0.36, 1.06); c.line_to(sd * 0.1, 1.2); c.close_path()
            setc(c, mixc(cloth, '#ffffff', 0.08)); c.fill_preserve(); setc(c, mixc(cloth, '#000000', 0.45)); c.stroke()
        setc(c, mixc(cloth, '#000000', 0.4)); c.set_line_width(0.012); c.move_to(0, 1.12); c.line_to(0, 2.4); c.stroke()
        for y in (1.32, 1.6, 1.88):
            setc(c, '#d9c9a8', 0.8); c.arc(0.035, y, 0.014, 0, 2 * math.pi); c.fill()
        # bolsos e dobras
        setc(c, mixc(cloth, '#000000', 0.3), 0.8); c.set_line_width(0.012)
        for sd in (-1, 1):
            c.rectangle(sd * 0.42 - 0.13, 1.45, 0.26, 0.24); c.stroke()
            c.move_to(sd * 0.42 - 0.13, 1.5); c.line_to(sd * 0.42 + 0.13, 1.5); c.stroke()
        setc(c, '#000000', 0.18); c.set_line_width(0.03)
        for sd in (-1, 1):
            c.move_to(sd * 0.7 * sw, 1.15); c.curve_to(sd * 0.75 * sw, 1.4, sd * 0.68 * sw, 1.7, sd * 0.78 * sw, 2.2); c.stroke()
        if vest:
            vc = mixc(vest['lit'], vest['mid'], 0.2)
            for sd in (-1, 1):
                c.move_to(sd * 0.24, 1.08); c.curve_to(sd * 0.5 * sw, 1.02, sd * 0.9 * sw, 1.1, sd * 1.12 * sw, 1.4)
                c.line_to(sd * 1.2 * sw, 4.5); c.line_to(sd * 0.16, 4.5); c.line_to(sd * 0.14, 1.5); c.close_path()
                setc(c, vc); c.fill()
            setc(c, '#e8e0cc'); c.rectangle(-1.3 * sw, 1.78, 2.6 * sw, 0.07); c.fill()
            setc(c, '#000000'); c.rectangle(-0.15, 1.5, 0.3, 1.2); c.fill()
            setc(c, cloth); c.rectangle(-0.13, 1.5, 0.26, 1.2); c.fill()
        if ch.get('strap'):
            setc(c, '#141018'); c.set_line_width(0.1); c.move_to(-0.62 * sw, 0.99); c.line_to(0.7, 2.6); c.stroke()
            setc(c, '#3a2a20'); c.set_line_width(0.012); c.move_to(-0.6 * sw, 1.03); c.line_to(0.72, 2.64); c.stroke()
    alb = T.paint(cloth if not wet else '#1c2436', cloth_det)
    ks = T.scal(0.3 if wet else 0.05, (lambda c: (c.set_source_rgba(0, 0, 0, 0.6), c.rectangle(-1.3 * sw, 1.78, 2.6 * sw, 0.07), c.fill())) if vest else None)
    h = T.dome(a, 0.45, smooth=0.3)
    P.add(a, h, alb, ks=ks, occ=0.05)
    if wet:   # gola alta da roupa de mergulho
        a = T.mask(lambda c: (c.move_to(-0.25, 0.7), c.line_to(-0.27, 1.02), c.curve_to(-0.1, 1.08, 0.1, 1.08, 0.27, 1.02), c.line_to(0.25, 0.7),
                              c.curve_to(0.1, 0.76, -0.1, 0.76, -0.25, 0.7), c.close_path()))
        P.add(a, T.dome(a, 0.6), T.paint('#1c2436', lambda c: (setc(c, '#2fb3a0'), c.set_line_width(0.014), c.move_to(-0.25, 0.72),
                                                                c.curve_to(-0.1, 0.78, 0.1, 0.78, 0.25, 0.72), c.stroke())), ks=0.3)

    # 4) orelhas
    a = T.mask(lambda c: (ell(c, -0.475, 0.07, 0.07, 0.135, -0.1), ell(c, 0.475, 0.07, 0.07, 0.135, 0.1)))
    def ear_det(c):
        for sd in (-1, 1):
            setc(c, mixc(skin, '#3a0c06', 0.35)); c.set_line_width(0.018)
            c.arc(sd * 0.475, 0.06, 0.04, -1.2 if sd > 0 else 1.9, 1.6 if sd > 0 else 4.7); c.stroke()
    P.add(a, T.dome(a, 0.6), T.paint(mixc(skin, '#8a2a18', 0.12), ear_det), ks=0.06)

    # 5) ROSTO: relevo + pele + olhos + sobrancelhas + boca
    fa = T.mask(lambda c: face_path(c, F))
    Hf = T.dome(fa, 0.85, smooth=0.25)
    g = lambda *a_, **k_: T.g(Hf, *a_, **k_)
    mx, my = fx * 0.9, 0.43
    for sd in (-1, 1):
        g(0.03, fx + sd * 0.19, -0.13, 0.13, 0.045)          # arco da sobrancelha
        g(-0.075, fx + sd * 0.2, 0.015, 0.085, 0.06)         # órbita
        g(0.04, fx + sd * 0.2, 0.015, 0.05, 0.028)           # globo do olho
        g(0.035, fx + sd * 0.29, 0.12, 0.1, 0.07)            # maçã do rosto
        g(-0.028 - 0.012 * ak, fx + sd * 0.27, 0.34, 0.09, 0.08)   # bochecha funda
        g(-0.02, sd * 0.43, -0.25, 0.07, 0.12)               # têmpora
        g(-0.012, mx + sd * 0.115, my + 0.005, 0.025, 0.03)  # canto da boca
        T.gline(Hf, -0.011 - 0.016 * ak, (fx + sd * 0.085, 0.27), (mx + sd * 0.135, my + 0.06), 0.012)   # bigode chinês
        g(0.008 + 0.014 * ak, fx + sd * 0.2, 0.085, 0.05, 0.014)     # bolsa embaixo do olho
        if ak > 0.4:
            for k in range(3):                                # pé de galinha
                T.gline(Hf, -0.004 * ak, (fx + sd * 0.3, 0.0 + k * 0.025 - 0.02), (fx + sd * 0.36, -0.02 + k * 0.045 - 0.04), 0.006)
    g(0.02, fx, -0.11, 0.05, 0.04)                            # glabela
    for k in range(8):                                        # nariz: dorso
        t = k / 7; g(0.025 + 0.045 * t, fx + turn * 0.02 * t, -0.06 + t * 0.27, 0.03 + 0.012 * t, 0.045, sy2=0.045 + 0.04 * t)
    g(0.055, fx + turn * 0.03, 0.225, 0.045, 0.045, sy2=0.085)             # ponta
    for sd in (-1, 1): g(0.022, fx + sd * 0.055, 0.255, 0.028, 0.03, sy2=0.07)   # asas
    for sd in (-1, 1): g(0.008, fx + sd * 0.022, 0.345, 0.008, 0.025)  # filtro
    g(0.022, mx, my - 0.02 - mo * 0.01, 0.08, 0.016)          # lábio de cima
    g(0.03, mx, my + 0.03 + mo * 0.11, 0.07, 0.02)           # lábio de baixo
    g(0.045, mx, 0.64 + mo * 0.1, 0.09, 0.065)               # queixo
    g(-0.015, mx, 0.535 + mo * 0.09, 0.07, 0.02)              # covinha do queixo
    b = e['brow']; fr = e.get('frown', 0)
    if b < -0.02:                                             # medo: testa franzida no meio
        for k in range(3): T.gline(Hf, -0.006, (fx - 0.12, -0.3 - k * 0.06), (fx + 0.12, -0.3 - k * 0.06), 0.008)
    if fr > 0.3:                                              # raiva/desconfiança: ruga entre as sobrancelhas
        for sd in (-1, 1): T.gline(Hf, -0.009 * fr, (fx + sd * 0.028, -0.15), (fx + sd * 0.022, -0.06), 0.008)
    if ak > 0.3:
        for k in range(2): T.gline(Hf, -0.005 * ak, (fx - 0.22, -0.36 - k * 0.07), (fx + 0.22, -0.37 - k * 0.07), 0.009)
    # boca aberta: escava
    def mouth_open(c):
        c.move_to(mx - 0.085, my); c.curve_to(mx - 0.04, my - 0.006 - mo * 0.02, mx + 0.04, my - 0.006 - mo * 0.02, mx + 0.085, my)
        c.curve_to(mx + 0.04, my + 0.01 + mo * 0.15, mx - 0.04, my + 0.01 + mo * 0.15, mx - 0.085, my); c.close_path()
    mopen = T.mask(mouth_open) if mo > 0.04 else None
    if mopen is not None: Hf -= 0.05 * U * nd.gaussian_filter(mopen, 0.01 * U)

    lipc = mixc(skin, '#8a3028', 0.38); lipc2 = mixc(skin, '#9a3a30', 0.3)
    brow_c = mixc(hc, '#000000', 0.25) if ch['hair_c'] not in ('#9aa0ab', '#d8d4cc') else mixc(hc, '#4a4038', 0.55)
    iris = hx('#3a2214') if name not in ('helena', 'otavio') else hx('#3c4a3a')
    E = []   # (almond fn) para o brilho molhado
    def face_det(c):
        # rubor no nariz, bochecha e orelha, órbita mais escura
        for (x, y, r, col, a_) in ((fx, 0.22, 0.09, '#a8321e', 0.16), (fx - 0.28, 0.2, 0.13, '#a8321e', 0.1), (fx + 0.28, 0.2, 0.13, '#a8321e', 0.1),
                                   (fx - 0.2, 0.02, 0.12, '#1a0806', 0.18 + 0.1 * ak), (fx + 0.2, 0.02, 0.12, '#1a0806', 0.18 + 0.1 * ak)):
            gr = cairo.RadialGradient(x, y, 0, x, y, r); col_ = hx(col)
            gr.add_color_stop_rgba(0, col_[0], col_[1], col_[2], a_); gr.add_color_stop_rgba(1, col_[0], col_[1], col_[2], 0)
            c.set_source(gr); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
        # olhos
        op = e['open']; lx_, ly_ = e['look']
        for sd in (-1, 1):
            cx, cy = fx + sd * 0.2, 0.018
            w = 0.088 * (1 - 0.12 * turn * sd); up = 0.033 * op; dn = 0.02 * min(1.0, op) + 0.004
            def alm(c, cx=cx, cy=cy, w=w, up=up, dn=dn, sd=sd):
                c.save(); c.translate(cx, cy); c.scale(sd, 1)
                c.move_to(-w, 0.006); c.curve_to(-w * 0.55, -up * 1.3, w * 0.45, -up * 1.38, w, -0.004)
                c.curve_to(w * 0.5, dn * 1.3, -w * 0.5, dn * 1.35, -w, 0.006); c.close_path(); c.restore()
            E.append(alm)
            alm(c); setc(c, '#d2c0a4'); c.fill()
            c.save(); alm(c); c.clip()
            ix, iy = cx + lx_ * 0.03, cy + 0.002 + ly_ * 0.015
            setc(c, iris); c.arc(ix, iy, 0.03, 0, 2 * math.pi); c.fill()
            setc(c, '#140a06'); c.set_line_width(0.006); c.arc(ix, iy, 0.028, 0, 2 * math.pi); c.stroke()
            setc(c, '#050304'); c.arc(ix, iy, 0.013, 0, 2 * math.pi); c.fill()
            setc(c, '#1a0c08', 0.6); c.set_line_width(0.026)
            c.save(); c.translate(cx, cy); c.scale(sd, 1); c.move_to(-w, 0.0); c.curve_to(-w * 0.55, -up * 1.3, w * 0.45, -up * 1.38, w, -0.008); c.restore(); c.stroke()
            c.restore()
            # cílios / pálpebra
            c.save(); c.translate(cx, cy); c.scale(sd, 1)
            c.move_to(-w * 1.02, 0.007); c.curve_to(-w * 0.55, -up * 1.3, w * 0.45, -up * 1.38, w * 1.08, -0.01)
            c.restore(); setc(c, '#120806'); c.set_line_width(0.011); c.stroke()
            c.save(); c.translate(cx, cy); c.scale(sd, 1)
            c.move_to(-w * 0.6, -up * 1.3 - 0.022 - 0.008 * ak); c.curve_to(-w * 0.1, -up * 1.6 - 0.03, w * 0.5, -up * 1.5 - 0.03, w * 1.05, -0.02)
            c.restore(); setc(c, mixc(skin, '#1a0806', 0.5), 0.55); c.set_line_width(0.007); c.stroke()
            c.save(); c.translate(cx, cy); c.scale(sd, 1)
            c.move_to(-w * 0.8, dn * 0.9); c.curve_to(-w * 0.3, dn * 1.35, w * 0.4, dn * 1.3, w * 0.95, 0.0)
            c.restore(); setc(c, '#3a1810', 0.45); c.set_line_width(0.006); c.stroke()
        # sobrancelhas (pinceladas grossas que afinam pra fora)
        asym = e.get('asym', 0.0)
        for sd in (-1, 1):
            bb = b - (asym if sd > 0 else 0)
            inner = (fx + sd * (0.062 - (0.15 * bb if bb > 0 else 0)), -0.112 + bb)
            mid = (fx + sd * 0.17, -0.155 + bb * (0.6 if bb < 0 else 0.3))
            outer = (fx + sd * 0.285, -0.128 + bb * 0.1)
            th0 = 0.034 if not fem else 0.026
            up_, dn_ = [], []
            for k in range(13):
                t = k / 12
                x = (1 - t) ** 2 * inner[0] + 2 * t * (1 - t) * mid[0] + t * t * outer[0]
                y = (1 - t) ** 2 * inner[1] + 2 * t * (1 - t) * mid[1] + t * t * outer[1]
                th = th0 * (1 - 0.65 * t)
                up_.append((x, y - th * 0.55)); dn_.append((x, y + th * 0.45))
            c.move_to(*up_[0])
            for p in up_[1:]: c.line_to(*p)
            for p in reversed(dn_): c.line_to(*p)
            c.close_path(); setc(c, brow_c); c.fill()
        # narinas
        for sd in (-1, 1):
            ell(c, fx + sd * 0.032, 0.292, 0.017, 0.008, sd * 0.35); setc(c, '#1a0604', 0.7); c.fill()
        # boca
        cy_ = my - e['corner'] * 0.025
        Lc, Rc = (mx - 0.105, cy_), (mx + 0.105, cy_)
        c.move_to(*Lc); c.curve_to(mx - 0.07, my - 0.03, mx - 0.04, my - 0.042 - mo * 0.012, mx, my - 0.03 - mo * 0.012)
        c.curve_to(mx + 0.04, my - 0.042 - mo * 0.012, mx + 0.07, my - 0.03, *Rc)
        c.curve_to(mx + 0.04, my - 0.004 - mo * 0.02, mx - 0.04, my - 0.004 - mo * 0.02, *Lc); c.close_path()
        setc(c, lipc); c.fill()
        c.move_to(*Lc); c.curve_to(mx - 0.04, my + 0.004 + mo * 0.15, mx + 0.04, my + 0.004 + mo * 0.15, *Rc)
        c.curve_to(mx + 0.05, my + 0.06 + mo * 0.12, mx - 0.05, my + 0.06 + mo * 0.12, *Lc); c.close_path()
        setc(c, lipc2); c.fill()
        if mo > 0.04:
            c.move_to(*Lc); c.curve_to(mx - 0.04, my - 0.004 - mo * 0.02, mx + 0.04, my - 0.004 - mo * 0.02, *Rc)
            c.curve_to(mx + 0.04, my + 0.004 + mo * 0.15, mx - 0.04, my + 0.004 + mo * 0.15, *Lc); c.close_path()
            setc(c, '#160604'); c.fill_preserve(); c.save(); c.clip()
            if mo > 0.18:
                setc(c, '#cbbfa6'); c.rectangle(mx - 0.08, my - 0.03 - mo * 0.02, 0.16, 0.022 + mo * 0.012); c.fill()
                setc(c, '#2a120c', 0.6); c.set_line_width(0.004)
                for k in range(-3, 4): c.move_to(mx + k * 0.022, my - 0.03); c.line_to(mx + k * 0.022, my - 0.004); c.stroke()
            c.restore()
        else:
            c.move_to(*Lc); c.curve_to(mx - 0.04, my - 0.002, mx + 0.04, my - 0.002, *Rc); setc(c, '#2a0e0a'); c.set_line_width(0.008); c.stroke()
        # rugas desenhadas (idade)
        if ak > 0.3:
            setc(c, mixc(skin, '#1a0806', 0.5), 0.3 * ak); c.set_line_width(0.006)
            for k in range(2): c.move_to(fx - 0.2, -0.36 - k * 0.07); c.curve_to(fx - 0.07, -0.38 - k * 0.07, fx + 0.07, -0.38 - k * 0.07, fx + 0.2, -0.37 - k * 0.07); c.stroke()
    alb = T.paint(skin, face_det)
    # barba / barba por fazer (pontilhado em cima da pele)
    beard = ch.get('beard'); stub = ch.get('stubble')
    if beard or stub:
        ycut = 0.34 - 0.39 * np.clip(np.abs(T.X - fx) / 0.46, 0, 1) ** 1.3
        bm = fa * sstep((T.Y - ycut) / 0.03)
        mus = sstep((T.Y - 0.335) / 0.012) * sstep((0.405 - T.Y) / 0.012) * sstep((0.12 - np.abs(T.X - mx)) / 0.02)
        bm = np.maximum(bm, mus * fa)
        lipm = T.mask(lambda c: ell(c, mx, my + 0.012 + mo * 0.04, 0.115, 0.05 + mo * 0.05))
        bm *= 1 - nd.gaussian_filter(lipm, 0.006 * U)
        dens = 0.88 if beard else 0.3
        st = np.clip(0.8 + 0.2 * fine, 0, 1) if beard else np.clip(0.85 + 0.15 * soft, 0, 1)
        k_ = (bm * dens * st)[..., None]
        alb = alb * (1 - k_) + mixc(hc, '#000000', 0.45 if beard else 0.6) * k_
        Hf += nd.gaussian_filter(bm, 0.01 * U) * 0.012 * U * (1 if beard else 0.0)
    eye = T.scal(0, lambda c: [(f(c), c.set_source_rgba(0, 0, 0, 1), c.fill()) for f in E])
    def ks_det(c):
        c.set_source_rgba(0, 0, 0, 0.2); ell(c, fx, -0.32, 0.25, 0.12); c.fill(); ell(c, fx, 0.23, 0.05, 0.06); c.fill()
        c.set_source_rgba(0, 0, 0, 0.32); ell(c, mx, my + 0.03, 0.09, 0.035); c.fill()
    ks = T.scal(0.09, ks_det)
    P.add(fa, Hf, alb, ks=ks, eye=eye, occ=0.04)

    # 6) bigode do Josué
    if ch.get('mustache'):
        def mus(c):
            c.move_to(mx - 0.16, my + 0.03); c.curve_to(mx - 0.13, my - 0.06, mx - 0.05, my - 0.1, mx, my - 0.08)
            c.curve_to(mx + 0.05, my - 0.1, mx + 0.13, my - 0.06, mx + 0.16, my + 0.03)
            c.curve_to(mx + 0.1, my - 0.02, mx + 0.04, my - 0.025, mx, my - 0.02)
            c.curve_to(mx - 0.04, my - 0.025, mx - 0.1, my - 0.02, mx - 0.16, my + 0.03); c.close_path()
        hair_layer(mus, depth=0.7, col=hx(ch['mustache']), st=T.noise(1, aniso=(1, 5)))
    # 7) cabelo da frente
    hs = ch['hair']
    if hs == 'messy':
        R_ = np.random.default_rng(3); jag = []
        for k in range(23):
            a_ = math.radians(185 + k * 170 / 22); r = 1.0 + (0.1 if k % 2 else -0.02) * R_.uniform(0.6, 1.2)
            jag.append((0.56 * r * math.cos(a_), -0.34 + 0.66 * r * math.sin(a_)))
        def messy(c):
            cap_path(c, top=-0.98, hl=-0.38, vol=0.06, jag=jag)
        hair_layer(messy, depth=0.5, st=T.noise(1, aniso=(8, 1), ang=0.2))
    elif hs == 'bun':
        hair_layer(lambda c: cap_path(c, top=-0.87, hl=-0.5, vol=0.02), depth=0.45)
        setp = None
    elif hs == 'buzz':
        hair_layer(lambda c: cap_path(c, top=-0.875, hl=-0.52, vol=0.0, side=-0.12), depth=0.12, col=mixc(hc, skin, 0.25),
                   st=T.noise(0.7), ks=0.05, occ=0.01)
    elif hs == 'curly':
        def front(c):
            R_ = np.random.default_rng(5)
            cap_path(c, top=-1.02, hl=-0.42, vol=0.1)
            for k in range(9):
                x = -0.42 + k * 0.105; c.new_sub_path(); c.arc(x, -0.47 + 0.05 * abs(math.sin(k)), 0.07, 0, 2 * math.pi)
        hair_layer(front, depth=0.45, curl=True)
    elif hs == 'side':
        hair_layer(lambda c: cap_path(c, top=-0.95, hl=-0.42, vol=0.05, part=-0.16), depth=0.5, st=T.noise(1, aniso=(8, 1), ang=-0.5))
    elif hs == 'pony':
        hair_layer(lambda c: cap_path(c, top=-0.88, hl=-0.48, vol=0.025, part=0.02), depth=0.45)
    elif hs == 'short':
        if not (ch.get('cap') or ch.get('beanie')):
            hair_layer(lambda c: cap_path(c, top=-0.92, hl=-0.47, vol=0.03), depth=0.4)
        else:
            pass
    # 8) bandana, faixa da lanterna de cabeça, boné, gorro
    if ch.get('bandana'):
        def band(c):
            c.move_to(-0.6, -0.42); c.curve_to(-0.4, -0.86, 0.4, -0.86, 0.6, -0.42); c.line_to(0.6, -0.3)
            c.curve_to(0.4, -0.72, -0.4, -0.72, -0.6, -0.3); c.close_path()
            ell(c, 0.62, -0.3, 0.07, 0.06)
        a = T.mask(band)
        P.add(a, T.dome(a, 0.7), T.paint(mixc(ch['bandana'], '#ffffff', 0.05) if isinstance(ch['bandana'], str) else '#c0321b',
                                          lambda c: (setc(c, '#000000', 0.25), c.set_line_width(0.01), [ (c.move_to(-0.4 + k * 0.16, -0.72), c.line_to(-0.36 + k * 0.16, -0.62), c.stroke()) for k in range(6)])), ks=0.1)
    if ch.get('headlamp'):
        def strap(c):
            c.move_to(-0.53, -0.4); c.curve_to(-0.35, -0.68, 0.35, -0.68, 0.53, -0.4); c.line_to(0.53, -0.33)
            c.curve_to(0.35, -0.6, -0.35, -0.6, -0.53, -0.33); c.close_path()
        a = T.mask(strap); P.add(a, T.dome(a, 0.5), T.paint('#1a1d24'), ks=0.12)
        a = T.mask(lambda c: (c.rectangle(-0.09, -0.69, 0.18, 0.12)))
        P.add(a, T.dome(a, 0.8, smooth=0.1), T.paint('#454c58'), ks=0.35)
        a = T.mask(lambda c: ell(c, 0, -0.63, 0.045, 0.04))
        P.add(a, T.dome(a, 1.0), T.paint('#d8d0b8'), ks=0.9)
    if ch.get('cap'):
        capc = mixc(ch['cap'], '#2a3a58', 0.5)
        def crown(c):
            c.move_to(-0.54, -0.4); c.curve_to(-0.58, -0.9, -0.3, -1.06, 0, -1.06); c.curve_to(0.3, -1.06, 0.58, -0.9, 0.54, -0.4)
            c.curve_to(0.3, -0.5, -0.3, -0.5, -0.54, -0.4); c.close_path()
        a = T.mask(crown)
        P.add(a, T.dome(a, 0.55), T.paint(capc, lambda c: (setc(c, '#d9cfb8', 0.85), ell(c, 0, -0.78, 0.075, 0.075), c.fill(),
                                                          setc(c, capc), ell(c, 0, -0.78, 0.045, 0.045), c.fill(),
                                                          setc(c, '#000000', 0.3), c.set_line_width(0.012), c.move_to(0, -1.04), c.line_to(0, -0.86), c.stroke())), ks=0.08)
        def brim(c):
            c.move_to(-0.56, -0.42); c.curve_to(-0.3, -0.53, 0.3, -0.53, 0.56, -0.42); c.curve_to(0.45, -0.26, -0.45, -0.26, -0.56, -0.42); c.close_path()
        a = T.mask(brim); P.add(a, T.dome(a, 0.5, smooth=0.15), T.paint(mixc(capc, '#000000', 0.2)), ks=0.1, occ=0.07)
    if ch.get('beanie'):
        bc = mixc(ch['beanie'], '#2a3040', 0.5)
        def bean(c):
            c.move_to(-0.55, -0.36); c.curve_to(-0.6, -0.95, -0.3, -1.1, 0, -1.1); c.curve_to(0.3, -1.1, 0.6, -0.95, 0.55, -0.36)
            c.curve_to(0.3, -0.42, -0.3, -0.42, -0.55, -0.36); c.close_path()
        rib = T.noise(1, aniso=(14, 1.2))
        a = T.mask(bean); h = T.dome(a, 0.5) + rib * 0.005 * U * a
        P.add(a, h, T.paint(bc, lambda c: (setc(c, '#000000', 0.35), c.set_line_width(0.012),
                                          [(c.move_to(-0.6, y), c.curve_to(-0.3, y - 0.07, 0.3, y - 0.07, 0.6, y), c.stroke()) for y in (-0.52,)])), ks=0.05)
    if extra: extra(T, P)

    out, att = _luz(T, P, L)
    lx, ly, lz = L['pos']
    # ------------------------------------------------------------ por cima: brilho no olho, óculos
    sf = cairo.ImageSurface.create_for_data(memoryview(out), cairo.FORMAT_ARGB32, T.W, T.H)
    c = cairo.Context(sf); c.translate(T.ox, T.oy); c.scale(U, U)
    if L.get('catch'):
        lx_, ly_ = e['look']
        for sd in (-1, 1):
            ix, iy = fx + sd * 0.2 + lx_ * 0.03, 0.02 + ly_ * 0.015
            ang = math.atan2(ly - iy, lx - ix)
            k_ = float(np.clip(att.mean() if False else 1.0, 0, 1))
            setc(c, '#fff1cf', 0.85 * min(1.0, e['open'])); c.arc(ix + math.cos(ang) * 0.014, iy + math.sin(ang) * 0.012, 0.0075, 0, 2 * math.pi); c.fill()
    if ch.get('glasses'):
        for sd in (-1, 1):
            cx, cy = fx + sd * 0.205, 0.02
            setc(c, '#0e0806', 0.95); c.set_line_width(0.016); c.arc(cx, cy, 0.112, 0, 2 * math.pi); c.stroke()
            ang = math.atan2(ly - cy, lx - cx)
            setc(c, '#ffd27a', 0.85); c.set_line_width(0.009); c.arc(cx, cy, 0.112, ang - 0.6, ang + 0.6); c.stroke()
            setc(c, '#ffffff', 0.09); c.move_to(cx - 0.06, cy - 0.05); c.line_to(cx + 0.02, cy - 0.09); c.line_to(cx + 0.05, cy - 0.07); c.line_to(cx - 0.04, cy - 0.02); c.fill()
            setc(c, '#0e0806', 0.95); c.set_line_width(0.014); c.move_to(cx + sd * 0.11, cy - 0.01); c.line_to(sd * 0.47, -0.01); c.stroke()
        c.set_line_width(0.014); setc(c, '#0e0806', 0.95)
        c.move_to(fx - 0.094, 0.0); c.curve_to(fx - 0.05, -0.04, fx + 0.05, -0.04, fx + 0.094, 0.0); c.stroke()
    sf.flush()
    return out, T.ox, T.oy

def _luz(T, P, L):
    U = T.U
    N = P.N / np.linalg.norm(P.N, axis=2, keepdims=True)
    lx, ly, lz = L['pos']
    Vx = (lx - T.X) * U; Vy = (ly - T.Y) * U; Vz = lz * U - P.HP
    d = np.sqrt(Vx * Vx + Vy * Vy + Vz * Vz) + 1e-6
    ndl = np.clip((N[..., 0] * Vx + N[..., 1] * Vy + N[..., 2] * Vz) / d, 0, 1)
    rx_, ry_ = L.get('ref', (0.0, 0.0)); fall = L['fall'] * U; d0 = math.sqrt((lx - rx_) ** 2 + (ly - ry_) ** 2 + lz * lz) * U
    att = (1 + (d0 / fall) ** 2) / (1 + (d / fall) ** 2)
    kd = ndl * att
    # borda das faixas quebrada em PINCELADAS (ruído esticado na diagonal), não em manchas
    sm = T.rng.normal(0, 1, (T.H // 2 + 1, T.W // 2 + 1)).astype(np.float32)
    sm = nd.rotate(nd.gaussian_filter(sm, (0.7, 7)), 35, reshape=False, mode='reflect', order=1)
    nz = nd.zoom(sm / (sm.std() + 1e-6), 2, order=1)[:T.H, :T.W] * 0.035
    q = np.zeros_like(kd)
    for t in L['bands']: q += np.clip(((kd + nz) - (t - 0.03)) / 0.06, 0, 1)
    q /= len(L['bands'])
    bm = L['band_mix']; kq = bm * q + (1 - bm) * np.clip(kd, 0, 1.3)
    hxv, hyv, hzv = Vx / d, Vy / d, Vz / d + 1
    hn = np.sqrt(hxv * hxv + hyv * hyv + hzv * hzv)
    ndh = np.clip((N[..., 0] * hxv + N[..., 1] * hyv + N[..., 2] * hzv) / hn, 0, 1)
    spec = (P.KS * ndh ** 14 + P.EYE * ndh ** 140 * 2.2) * np.minimum(att, 1.6)
    rl = np.array(L['rim'], np.float32); rl /= np.linalg.norm(rl)
    rimv = (1 - N[..., 2]) ** 1.2 * np.clip(N[..., 0] * rl[0] + N[..., 1] * rl[1], 0, 1)
    rimv = np.clip((rimv - 0.22) / 0.14, 0, 1)
    edge = nd.distance_transform_edt(P.A > 0.5)          # contraluz só no contorno da silhueta
    rimv *= np.clip(1 - edge / L.get('rim_w', 0.045 * U), 0, 1)
    fd = np.array(L['fill'], np.float32); fd /= np.linalg.norm(fd)
    fil = np.clip(N[..., 0] * fd[0] + N[..., 1] * fd[1] + N[..., 2] * fd[2], 0, 1) * L['fill_k']
    key = hx(L['key']) * L['key_k']; amb = hx(L['amb']) * L['amb_k']
    shade = (1 - 0.6 * P.OCC)[..., None]
    col = P.ALB * (amb + key * kq[..., None] + hx(L['fill_col']) * fil[..., None]) * shade + hx(L['key']) * spec[..., None] * 0.9 \
          + hx(L['rim_col']) * L['rim_k'] * (rimv * (1 - 0.6 * q))[..., None] * shade
    A = P.A
    out = np.empty((T.H, T.W, 4), np.uint8)
    out[..., 0] = np.clip(col[..., 2] * A * 255, 0, 255); out[..., 1] = np.clip(col[..., 1] * A * 255, 0, 255)
    out[..., 2] = np.clip(col[..., 0] * A * 255, 0, 255); out[..., 3] = np.clip(A * 255, 0, 255)
    return out, att

def colar(c, img, ox, oy, x, y, scale=1.0, alpha=1.0):
    H, W = img.shape[:2]
    s = cairo.ImageSurface.create_for_data(memoryview(np.ascontiguousarray(img)), cairo.FORMAT_ARGB32, W, H)
    c.save(); c.translate(x, y); c.scale(scale, scale); c.set_source_surface(s, -ox, -oy); c.paint_with_alpha(alpha); c.restore()

def cena(W, H, seed=0):
    """Tela em pixels da cena (U=1, origem no canto): pra pintar volumes soltos (criatura, objetos) com a mesma luz"""
    T = Tela(1, W, H, 0, seed); T.ox = 0; T.oy = 0
    T.X = np.arange(W, dtype=np.float32)[None, :].repeat(H, 0); T.Y = np.arange(H, dtype=np.float32)[:, None].repeat(W, 1)
    return T, _Pilha(T)

def volume(T, P, draw, col, depth=0.8, smooth=0.22, ks=0.1, occ=6.0, tex=None, tex_k=0.0, alb_draw=None, rule=cairo.FILL_RULE_WINDING):
    a = T.mask(draw, rule); h = T.dome(a, depth, smooth)
    if tex is not None: h = h + tex * tex_k * a
    alb = T.paint(col, alb_draw)
    P.add(a, h, alb, ks=ks, occ=occ)
    return a

def iluminar(T, P, luz):
    L = dict(LUZ); L.update(luz or {}); L.setdefault('catch', False)
    return _luz(T, P, L)[0]
