# O ROCHEDO · bonecos 2D no ESTILO PAPEL. Mesmo boneco em todas as cenas e episódios (modela uma vez, usa sempre).
# Proporção de gente (cabeça ~1/5,5 da altura), luz de quadrinho em duas cores por peça (lado aceso + sombra
# azul-escura), contraluz quando é noite. Mesma chamada do rig antigo: character(c, x, y, r, ch, pose, t), com
# y = centro da cabeça antiga e o pé em y + 4.3 r.
import math, random
import cairo
import papel as P
from papel import src, hexc, mix, INK, NAVY, NAVY2, SLATE, STEEL, RUST, CRIM, RED, ORANGE, AMBER, CREAM, CREAM2, GOLD, LIGHT

# ---------------------------------------------------------------- elenco (cores só da paleta do papel)
def _p(**k): return k
SHIRT = dict(lit=ORANGE, mid=RED, sh=RUST, rim=AMBER)
VEST = dict(lit='#f07a2c', mid=RED, sh=RUST, rim=GOLD)
VOCE = _p(name='voce', skin='#b67a4e', hair='messy', hair_c=INK, top=SHIRT, pants=SLATE, shoe=INK, build='m', strap=True, age=27)
HELENA = _p(name='helena', skin='#e5bf98', hair='bun', hair_c='#9aa0ab', top=SHIRT, pants=SLATE, shoe=INK, build='f', glasses=True, age=54, h=0.97)
CAIO = _p(name='caio', skin='#c58a5c', hair='buzz', hair_c=INK, top=dict(lit=STEEL, mid=NAVY2, sh=INK, rim=CREAM2), pants=NAVY2, shoe=INK,
          build='broad', beard=True, wetsuit=True, age=31, h=1.03)
PRI = _p(name='pri', skin='#7a4a2e', hair='curly', hair_c=INK, top=SHIRT, pants=SLATE, shoe=INK, build='f', bandana=RED, age=34, h=0.96)
OTAVIO = _p(name='otavio', skin='#e2b08a', hair='side', hair_c='#5a2414', top=SHIRT, pants=SLATE, shoe=INK, build='m', headlamp=True, stubble=True, age=40, h=1.01)
LIA = _p(name='lia', skin='#c7926a', hair='pony', hair_c=INK, top=SHIRT, pants=SLATE, shoe=INK, build='f', age=29, h=0.95)
JOSUE = _p(name='josue', skin='#a06a44', hair='short', hair_c='#d8d4cc', top=dict(lit='#8a93a3', mid=STEEL, sh=NAVY, rim=CREAM2), vest=VEST,
           pants=NAVY2, shoe=INK, build='heavy', cap=NAVY2, mustache='#e8e2d4', knife=True, age=61, h=1.0)
TONHO = _p(name='tonho', skin='#7a4a2e', hair='short', hair_c=INK, top=dict(lit=CREAM, mid=CREAM2, sh=STEEL, rim=LIGHT), vest=VEST,
           pants='#24324a', shoe=INK, build='thin', beanie=INK, age=21, h=1.02)
CAST8 = [VOCE, HELENA, CAIO, PRI, OTAVIO, LIA, JOSUE, TONHO]
NOMES = dict(voce='VOCÊ', helena='HELENA', caio='CAIO', pri='PRI', otavio='OTÁVIO', lia='LIA', josue='MESTRE JOSUÉ', tonho='TONHO')
FUNCAO = dict(voce='BIÓLOGO', helena='COORDENADORA', caio='MERGULHADOR', pri='GEÓLOGA', otavio='SISMÓLOGO', lia='OCEANÓGRAFA',
              josue='MESTRE DO BARCO', tonho='MARINHEIRO')
BUILD = dict(m=(0.62, 0.42, 1.0), f=(0.54, 0.47, 0.93), broad=(0.72, 0.45, 1.08), heavy=(0.7, 0.55, 1.12), thin=(0.56, 0.38, 0.92))

def _pal(x, kind='cloth'):
    """cor → (aceso, meio, sombra, contraluz)"""
    if isinstance(x, dict): return x['lit'], x['mid'], x['sh'], x['rim']
    return x, mix(x, INK, 0.35), mix(x, INK, 0.78), mix(x, CREAM, 0.55)

def skin_pal(h):
    return h, mix(h, RUST, 0.35), mix(h, INK, 0.8), mix(h, GOLD, 0.6)

# ---------------------------------------------------------------- luz
class Luz:
    """como a peça recebe luz: modo 'rim' (silhueta com fio de luz), 'half' (meio rosto aceso), 'flat' (dia nublado);
    L = direção de onde vem a luz (x, y), d = largura do lado aceso em fração do tamanho da peça"""
    def __init__(self, mode='half', L=(-1, -0.3), d=None, tint=None):
        self.mode = mode; n = math.hypot(*L) or 1; self.L = (L[0] / n, L[1] / n)
        self.d = d if d is not None else {'rim': 0.09, 'half': 0.45, 'flat': 0.9}[mode]; self.tint = tint

