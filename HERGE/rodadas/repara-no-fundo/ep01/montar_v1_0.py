#!/usr/bin/env python3
# Repara no Fundo · EP. 1 "A Chamada" · v1.0 (HERGÉ, 17/12/2026)
# Monta episodio.json a partir de falas.json (voz grátis Kokoro). Tudo sai dos tempos das palavras.
# A coisa só existe dentro de reflexo: lente da vó, TV apagada, vidro da janela, espelho do corredor.
import json, math

FJ = json.load(open('falas.json')); F = FJ['falas']
DUR = round(FJ['duracao'], 2)


def palavra(i, txt, n=1):
    k = 0
    for p in F[i]['palavras']:
        if p['texto'].lower().strip(',.?!:…').startswith(txt):
            k += 1
            if k == n:
                return p['t']
    raise KeyError((i, txt, n))


def corte(i): return round(F[i]['t'] - 0.12, 3)
def r3(x): return round(x, 3)


# ---------------- formas ----------------
def ret(x, y, l, a, cor, raio=None, **k):
    d = {"tipo": "ret", "x": x, "y": y, "l": l, "a": a, "cor": cor}
    if raio is not None: d["raio"] = raio
    d.update(k); return d
def elip(x, y, rx, ry, cor, **k):
    d = {"tipo": "elipse", "x": x, "y": y, "rx": rx, "ry": ry, "cor": cor}; d.update(k); return d
def circ(x, y, r, cor, **k):
    d = {"tipo": "circ", "x": x, "y": y, "r": r, "cor": cor}; d.update(k); return d
def linha(pts, larg, cor, **k):
    d = {"tipo": "linha", "pontos": pts, "largura": larg, "cor": cor}; d.update(k); return d
def poli(pts, cor, **k):
    d = {"tipo": "poli", "pontos": pts, "cor": cor}; d.update(k); return d
def grupo(itens, x=0, y=0, esc=1.0, **k):
    d = {"tipo": "grupo", "x": x, "y": y, "escala": esc, "itens": itens}; d.update(k); return d
def ent(o, t, ef="pop", som="nenhum", dur=None):
    o["entrada"] = {"t": r3(t), "efeito": ef}
    if dur: o["entrada"]["dur"] = dur
    o["som"] = som; return o
def txt(t, texto, x, y, tam=80, cor="papel", ef="pop", som="nenhum", **k):
    d = {"tipo": "texto", "texto": texto, "x": x, "y": y, "tamanho": tam, "cor": cor}
    if t is not None: ent(d, t, ef, som)
    d.update(k); return d
def gente(quem, x, y, esc, vista=0, **k):
    d = {"tipo": "personagem", "quem": quem, "x": x, "y": y, "escala": esc, "vista": vista}; d.update(k); return d
def pre(nome, x, y, esc=1.0, t=None, ef="pop", som="nenhum", **k):
    d = {"tipo": "prefab", "nome": nome, "x": x, "y": y, "escala": esc}
    if t is not None: ent(d, t, ef, som)
    d.update(k); return d
def sumir(o, t, dur=0.3):
    o["saida"] = {"t": r3(t), "dur": dur, "efeito": "sumir"}; return o
def fade(t0, t1, v0=0.0, v1=1.0):
    return [{"t": r3(t0), "v": v0}, {"t": r3(t1), "v": v1}]
def cam(*ks):  # (t, zoom, x, y[, curva])
    out = []
    for k in ks:
        d = {"t": r3(k[0]), "zoom": k[1], "x": k[2], "y": k[3]}
        if len(k) > 4: d["curva"] = k[4]
        out.append(d)
    return out
def anel(t, x, y, r, cor="destaque", ate=None, som="nenhum"):
    pts = [[x + r * math.cos(a / 24 * 6.2832), y + r * math.sin(a / 24 * 6.2832)] for a in range(25)]
    d = linha(pts, 12, cor, comprimento=r * 6.3, pulsar=0.04, pulsarVel=2)
    d["entrada"] = {"t": r3(t), "efeito": "desenhar", "dur": 0.3}; d["som"] = som
    if ate: d["ate"] = r3(ate)
    return d


# ---------------- a coisa (só em reflexo) ----------------
def coisa_itens(braco=True, mao=None):
    """Pés em (0,0), ~380 de altura, curvada para a direita. Borda pálida (osso) atrás do preto (coisa)."""
    pernas = [[[-28, 0], [-18, -170]], [[28, 0], [18, -170]]]
    espinha = [[0, -165], [12, -250], [60, -320], [135, -350]]
    braco_pts = mao or [[115, -345], [165, -255], [178, -140]]
    fim = braco_pts[-1]
    dedos = [[[fim[0], fim[1]], [fim[0] - 10, fim[1] + 46]], [[fim[0], fim[1]], [fim[0] + 6, fim[1] + 50]], [[fim[0], fim[1]], [fim[0] + 20, fim[1] + 40]]]
    out = []
    for c, ex in (("osso", 10), ("coisa", 0)):
        for p in pernas: out.append(linha(p, 26 + ex, c, traco=False))
        out.append(linha(espinha, 58 + ex, c, traco=False))
        if braco:
            out.append(linha(braco_pts, 16 + ex, c, traco=False))
            for p in dedos: out.append(linha(p, 7 + ex * 0.6, c, traco=False))
        out.append(elip(185, -330, 40 + ex / 2, 54 + ex / 2, c, giroForma=0.6, traco=False))
    return out
def coisa(x, y, esc, t_in=None, dur=0.8, alfa=1.0, espelhar=False, **k):
    g = grupo(coisa_itens(k.pop("braco", True), k.pop("mao", None)), x, y, esc, espelhar=espelhar)
    if t_in is not None: g["opacidadeMov"] = fade(t_in, t_in + dur, 0.0, alfa)
    else: g["opacidade"] = alfa
    g.update(k); return g


def chinelo(x, y, esc=1.0, **k):
    return grupo([elip(0, 0, 52, 22, "chinelo"), linha([[-18, -4], [6, -22], [26, -4]], 10, "chinelo.sombra", traco=False)], x, y, esc, **k)


