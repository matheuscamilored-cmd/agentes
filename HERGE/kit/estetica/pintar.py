# Personagem PINTADO (estilo pintura sombreada): o mesmo boneco 2D do boneco.py, mas cada peça ganha volume
# (a forma é "inflada" pela distância até a borda), luz de verdade (chave dourada + contraluz colorido),
# sombra de contato entre as peças e luz em faixas de pincel. Os traços do rosto (olho, boca, sobrancelha) ficam
# por cima como desenho. Uso: layer = pintar(lambda c: B.bust(c, ...), key=(...), rim=(...))
import math
import numpy as np, cairo
import scipy.ndimage as nd
import boneco as B, papel as P
W, H = 1080, 1920

def _rgb(h):
    h = h.lstrip('#'); return np.array([int(h[4:6], 16), int(h[2:4], 16), int(h[0:2], 16)], np.float32) / 255   # BGR

def capture(draw):
    rec = []; orig = B.paint
    def flat(c, path, pal, luz, size):
        path(c); P.src(c, pal[0] if isinstance(pal[0], str) else '#888888'); c.fill()
        rec.append((c.get_matrix(), path, size))
    B.paint = flat
    try:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); draw(c); s.flush()
    finally:
        B.paint = orig
    alb = np.ndarray((H, W, 4), np.uint8, s.get_data()).copy()
    return alb, rec

def _mask(m, path):
    s = cairo.ImageSurface(cairo.FORMAT_A8, W, H); c = cairo.Context(s); c.set_matrix(m); path(c); c.set_source_rgba(0, 0, 0, 1); c.fill(); s.flush()
    return np.ndarray((H, s.get_stride()), np.uint8, s.get_data())[:, :W].copy()

def pintar(draw, key=(0.25, 0.55, 0.8), key_col='#ffc45a', key_k=1.25, rim=(-0.9, -0.3), rim_col='#ff4a24', rim_k=0.9,
           amb_col='#1a2236', amb_k=0.5, bands=(0.16, 0.38, 0.62, 0.84), bulge=0.9, seed=0, point=None, fall=700.0):
    """point=(x, y, z): luz pontual (lanterna) no quadro, z = quanto está à frente do plano (px); fall = alcance"""
    alb, rec = capture(draw)
    N = np.zeros((H, W, 3), np.float32); N[..., 2] = 1
    occ = np.zeros((H, W), np.float32)
    for m, path, size in rec:
        mk = _mask(m, path)
        ys, xs = np.nonzero(mk > 8)
        if len(xs) == 0: continue
        y0, y1, x0, x1 = max(0, ys.min() - 4), min(H, ys.max() + 5), max(0, xs.min() - 4), min(W, xs.max() + 5)
        sub = mk[y0:y1, x0:x1] > 127
        d = nd.distance_transform_edt(sub)
        R = max(4.0, float(d.max()))
        u = np.clip(d / R, 0, 1)
        hgt = np.sqrt(np.clip(1 - (1 - u) ** 2, 0, 1)) * R * bulge
        hgt = nd.gaussian_filter(hgt, 1.2)
        gy, gx = np.gradient(hgt)
        n = np.dstack([-gx, -gy, np.ones_like(gx)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
        # sombra de contato: a peça de cima escurece a de baixo perto da borda dela
        a = mk[y0:y1, x0:x1].astype(np.float32) / 255
        sh = nd.gaussian_filter(a, max(3.0, R * 0.12)) * (1 - a)
        occ[y0:y1, x0:x1] = np.maximum(occ[y0:y1, x0:x1] * (1 - a), sh)
        N[y0:y1, x0:x1][sub] = n[sub]
    if point is None:
        L = np.array(key, np.float32); L /= np.linalg.norm(L)
        kd = np.clip((N * L).sum(axis=2), 0, 1)
    else:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        lx, ly, lz = point
        Lv = np.dstack([lx - xx, ly - yy, np.full_like(xx, lz)]); dist = np.linalg.norm(Lv, axis=2, keepdims=True); Lv /= dist
        kd = np.clip((N * Lv).sum(axis=2), 0, 1) / (1 + (dist[..., 0] / fall) ** 2)
    # luz em faixas de pincel (degraus macios), com a borda do degrau quebrada pelo risco
    rng = np.random.default_rng(seed)
    nz = nd.gaussian_filter(rng.normal(0, 1, (H // 4, W // 4)).astype(np.float32), 1.0)
    nz = np.kron(nz, np.ones((4, 4), np.float32))[:H, :W] * 0.06
    q = np.zeros_like(kd)
    for t in bands: q += np.clip(((kd + nz) - (t - 0.035)) / 0.07, 0, 1)
    q /= len(bands)
    rl = np.array(rim, np.float32); rl /= np.linalg.norm(rl)
    rimv = (1 - N[..., 2]) ** 1.2 * np.clip(N[..., 0] * rl[0] + N[..., 1] * rl[1], 0, 1)
    rimv = np.clip((rimv - 0.28) / 0.14, 0, 1)
    shade = (1 - 0.65 * occ)
    A = alb[..., 3:4].astype(np.float32) / 255
    C = alb[..., :3].astype(np.float32) / 255          # pré-multiplicado
    light = _rgb(amb_col) * amb_k + _rgb(key_col) * key_k * q[..., None]
    out = C * light * shade[..., None] + _rgb(rim_col) * rim_k * rimv[..., None] * A * (1 - 0.6 * q[..., None])
    res = np.empty_like(alb)
    res[..., :3] = np.clip(np.minimum(out, A) * 255, 0, 255).astype(np.uint8)
    res[..., 3] = alb[..., 3]
    return res

def blit(c, layer):
    """cola a camada pintada (BGRA pré-multiplicado) no contexto"""
    s = cairo.ImageSurface.create_for_data(memoryview(np.ascontiguousarray(layer)), cairo.FORMAT_ARGB32, W, H)
    c.save(); c.identity_matrix(); c.set_source_surface(s, 0, 0); c.paint(); c.restore()