def paint(c, path, pal, luz, size):
    lit, mid, sh, rim = pal
    if luz.mode == 'rim':
        P.toned(c, path, rim, mix(sh, INK, 0.55) if isinstance(sh, str) else mix('#%02x%02x%02x' % tuple(int(v * 255) for v in sh[:3]), INK, 0.55),
                luz.L, d=max(2.0, size * luz.d))
    elif luz.mode == 'flat':
        P.toned(c, path, lit, mid, luz.L, d=size * 0.75)
    else:
        # três tons: aceso, faixa do meio e sombra (a sombra entra em degrau, como recorte de papel)
        path(c); src(c, lit); c.fill()
        c.save(); path(c); c.clip()
        c.save(); c.translate(-luz.L[0] * size * luz.d, -luz.L[1] * size * luz.d); path(c); src(c, mid); c.fill(); c.restore()
        c.translate(-luz.L[0] * size * luz.d * 1.3, -luz.L[1] * size * luz.d * 1.3); path(c); src(c, sh); c.fill()
        c.restore()

# ---------------------------------------------------------------- formas
def _limb_path(pts, w0, w1):
    """membro afinando (polígono liso entre os pontos)"""
    n = len(pts)
    def path(c):
        L, R = [], []
        for i, (x, y) in enumerate(pts):
            ww = (w0 + (w1 - w0) * i / max(1, n - 1)) / 2
            xa, ya = pts[max(0, i - 1)]; xb, yb = pts[min(n - 1, i + 1)]
            dx, dy = xb - xa, yb - ya; dl = math.hypot(dx, dy) or 1
            L.append((x - dy / dl * ww, y + dx / dl * ww)); R.append((x + dy / dl * ww, y - dx / dl * ww))
        c.move_to(*L[0])
        for p in L[1:]: c.line_to(*p)
        x, y = pts[-1]; xa, ya = pts[-2]; ang = math.atan2(y - ya, x - xa)
        c.arc(x, y, w1 / 2, ang - math.pi / 2, ang + math.pi / 2)
        for p in reversed(R): c.line_to(*p)
        x, y = pts[0]; xb, yb = pts[1]; ang = math.atan2(yb - y, xb - x)
        c.arc(x, y, w0 / 2, ang + math.pi / 2, ang + 3 * math.pi / 2)
        c.close_path()
    return path

def _ell(x, y, rx, ry, rot=0.0):
    def path(c):
        c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(rx, 0.1), max(ry, 0.1)); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    return path