# ---------------- cenários ----------------
SALA_PAREDE = [
    pre("janela", 0, -460, 1.0, l=600, a=480, cor="vidro", corMoldura="madeira"),
    circ(150, -600, 36, "osso", opacidade=0.55, traco=False),
    ret(-370, -470, 150, 620, "cortina", raio=30), ret(370, -470, 150, 620, "cortina", raio=30),
    circ(440, -170, 230, "abajur", opacidade=0.13, traco=False),
    linha([[440, -110], [440, 220]], 10, "tinta"),
    poli([[370, -110], [510, -110], [480, -215], [400, -215]], "abajur"),
]
SALA_CHAO = [
    ret(0, 660, 1400, 900, "piso", raio=0, traco=False),
    elip(0, 600, 470, 120, "tapete"),
    ret(0, -20, 900, 320, "sofa", raio=70),
    ret(-215, -40, 390, 220, "sofa", raio=50), ret(215, -40, 390, 220, "sofa", raio=50),
]
def sofa_frente():
    return [ret(0, 170, 980, 150, "sofa", raio=40), ret(-475, 70, 120, 300, "sofa", raio=55), ret(475, 70, 120, 300, "sofa", raio=55)]

E_SALA = 1.6
VOCE_X, NINA_X = -215, 185
def voce_sentado(**k):
    """Você no sofá, o celular na frente do rosto (o rosto nunca aparece)."""
    y = 95 + 92 * E_SALA
    cy = y - 289.2 * E_SALA
    return [gente("voce", VOCE_X, y, E_SALA, 0.2, poses=[{"t": 0, "pose": "segurar"}], **k),
            pre("celular", VOCE_X + 15, cy + 10, 1.3, cor="tinta", corTela="tinta.luz"),
            pre("mao", VOCE_X - 55, cy + 120, 0.42, cor="pele3", fechada=True),
            pre("mao", VOCE_X + 85, cy + 120, 0.42, cor="pele3", fechada=True, espelhar=True)]
def nina_sentada(**k):
    y = 95 + 62 * E_SALA
    return gente("nina", NINA_X, y, E_SALA, -0.3, **k)
NINA_CAB = (NINA_X, 95 + 62 * E_SALA - 227.9 * E_SALA)

def mini_sala(com_gente=True, chinelo_em=None, figura=None, extra=None):
    """A sala inteira em miniatura, para os reflexos (mesmas coordenadas da cena sala)."""
    it = [ret(0, -200, 1600, 1400, "parede", raio=0, traco=False)] + SALA_PAREDE + SALA_CHAO[:2]
    if figura: it.append(figura)
    it += SALA_CHAO[2:]
    if com_gente:
        it += voce_sentado() + [nina_sentada(expr=[{"t": 0, "e": "muito_feliz"}], poses=[{"t": 0, "pose": "acenar"}])]
    it += sofa_frente()
    if chinelo_em: it.append(chinelo_em)
    if extra: it += extra
    return it

def tv(x, y, l, a, conteudo, veu=0.38, esc=0.55, cy=150, sobre=None, **k):
    """TV apagada: moldura, vidro escuro e o reflexo da sala (recortado) sob um véu escuro e um brilho."""
    li, ai = l - 50, a - 50
    refl = grupo([grupo(conteudo, 0, -cy * esc, esc), ret(0, 0, li + 20, ai + 20, "tela", raio=0, opacidade=veu, traco=False)] +
                 ([grupo(sobre, 0, -cy * esc, esc)] if sobre else []) + [
                  linha([[-li * 0.42, ai * 0.5], [-li * 0.1, -ai * 0.5]], 60, "papel", opacidade=0.05, traco=False)],
                 0, 0, 1.0, recorte={"tipo": "ret", "x": 0, "y": 0, "l": li, "a": ai})
    return grupo([ret(0, 0, l, a, "tinta", raio=26), ret(0, 0, li, ai, "tela", raio=10, traco=False), refl,
                  circ(l / 2 - 40, a / 2 - 14, 6, "quente", opacidade=0.8, traco=False)], x, y, 1.0, **k)


# casa da vó: parede quente, espelho oval do corredor atrás dela, abajur
ESP = (390, -60, 150, 200)  # x, y, rx, ry do espelho (desenhado a 0,9)
def espelho(conteudo, x=ESP[0], y=ESP[1], rx=ESP[2], ry=ESP[3], esc=0.9, **k):
    return grupo([elip(0, 0, rx + 22, ry + 22, "moldura"),
                  grupo(conteudo + [linha([[-rx * 0.5, ry * 0.55], [rx * 0.1, -ry * 0.6]], 40, "papel", opacidade=0.08, traco=False)],
                        recorte={"tipo": "elipse", "x": 0, "y": 0, "rx": rx, "ry": ry})], x, y, esc, **k)
def corredor_no_espelho(vo_costas=True, figura=None, perto=False):
    """Dentro do espelho (coordenadas do espelho, 0,0 no centro): corredor fundo, a nuca da vó e a coisa."""
    it = [ret(0, 0, 400, 500, "parede2.sombra", raio=0, traco=False),
          poli([[-200, 250], [200, 250], [70, 40], [-70, 40]], "piso2", traco=False),
          ret(0, -40, 120, 190, "tinta.luz", raio=6, traco=False),
          circ(120, -150, 60, "abajur", opacidade=0.25, traco=False)]
    if vo_costas:
        it += [elip(-60, 190, 125, 75, "cardiga"), circ(-60, 70, 74, "grisalho"), circ(-60, 6, 26, "grisalho")]
    if figura: it.append(figura)
    return it
CASA_PAREDE = [
    circ(-430, -560, 260, "abajur", opacidade=0.16, traco=False),
    ret(-430, -820, 120, 90, "abajur", raio=20),
    ret(-300, -120, 170, 220, "moldura", raio=10), ret(-300, -120, 130, 180, "parede2.luz", raio=6, traco=False),
]
E_CALL, X_CALL, Y_CALL = 3.8, -170, 738        # vó na chamada, sentada à mesa (a mesa esconde as pernas)
E_PERTO, X_PERTO, Y_PERTO = 5.4, 0, 1154         # quadro zero: o rosto e os óculos
LENTE_PERTO = (-33.84 * E_PERTO, -260 * E_PERTO + Y_PERTO)   # lente esquerda (x, y) no quadro zero
K_PERTO = 2.4 * 13 * 1.08 / 100 * E_PERTO                     # px do mundo por unidade da lente


