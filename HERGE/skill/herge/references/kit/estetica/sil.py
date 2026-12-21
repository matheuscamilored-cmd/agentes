# sil.py (HERGÉ kit/estetica, v1.11, 18/12/2026) · silhuetas do O Rochedo: forma em UNIÃO (cada pedaço preenchido sozinho, nunca fura) + luz de contorno suave
# desenha(c, forma, bbox, luzes): rasteriza a forma na resolução do aparelho, acha a borda virada pra cada luz,
# amacia, põe um "volume" leve por dentro e um halo por fora. Nada de traço interno: é uma mancha só.
import math, cairo
import numpy as np
from scipy import ndimage as nd
from papel import hexc

# ------------------------------------------------------------------ peças (cada uma faz o próprio fill)
def bola(c, x, y, rx, ry=None, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(rx, ry or rx); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
def osso(c, p0, p1, r0, r1):
    """membro afinando de r0 a r1 (cápsula cônica)"""
    (x0, y0), (x1, y1) = p0, p1
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1e-6; nx, ny = -dy / L, dx / L
    c.move_to(x0 + nx * r0, y0 + ny * r0); c.line_to(x1 + nx * r1, y1 + ny * r1)
    c.line_to(x1 - nx * r1, y1 - ny * r1); c.line_to(x0 - nx * r0, y0 - ny * r0); c.close_path(); c.fill()
    bola(c, x0, y0, r0); bola(c, x1, y1, r1)
def contorno(c, pts):
    """contorno fechado suave (catmull-rom)"""
    n = len(pts); P = [np.array(p, float) for p in pts]
    c.move_to(*P[0])
    for i in range(n):
        p0, p1, p2, p3 = P[i - 1], P[i], P[(i + 1) % n], P[(i + 2) % n]
        a = p1 + (p2 - p0) / 6; b = p2 - (p3 - p1) / 6
        c.curve_to(a[0], a[1], b[0], b[1], p2[0], p2[1])
    c.close_path(); c.fill()
def fio(c, pts, r0, r1):
    """mecha de cabelo / dedo: curva aberta que afina"""
    n = len(pts)
    for i in range(n - 1):
        k0, k1 = i / (n - 1), (i + 1) / (n - 1)
        osso(c, pts[i], pts[i + 1], r0 + (r1 - r0) * k0, r0 + (r1 - r0) * k1)

def junta(a, L, ang):
    return (a[0] + L * math.cos(ang), a[1] + L * math.sin(ang))

# ------------------------------------------------------------------ o desenho da silhueta
def _sh(m, dy, dx):
    """m deslocado: out(p) = m(p + (dy, dx)), inteiro, fora = 0"""
    dy, dx = int(round(dy)), int(round(dx)); h, w = m.shape; o = np.zeros_like(m)
    ys, yd = (slice(dy, h), slice(0, h - dy)) if dy >= 0 else (slice(0, h + dy), slice(-dy, h))
    xs, xd = (slice(dx, w), slice(0, w - dx)) if dx >= 0 else (slice(0, w + dx), slice(-dx, w))
    o[yd, xd] = m[ys, xs]; return o
def _blur(a, s):
    if s < 0.6: return a
    if s > 6:   # borrão largo em 1/4 do tamanho
        h, w = a.shape; sm = a[::4, ::4]; b = nd.gaussian_filter(sm, s / 4)
        return np.clip(nd.zoom(b, (h / b.shape[0], w / b.shape[1]), order=1)[:h, :w], 0, 1)
    return nd.gaussian_filter(a, s)

def render(c, forma, bbox, luzes, corpo='#050507', halo=0.5, volume=0.07, pad=60):
    """devolve (sup_corpo, sup_halo, dx0, dy0) em coordenadas do aparelho, sem pintar"""
    xx, yx, xy, yy, x0, y0 = c.get_matrix(); sc = math.sqrt(abs(xx * yy - xy * yx))
    X0, Y0, X1, Y1 = bbox
    ds = [c.user_to_device(px, py) for px, py in ((X0, Y0), (X1, Y0), (X0, Y1), (X1, Y1))]
    p = int(pad * sc) + 4
    dx0 = int(math.floor(min(d[0] for d in ds))) - p; dy0 = int(math.floor(min(d[1] for d in ds))) - p
    dx1 = int(math.ceil(max(d[0] for d in ds))) + p; dy1 = int(math.ceil(max(d[1] for d in ds))) + p
    w, h = dx1 - dx0, dy1 - dy0
    A = cairo.ImageSurface(cairo.FORMAT_A8, w, h); a = cairo.Context(A)
    a.set_matrix(cairo.Matrix(xx, yx, xy, yy, x0 - dx0, y0 - dy0)); a.set_source_rgba(0, 0, 0, 1); forma(a); A.flush()
    m = np.ndarray((h, A.get_stride()), np.uint8, A.get_data())[:, :w].astype(np.float32) / 255
    out = m[..., None] * np.array(hexc(corpo)[:3], np.float32)
    hal = np.zeros((h, w, 3), np.float32)
    for (lx, ly, cor, forca, larg) in luzes:
        ddx, ddy = xx * lx + xy * ly, yx * lx + yy * ly; n = math.hypot(ddx, ddy) or 1; ddx, ddy = ddx / n, ddy / n
        L = max(1.5, larg * sc)
        rim = np.clip(m - _sh(m, ddy * L, ddx * L), 0, 1)
        rim = _blur(rim, 0.18 * L) * m
        wrap = _blur(np.clip(m - _sh(m, ddy * L * 6, ddx * L * 6), 0, 1), 2.2 * L) * m
        cc = np.array(hexc(cor)[:3], np.float32)
        out += (forca * rim + forca * volume * wrap)[..., None] * cc
        hal += (_blur(rim, 3 * L + 4) * (1 - m) * halo * forca)[..., None] * cc
    out = np.minimum(out, m[..., None])
    def sup(rgb, al):
        b = np.zeros((h, w, 4), np.uint8)
        b[..., 0] = np.clip(rgb[..., 2] * 255, 0, 255); b[..., 1] = np.clip(rgb[..., 1] * 255, 0, 255)
        b[..., 2] = np.clip(rgb[..., 0] * 255, 0, 255); b[..., 3] = np.clip(al * 255, 0, 255)
        return cairo.ImageSurface.create_for_data(memoryview(b), cairo.FORMAT_ARGB32, w, h), b
    s1, b1 = sup(out, m); s2, b2 = sup(hal, np.clip(hal.max(2), 0, 1))
    return (s1, b1, s2, b2, dx0, dy0)

def pinta(c, r, a=1.0):
    s1, _, s2, _, dx0, dy0 = r
    c.save(); c.identity_matrix()
    c.set_source_surface(s1, dx0, dy0); c.paint_with_alpha(a)
    c.set_operator(cairo.OPERATOR_ADD); c.set_source_surface(s2, dx0, dy0); c.paint_with_alpha(a)
    c.restore()

def desenha(c, forma, bbox, luzes, a=1.0, **kw):
    pinta(c, render(c, forma, bbox, luzes, **kw), a)

# sprite: a silhueta assada uma vez numa escala S e reusada com a câmera (pra cenas que mexem)
_spr = {}
def sprite(key, forma, bbox, luzes, S=1.6, **kw):
    if key not in _spr:
        X0, Y0, X1, Y1 = bbox
        w, h = int((X1 - X0 + 200) * S), int((Y1 - Y0 + 200) * S)
        T = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); t = cairo.Context(T)
        t.scale(S, S); t.translate(-(X0 - 100), -(Y0 - 100))
        _spr[key] = (render(t, forma, bbox, luzes, **kw), X0 - 100, Y0 - 100, S)
    return _spr[key]