def _poly(pts, smooth=True):
    def path(c):
        if smooth:
            n = len(pts); c.move_to((pts[-1][0] + pts[0][0]) / 2, (pts[-1][1] + pts[0][1]) / 2)
            for i in range(n):
                p1 = pts[i]; p2 = pts[(i + 1) % n]; m = ((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2)
                c.curve_to(p1[0], p1[1], p1[0], p1[1], m[0], m[1])
            c.close_path()
        else:
            c.move_to(*pts[0])
            for p in pts[1:]: c.line_to(*p)
            c.close_path()
    return path

def _dir(a, b, L):
    dx, dy = b[0] - a[0], b[1] - a[1]; dl = math.hypot(dx, dy) or 1
    return dx / dl * L, dy / dl * L

# ---------------------------------------------------------------- cabeça
def head(c, hx, hy, h, ch, pose, t, luz):
    """h = meia altura da cabeça (px). look desloca o rosto; back = de costas"""
    lk = pose.get('look', (0, 0)); back = pose.get('back', False)
    fear = pose.get('fear', 0.0)
    wf = 0.8 if ch.get('build') in ('f', 'thin') else 0.86
    c.save(); c.translate(hx, hy)
    if fear: c.translate(math.sin(t * 53) * h * 0.015 * fear, math.cos(t * 61) * h * 0.01 * fear)
    c.rotate(pose.get('tilt', 0.0))
    sk = skin_pal(ch['skin']); hp = _pal(ch['hair_c'])
    hair_mode = 'rim' if luz.mode == 'rim' else 'half'
    hl = Luz(hair_mode, luz.L, 0.12 if hair_mode == 'rim' else 0.35)
    # cabelo de trás
    _hair(c, h, ch, hp, hl, 'back', wf, pose)
    ox = lk[0] * h * 0.12
    face = _poly([(0, -h), (wf * h * 0.82, -h * 0.62), (wf * h, -h * 0.05), (wf * h * 0.8, h * 0.55), (wf * h * 0.3, h * 0.98),
                  (-wf * h * 0.3, h * 0.98), (-wf * h * 0.8, h * 0.55), (-wf * h, -h * 0.05), (-wf * h * 0.82, -h * 0.62)])
    if not back:
        for sx in (-1, 1):
            paint(c, _ell(sx * wf * h * 0.98 + ox * 0.3, h * 0.08, h * 0.13, h * 0.22), sk, luz, h * 0.26)
    paint(c, face, sk, luz, 2 * h)
    if back:
        _hair(c, h, ch, hp, hl, 'backfull', wf, pose); c.restore(); return
    big = h >= 14
    if big: _face(c, h, ch, pose, t, luz, wf, ox, sk, fear)
    _hair(c, h, ch, hp, hl, 'front', wf, pose)
    if ch.get('cap'): _cap(c, h, ch, luz, wf)
    if ch.get('beanie'): _beanie(c, h, ch, luz, wf)
    if ch.get('headlamp'): _headlamp(c, h, ch, luz, wf, pose)
    if ch.get('glasses') and big: _glasses(c, h, ox, luz)
    c.restore()

def _shade_side(luz):
    return -1 if luz.L[0] > 0.15 else (1 if luz.L[0] < -0.15 else 0)

def _face(c, h, ch, pose, t, luz, wf, ox, sk, fear):
    lit, mid, sh, rim = sk
    dark = luz.mode == 'rim'
    side = _shade_side(luz)                       # +1: a sombra está à direita
    under = luz.L[1] > 0.6
    # traços: olhos, sobrancelha, nariz, boca (no lado escuro quase somem)
    def tone_at(x):
        if dark: return 0.25
        if side == 0: return 1.0
        return 0.35 if x * side > h * 0.15 else 1.0
    ey = -h * 0.06; ex = h * 0.34 * wf / 0.86
    blink = pose.get('blink', 0.0) if fear < 0.5 else 0.0
    lx, ly = pose.get('look', (0, 0))
    for sx in (-1, 1):
        x = sx * ex + ox; k = tone_at(x)
        # cavidade do olho
        src(c, sh, 0.28 if not under else 0.1); _ell(x, ey - h * 0.03, h * 0.2, h * 0.13)(c); c.fill()
        shade = k < 0.5 and not dark        # olho do lado escuro: MESMO tamanho, só mais apagado (pedido do Teus 18/12)
        if dark:
            continue
        rw, rh = h * 0.15 * (1 + 0.15 * fear), h * 0.075 * (1 + 0.5 * fear)
        if blink >= 0.95:
            P.brush(c, [(x - rw, ey), (x, ey + rh * 0.6), (x + rw, ey)], h * 0.04, INK, 0.9, taper=(0.3, 1, 0.3), seed=3)
            continue
        def almond(c, x=x):
            c.move_to(x - rw, ey); c.curve_to(x - rw * 0.4, ey - rh * 1.25, x + rw * 0.4, ey - rh * 1.25, x + rw, ey)
            c.curve_to(x + rw * 0.4, ey + rh * 1.15, x - rw * 0.4, ey + rh * 1.15, x - rw, ey); c.close_path()
        almond(c); src(c, mix(CREAM, sh if isinstance(sh, str) else INK, 0.45) if shade else CREAM); c.fill()
        c.save(); almond(c); c.clip()
        ir = h * (0.07 - 0.025 * fear); jx = math.sin(t * 41 + sx) * h * 0.01 * fear
        px = x + lx * rw * 0.45 + jx; py = ey + ly * rh * 0.4
        c.arc(px, py, ir, 0, 2 * math.pi); src(c, '#2a1a12'); c.fill()
        c.arc(px, py, ir * 0.55, 0, 2 * math.pi); src(c, INK); c.fill()
        c.arc(px + ir * 0.35, py - ir * 0.4, ir * 0.28, 0, 2 * math.pi); src(c, LIGHT, 0.6 if shade else 0.95); c.fill()
        src(c, sh, 0.55); c.rectangle(x - rw, ey - rh * 1.3, 2 * rw, rh * (0.6 - 0.5 * fear)); c.fill()   # pálpebra
        c.restore()
        P.brush(c, [(x - rw * 1.05, ey + rh * 0.05), (x, ey - rh * 1.05), (x + rw * 1.05, ey)], h * 0.03, INK, 0.9, taper=(0.2, 1, 0.4), seed=5 + sx)
    # sobrancelhas (pincelada)
    kind = pose.get('brow', 'neutral')
    for sx in (-1, 1):
        x = sx * ex + ox; y = ey - h * 0.22
        inner = {'worried': -0.1, 'scared': -0.14, 'terror': -0.2, 'angry': 0.08, 'stern': 0.04}.get(kind, 0.0)
        outer = {'worried': 0.04, 'scared': -0.06, 'terror': -0.1, 'angry': -0.06, 'stern': -0.01}.get(kind, -0.02)
        a = (x - sx * h * 0.16, y + inner * h); b = (x + sx * h * 0.2, y + outer * h)
        col = ch['hair_c'] if ch['hair_c'] not in ('#9aa0ab', '#d8d4cc') else mix(ch['hair_c'], INK, 0.3)
        P.brush(c, [a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - h * 0.04), b], h * 0.075, col, 0.95 if tone_at(x) > 0.5 or dark else 0.85,
                taper=(0.9, 1.0, 0.2), seed=11 + sx)
    # nariz: sombra do lado oposto à luz
    nx = ox * 1.2; ny = h * 0.28
    ns = side if side != 0 else 1
    if under:
        src(c, sh, 0.7); _poly([(nx - h * 0.1, ny - h * 0.02), (nx + h * 0.1, ny - h * 0.02), (nx, ny - h * 0.5)], smooth=False)(c); c.fill()
    else:
        src(c, sh, 0.55 if not dark else 0.2)
        c.move_to(nx + ns * h * 0.02, ey + h * 0.06); c.curve_to(nx + ns * h * 0.1, ny - h * 0.1, nx + ns * h * 0.14, ny, nx + ns * h * 0.02, ny + h * 0.04)
        c.line_to(nx - ns * h * 0.08, ny + h * 0.02); c.curve_to(nx, ny - h * 0.05, nx, ny - h * 0.2, nx + ns * h * 0.02, ey + h * 0.06); c.close_path(); c.fill()
    for sx in (-1, 1):
        src(c, INK, 0.5); c.arc(nx + sx * h * 0.06, ny + h * 0.01, h * 0.022, 0, 2 * math.pi); c.fill()
    # bigode / barba
    if ch.get('stubble'):
        src(c, INK, 0.18); _poly([(-h * 0.62 + ox, h * 0.35), (h * 0.62 + ox, h * 0.35), (h * 0.3 + ox, h * 0.95), (-h * 0.3 + ox, h * 0.95)])(c); c.fill()
    if ch.get('beard'):
        bp = _poly([(-wf * h * 0.86, h * 0.2), (-h * 0.3 + ox, h * 0.72), (h * 0.3 + ox, h * 0.72), (wf * h * 0.86, h * 0.2),
                    (wf * h * 0.72, h * 0.66), (h * 0.3, h * 1.04), (-h * 0.3, h * 1.04), (-wf * h * 0.72, h * 0.66)])
        paint(c, bp, _pal(ch['hair_c']), Luz('rim' if dark else 'half', luz.L, 0.2), 2 * h)
    # boca
    my = h * 0.55; mx = ox
    mk = pose.get('mouth', 'neutral'); op = pose.get('open', 0.0) if mk.startswith('talk') else 0.0
    if mk.startswith('talk') and op > 0.08:
        rw, rh = h * (0.16 if not fear else 0.14), h * (0.03 + 0.14 * op) * (1 + (0.1 * math.sin(t * 43) if fear else 0))
        src(c, '#2a0b0a'); _ell(mx, my + rh * 0.3, rw, rh)(c); c.fill()
        if fear:
            c.save(); _ell(mx, my + rh * 0.3, rw, rh)(c); c.clip(); src(c, CREAM, 0.9); c.rectangle(mx - rw, my + rh * 0.3 - rh, 2 * rw, h * 0.045); c.fill(); c.restore()
    elif mk == 'o':
        src(c, '#2a0b0a'); _ell(mx, my + h * 0.03, h * 0.08, h * 0.1)(c); c.fill()
    else:
        curve = {'frown': -0.05, 'smile': 0.06, 'grimace': -0.02}.get(mk, -0.01)
        P.brush(c, [(mx - h * 0.16, my), (mx, my + curve * h), (mx + h * 0.16, my)], h * 0.035, '#2a0b0a', 0.85, taper=(0.3, 1, 0.3), seed=21)
    src(c, sh, 0.35 if not dark else 0.15); _ell(mx, my + h * 0.15, h * 0.12, h * 0.035)(c); c.fill()   # sombra do lábio de baixo
    if ch.get('mustache'):
        mp = _poly([(mx - h * 0.36, my + h * 0.06), (mx - h * 0.3, my - h * 0.12), (mx - h * 0.08, my - h * 0.2), (mx + h * 0.08, my - h * 0.2),
                    (mx + h * 0.3, my - h * 0.12), (mx + h * 0.36, my + h * 0.06), (mx + h * 0.12, my - h * 0.02), (mx - h * 0.12, my - h * 0.02)])
        paint(c, mp, _pal(ch['mustache']), Luz('rim' if dark else 'half', luz.L, 0.25), h * 0.5)
    if fear >= 0.5 and not dark:      # pele fria de medo
        src(c, STEEL, 0.12 * fear); _ell(ox, 0, wf * h, h)(c); c.fill()