# ---------------- reflexos nas lentes da vó ----------------
def lente_tres():
    """A tela do celular refletida no alto da lente: você, a Nina e a terceira cabeça (curvada)."""
    return [ret(-5, -60, 156, 56, "sofa", raio=14, opacidade=0.92, traco=False),
            elip(-52, -36, 20, 14, "moletom", traco=False), circ(-52, -60, 12, "pele3", traco=False),
            elip(-8, -36, 18, 13, "pijama", traco=False), circ(-8, -58, 11, "pele2", traco=False), circ(-8, -71, 6, "cabelo", traco=False),
            linha([[34, -33], [36, -52], [26, -66]], 12, "osso", traco=False), linha([[34, -33], [36, -52], [26, -66]], 7, "coisa", traco=False),
            elip(22, -72, 12, 15, "osso", giroForma=0.7, traco=False), elip(22, -72, 9, 12, "coisa", giroForma=0.7, traco=False),
            linha([[-80, 70], [-40, 20]], 12, "papel", opacidade=0.35, traco=False)]
def lente_depois():
    """Depois de virar a câmera: a Nina na frente da TV escura."""
    return [ret(-5, -60, 156, 56, "sofa", raio=14, opacidade=0.92, traco=False),
            ret(18, -66, 70, 40, "tela", raio=4, traco=False),
            elip(-22, -36, 18, 13, "pijama", traco=False), circ(-22, -56, 11, "pele2", traco=False), circ(-22, -69, 6, "cabelo", traco=False),
            linha([[-80, 70], [-40, 20]], 12, "papel", opacidade=0.35, traco=False)]