def pinta_sprite(c, spr, dx=0.0, dy=0.0, a=1.0):
    r, ox, oy, S = spr; s1, _, s2, _, dx0, dy0 = r
    c.save(); c.translate(ox + dx, oy + dy); c.scale(1 / S, 1 / S)
    c.set_source_surface(s1, dx0, dy0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint_with_alpha(a)
    c.set_operator(cairo.OPERATOR_ADD); c.set_source_surface(s2, dx0, dy0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint_with_alpha(a)
    c.restore()

# ------------------------------------------------------------------ AS FORMAS
def coisa(c):
    """a coisa saindo do mar, de PERFIL olhando pra direita (pras janelas da estação, no alto). Quase gente, mas
    errada: corcunda, pescoço comprido e fino jogado pra frente (feito urubu), costela saltada e barriga funda,
    braço comprido pendurado com dedos longos, cabelo molhado em mechas. Água pela coxa (y = 1236). Cabeça ~ (752, 640)."""
    # cabeça de perfil (cabelo molhado colado), queixo erguido pra estação
    contorno(c, [(694, 646), (697, 608), (716, 580), (748, 566), (780, 570), (802, 588), (811, 612), (812, 630),
                 (826, 650), (821, 659), (813, 662), (816, 674), (811, 681), (813, 692), (804, 704), (790, 714),
                 (770, 720), (750, 716), (728, 700), (708, 678)])
    # pescoço comprido e fino, saindo das costas curvadas pra frente
    osso(c, (668, 806), (712, 696), 27, 21)
    contorno(c, [(704, 690), (742, 714), (736, 748), (712, 800), (686, 830), (662, 820), (680, 760)])
    # tronco corcunda: escápula alta nas costas, costela saltada, barriga funda, quadril, começo da coxa
    contorno(c, [(668, 790), (700, 806), (728, 840), (746, 884), (750, 930), (738, 970), (712, 1010), (704, 1060),
                 (716, 1110), (726, 1170), (722, 1244), (626, 1244), (616, 1180), (606, 1120), (622, 1050),
                 (620, 980), (612, 920), (618, 866), (636, 822), (652, 800)])
    for (yy, d) in ((880, 4), (912, 5), (944, 4)):                          # as costelas marcando na luz
        bola(c, 744 + d * 0.2, yy, 9, 6)
    # braço de cá, comprido, pendurado na frente da barriga funda; dedos compridos entram na água
    sh = (690, 844); el = (742, 1030); wr = (770, 1196)
    osso(c, sh, el, 29, 17); osso(c, el, wr, 16, 10)
    bola(c, 775, 1208, 11, 16, -0.25)
    for (fx, fy, r) in ((772, 1258, 3.2), (782, 1260, 3.4), (791, 1252, 3.0), (798, 1238, 2.6)):
        fio(c, [(776, 1214), ((776 + fx) / 2 + 3, (1214 + fy) / 2), (fx, fy)], 4.2, r * 0.55)
    # mechas de cabelo molhado caindo reto da nuca (com vão entre elas: a luz passa)
    for (x0, y0, x1, y1, r, bow) in ((698, 626, 668, 900, 10, -14), (702, 646, 690, 968, 8, -8), (708, 664, 708, 930, 6, -4),
                                     (696, 606, 652, 846, 7, -20), (714, 676, 724, 872, 4.5, 2), (700, 600, 646, 800, 5, -24)):
        fio(c, [(x0, y0), (x0 + bow, y0 + 60), ((x0 + x1) / 2 + bow * 0.6, (y0 + y1) / 2 + 20), (x1, y1)], r, 1.2)

COISA_BBOX = (590, 540, 850, 1270)

def pessoa_frente(c, x, y, k=1.0, inclina=0.0, braco_cima=False):
    """alguém em pé de frente (contraluz), cabeça em (x, y). Ombro natural, braços soltos, perna levemente aberta.
    Altura ~ 830 * k. 'inclina' entorta a cabeça (radianos)."""
    c.save(); c.translate(x, y); c.scale(k, k)
    bola(c, 0, 0, 41, 52, inclina); bola(c, -4, -14, 44, 42, inclina)             # cabeça + cabelo
    contorno(c, [(-21, 30), (21, 30), (24, 74), (-24, 74)])                       # pescoço
    contorno(c, [(-24, 66), (24, 66), (52, 78), (84, 94), (104, 122), (110, 162), (102, 226), (92, 298), (84, 356),
                 (92, 430), (56, 448), (0, 440), (-60, 444), (-96, 424), (-88, 356), (-94, 298), (-104, 226),
                 (-110, 166), (-104, 124), (-86, 96), (-54, 80)])                  # tronco de jaqueta, ombro caído
    for s in (-1, 1):
        if braco_cima and s == 1:
            osso(c, (100, 120), (150, 0), 28, 22); osso(c, (150, 0), (170, -130), 22, 16); bola(c, 172, -150, 17, 24, 0.2)
        else:
            osso(c, (s * 98, 124), (s * 120, 296), 27, 20); osso(c, (s * 120, 296), (s * 116, 448), 20, 15)
            bola(c, s * 114, 478, 15, 26, -s * 0.08)
        osso(c, (s * 46, 430), (s * 54, 606), 46, 32); osso(c, (s * 54, 606), (s * 58, 768), 31, 21)
        bola(c, s * 64, 786, 30, 15)
    c.restore()

def sentado_perfil(c, x, y, k=1.0):
    """você sentado no degrau, de PERFIL virado pra esquerda, curvado, cotovelo no joelho, olhando a câmera nas
    mãos. Cabeça em (x, y). Devolve onde fica a telinha da câmera (pra luz no rosto)."""
    c.save(); c.translate(x, y); c.scale(-k, k)        # desenhado virado pra direita e espelhado
    bola(c, 0, 0, 50, 57, 0.5)                                            # cabeça baixa
    contorno(c, [(26, 20), (44, 30), (50, 44), (40, 52), (30, 50)])        # nariz e queixo de perfil
    contorno(c, [(-34, -30), (-6, -52), (30, -46), (48, -24), (20, -30), (-20, -20)])   # cabelo curto
    contorno(c, [(-26, 40), (18, 56), (24, 84), (-14, 92)])                # pescoço
    contorno(c, [(-18, 76), (26, 82), (46, 124), (44, 190), (32, 250), (22, 306), (-20, 346), (-84, 352), (-104, 320),
                 (-104, 250), (-96, 170), (-78, 112), (-48, 84)])           # tronco curvado (costas em arco)
    osso(c, (-56, 322), (132, 282), 50, 37)                                # coxa (joelho alto: degrau de baixo)
    osso(c, (132, 282), (128, 470), 34, 22)                                # canela
    contorno(c, [(108, 454), (146, 452), (196, 474), (200, 494), (106, 496)])  # pé
    osso(c, (-4, 116), (104, 252), 28, 21)                                 # braço até o joelho
    osso(c, (104, 252), (148, 194), 20, 15)                                # antebraço pra frente, mão na frente do rosto
    contorno(c, [(132, 172), (186, 168), (190, 202), (136, 208)])          # a câmera nas mãos (de lado)
    bola(c, 192, 186, 9, 11)                                               # lente
    bola(c, 146, 204, 16, 13)                                              # mão
    c.restore()
    return (x - 150 * k, y + 160 * k)

def andando_perfil(c, x, y, k=1.0, fase=0.0, mira=-0.5):
    """você andando pra direita, de PERFIL, mochila nas costas, braço esticado com a lanterna (ângulo 'mira').
    Cabeça em (x, y). Devolve a ponta da lanterna em coordenadas do desenho."""
    c.save(); c.translate(x, y); c.scale(k, k)
    bola(c, 0, 0, 44, 50, -0.1)
    contorno(c, [(30, -14), (48, -6), (52, 8), (44, 18), (46, 30), (34, 42)])       # rosto (nariz, queixo)
    contorno(c, [(-44, -14), (-30, -48), (6, -58), (40, -44), (54, -30), (20, -34), (-20, -30)])   # boné
    contorno(c, [(-10, 34), (18, 34), (24, 70), (-16, 74)])                          # pescoço
    contorno(c, [(-20, 66), (28, 70), (48, 120), (46, 220), (36, 330), (30, 390), (-36, 396), (-46, 320), (-56, 210),
                 (-50, 110)])                                                       # tronco
    contorno(c, [(-46, 86), (-14, 92), (-14, 300), (-56, 316), (-104, 296), (-112, 150), (-90, 96)])   # mochila
    s = math.sin(fase * 2 * math.pi); s2 = math.sin(fase * 2 * math.pi + math.pi)
    hip = (-6, 380)
    for sw, ph in ((s, fase), (s2, fase + 0.5)):
        a1 = math.pi / 2 - 0.42 * sw                                                 # coxa balança
        kn = junta(hip, 200, a1)
        bend = 0.1 + 0.55 * max(0.0, math.sin(ph * 2 * math.pi + 1.2))
        an = junta(kn, 196, a1 + bend)
        osso(c, hip, kn, 40, 30); osso(c, kn, an, 29, 20)
        fa = a1 + bend - math.pi / 2
        toe = (an[0] + 64 * math.cos(fa), an[1] + 64 * math.sin(fa))
        osso(c, (an[0] - 6, an[1] + 6), toe, 18, 11)
    shp = (14, 112)
    el = junta(shp, 140, 1.25); hd = junta(el, 128, mira * 0.6 - 0.1)                # cotovelo pra baixo, mão na altura do peito
    osso(c, shp, el, 26, 20); osso(c, el, hd, 20, 16); bola(c, hd[0], hd[1], 17, 15)
    tip = junta(hd, 58, mira); osso(c, hd, tip, 13, 15)                              # a lanterna aponta pro alvo
    osso(c, (-10, 120), junta((-10, 120), 140, math.pi / 2 + 0.35 * s), 24, 19)       # o outro braço balançando
    c.restore()
    return (x + tip[0] * k, y + tip[1] * k)