def _hair(c, h, ch, hp, hl, layer, wf, pose):
    st = ch['hair']; W_ = wf * h
    if st == 'bun':
        if layer == 'back':
            paint(c, _ell(0, -h * 1.02, h * 0.36, h * 0.3), hp, hl, h * 0.7)
        elif layer in ('front', 'backfull'):
            p = _poly([(-W_ * 1.04, -h * 0.05), (-W_ * 0.96, -h * 0.7), (-h * 0.3, -h * 1.06), (h * 0.3, -h * 1.06), (W_ * 0.96, -h * 0.7), (W_ * 1.04, -h * 0.05),
                       (W_ * 0.86, -h * 0.25), (W_ * 0.5, -h * 0.55), (0, -h * 0.62), (-W_ * 0.5, -h * 0.55), (-W_ * 0.86, -h * 0.25)])
            if layer == 'backfull':
                p = _poly([(-W_ * 1.04, h * 0.2), (-W_ * 1.0, -h * 0.7), (-h * 0.3, -h * 1.06), (h * 0.3, -h * 1.06), (W_ * 1.0, -h * 0.7), (W_ * 1.04, h * 0.2), (0, h * 0.35)])
            paint(c, p, hp, hl, 2 * h)
            if layer == 'backfull': paint(c, _ell(0, -h * 0.95, h * 0.36, h * 0.3), hp, hl, h * 0.7)
            for k in (1, 3):
                P.brush(c, [(-W_ * 0.7 + k * W_ * 0.3, -h * 0.58), (-W_ * 0.5 + k * W_ * 0.25, -h * 0.86), (-h * 0.1 + k * h * 0.05, -h * 1.0)],
                        h * 0.025, hp[3], 0.25, taper=(0.3, 1, 0), seed=31 + k)
    elif st == 'pony':
        if layer == 'back':
            tail = _limb_path([(W_ * 0.5, -h * 0.75), (W_ * 1.0, -h * 0.3 + math.sin(pose.get('_t', 0) * 2) * h * 0.04), (W_ * 1.05, h * 0.6)], h * 0.34, h * 0.1)
            paint(c, tail, hp, hl, h * 0.4)
        elif layer in ('front', 'backfull'):
            p = _poly([(-W_ * 1.03, h * 0.05), (-W_ * 0.98, -h * 0.7), (-h * 0.2, -h * 1.07), (h * 0.4, -h * 1.04), (W_ * 0.98, -h * 0.66), (W_ * 1.03, h * 0.0),
                       (W_ * 0.8, -h * 0.4), (h * 0.1, -h * 0.66), (-W_ * 0.7, -h * 0.5), (-W_ * 0.9, -h * 0.2)])
            if layer == 'backfull': p = _poly([(-W_ * 1.03, h * 0.3), (-W_ * 1.0, -h * 0.7), (0, -h * 1.07), (W_ * 1.0, -h * 0.7), (W_ * 1.03, h * 0.3), (0, h * 0.4)])
            paint(c, p, hp, hl, 2 * h)
    elif st == 'curly':
        R = random.Random(41)
        blobs = [(R.uniform(-1.25, 1.25) * W_, R.uniform(-1.35, 0.2) * h, R.uniform(0.28, 0.42) * h) for _ in range(26)]
        blobs = [b for b in blobs if (b[0] / (1.25 * W_)) ** 2 + ((b[1] + 0.55 * h) / (0.95 * h)) ** 2 < 1.1]
        if layer in ('back', 'backfull'):
            def p(c):
                for x, y, r in blobs: c.new_sub_path(); c.arc(x, y, r, 0, 2 * math.pi)
                c.new_sub_path(); _ell(0, -h * 0.5, W_ * 1.15, h * 0.8)(c)
            paint(c, p, hp, hl, h * 0.5)
        if layer == 'front':
            def p(c):
                for x, y, r in blobs:
                    if y < -h * 0.55: c.new_sub_path(); c.arc(x, y, r, 0, 2 * math.pi)
                c.new_sub_path(); _ell(0, -h * 0.85, W_ * 0.95, h * 0.33)(c)
            paint(c, p, hp, hl, h * 0.5)
            if ch.get('bandana'):
                bp = _poly([(-W_ * 1.02, -h * 0.5), (-W_ * 0.5, -h * 0.78), (W_ * 0.5, -h * 0.78), (W_ * 1.02, -h * 0.5), (W_ * 0.95, -h * 0.32), (0, -h * 0.55), (-W_ * 0.95, -h * 0.32)])
                paint(c, bp, _pal(ch['bandana']), Luz(hl.mode, hl.L, 0.3), h * 0.5)
    elif st in ('short', 'messy', 'buzz', 'side'):
        if layer in ('front', 'backfull'):
            top = -h * (1.08 if st != 'buzz' else 1.02)
            if layer == 'backfull':
                p = _poly([(-W_ * 1.02, h * 0.15), (-W_ * 1.0, -h * 0.6), (0, top), (W_ * 1.0, -h * 0.6), (W_ * 1.02, h * 0.15), (0, h * 0.3)])
            elif st == 'messy':
                p = _poly([(-W_ * 1.04, -h * 0.05), (-W_ * 1.02, -h * 0.72), (-h * 0.45, -h * 1.12), (h * 0.1, -h * 1.06), (h * 0.55, -h * 1.14), (W_ * 1.04, -h * 0.66),
                           (W_ * 1.04, -h * 0.1), (W_ * 0.8, -h * 0.42), (h * 0.35, -h * 0.5), (h * 0.1, -h * 0.66), (-h * 0.2, -h * 0.5), (-W_ * 0.8, -h * 0.45)], smooth=False)
            elif st == 'side':
                p = _poly([(-W_ * 1.03, -h * 0.1), (-W_ * 1.0, -h * 0.72), (-h * 0.3, -h * 1.08), (h * 0.4, -h * 1.06), (W_ * 1.02, -h * 0.62), (W_ * 1.03, -h * 0.15),
                           (W_ * 0.85, -h * 0.45), (h * 0.2, -h * 0.62), (-h * 0.4, -h * 0.72), (-W_ * 0.85, -h * 0.4)])
            else:
                hl0 = 0.66 if st == 'short' else 0.74
                p = _poly([(-W_ * 1.02, -h * 0.15), (-W_ * 0.98, -h * 0.72), (0, top), (W_ * 0.98, -h * 0.72), (W_ * 1.02, -h * 0.15),
                           (W_ * 0.86, -h * 0.5), (0, -h * hl0), (-W_ * 0.86, -h * 0.5)])
            paint(c, p, hp, hl, 2 * h)