# ---------------- interface da chamada (presa na tela) ----------------
def relogio_chamada(t0, t1):
    out = []
    s = int(t0)
    while s < t1:
        v = 41 + s
        out.append(txt(None, "%02d:%02d" % (v // 60, v % 60), 400, -880, 50, "papel", contorno=False, sombra=False, peso=600, de=max(t0, s), ate=min(t1, s + 1)))
        s += 1
    return out
def preview(conteudo, x=400, y=-700, l=200, a=290):
    return [ret(x, y, l + 12, a + 12, "papel", raio=26, traco=False),
            grupo([ret(0, 0, l, a, "parede", raio=0, traco=False)] + conteudo, x, y, 1.0, recorte={"tipo": "ret", "x": 0, "y": 0, "l": l, "a": a})]
PREV_FRENTE = [  # câmera da frente: a Nina e o seu ombro (o rosto fica fora do quadro)
    ret(0, 120, 220, 80, "sofa", raio=0, traco=False),
    gente("nina", 25, 200, 0.75, -0.2, expr=[{"t": 0, "e": "muito_feliz"}], poses=[{"t": 0, "pose": "acenar"}]),
    elip(-95, 150, 60, 110, "moletom")]
PREV_TRAS = [  # câmera de trás: a Nina na frente da TV
    ret(10, -70, 170, 110, "tinta", raio=8), ret(10, -70, 150, 92, "tela", raio=4, traco=False),
    gente("nina", -20, 210, 0.75, 0.1, expr=[{"t": 0, "e": "muito_feliz"}], poses=[{"t": 0, "pose": "acenar"}])]
def ui(t0, t1, prev=PREV_FRENTE, nome="Vó Cida"):
    return [ret(0, -880, 1010, 110, "ui", raio=55, opacidade=0.78, traco=False),
            circ(-440, -880, 14, "verde", traco=False, pulsar=0.15, pulsarVel=1),
            txt(None, nome, -300, -880, 52, "papel", contorno=False, sombra=False)] + relogio_chamada(t0, t1) + preview(prev)
def botao_desligar(x, y, esc=1.0, **k):
    return grupo([circ(0, 0, 80, "quente"), grupo([ret(0, 0, 90, 30, "papel", raio=15, traco=False),
                  ret(-40, 10, 26, 34, "papel", raio=10, traco=False), ret(40, 10, 26, 34, "papel", raio=10, traco=False)], 0, 0, 1.0, giro=0)], x, y, esc, **k)
def voto(t1, t2, ate=None, y=-720, som="carimbo"):
    a = txt(t1, "1 DESLIGA", -230, y, 78, "quente", ef="carimbo", som=som)
    b = txt(t2, "2 FICA", 250, y, 78, "destaque", ef="carimbo", som=som)
    c = txt(t2, "·", 40, y, 78, "papel", som="nenhum")
    for o in (a, b, c):
        if ate: sumir(o, ate - 0.3, 0.3)
    return [a, c, b]


# ---------------- vó ----------------
def vo_call(expr, fala=None, poses=None, reflexo=None, **k):
    d = gente("vo", X_CALL, Y_CALL, E_CALL, 0, expr=expr, olhar=k.pop("olhar", [{"t": 0, "x": 0, "y": 0.5}]))
    if fala: d["fala"] = fala
    if poses: d["poses"] = poses
    if reflexo: d["reflexoOculos"] = reflexo
    d.update(k); return d
def vo_perto(expr, reflexo, **k):
    d = gente("vo", X_PERTO, Y_PERTO, E_PERTO, 0, expr=expr, olhar=[{"t": 0, "x": 0, "y": 0.6}], reflexoOculos=reflexo)
    d.update(k); return d


CENAS = {
    "sala": {"fundo": "parede", "camadas": [{"prof": 0.6, "itens": SALA_PAREDE}, {"prof": 1, "itens": SALA_CHAO}]},
    "casa": {"fundo": "parede2", "camadas": [{"prof": 0.7, "itens": CASA_PAREDE},
                                             {"prof": 1.001, "itens": [ret(0, 700, 1500, 640, "madeira", raio=0), ret(0, 395, 1500, 30, "madeira.luz", raio=0, traco=False)]}]},
    "parede": {"fundo": "parede", "camadas": []},
    "escuro": {"fundo": "fundo", "camadas": []},
    "corredor": {"fundo": "parede2.sombra", "camadas": [{"prof": 1, "itens": [
        poli([[-700, 960], [700, 960], [170, 120], [-170, 120]], "piso2", traco=False),
        ret(0, -120, 340, 520, "tinta.luz", raio=8, traco=False), ret(0, -120, 380, 560, "madeira", raio=10, opacidade=0.0),
        linha([[-170, 120], [-170, -380], [170, -380], [170, 120]], 18, "madeira"),
        circ(-420, -500, 240, "abajur", opacidade=0.14, traco=False), ret(-420, -700, 110, 80, "abajur", raio=18)]}]},
}

planos = []
def plano(t0, t1, cena, itens, camera=None, hud=None, fundo=None, **k):
    p = {"inicio": r3(t0), "fim": r3(t1), "cena": cena, "camera": camera or cam((t0, 1.0, 0, 0)), "somCorte": "nenhum",
         "camadas": [{"prof": 1, "itens": itens}]}
    if fundo: p["camadas"].insert(0, {"prof": 0.6, "itens": fundo})
    if hud: p["camadas"].append({"hud": True, "itens": hud})
    p.update(k); planos.append(p); return p

sons = []
def som(t, nome, vol=1.0): sons.append({"t": r3(t), "som": nome, "vol": vol})

# ======================= 0 · GANCHO =======================
# A · 0 → "Três": o rosto da vó, os óculos com três cabeças; a câmera mergulha na lente
tA = corte(1)
lx, ly = LENTE_PERTO
plano(0, tA, "casa", [vo_perto([{"t": 0, "e": "feliz"}], lente_tres()),
                      pre("brilho", lx - 70, ly - 95, 0.35, t=0.12, ef="pop", cor="papel", pulsar=0.2, pulsarVel=2)],
      camera=cam((0, 1.0, 0, 0), (1.3, 1.25, lx * 0.5, ly * 0.4), (tA, 2.1, lx, ly + 100, "sai")), hud=ui(0, tA), respirar=False)
som(2.36, "zum", 0.5)
# A2 · "Três." · a lente bem de perto, 1 2 3
tB = r3(palavra(1, "só") - 0.1)
cabs = [(-52, -60), (-8, -58), (22, -72)]
num = []
for i, (cx, cy) in enumerate(cabs):
    wx, wy = lx + cx * K_PERTO, ly + cy * K_PERTO
    num.append(txt(r3(F[1]['t'] + i * 0.12), str(i + 1), wx, wy - 50, 34, "quente" if i == 2 else "papel", contornoLargura=6, som="pop" if i < 2 else "susto"))
plano(tA, tB, "casa", [vo_perto([{"t": 0, "e": "feliz"}], lente_tres())] + num,
      camera=cam((tA, 3.3, lx - 10, ly + 45), (tB, 3.45, lx - 10, ly + 45)), hud=ui(tA, tB), respirar=False)
# B · "Na sala só tem você e a Nina." · a sala de verdade: só os dois
tC = corte(2)
plano(tB, tC, "sala", voce_sentado() + [nina_sentada(expr=[{"t": 0, "e": "muito_feliz"}], poses=[{"t": 0, "pose": "acenar"}])] + sofa_frente() + [
    txt(palavra(1, "você"), "VOCÊ", VOCE_X, -440, 60, "papel", som="pop"),
    txt(palavra(1, "nina"), "NINA", NINA_X, -410, 60, "pijama", som="pop")],
    camera=cam((tB, 1.08, 0, -80), (tC, 1.14, 0, -80)))
# C · "A vó liga toda noite, às onze..." · a Nina acena para o celular; o relógio marca onze
tD = corte(3)
t_on = palavra(2, "onze")
mini_vo = grupo([ret(0, 0, 106, 196, "parede2", raio=14, traco=False), circ(0, 10, 34, "pele"), elip(0, -18, 36, 18, "grisalho", traco=False),
                 elip(-12, 12, 9, 8, "papel", opacidade=0.5, traco=False), elip(12, 12, 9, 8, "papel", opacidade=0.5, traco=False),
                 elip(0, 70, 44, 26, "cardiga", traco=False)], 0, 0, 1.0, recorte={"tipo": "ret", "x": 0, "y": 0, "l": 106, "a": 196})
celular_pov = grupo([pre("celular", 0, 0, 1.0, cor="tinta", corTela="parede2"), mini_vo, pre("mao", -10, 120, 0.55, cor="pele3", fechada=True)], -300, 470, 1.6, giro=-10,
                    mov=[{"t": tC, "x": -300, "y": 520}, {"t": tC + 0.5, "x": -300, "y": 470, "curva": "sai"}])
plano(tC, tD, "sala", voce_sentado() + [nina_sentada(expr=[{"t": 0, "e": "muito_feliz"}], poses=[{"t": 0, "pose": "acenar"}, {"t": palavra(2, "boa"), "pose": "comemorar"}])] + sofa_frente(),
      fundo=[pre("relogio", 330, -560, 0.55, t=t_on, cor="papel", horas=11, minutos=0)],
      hud=[celular_pov, txt(t_on, "23:00", 335, -595, 70, "destaque", som="tique")],
      camera=cam((tC, 1.5, 120, -20), (tD, 1.6, 140, -20)))
# D · vó: "Reflexo não mente, viu? O que só aparece no vidro... já entrou." · REGRA 1
tE = corte(4)
t_ap = palavra(3, "aparece")
regra1 = [ret(-110, -690, 640, 230, "ui", raio=30, opacidade=0.82, traco=False),
          txt(None, "REGRA 1", -110, -770, 40, "destaque", contorno=False, sombra=False),
          txt(None, "O QUE SÓ APARECE NO\nREFLEXO JÁ ENTROU.", -110, -670, 50, "papel", contorno=False, sombra=False)]
for o in regra1: ent(o, t_ap, "carimbo" if o["tipo"] == "texto" else "pop", "nenhum")
regra1[1]["som"] = "carimbo"
plano(tD, tE, "casa", [espelho(corredor_no_espelho()),
                       vo_call([{"t": 0, "e": "feliz"}, {"t": palavra(3, "o"), "e": "convencido"}], fala=[[F[3]['t'], F[3]['fim']]],
                               poses=[{"t": palavra(3, "mente"), "pose": "apontar_cima"}], reflexo=lente_tres())],
      hud=ui(tD, tE) + regra1, camera=cam((tD, 1.0, 0, 0), (tE, 1.04, 0, -20)))

# ======================= prova · a TV, o chinelo e a janela =======================
TVY = -200
# E · "Na TV apagada, tem um chinelo no tapete."
tF = corte(5)
t_ch = palavra(4, "chinelo")
ch_tv = chinelo(150, 600, 1.5)
plano(tE, tF, "parede", [ret(0, 280, 760, 70, "madeira", raio=12), tv(0, TVY, 1020, 660, mini_sala(chinelo_em=ch_tv)),
                         anel(t_ch, 150 * 0.55, TVY + (600 - 150) * 0.55, 70, som="zum")],
      camera=cam((tE, 1.15, 0, -120), (tF, 1.35, 60, -40)))
# F · "No tapete, nada." · o tapete de verdade, vazio
tG = corte(6)
plano(tF, tG, "sala", sofa_frente() + [chinelo(150, 600, 1.0, opacidade=0.0, opacidadeMov=fade(palavra(5, "nada"), palavra(5, "nada") + 0.3, 0.0, 0.22)),
                                        txt(palavra(5, "nada"), "?", 150, 470, 90, "osso", som="nenhum")],
      camera=cam((tF, 2.0, 60, 520), (tG, 2.1, 90, 540)))
# G · "Aí ele pula pro vidro da janela. De frente pra TV." · dois quadros: TV em cima, janela embaixo
tH = corte(7)
t_pu = palavra(6, "pula"); t_fr = palavra(6, "frente")
PY1, PY2 = -600, -170
ch_cima = chinelo(150, 600, 1.0, ate=t_pu)
janela_refl = [ret(0, 0, 1200, 1000, "vidro", raio=0, traco=False),
               ret(0, 60, 520, 330, "tinta", raio=16, opacidade=0.7), ret(0, 60, 480, 290, "tela", raio=8, opacidade=0.7, traco=False),
               elip(0, 380, 420, 90, "tapete", opacidade=0.45, traco=False),
               chinelo(60, 360, 1.3, de=t_pu + 0.5),
               linha([[-520, 0], [520, 0]], 22, "madeira"), linha([[0, -500], [0, 500]], 22, "madeira")]
jan = grupo([ret(0, 0, 900, 380, "madeira", raio=20), grupo(janela_refl, 0, 0, 0.42, recorte={"tipo": "ret", "x": 0, "y": 0, "l": 860 / 0.42, "a": 340 / 0.42})], 0, PY2, 1.0)
salto = chinelo(0, 0, 0.55, de=t_pu, ate=t_pu + 0.5, mov=[{"t": t_pu, "x": 82, "y": PY1 + 140}, {"t": t_pu + 0.25, "x": 160, "y": (PY1 + PY2) / 2 - 60, "curva": "sai"},
                                                        {"t": t_pu + 0.5, "x": 25, "y": PY2 + 150, "curva": "entra"}], girar=720)
plano(tG, tH, "escuro", [tv(0, PY1, 900, 400, mini_sala(chinelo_em=ch_cima), esc=0.42, cy=250), jan, salto,
                         txt(tG + 0.1, "TV", -370, PY1 - 155, 46, "papel", som="nenhum"), txt(t_pu, "JANELA", -310, PY2 - 145, 46, "papel", som="nenhum"),
                         dict(linha([[430, PY1 + 60], [470, (PY1 + PY2) / 2], [430, PY2 - 60]], 10, "destaque", comprimento=600), entrada={"t": r3(t_fr), "efeito": "desenhar", "dur": 0.35}, som="risco"),
                         txt(t_fr + 0.2, "de frente", 330, (PY1 + PY2) / 2, 44, "destaque", som="nenhum", giro=-90)],
      camera=cam((tG, 1.16, 0, -330), (t_pu, 1.18, 0, -330), (t_pu + 0.45, 1.45, 0, PY2 + 150, "sai"), (t_fr - 0.05, 1.5, 0, PY2 + 150),
                 (t_fr + 0.35, 1.12, 0, -380, "sai"), (tH, 1.16, 0, -380)))
som(t_pu, "pulo", 0.7)
# H · "Atrás da Nina, na TV, tem alguém curvado sobre ela." · a figura aparece no reflexo
tI = corte(8)
t_al = palavra(7, "alguém"); t_cu = palavra(7, "curvado")
fig = coisa(0, 40, 1.45, t_in=t_al, dur=0.9, mov=[{"t": t_cu, "x": 0, "y": 40}, {"t": t_cu + 0.8, "x": 10, "y": 62, "curva": "suave"}])
CY_H = -60
ninaR = (NINA_X * 0.55, TVY + (NINA_CAB[1] - CY_H) * 0.55)
plano(tH, tI, "parede", [ret(0, 280, 760, 70, "madeira", raio=12), tv(0, TVY, 1020, 660, mini_sala(figura=fig), veu=0.28, cy=CY_H)],
      camera=cam((tH, 1.25, ninaR[0] - 60, ninaR[1] + 40), (t_al, 1.45, ninaR[0] - 40, ninaR[1] + 10), (tI, 1.7, ninaR[0] - 20, ninaR[1] - 10)),
      tremores=[[t_cu, 0.4, 10]])
som(t_al, "zum", 0.8)
# I · "A Nina não vê. Tá rindo pra vó." · a Nina de verdade, rindo; atrás dela, nada
tJ = corte(9)
plano(tI, tJ, "sala", voce_sentado() + [nina_sentada(expr=[{"t": 0, "e": "muito_feliz"}], poses=[{"t": 0, "pose": "acenar"}], pulos=[palavra(8, "rindo")])] + sofa_frente(),
      hud=[dict(celular_pov, mov=[{"t": tI, "x": -300, "y": 470}])], camera=cam((tI, 1.9, 175, -60), (tJ, 2.0, 175, -60)))
# J · vó: "Vira a câmera pra Nina, deixa eu ver ela."
tK = corte(10)
plano(tJ, tK, "casa", [espelho(corredor_no_espelho()),
                       vo_call([{"t": 0, "e": "feliz"}], fala=[[F[9]['t'], F[9]['fim']]], poses=[{"t": palavra(9, "câmera"), "pose": "apontar"}], reflexo=lente_tres())],
      hud=ui(tJ, tK), camera=cam((tJ, 1.0, 0, 0), (tK, 1.05, 0, -30)))

# ======================= virada · virar a câmera =======================
# K · "Você vira. A TV aparece no fundo... com o sofá vazio."
tL = corte(11)
t_fu = palavra(10, "fundo"); t_so = palavra(10, "sofá")
sala_vazia = mini_sala(com_gente=False)
cantos = []
for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
    x0, y0 = sx * 470, sy * 600 - 40
    cantos.append(linha([[x0, y0 - sy * 90], [x0, y0], [x0 - sx * 90, y0]], 10, "papel", traco=False, opacidade=0.85))
plano(tK, tL, "parede", [ret(180, -170, 700, 70, "madeira", raio=12), tv(180, -430, 640, 420, sala_vazia, esc=0.4, cy=150),
                         gente("nina", -200, 330, 2.6, 0.25, expr=[{"t": 0, "e": "muito_feliz"}], poses=[{"t": 0, "pose": "acenar"}]),
                         anel(t_fu, 180, -430, 260, ate=t_so + 0.6), anel(t_so, 180, -430 + (20 - 150) * 0.4, 120, cor="papel")],
      hud=ui(tK, tL, prev=PREV_TRAS)[:-2] + cantos, entrada={"tipo": "chicote", "dur": 0.3},
      camera=cam((tK, 1.0, 0, 0), (palavra(10, "aparece"), 1.02, 0, 0), (palavra(10, "aparece") + 0.35, 1.3, 150, -330, "sai"), (tL, 1.36, 150, -330)))
# L · "Você solta o ar." · a vó feliz acena (alívio falso)
tM = corte(12)
plano(tL, tM, "casa", [espelho(corredor_no_espelho()),
                       vo_call([{"t": 0, "e": "muito_feliz"}], poses=[{"t": 0, "pose": "acenar"}], reflexo=lente_depois())],
      hud=ui(tL, tM, prev=PREV_TRAS), camera=cam((tL, 1.0, 0, 0), (tM, 1.02, 0, 0)))
# M · "Só que a vó parou de sorrir."
tN = corte(13)
t_pa = palavra(12, "parou")
fig_esp = lambda t_in, esc=0.7, alfa=1.0, dur=0.8, **k: coisa(110, 200, esc, t_in=t_in, dur=dur, alfa=alfa, espelhar=True, **k)
FIG_PERTO = (145, 300)  # pés da coisa quando chega mais perto (escala 1)
plano(tM, tN, "casa", [espelho(corredor_no_espelho(figura=fig_esp(tN - 0.5, alfa=0.35))),
                       vo_call([{"t": 0, "e": "muito_feliz"}, {"t": t_pa, "e": "neutro"}, {"t": palavra(12, "sorrir"), "e": "surpreso"}], reflexo=lente_depois())],
      hud=ui(tM, tN, prev=PREV_TRAS), camera=cam((tM, 1.05, -60, -150), (tN, 1.35, -60, -200, "sai")), respirar=False)
som(t_pa, "queda", 0.5)
# N · "No espelho do corredor, atrás dela: alguém curvado." · a câmera vai até o espelho
tO = corte(14)
t_es = palavra(13, "espelho"); t_al2 = palavra(13, "alguém"); t_cu2 = palavra(13, "curvado")
plano(tN, tO, "casa", [espelho(corredor_no_espelho(figura=fig_esp(tN, alfa=1.0, dur=t_al2 - tN, mov=[{"t": t_cu2, "x": 110, "y": 200}, {"t": t_cu2 + 0.6, "x": 100, "y": 218}]))),
                       vo_call([{"t": 0, "e": "surpreso"}], reflexo=lente_depois())],
      hud=ui(tN, tO, prev=PREV_TRAS), camera=cam((tN, 1.1, 0, -150), (t_es, 1.15, 100, -200), (t_es + 1.0, 2.0, ESP[0], ESP[1] + 110, "sai"), (tO, 2.2, ESP[0], ESP[1] + 105)),
      respirar=False, tremores=[[t_al2, 0.35, 12]])
som(t_es, "zum", 0.7)

# ======================= regra 2 · o diagrama =======================
tP = corte(15)
t_tv = palavra(14, "tv"); t_ch2 = palavra(14, "chamada"); t_rf = palavra(14, "reflexo"); t_po = palavra(14, "porta")
tvi = grupo([ret(0, 0, 260, 170, "osso", raio=14), ret(0, 0, 226, 136, "tela", raio=6, traco=False), txt(None, "TV", 0, 135, 40, "papel")], -310, -330, 1.0)
cel = pre("celular", 0, -60, 1.0, cor="tinta", corTela="sofa")
espi = grupo([elip(0, 0, 100, 135, "moldura"), elip(0, 0, 80, 115, "parede2.sombra", traco=False), txt(None, "ESPELHO", 0, 175, 40, "papel")], 310, -330, 1.0)
for o, t in ((tvi, t_tv), (cel, t_ch2 - 0.3), (espi, t_ch2)): ent(o, t, "pop", "pop2")
seta1 = dict(linha([[-190, -280], [-80, -160]], 14, "destaque", comprimento=200), entrada={"t": r3(t_ch2 - 0.25), "efeito": "desenhar", "dur": 0.3}, som="risco")
seta2 = dict(linha([[80, -160], [200, -280]], 14, "destaque", comprimento=200), entrada={"t": r3(t_ch2 + 0.15), "efeito": "desenhar", "dur": 0.3}, som="nenhum")
viajante = coisa(0, 0, 0.22, alfa=1.0, de=t_tv, mov=[{"t": t_tv, "x": -350, "y": -280}, {"t": t_ch2, "x": -40, "y": -30, "curva": "suave"},
                                                    {"t": t_rf, "x": 0, "y": -20}, {"t": t_po - 0.2, "x": 300, "y": -230, "curva": "suave"}])
regra2 = [ret(0, -720, 900, 230, "ui", raio=30, opacidade=0.85, traco=False),
          txt(None, "REGRA 2", 0, -800, 40, "destaque", contorno=False, sombra=False),
          txt(None, "REFLEXO QUE VÊ\nREFLEXO VIRA PORTA.", 0, -700, 54, "papel", contorno=False, sombra=False)]
for o in regra2: ent(o, t_rf, "carimbo" if o["tipo"] == "texto" else "pop", "nenhum")
regra2[1]["som"] = "carimbo"
diagrama = grupo([tvi, cel, espi, seta1, seta2, viajante, txt(t_po, "PORTA", 310, -330, 64, "quente", ef="carimbo", som="carimbo", giro=-12)], 0, -125, 1.0)
plano(tO, tP, "escuro", [diagrama] + regra2,
      camera=cam((tO, 1.0, 0, -150), (tP, 1.06, 0, -170)))

# ======================= custo crescente =======================
# P · "Você mandou ele pra vó." · a vó assustada vira a cabeça para o corredor
tQ = corte(16)
plano(tP, tQ, "casa", [espelho(corredor_no_espelho(figura=fig_esp(None, esc=0.72))),
                              vo_call([{"t": 0, "e": "surpreso"}], vistaMov=[{"t": tP, "v": 0}, {"t": palavra(15, "pra"), "v": 0}, {"t": palavra(15, "vó") + 0.2, "v": 0.7}],
                                      reflexo=lente_depois())],
      hud=ui(tP, tQ, prev=PREV_TRAS), camera=cam((tP, 1.0, 0, 0), (tQ, 1.06, 60, -40)), tremores=[[palavra(15, "mandou"), 0.4, 14]])
# Q · vó: "Não tem nada aqui, filha." · ela volta e sorri; no espelho a coisa continua
tR = corte(17)
plano(tQ, tR, "casa", [espelho(corredor_no_espelho(figura=fig_esp(None, esc=0.76))),
                       vo_call([{"t": 0, "e": "neutro"}, {"t": palavra(16, "aqui"), "e": "feliz"}], fala=[[F[16]['t'], F[16]['fim']]],
                               vistaMov=[{"t": tQ, "v": 0.7}, {"t": tQ + 0.4, "v": 0}], reflexo=lente_depois())],
      hud=ui(tQ, tR, prev=PREV_TRAS), camera=cam((tQ, 1.06, 60, -40), (tR, 1.1, 60, -40)))
# R1 · "No corredor, nada." · o corredor de verdade, vazio
tR2 = r3(palavra(17, "no", 2) - 0.1)
plano(tR, tR2, "corredor", [], camera=cam((tR, 1.0, 0, -100), (tR2, 1.08, 0, -120)))
# R2 · "No espelho, mais perto." · o espelho de perto: a coisa maior
tS = corte(18)
t_pe = palavra(17, "perto")
plano(tR2, tS, "casa", [espelho(corredor_no_espelho(figura=coisa(110, 200, 0.76, espelhar=True, mov=[{"t": t_pe, "x": 110, "y": 200, "escala": 0.76},
                                                                                                    {"t": t_pe + 0.25, "x": FIG_PERTO[0], "y": FIG_PERTO[1], "escala": 1.0, "curva": "sai"}])))],
      camera=cam((tR2, 2.3, ESP[0], ESP[1] + 95), (tS, 2.45, ESP[0], ESP[1] + 95)), respirar=False)
som(t_pe, "susto", 0.8)
# S · "A mão dele encosta no ombro dela." · no espelho, a mão desce até o ombro
tT = corte(19)
t_en = palavra(18, "encosta")
mao_esp = coisa(FIG_PERTO[0], FIG_PERTO[1], 1.0, espelhar=True, braco=False)
BR = [[0, 0], [5, 100], [-5, 195]]
braco_itens = [linha(BR, 28, "osso", traco=False)] + [linha([BR[-1], [BR[-1][0] + dx, BR[-1][1] + dy]], 13, "osso", traco=False) for dx, dy in ((-16, 46), (2, 54), (20, 42))] + \
              [linha(BR, 17, "coisa", traco=False)] + [linha([BR[-1], [BR[-1][0] + dx, BR[-1][1] + dy]], 7, "coisa", traco=False) for dx, dy in ((-16, 46), (2, 54), (20, 42))]
OMBRO = (FIG_PERTO[0] - 115, FIG_PERTO[1] - 345)
def fig_mao(): return grupo([coisa(FIG_PERTO[0], FIG_PERTO[1], 1.0, espelhar=True, braco=False), grupo(braco_itens, OMBRO[0], OMBRO[1], 1.0)])
braco = grupo(braco_itens, OMBRO[0], OMBRO[1], 1.0, mov=[{"t": tS, "giro": -75}, {"t": t_en, "giro": -75}, {"t": t_en + 0.5, "giro": 0, "curva": "sai"}])
plano(tS, tT, "casa", [espelho(corredor_no_espelho(figura=grupo([mao_esp, braco]), vo_costas=True))],
      camera=cam((tS, 2.45, ESP[0], ESP[1] + 95), (tT, 2.6, ESP[0] - 20, ESP[1] + 95)), respirar=False)
som(t_en, "zum", 0.8)
# T · vó: "Nossa... que friagem." · ela se encolhe de frio; no espelho, a mão no ombro
tU = r3(F[19]['fim'] + 0.1)
plano(tT, tU, "casa", [espelho(corredor_no_espelho(figura=fig_mao())),
                       vo_call([{"t": 0, "e": "surpreso"}, {"t": palavra(19, "que"), "e": "enjoado"}], fala=[[F[19]['t'], F[19]['fim']]],
                               poses=[{"t": palavra(19, "nossa") + 0.3, "pose": "encolher"}], tremer=[[F[19]['t'], tU]], reflexo=lente_depois())],
      hud=ui(tT, tU, prev=PREV_TRAS), camera=cam((tT, 1.0, 0, 0), (tU, 1.05, 0, -30)))
# U · (pausa) a sua janela: uma mão comprida na cortina
tV = corte(20)
mao_jan = grupo([pre("mao", 0, 0, 0.55, cor="osso"), pre("mao", 150, 40, 0.5, cor="osso", giro=14, espelhar=True)],
                -200, -560, 1.0, opacidadeMov=fade(tU + 0.05, tU + 0.4, 0.0, 0.7))
plano(tU, tV, "sala", sofa_frente(), fundo=[mao_jan], camera=cam((tU, 1.6, -60, -380), (tV, 1.68, -80, -400)), respirar=False)
som(tU + 0.05, "zum", 0.5)

# ======================= dilema =======================
# V1 · "Desligar fecha a porta." · o botão vermelho
tV2 = r3(palavra(20, "mas") - 0.1)
plano(tV, tV2, "escuro", [botao_desligar(0, -300, 1.6, pulsar=0.06, pulsarVel=2.2),
                          txt(tV + 0.05, "1 DESLIGA", 0, -620, 90, "quente", ef="carimbo", som="carimbo"),
                          ent(pre("raios", 0, -300, 1.4, n=12, r0=170, r1=230, cor="quente", largura=10, fase=0.2), palavra(20, "porta"), "escala", "nenhum")],
      camera=cam((tV, 1.0, 0, -150), (tV2, 1.08, 0, -170)))
# V2 · "Mas a vó fica sozinha com ele." · a vó sozinha, a chamada encerrada, a coisa no espelho
tW = corte(21)
plano(tV2, tW, "casa", [espelho(corredor_no_espelho(figura=fig_mao(), vo_costas=True)),
                        gente("vo", -120, 620, 2.2, 0.3, expr=[{"t": 0, "e": "triste"}], poses=[{"t": 0, "pose": "encolher"}], olhar=[{"t": 0, "x": -0.4, "y": 0.6}]),
                        ret(0, 0, 1300, 2100, "tinta", raio=0, traco=False, opacidade=0.0, opacidadeMov=fade(tV2, tW, 0.0, 0.45)),
                        txt(tV2 + 0.15, "chamada encerrada", 0, -760, 50, "papel", som="nenhum")],
      camera=cam((tV2, 1.1, 0, -120), (tW, 1.2, 60, -160)))
# W · "Ficar te deixa guiar a vó." · 2 FICA: você guia a vó
tX = corte(22)
t_gu = palavra(21, "guiar")
plano(tW, tX, "casa", [espelho(corredor_no_espelho(figura=fig_mao(), vo_costas=True)),
                       vo_call([{"t": 0, "e": "medo"}], vistaMov=[{"t": t_gu, "v": 0}, {"t": t_gu + 0.3, "v": -0.6}], reflexo=lente_depois()),
                       ent(pre("seta", -400, 150, 0.8, cor="destaque", giro=180), t_gu, "pop", "pop"),
                       txt(tW + 0.05, "2 FICA", -60, -740, 96, "destaque", ef="carimbo", som="carimbo")],
      hud=ui(tW, tX, prev=PREV_TRAS), camera=cam((tW, 1.0, 0, 0), (tX, 1.05, 0, -20)))
# X · "Mas a porta fica aberta. Do lado da Nina." · a TV atrás da Nina: uma mão pálida na borda
tY = corte(23)
t_ab = palavra(22, "aberta"); t_ni = palavra(22, "nina")
mao_tv = pre("mao", 300, -60, 1.5, cor="osso", giro=-15, opacidadeMov=fade(t_ab, t_ab + 0.5, 0.0, 0.8))
plano(tX, tY, "parede", [ret(180, -170, 700, 70, "madeira", raio=12), tv(180, -430, 640, 420, sala_vazia, esc=0.4, cy=150, sobre=[mao_tv]),
                         gente("nina", -200, 330, 2.6, 0.25, expr=[{"t": 0, "e": "muito_feliz"}], poses=[{"t": 0, "pose": "acenar"}]),
                         anel(t_ab + 0.1, 180 + 300 * 0.4, -430 + (-60 - 150) * 0.4, 85, cor="quente")],
      camera=cam((tX, 1.0, 0, 0), (t_ab, 1.1, 120, -250), (tY, 1.3, 40, -250)), respirar=False)
som(t_ab, "zum", 0.8)
# Y · "Você desliga ou fica? Um ou dois." · o polegar sobre o botão
tZ = corte(24)
polegar = pre("mao", 120, 980, 1.1, cor="pele3", fechada=True, giro=-25, mov=[{"t": tY, "x": 160, "y": 1000}, {"t": tY + 0.8, "x": 90, "y": 760, "curva": "sai"},
                                                                               {"t": palavra(23, "um"), "x": 70, "y": 740}, {"t": tZ, "x": 60, "y": 730}])
plano(tY, tZ, "casa", [espelho(corredor_no_espelho(figura=fig_mao(), vo_costas=True)),
                       vo_call([{"t": 0, "e": "medo"}], reflexo=lente_depois())],
      hud=ui(tY, tZ, prev=PREV_TRAS) + [botao_desligar(0, 560, 1.0, pulsar=0.05, pulsarVel=2), polegar] + voto(palavra(23, "um"), palavra(23, "dois")),
      camera=cam((tY, 1.0, 0, 0), (tZ, 1.04, 0, 0)))
# Z · "O resultado abre o episódio dois, às seis da tarde. Segue pra ver quem você salvou." · laço: volta ao quadro zero
t_fim = r3(DUR - 0.45)
ep2 = [ret(0, -585, 520, 96, "ui", raio=48, opacidade=0.85, traco=False), txt(None, "EP. 2 · 18h", 0, -585, 58, "destaque", contorno=False, sombra=False)]
for o in ep2: ent(o, palavra(24, "episódio"), "pop", "nenhum"); sumir(o, t_fim - 0.3, 0.3)
ep2[0]["som"] = "pop"
plano(tZ, DUR, "casa", [vo_perto([{"t": 0, "e": "feliz"}], lente_tres())],
      hud=ui(tZ, DUR) + [sumir(o, t_fim - 0.3, 0.3) for o in voto(tZ - 5, tZ - 5, som="nenhum")] + ep2,
      camera=cam((tZ, 1.1, 0, -40), (palavra(25, "segue"), 1.06, 0, -20), (t_fim, 1.0, 0, 0, "sai")), respirar=False)

ep = {"nome": "Repara no Fundo · EP. 1 · A Chamada", "formato": "9:16", "fps": 30, "duracao": DUR, "biblia": "biblia.json",
      "personagens": {"vo": "vo.json", "nina": "nina.json", "voce": "voce.json"},
      "falas": "falas.json", "visemas": "visemas.json", "cenas": CENAS, "planos": planos, "sons": sons}
json.dump(ep, open('episodio.json', 'w'), ensure_ascii=False, indent=1)
print(len(planos), "planos:", [(round(p['inicio'], 2), round(p['fim'], 2)) for p in planos], DUR)