def _cap(c, h, ch, luz, wf):
    W_ = wf * h; pal = _pal(ch['cap']); l2 = Luz('rim' if luz.mode == 'rim' else 'half', luz.L, 0.3)
    paint(c, _poly([(-W_ * 1.06, -h * 0.42), (-W_ * 0.98, -h * 0.95), (0, -h * 1.22), (W_ * 0.98, -h * 0.95), (W_ * 1.06, -h * 0.42), (0, -h * 0.55)]), pal, l2, 2 * h)
    paint(c, _poly([(-W_ * 1.1, -h * 0.5), (W_ * 1.1, -h * 0.5), (W_ * 0.95, -h * 0.32), (-W_ * 0.95, -h * 0.32)]), pal, l2, h * 0.3)
    src(c, CREAM2, 0.8); c.arc(0, -h * 0.85, h * 0.1, 0, 2 * math.pi); c.fill()      # âncora/emblema

def _beanie(c, h, ch, luz, wf):
    W_ = wf * h; pal = _pal(ch['beanie']); l2 = Luz('rim' if luz.mode == 'rim' else 'half', luz.L, 0.3)
    paint(c, _poly([(-W_ * 1.06, -h * 0.4), (-W_ * 0.96, -h * 1.0), (0, -h * 1.3), (W_ * 0.96, -h * 1.0), (W_ * 1.06, -h * 0.4)]), pal, l2, 2 * h)
    paint(c, _poly([(-W_ * 1.1, -h * 0.62), (W_ * 1.1, -h * 0.62), (W_ * 1.08, -h * 0.36), (-W_ * 1.08, -h * 0.36)], smooth=False), pal, l2, h * 0.3)

def _headlamp(c, h, ch, luz, wf, pose):
    W_ = wf * h
    src(c, INK); c.set_line_width(h * 0.09)
    c.move_to(-W_ * 1.02, -h * 0.45); c.curve_to(-W_ * 0.4, -h * 0.62, W_ * 0.4, -h * 0.62, W_ * 1.02, -h * 0.45); c.stroke()
    on = pose.get('lamp', 0.0)
    paint(c, _ell(0, -h * 0.62, h * 0.17, h * 0.12), _pal(STEEL), Luz('half', luz.L, 0.4), h * 0.3)
    if on > 0:
        src(c, LIGHT, on); c.arc(0, -h * 0.62, h * 0.09, 0, 2 * math.pi); c.fill(); P.glow(c, 0, -h * 0.62, h * 0.8, GOLD, 0.6 * on)

def _glasses(c, h, ox, luz):
    for sx in (-1, 1):
        x = sx * h * 0.3 + ox
        c.save(); c.translate(x, -h * 0.05); c.scale(h * 0.24, h * 0.18); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        src(c, INK, 0.9); c.set_line_width(h * 0.04); c.stroke()
        if luz.mode != 'rim':
            src(c, LIGHT, 0.35); c.move_to(x - h * 0.12, -h * 0.14); c.line_to(x - h * 0.02, -h * 0.2); c.set_line_width(h * 0.03); c.stroke()
        else:
            src(c, GOLD, 0.8); c.arc(x - sx * h * 0.1, -h * 0.12, h * 0.025, 0, 2 * math.pi); c.fill()
    src(c, INK, 0.9); c.set_line_width(h * 0.035); c.move_to(ox - h * 0.06, -h * 0.08); c.line_to(ox + h * 0.06, -h * 0.08); c.stroke()

# ---------------------------------------------------------------- corpo inteiro
def _conv_arm(old, sh_new, U, up, fo):
    """traduz o braço do rig antigo (cotovelo/mão relativos ao topo do tronco) pra direção + comprimento de gente"""
    (ex, ey), (hx, hy) = old
    return old

def character(c, x, y, r, ch, pose=None, t=0.0):
    pose = dict(pose or {}); pose['_t'] = t
    U = r * ch.get('h', 1.0)
    fy = y + 4.3 * r                       # o pé (igual ao rig antigo)
    sw, hw, mass = BUILD[ch.get('build', 'm')]
    luz = pose.get('luz') or Luz('half', (-1, -0.4))
    back = pose.get('back', False)
    flip = -1 if back else 1
    hd = 0.41 * U                          # meia altura da cabeça
    top = fy - 4.42 * U                    # topo da cabeça
    hy = top + hd
    sy = fy - 3.42 * U                     # linha do ombro
    hipy = fy - 2.12 * U
    S = U * sw; Hh = U * hw
    cloth = _pal(ch['top']); vest = _pal(ch['vest']) if ch.get('vest') else None
    pants = _pal(ch['pants']); skin = skin_pal(ch['skin'])
    fear = pose.get('fear', 0.0)
    bob = 0.0
    # pernas
    legs = pose.get('legs', ((-0.3, 0.0), (0.3, 0.0)))
    leg_w = U * 0.36 * mass
    for i, (lx, ph) in enumerate(legs):
        hx0 = x + (lx / 0.3) * Hh * 0.52; kx = hx0 + ph * U * 0.35; fx = hx0 + ph * U * 0.12
        ky = hipy + (fy - hipy) * 0.5 - abs(ph) * U * 0.05
        paint(c, _limb_path([(hx0, hipy), (kx, ky), (fx, fy - U * 0.12)], leg_w, leg_w * 0.62), pants, luz, leg_w)
        sd = 1 if lx > 0 else -1
        paint(c, _poly([(fx - U * 0.14, fy - U * 0.2), (fx + U * 0.14, fy - U * 0.2), (fx + sd * U * 0.32, fy - U * 0.04), (fx + sd * U * 0.3, fy), (fx - U * 0.16, fy)]),
              _pal(ch['shoe']), luz, U * 0.3)
    # tronco
    tor = _poly([(x - S, sy + U * 0.1), (x - S * 0.35, sy - U * 0.1), (x + S * 0.35, sy - U * 0.1), (x + S, sy + U * 0.1),
                 (x + S * 0.9, sy + U * 0.6), (x + Hh * 0.88, hipy - U * 0.45), (x + Hh * 1.02, hipy + U * 0.12), (x - Hh * 1.02, hipy + U * 0.12),
                 (x - Hh * 0.88, hipy - U * 0.45), (x - S * 0.9, sy + U * 0.6)])
    paint(c, tor, cloth, luz, 2 * S)
    if vest:
        for sd in (-1, 1):
            vp = _poly([(x + sd * U * 0.12, sy), (x + sd * S * 0.95, sy + U * 0.08), (x + sd * S * 0.93, sy + U * 0.7), (x + sd * Hh * 1.05, hipy - U * 0.05),
                        (x + sd * U * 0.1, hipy - U * 0.05), (x + sd * U * 0.16, sy + U * 0.6)], smooth=False)
            paint(c, vp, vest, luz, S)
            src(c, CREAM, 0.85 if luz.mode != 'rim' else 0.3); c.rectangle(x + sd * S * 0.55 - U * 0.14, sy + U * 0.95, U * 0.28, U * 0.07); c.fill()
    if ch.get('wetsuit'):
        src(c, ORANGE, 0.9 if luz.mode != 'rim' else 0.45)
        c.move_to(x - S * 0.98, sy + U * 0.25); c.line_to(x + S * 0.98, sy + U * 0.25); c.line_to(x + S * 0.95, sy + U * 0.36); c.line_to(x - S * 0.95, sy + U * 0.36); c.close_path(); c.fill()
    if not back and not vest and not ch.get('wetsuit'):
        P.brush(c, [(x - U * 0.22, sy - U * 0.02), (x, sy + U * 0.3), (x + U * 0.22, sy - U * 0.02)], U * 0.06, cloth[2], 0.8, taper=(0.4, 1, 0.4), seed=2)
        src(c, cloth[2], 0.6); c.rectangle(x - S * 0.62, sy + U * 0.55, U * 0.32, U * 0.26); c.fill()     # bolso
    if ch.get('strap') and not back:
        P.brush(c, [(x - S * 0.75, sy), (x, sy + U * 0.75), (x + Hh * 0.95, hipy - U * 0.1)], U * 0.09, INK, 0.9, taper=(1, 1, 1), seed=4)
    if ch.get('knife'):
        kx = x + Hh * 0.95 * flip; ky = hipy - U * 0.05
        paint(c, _poly([(kx - U * 0.08, ky), (kx + U * 0.08, ky), (kx + U * 0.07, ky + U * 0.55), (kx - U * 0.07, ky + U * 0.55)], smooth=False), _pal('#3b2418'), luz, U * 0.16)
        src(c, INK); c.rectangle(kx - U * 0.05, ky - U * 0.22, U * 0.1, U * 0.24); c.fill()
    # pescoço
    paint(c, _poly([(x - U * 0.15, hy + hd * 0.5), (x + U * 0.15, hy + hd * 0.5), (x + U * 0.17, sy + U * 0.02), (x - U * 0.17, sy + U * 0.02)], smooth=False),
          skin, luz, U * 0.34)
    # braços (direção do rig antigo, comprimento de gente)
    arms = pose.get('arms', (((-0.6, 0.8), (-0.55, 1.4)), ((0.6, 0.8), (0.55, 1.4))))
    ty_old = y + 0.85 * r
    hands = []
    arm_w = U * 0.27 * mass
    sleeve = cloth if not vest else _pal(ch['top'])
    for side, pts in zip((-1, 1), arms):
        shp = (x + side * (S - U * 0.16), sy + U * 0.16)
        old_sh = (x + side * 0.525 * r, ty_old + 0.12 * r)
        e_old = (x + pts[0][0] * r, ty_old + pts[0][1] * r); h_old = (x + pts[-1][0] * r, ty_old + pts[-1][1] * r)
        d1 = _dir(old_sh, e_old, U * 0.86); el = (shp[0] + d1[0], shp[1] + d1[1])
        d2 = _dir(e_old, h_old, U * 0.74); hd_ = (el[0] + d2[0], el[1] + d2[1])
        paint(c, _limb_path([shp, el, hd_], arm_w, arm_w * 0.72), sleeve, luz, arm_w)
        d3 = _dir(e_old, h_old, U * 0.16)
        paint(c, _ell(hd_[0] + d3[0], hd_[1] + d3[1], U * 0.1, U * 0.15, math.atan2(d3[1], d3[0]) - math.pi / 2), skin, luz, U * 0.2)
        hands.append((hd_[0] + d3[0], hd_[1] + d3[1]))
    ho = pose.get('head_off', (0, 0))
    head(c, x + ho[0] * r * 0.5, hy + ho[1] * r * 0.5, hd, ch, pose, t, luz)
    return dict(hands=hands, head=(x + ho[0] * r * 0.5, hy + ho[1] * r * 0.5), hd=hd, top=top)

# ---------------------------------------------------------------- close (do peito pra cima, rosto grande)
def bust(c, x, y, h, ch, pose=None, t=0.0):
    """rosto grande pro close: (x, y) = centro da cabeça, h = meia altura da cabeça em px"""
    pose = dict(pose or {}); pose['_t'] = t
    luz = pose.get('luz') or Luz('half', (-1, -0.4))
    cloth = _pal(ch['top']); vest = _pal(ch['vest']) if ch.get('vest') else None
    sw, hw, mass = BUILD[ch.get('build', 'm')]
    U = h / 0.41; sy = y + h * 1.42; S = U * sw * 1.05
    br = pose.get('breath', math.sin(t * 1.6) * h * 0.012)
    tor = _poly([(x - S * 1.22, y + h * 4), (x - S * 1.2, sy + U * 0.75), (x - S * 1.08, sy + U * 0.28), (x - S * 0.45, sy - U * 0.04 + br),
                 (x + S * 0.45, sy - U * 0.04 + br), (x + S * 1.08, sy + U * 0.28), (x + S * 1.2, sy + U * 0.75), (x + S * 1.22, y + h * 4)], smooth=False)
    paint(c, tor, cloth, luz, 2 * S)
    if vest:
        for sd in (-1, 1):
            paint(c, _poly([(x + sd * U * 0.15, sy + br), (x + sd * S * 0.95, sy + U * 0.12), (x + sd * S * 1.15, y + h * 4), (x + sd * U * 0.18, y + h * 4)], smooth=False), vest, luz, S)
    if ch.get('wetsuit'):
        src(c, ORANGE, 0.85); c.rectangle(x - S * 1.2, sy + U * 0.45, S * 2.4, U * 0.12); c.fill()
    if ch.get('strap'):
        P.brush(c, [(x - S * 0.85, sy + U * 0.05), (x + S * 0.2, sy + U * 0.9), (x + S * 1.0, y + h * 4)], U * 0.1, INK, 0.9, taper=(1, 1, 1), seed=4)
    paint(c, _poly([(x - h * 0.44, y + h * 0.5), (x + h * 0.44, y + h * 0.5), (x + h * 0.52, sy + br), (x - h * 0.52, sy + br)], smooth=False), skin_pal(ch['skin']), luz, h * 1.0)
    if not vest and not ch.get('wetsuit'):
        P.brush(c, [(x - h * 0.55, sy - h * 0.05 + br), (x, sy + h * 0.6 + br), (x + h * 0.55, sy - h * 0.05 + br)], h * 0.12, cloth[2], 0.9, taper=(0.4, 1, 0.4), seed=2)
    head(c, x, y, h, ch, pose, t, luz)
