#!/usr/bin/env python3
# Repara no Fundo · EP. 1 "A Chamada" · v1.1 (HERGÉ, 17/12/2026): mais devagar, universo explicado, suspense preparado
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
def relogio_chamada(t0, t1, base=None):
    """Tempo da chamada: conta desde o "liga" (fala 2); no gancho (flash-forward), base fixa."""
    out = []
    s = int(t0)
    while s < t1:
        v = (base + s - int(t0)) if base is not None else max(0, s - int(T_LIGA))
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
def ui(t0, t1, prev=PREV_FRENTE, nome="Vó Cida", base=None):
    return [ret(0, -880, 1010, 110, "ui", raio=55, opacidade=0.78, traco=False),
            circ(-440, -880, 14, "verde", traco=False, pulsar=0.15, pulsarVel=1),
            txt(None, nome, -300, -880, 52, "papel", contorno=False, sombra=False)] + relogio_chamada(t0, t1, base) + preview(prev)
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

T_LIGA = palavra(2, "liga")
def fim(i, mais=0.0): return r3(F[i]['fim'] + mais)
def dica(t0, t1, texto, y=-700):
    """Notificação no alto da tela (o universo explicado sem parar a história)."""
    it = [ret(0, y, 980, 190, "ui", raio=44, opacidade=0.92, traco=False), circ(-410, y, 38, "destaque", traco=False),
          txt(None, texto, 40, y, 52, "papel", contorno=False, sombra=False)]
    for o in it: ent(o, t0, "subir", "nenhum"); sumir(o, t1 - 0.3, 0.3)
    it[0]["som"] = "plim"
    return it

# ======================= 0 · GANCHO (flash-forward do momento das três cabeças) =======================
lx, ly = LENTE_PERTO
BASE_GANCHO = int(palavra(16, "alguém") - T_LIGA) - 4
tA = fim(0, 0.1)
plano(0, tA, "casa", [vo_perto([{"t": 0, "e": "feliz"}], lente_tres()),
                      pre("brilho", lx - 70, ly - 95, 0.35, t=0.12, ef="pop", cor="papel", pulsar=0.2, pulsarVel=2)],
      camera=cam((0, 1.0, 0, 0), (1.6, 1.2, lx * 0.4, ly * 0.3), (tA, 2.2, lx, ly + 90, "suave")), hud=ui(0, tA, base=BASE_GANCHO), respirar=False)
# A2 · a pausa: o público conta junto (1, 2... 3), e só então "Três."
tB = r3(palavra(1, "mas") - 0.1)
cabs = [(-52, -60), (-8, -58), (22, -72)]
num = []
for i, (cx, cy) in enumerate(cabs):
    wx, wy = lx + cx * K_PERTO, ly + cy * K_PERTO
    num.append(txt(r3(tA + 0.2 + i * 0.35), str(i + 1), wx, wy - 50, 34, "quente" if i == 2 else "papel", contornoLargura=6, som="pop" if i < 2 else "susto"))
plano(tA, tB, "casa", [vo_perto([{"t": 0, "e": "feliz"}], lente_tres())] + num,
      camera=cam((tA, 3.2, lx - 10, ly + 45), (tB, 3.4, lx - 10, ly + 45)), hud=ui(tA, tB, base=BASE_GANCHO + int(tA)), respirar=False)

# ======================= 1 · O UNIVERSO =======================
# B · "Mas na sala só tem você e a sua irmã, a Nina." · a sala de verdade, só os dois
tC = corte(2)
plano(tB, tC, "sala", voce_sentado() + [nina_sentada(expr=[{"t": 0, "e": "muito_feliz"}], poses=[{"t": 0, "pose": "acenar"}])] + sofa_frente() + [
    txt(palavra(1, "você"), "VOCÊ", VOCE_X, -440, 60, "papel", som="pop"),
    txt(palavra(1, "nina"), "NINA", NINA_X, -410, 60, "pijama", som="pop")],
    camera=cam((tB, 1.16, 0, -80), (tC, 1.06, 0, -60)))
# C · "Seus pais trabalham de noite. E às onze, a vó sempre liga pra Nina." · a mensagem da mãe, o relógio, a chamada
tD = corte(3)
t_on = palavra(2, "onze")
mini_vo = grupo([ret(0, 0, 106, 196, "parede2", raio=14, traco=False), circ(0, 10, 34, "pele"), elip(0, -18, 36, 18, "grisalho", traco=False),
                 elip(-12, 12, 9, 8, "papel", opacidade=0.5, traco=False), elip(12, 12, 9, 8, "papel", opacidade=0.5, traco=False),
                 elip(0, 70, 44, 26, "cardiga", traco=False)], 0, 0, 1.0, recorte={"tipo": "ret", "x": 0, "y": 0, "l": 106, "a": 196})
t_li = palavra(2, "liga")
celular_pov = grupo([pre("celular", 0, 0, 1.0, cor="tinta", corTela="parede2"), mini_vo, pre("mao", -10, 120, 0.55, cor="pele3", fechada=True)], -300, 470, 1.6, giro=-10,
                    mov=[{"t": t_li - 0.4, "x": -300, "y": 1300}, {"t": t_li + 0.4, "x": -300, "y": 470, "curva": "sai"}])
plano(tC, tD, "sala", voce_sentado() + [nina_sentada(expr=[{"t": 0, "e": "muito_feliz"}], poses=[{"t": 0, "pose": "acenar"}, {"t": t_li, "pose": "comemorar"}])] + sofa_frente(),
      fundo=[pre("relogio", 330, -560, 0.55, t=t_on, cor="papel", horas=11, minutos=0)],
      hud=dica(palavra(2, "pais"), t_on, "MÃE: plantão até as 6h.\nCuida da Nina.") + [celular_pov, txt(t_on, "23:00", 335, -595, 70, "destaque", som="tique")],
      camera=cam((tC, 1.2, -40, -120), (t_on, 1.35, 100, -60), (tD, 1.5, 140, -20)))

# D1 · vó: "Boa noite, meu anjo. Lembra das regras da vó?" · a vó na chamada (o espelho do corredor atrás dela, plantado)
tD2 = corte(4)
plano(tD, tD2, "casa", [espelho(corredor_no_espelho()),
                        vo_call([{"t": 0, "e": "muito_feliz"}, {"t": palavra(3, "lembra"), "e": "convencido"}], fala=[[F[3]['t'], F[3]['fim']]],
                                poses=[{"t": 0, "pose": "acenar"}, {"t": palavra(3, "lembra"), "pose": "apontar_cima"}], reflexo=lente_depois())],
      hud=ui(tD, tD2), camera=cam((tD, 1.0, 0, 0), (tD2, 1.08, -40, -40)))
# D2 · "O que aparece no vidro e não aparece na sala... já entrou." + "Se acontecer, tira a Nina de perto do vidro." · REGRA 1
tE0 = corte(6)
t_ap = palavra(4, "aparece"); t_ti = palavra(5, "tira")
regra1 = [ret(-110, -690, 700, 300, "ui", raio=30, opacidade=0.85, traco=False),
          txt(None, "REGRA 1", -110, -800, 40, "destaque", contorno=False, sombra=False),
          txt(None, "O QUE APARECE NO VIDRO\nE NÃO NA SALA JÁ ENTROU.", -110, -705, 46, "papel", contorno=False, sombra=False)]
for o in regra1: ent(o, t_ap, "carimbo" if o["tipo"] == "texto" else "pop", "nenhum")
regra1[1]["som"] = "carimbo"
regra1.append(txt(t_ti, "TIRA A NINA DE PERTO DO VIDRO", -110, -590, 38, "destaque", contorno=False, sombra=False, som="pop"))
plano(tD2, tE0, "casa", [espelho(corredor_no_espelho()),
                         vo_call([{"t": 0, "e": "convencido"}, {"t": palavra(5, "se"), "e": "neutro"}], fala=[[F[4]['t'], F[4]['fim']], [F[5]['t'], F[5]['fim']]],
                                 poses=[{"t": t_ap, "pose": "apontar"}], reflexo=lente_depois())],
      hud=ui(tD2, tE0) + regra1, camera=cam((tD2, 1.1, -80, -60), (tE0, 1.22, -120, -80)))
# D3 · "E nunca deixa um vidro olhar pro outro. Vira porta." · REGRA 2; a câmera escorrega até o espelho atrás dela
tE = corte(7)
t_vi = palavra(6, "vidro"); t_po0 = palavra(6, "porta")
regra2a = [ret(-110, -700, 700, 240, "ui", raio=30, opacidade=0.85, traco=False),
           txt(None, "REGRA 2", -110, -790, 40, "destaque", contorno=False, sombra=False),
           txt(None, "VIDRO QUE VÊ VIDRO\nVIRA PORTA.", -110, -690, 54, "papel", contorno=False, sombra=False)]
for o in regra2a: ent(o, t_vi, "carimbo" if o["tipo"] == "texto" else "pop", "nenhum")
regra2a[1]["som"] = "carimbo"
plano(tE0, tE, "casa", [espelho(corredor_no_espelho()),
                        vo_call([{"t": 0, "e": "neutro"}, {"t": t_po0, "e": "convencido"}], fala=[[F[6]['t'], F[6]['fim']]],
                                poses=[{"t": t_vi, "pose": "apontar_cima"}], reflexo=lente_depois())],
      hud=ui(tE0, tE) + regra2a, camera=cam((tE0, 1.05, 0, 0), (t_po0, 1.2, 200, -40, "suave"), (tE, 1.4, ESP[0] - 60, ESP[1] + 40, "suave")))

# ======================= 2 · A PROVA (devagar) =======================
TVY = -200
# E1 · "Você acha graça." · a sala: a Nina rindo para a vó; você treme de rir
tE2 = r3(palavra(7, "até") - 0.1)
plano(tE, tE2, "sala", voce_sentado(tremer=[[tE, tE2]]) + [nina_sentada(expr=[{"t": 0, "e": "muito_feliz"}], poses=[{"t": 0, "pose": "acenar"}])] + sofa_frente(),
      hud=[dict(celular_pov, mov=[{"t": tE, "x": -300, "y": 470}])], camera=cam((tE, 1.3, -60, -60), (tE2, 1.36, -40, -60)))
# E2 · "Até olhar pra TV apagada." (silêncio) "No reflexo, tem um chinelo no tapete." · a TV, a câmera chega devagar; o chinelo surge no vidro
tF = corte(9)
t_ch = palavra(8, "chinelo"); t_ta = palavra(8, "tapete")
ch_tv = chinelo(150, 600, 1.5, opacidade=0.0, opacidadeMov=fade(t_ch - 0.5, t_ch, 0.0, 1.0))
plano(tE2, tF, "parede", [ret(0, 280, 760, 70, "madeira", raio=12), tv(0, TVY, 1020, 660, mini_sala(chinelo_em=ch_tv)),
                          anel(t_ta, 150 * 0.55, TVY + (600 - 150) * 0.55, 70, som="nenhum")],
      camera=cam((tE2, 1.0, 0, -100), (F[8]['t'], 1.15, 30, -80), (tF, 1.55, 82, 20, "suave")))
som(t_ch, "zum", 0.6)
# F · "No tapete de verdade..." (silêncio) "nada." · a câmera desce devagar até o tapete vazio
tG = corte(11)
t_na = palavra(10, "nada")
plano(tF, tG, "sala", voce_sentado() + [nina_sentada(expr=[{"t": 0, "e": "muito_feliz"}], poses=[{"t": 0, "pose": "acenar"}])] + sofa_frente() + [
    chinelo(150, 600, 1.0, opacidade=0.0, opacidadeMov=fade(t_na, t_na + 0.4, 0.0, 0.22)),
    txt(t_na + 0.1, "?", 150, 470, 90, "osso", som="nenhum")],
      camera=cam((tF, 1.2, 0, 80), (F[9]['fim'], 1.7, 90, 420, "suave"), (tG, 2.0, 110, 520, "suave")))
# G1 · "Você volta pra TV. O chinelo sumiu." · o reflexo sem o chinelo
tG2 = corte(12)
t_su = palavra(11, "sumiu")
plano(tG, tG2, "parede", [ret(0, 280, 760, 70, "madeira", raio=12), tv(0, TVY, 1020, 660, mini_sala()),
                          anel(palavra(11, "chinelo"), 150 * 0.55, TVY + (600 - 150) * 0.55, 70, cor="papel"),
                          txt(t_su + 0.15, "?", 82 + 70, TVY + 250 - 110, 80, "osso", som="nenhum")],
      camera=cam((tG, 1.5, 82, 20), (t_su, 1.42, 70, 0), (tG2, 1.15, 0, -180, "suave")))
som(t_su, "queda", 0.5)
# G2 · "Tá no vidro da janela. Bem de frente pra TV." (silêncio) · dois quadros: TV em cima (vazia), janela embaixo (o chinelo)
tH0 = r3(F[13]['t'] - 0.55)
t_vj = palavra(12, "vidro"); t_fr = palavra(12, "frente")
PY1, PY2 = -600, -170
janela_refl = [ret(0, 0, 1200, 1000, "vidro", raio=0, traco=False),
               ret(0, 60, 520, 330, "tinta", raio=16, opacidade=0.7), ret(0, 60, 480, 290, "tela", raio=8, opacidade=0.7, traco=False),
               elip(0, 380, 420, 90, "tapete", opacidade=0.45, traco=False),
               chinelo(60, 360, 1.3, opacidade=0.0, opacidadeMov=fade(t_vj - 0.3, t_vj + 0.3, 0.0, 1.0)),
               linha([[-520, 0], [520, 0]], 22, "madeira"), linha([[0, -500], [0, 500]], 22, "madeira")]
jan = grupo([ret(0, 0, 900, 380, "madeira", raio=20), grupo(janela_refl, 0, 0, 0.42, recorte={"tipo": "ret", "x": 0, "y": 0, "l": 860 / 0.42, "a": 340 / 0.42})], 0, PY2, 1.0)
plano(tG2, tH0, "escuro", [tv(0, PY1, 900, 400, mini_sala(), esc=0.42, cy=250), jan,
                           txt(tG2 + 0.1, "TV", -370, PY1 - 155, 46, "papel", som="nenhum"), txt(t_vj, "JANELA", -310, PY2 - 145, 46, "papel", som="nenhum"),
                           dict(linha([[430, PY1 + 60], [470, (PY1 + PY2) / 2], [430, PY2 - 60]], 10, "destaque", comprimento=600), entrada={"t": r3(t_fr), "efeito": "desenhar", "dur": 0.5}, som="risco"),
                           txt(t_fr + 0.3, "de frente", 330, (PY1 + PY2) / 2, 44, "destaque", som="nenhum", giro=-90)],
      camera=cam((tG2, 1.12, 0, -400), (t_vj, 1.18, 0, -300), (t_fr + 0.6, 1.25, 0, -380, "suave"), (tH0, 1.7, 25, PY2 + 150, "suave")))
som(t_vj, "zum", 0.5)

# ======================= 3 · O FALSO SUSTO e a coisa (o público vê antes) =======================
# H0 · (estouro) "É só a Nina, rindo pra vó." · a gargalhada da Nina, de perto
tH1 = corte(14)
plano(tH0, tH1, "sala", voce_sentado() + [nina_sentada(expr=[{"t": 0, "e": "muito_feliz"}], poses=[{"t": 0, "pose": "comemorar"}], pulos=[tH0 + 0.02, palavra(13, "rindo")])] + sofa_frente(),
      camera=cam((tH0, 2.4, 185, -260), (tH0 + 0.5, 2.1, 175, -200, "sai"), (tH1, 1.9, 175, -160)), tremores=[[tH0, 0.3, 16]], respirar=False)
som(tH0, "susto", 0.9)
# H1 · "Sentada bem na frente da TV." (silêncio: a coisa sobe atrás dela no reflexo) "Você viu?"
tH2 = corte(16)
t_sobe = fim(14, 0.1)
fig = coisa(0, 40, 1.45, t_in=t_sobe, dur=1.6, mov=[{"t": t_sobe, "x": -30, "y": 160}, {"t": t_sobe + 1.6, "x": 0, "y": 40, "curva": "suave"}])
CY_H = -60
ninaR = (NINA_X * 0.55, TVY + (NINA_CAB[1] - CY_H) * 0.55)
plano(tH1, tH2, "parede", [ret(0, 280, 760, 70, "madeira", raio=12), tv(0, TVY, 1020, 660, mini_sala(figura=fig), veu=0.28, cy=CY_H)],
      camera=cam((tH1, 1.1, 0, -120), (t_sobe, 1.3, ninaR[0] - 60, ninaR[1] + 30, "suave"), (tH2, 1.55, ninaR[0] - 40, ninaR[1] + 10, "suave")))
som(t_sobe, "ronco", 0.6)
# H2 · "Atrás dela, no reflexo, tem alguém curvado." · a coisa se curva sobre a Nina
tI = corte(17)
t_cu = palavra(16, "curvado")
fig2 = coisa(0, 40, 1.45, mov=[{"t": tH2, "x": 0, "y": 40}, {"t": t_cu, "x": 0, "y": 40}, {"t": t_cu + 1.0, "x": 18, "y": 70, "curva": "suave"}])
plano(tH2, tI, "parede", [ret(0, 280, 760, 70, "madeira", raio=12), tv(0, TVY, 1020, 660, mini_sala(figura=fig2), veu=0.28, cy=CY_H)],
      camera=cam((tH2, 1.6, ninaR[0] - 30, ninaR[1] - 10), (tI, 1.85, ninaR[0] - 10, ninaR[1] - 30, "suave")), tremores=[[t_cu, 0.4, 8]])
som(t_cu, "zum", 0.7)
# I · "A Nina não vê nada." · a Nina de verdade, rindo; atrás dela, a sala vazia (ironia)
tJ = corte(18)
plano(tI, tJ, "sala", voce_sentado() + [nina_sentada(expr=[{"t": 0, "e": "muito_feliz"}], poses=[{"t": 0, "pose": "acenar"}])] + sofa_frente(),
      hud=[dict(celular_pov, mov=[{"t": tI, "x": -300, "y": 470}])], camera=cam((tI, 1.7, 175, -120), (tJ, 1.85, 175, -140)))
# J · vó: "Vira a câmera pra Nina, deixa eu ver ela."
tK = corte(19)
plano(tJ, tK, "casa", [espelho(corredor_no_espelho()),
                       vo_call([{"t": 0, "e": "feliz"}], fala=[[F[18]['t'], F[18]['fim']]], poses=[{"t": palavra(18, "câmera"), "pose": "apontar"}], reflexo=lente_tres())],
      hud=ui(tJ, tK), camera=cam((tJ, 1.0, 0, 0), (tK, 1.08, 0, -30)))

# ======================= 4 · VIRAR A CÂMERA (o falso alívio) =======================
sala_vazia = mini_sala(com_gente=False)
cantos = []
for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
    x0, y0 = sx * 470, sy * 600 - 40
    cantos.append(linha([[x0, y0 - sy * 90], [x0, y0], [x0 - sx * 90, y0]], 10, "papel", traco=False, opacidade=0.85))
cena_virada = lambda extra=(): [ret(180, -170, 700, 70, "madeira", raio=12), tv(180, -430, 640, 420, sala_vazia, esc=0.4, cy=150),
                                gente("nina", -200, 330, 2.6, 0.25, expr=[{"t": 0, "e": "muito_feliz"}], poses=[{"t": 0, "pose": "acenar"}])] + list(extra)
# K1 · "Você vira devagar." · a câmera do celular começa na Nina e abre devagar: a TV vai entrando
tK2 = corte(20)
plano(tK, tK2, "parede", cena_virada(), hud=ui(tK, tK2, prev=PREV_TRAS)[:-2] + cantos,
      camera=cam((tK, 1.9, -260, 0), (tK2, 1.15, -60, -120, "suave")))
# K2 · "A TV entra no fundo da chamada... e o sofá do reflexo tá vazio."
tL = corte(21)
t_fu = palavra(20, "fundo"); t_va = palavra(20, "vazio")
plano(tK2, tL, "parede", cena_virada([anel(t_fu, 180, -430, 260, ate=t_va + 0.6), anel(t_va, 180, -430 + (20 - 150) * 0.4, 120, cor="papel")]),
      hud=ui(tK2, tL, prev=PREV_TRAS)[:-2] + cantos,
      camera=cam((tK2, 1.15, -60, -120), (t_fu, 1.1, 40, -160, "suave"), (t_va, 1.3, 150, -330, "suave"), (tL, 1.4, 150, -330)))
# L · "Ele sumiu. Você solta o ar." (respiro) · a vó feliz acena
tM = corte(22)
plano(tL, tM, "casa", [espelho(corredor_no_espelho()),
                       vo_call([{"t": 0, "e": "muito_feliz"}], poses=[{"t": 0, "pose": "acenar"}], reflexo=lente_depois())],
      hud=ui(tL, tM, prev=PREV_TRAS), camera=cam((tL, 1.0, 0, 0), (tM, 1.05, 0, -10)))

# ======================= 5 · VIRADA =======================
fig_esp = lambda t_in, esc=0.7, alfa=1.0, dur=0.8, **k: coisa(110, 200, esc, t_in=t_in, dur=dur, alfa=alfa, espelhar=True, **k)
FIG_PERTO = (145, 300)
# M · "Só que a vó parou de sorrir." (silêncio: algo escurece no espelho)
tN = corte(23)
t_pa = palavra(22, "parou")
plano(tM, tN, "casa", [espelho(corredor_no_espelho(figura=fig_esp(fim(22, 0.1), alfa=0.45, dur=0.9))),
                       vo_call([{"t": 0, "e": "muito_feliz"}, {"t": t_pa, "e": "neutro"}, {"t": palavra(22, "sorrir"), "e": "surpreso"}], reflexo=lente_depois())],
      hud=ui(tM, tN, prev=PREV_TRAS), camera=cam((tM, 1.05, -60, -150), (tN, 1.3, 60, -180, "suave")), respirar=False)
som(fim(22, 0.1), "ronco", 0.5)
# N · "No espelho atrás dela... tem alguém curvado." · a câmera chega devagar no espelho
tO = corte(24)
t_es = palavra(23, "espelho"); t_al2 = palavra(23, "alguém"); t_cu2 = palavra(23, "curvado")
plano(tN, tO, "casa", [espelho(corredor_no_espelho(figura=fig_esp(tN, alfa=1.0, dur=t_al2 - tN, mov=[{"t": t_cu2, "x": 110, "y": 200}, {"t": t_cu2 + 0.8, "x": 100, "y": 218, "curva": "suave"}]))),
                       vo_call([{"t": 0, "e": "surpreso"}], reflexo=lente_depois())],
      hud=ui(tN, tO, prev=PREV_TRAS), camera=cam((tN, 1.3, 60, -180), (t_al2, 1.9, ESP[0] - 20, ESP[1] + 80, "suave"), (tO, 2.2, ESP[0], ESP[1] + 105, "suave")),
      respirar=False, tremores=[[t_cu2, 0.35, 8]])
som(t_al2, "zum", 0.7)
# O · "Sua TV apareceu na tela da vó. E o espelho dela vê a tela." "Vidro viu vidro. Você mandou ele pra vó." · o caminho
tP = corte(26)
t_tv = palavra(24, "tv"); t_te = palavra(24, "tela"); t_esp = palavra(24, "espelho"); t_vv = palavra(25, "vidro"); t_ma = palavra(25, "mandou"); t_vo = palavra(25, "vó")
tvi = grupo([ret(0, 0, 260, 170, "osso", raio=14), ret(0, 0, 226, 136, "tela", raio=6, traco=False), txt(None, "SUA TV", 0, 135, 40, "papel")], -330, -330, 1.0)
cel = grupo([pre("celular", 0, 0, 1.0, cor="tinta", corTela="sofa"), txt(None, "TELA DA VÓ", 0, 130, 34, "papel")], 0, -60, 1.0)
espi = grupo([elip(0, 0, 100, 135, "moldura"), elip(0, 0, 80, 115, "parede2.sombra", traco=False), txt(None, "ESPELHO", 0, 175, 40, "papel")], 330, -330, 1.0)
for o, t in ((tvi, t_tv), (cel, t_te), (espi, t_esp)): ent(o, t, "pop", "pop2")
seta1 = dict(linha([[-210, -280], [-90, -150]], 14, "destaque", comprimento=200), entrada={"t": r3(t_te + 0.1), "efeito": "desenhar", "dur": 0.4}, som="risco")
seta2 = dict(linha([[90, -150], [210, -280]], 14, "destaque", comprimento=200), entrada={"t": r3(t_esp + 0.2), "efeito": "desenhar", "dur": 0.4}, som="nenhum")
t_viu = palavra(25, "viu")
viajante = coisa(0, 0, 0.4, alfa=1.0, de=t_viu, mov=[{"t": t_viu, "x": -370, "y": -250}, {"t": t_ma, "x": -20, "y": -20, "curva": "suave"},
                                                   {"t": t_vo - 0.1, "x": 0, "y": -20}, {"t": t_vo + 0.5, "x": 320, "y": -230, "curva": "suave"}])
regra2 = [ret(0, 230, 900, 230, "ui", raio=30, opacidade=0.85, traco=False),
          txt(None, "REGRA 2", 0, 150, 40, "destaque", contorno=False, sombra=False),
          txt(None, "VIDRO QUE VÊ VIDRO\nVIRA PORTA.", 0, 250, 54, "papel", contorno=False, sombra=False)]
for o in regra2: ent(o, t_vv, "carimbo" if o["tipo"] == "texto" else "pop", "nenhum")
regra2[1]["som"] = "carimbo"
diagrama = grupo([tvi, cel, espi, seta1, seta2, viajante, txt(t_vo, "PORTA", 330, -330, 64, "quente", ef="carimbo", som="carimbo", giro=-12)], 0, -400, 1.0)
plano(tO, tP, "escuro", [diagrama] + regra2, camera=cam((tO, 1.0, 0, -330), (tP, 1.05, 0, -340, "suave")))

# ======================= 6 · CUSTO CRESCENTE =======================
# P · "E ela não sabe." · a vó olha para a câmera, sem entender; atrás, no espelho, ele
tQ = corte(27)
plano(tP, tQ, "casa", [espelho(corredor_no_espelho(figura=fig_esp(None, esc=0.72))),
                              vo_call([{"t": 0, "e": "neutro"}], reflexo=lente_depois())],
      hud=ui(tP, tQ, prev=PREV_TRAS), camera=cam((tP, 1.0, 0, 0), (tQ, 1.12, 120, -60, "suave")))
# Q · vó: "Que cara é essa, filha? Não tem nada aqui." · ela vira a cabeça para o corredor
tR = corte(28)
t_aq = palavra(27, "nada")
plano(tQ, tR, "casa", [espelho(corredor_no_espelho(figura=fig_esp(None, esc=0.72))),
                       vo_call([{"t": 0, "e": "neutro"}, {"t": t_aq, "e": "feliz"}], fala=[[F[27]['t'], F[27]['fim']]],
                               vistaMov=[{"t": tQ, "v": 0}, {"t": t_aq - 0.3, "v": 0}, {"t": t_aq + 0.3, "v": 0.7, "curva": "suave"}], reflexo=lente_depois())],
      hud=ui(tQ, tR, prev=PREV_TRAS), camera=cam((tQ, 1.06, 60, -40), (tR, 1.1, 60, -40)))
# R1 · "Ela olha o corredor. Nada." (silêncio) · o corredor de verdade, vazio
tR2 = corte(29)
t_pisca = r3(palavra(28, "nada") + 0.35)
luz_pisca = circ(-420, -500, 300, "abajur", opacidade=0.0, traco=False, opacidadeMov=[{"t": tR, "v": 0.0}, {"t": t_pisca, "v": 0.0}, {"t": t_pisca + 0.08, "v": 0.22}, {"t": t_pisca + 0.2, "v": 0.0}, {"t": t_pisca + 0.32, "v": 0.22}, {"t": t_pisca + 0.6, "v": 0.0}])
plano(tR, tR2, "corredor", [luz_pisca], camera=cam((tR, 1.0, 0, -100), (tR2, 1.15, 0, -130, "suave")))
# R2 · "Ela volta pra câmera." · ela vira de volta, sorrindo; no espelho, ele continua
tR3 = corte(30)
plano(tR2, tR3, "casa", [espelho(corredor_no_espelho(figura=fig_esp(None, esc=0.76))),
                         vo_call([{"t": 0, "e": "feliz"}], vistaMov=[{"t": tR2, "v": 0.7}, {"t": tR2 + 0.6, "v": 0, "curva": "suave"}], reflexo=lente_depois())],
      hud=ui(tR2, tR3, prev=PREV_TRAS), camera=cam((tR2, 1.05, 0, 0), (tR3, 1.5, ESP[0] - 120, ESP[1] + 60, "suave")))
# R3 · "No espelho, ele tá mais perto." (silêncio: a mão desce até o ombro dela)
tT = corte(31)
t_pe = palavra(30, "perto"); t_desce = fim(30, 0.15)
mao_esp = coisa(FIG_PERTO[0], FIG_PERTO[1], 1.0, espelhar=True, braco=False)
BR = [[0, 0], [5, 100], [-5, 195]]
braco_itens = [linha(BR, 28, "osso", traco=False)] + [linha([BR[-1], [BR[-1][0] + dx, BR[-1][1] + dy]], 13, "osso", traco=False) for dx, dy in ((-16, 46), (2, 54), (20, 42))] + \
              [linha(BR, 17, "coisa", traco=False)] + [linha([BR[-1], [BR[-1][0] + dx, BR[-1][1] + dy]], 7, "coisa", traco=False) for dx, dy in ((-16, 46), (2, 54), (20, 42))]
OMBRO = (FIG_PERTO[0] - 115, FIG_PERTO[1] - 345)
def fig_mao(): return grupo([coisa(FIG_PERTO[0], FIG_PERTO[1], 1.0, espelhar=True, braco=False), grupo(braco_itens, OMBRO[0], OMBRO[1], 1.0)])
perto = grupo([coisa(0, 0, 1.0, espelhar=True, braco=False),
               grupo(braco_itens, -115, -345, 1.0, mov=[{"t": tR3, "giro": -75}, {"t": t_desce, "giro": -75}, {"t": t_desce + 1.3, "giro": 0, "curva": "suave"}])],
              110, 200, 0.76, mov=[{"t": t_pe, "x": 110, "y": 200, "escala": 0.76}, {"t": t_pe + 0.25, "x": FIG_PERTO[0], "y": FIG_PERTO[1], "escala": 1.0, "curva": "sai"}])
plano(tR3, tT, "casa", [espelho(corredor_no_espelho(figura=perto))],
      camera=cam((tR3, 2.2, ESP[0], ESP[1] + 95), (t_pe, 2.3, ESP[0], ESP[1] + 95), (tT, 2.6, ESP[0] - 20, ESP[1] + 100, "suave")), respirar=False)
som(t_pe, "susto", 0.8)
som(t_desce + 1.2, "zum", 0.6)
# T · vó: "Nossa... que friagem." · ela se encolhe; no espelho, a mão no ombro
tU = corte(32)
plano(tT, tU, "casa", [espelho(corredor_no_espelho(figura=fig_mao())),
                       vo_call([{"t": 0, "e": "surpreso"}, {"t": palavra(31, "que"), "e": "enjoado"}], fala=[[F[31]['t'], F[31]['fim']]],
                               poses=[{"t": palavra(31, "nossa") + 0.3, "pose": "encolher"}], tremer=[[F[31]['t'], tU]], reflexo=lente_depois())],
      hud=ui(tT, tU, prev=PREV_TRAS), camera=cam((tT, 1.0, 0, 0), (tU, 1.1, 30, -40, "suave")))
# U · "E do seu lado, a porta continua aberta." (silêncio) · a sua janela: duas mãos compridas aparecem devagar no vidro
tV = corte(33)
t_pt = palavra(32, "porta")
mao_jan = grupo([pre("mao", 0, 0, 0.55, cor="osso"), pre("mao", 150, 40, 0.5, cor="osso", giro=14, espelhar=True)],
                -200, -560, 1.0, opacidade=0.0, opacidadeMov=fade(t_pt, t_pt + 1.4, 0.0, 0.75))
plano(tU, tV, "sala", voce_sentado() + [nina_sentada(expr=[{"t": 0, "e": "muito_feliz"}], poses=[{"t": 0, "pose": "acenar"}])] + sofa_frente(), fundo=[mao_jan],
      camera=cam((tU, 1.1, 0, -150), (t_pt, 1.3, -60, -300, "suave"), (tV, 1.7, -80, -420, "suave")), respirar=False)
som(t_pt + 0.4, "ronco", 0.5)

# ======================= 7 · DILEMA =======================
# V1 · "Se você desligar, a porta fecha e a Nina fica segura." · o botão vermelho
tV2 = r3(palavra(33, "mas") - 0.1)
plano(tV, tV2, "escuro", [botao_desligar(0, -300, 1.6, pulsar=0.06, pulsarVel=2.2),
                          txt(palavra(33, "desligar"), "1 DESLIGA", 0, -620, 90, "quente", ef="carimbo", som="carimbo"),
                          ent(pre("raios", 0, -300, 1.4, n=12, r0=170, r1=230, cor="quente", largura=10, fase=0.2), palavra(33, "fecha"), "escala", "nenhum"),
                          txt(palavra(33, "segura"), "A NINA SEGURA", 0, 40, 56, "papel", som="pop")],
      camera=cam((tV, 1.0, 0, -150), (tV2, 1.1, 0, -170)))
# V2 · "Mas a vó fica sozinha com ele." · a vó sozinha, a chamada encerrada, a coisa no espelho
tW = corte(34)
plano(tV2, tW, "casa", [espelho(corredor_no_espelho(figura=fig_mao(), vo_costas=True)),
                        gente("vo", -120, 620, 2.2, 0.3, expr=[{"t": 0, "e": "triste"}], poses=[{"t": 0, "pose": "encolher"}], olhar=[{"t": 0, "x": -0.4, "y": 0.6}]),
                        ret(0, 0, 1300, 2100, "tinta", raio=0, traco=False, opacidade=0.0, opacidadeMov=fade(tV2, tW, 0.0, 0.45)),
                        txt(tV2 + 0.15, "chamada encerrada", 0, -760, 50, "papel", som="nenhum")],
      camera=cam((tV2, 1.1, 0, -120), (tW, 1.2, 60, -160, "suave")))
# W · "Se você ficar, guia a vó." · 2 FICA
tX = r3(palavra(34, "mas") - 0.1)
t_gu = palavra(34, "guia")
plano(tW, tX, "casa", [espelho(corredor_no_espelho(figura=fig_mao(), vo_costas=True)),
                       vo_call([{"t": 0, "e": "medo"}], vistaMov=[{"t": t_gu, "v": 0}, {"t": t_gu + 0.3, "v": -0.6}], reflexo=lente_depois()),
                       ent(pre("seta", -400, 150, 0.8, cor="destaque", giro=180), t_gu, "pop", "pop"),
                       txt(palavra(34, "ficar"), "2 FICA", -60, -740, 96, "destaque", ef="carimbo", som="carimbo")],
      hud=ui(tW, tX, prev=PREV_TRAS), camera=cam((tW, 1.0, 0, 0), (tX, 1.06, 0, -20)))
# X · "Mas a porta fica aberta, do lado da Nina." · a TV atrás da Nina: uma mão pálida na borda
tY = corte(35)
t_ab = palavra(34, "aberta")
mao_tv = pre("mao", 300, -60, 1.5, cor="osso", giro=-15, opacidade=0.0, opacidadeMov=fade(t_ab, t_ab + 0.7, 0.0, 0.8))
plano(tX, tY, "parede", [ret(180, -170, 700, 70, "madeira", raio=12), tv(180, -430, 640, 420, sala_vazia, esc=0.4, cy=150, sobre=[mao_tv]),
                         gente("nina", -200, 330, 2.6, 0.25, expr=[{"t": 0, "e": "muito_feliz"}], poses=[{"t": 0, "pose": "acenar"}]),
                         anel(t_ab + 0.3, 180 + 300 * 0.4, -430 + (-60 - 150) * 0.4, 85, cor="quente")],
      camera=cam((tX, 1.0, 0, 0), (t_ab, 1.1, 120, -250, "suave"), (tY, 1.3, 40, -250, "suave")), respirar=False)
som(t_ab, "zum", 0.8)
# Y · "Você desliga ou fica? Um ou dois." · o polegar sobre o botão
tZ = corte(36)
polegar = pre("mao", 120, 980, 1.1, cor="pele3", fechada=True, giro=-25, mov=[{"t": tY, "x": 160, "y": 1000}, {"t": tY + 0.8, "x": 90, "y": 760, "curva": "sai"},
                                                                               {"t": palavra(35, "um"), "x": 70, "y": 740}, {"t": tZ, "x": 60, "y": 730}])
plano(tY, tZ, "casa", [espelho(corredor_no_espelho(figura=fig_mao(), vo_costas=True)),
                       vo_call([{"t": 0, "e": "medo"}], reflexo=lente_depois())],
      hud=ui(tY, tZ, prev=PREV_TRAS) + [botao_desligar(0, 560, 1.0, pulsar=0.05, pulsarVel=2), polegar] + voto(palavra(35, "um"), palavra(35, "dois")),
      camera=cam((tY, 1.0, 0, 0), (tZ, 1.04, 0, 0)))
# Z · "O resultado abre o episódio dois, às seis da tarde. Segue pra ver quem você salvou." · laço: volta ao quadro zero
t_fim = r3(DUR - 0.45)
ep2 = [ret(0, -585, 520, 96, "ui", raio=48, opacidade=0.85, traco=False), txt(None, "EP. 2 · 18h", 0, -585, 58, "destaque", contorno=False, sombra=False)]
for o in ep2: ent(o, palavra(36, "episódio"), "pop", "nenhum"); sumir(o, t_fim - 0.3, 0.3)
ep2[0]["som"] = "pop"
plano(tZ, DUR, "casa", [vo_perto([{"t": 0, "e": "feliz"}], lente_tres())],
      hud=ui(tZ, DUR, base=BASE_GANCHO - int(DUR - tZ) - 1) + [sumir(o, t_fim - 0.3, 0.3) for o in voto(tZ - 5, tZ - 5, som="nenhum")] + ep2,
      camera=cam((tZ, 1.1, 0, -40), (palavra(37, "segue"), 1.06, 0, -20), (t_fim, 1.0, 0, 0, "sai")), respirar=False)

ep = {"nome": "Repara no Fundo · EP. 1 · A Chamada", "formato": "9:16", "fps": 30, "duracao": DUR, "biblia": "biblia.json",
      "personagens": {"vo": "vo.json", "nina": "nina.json", "voce": "voce.json"},
      "falas": "falas.json", "visemas": "visemas.json", "cenas": CENAS, "planos": planos, "sons": sons}
json.dump(ep, open('episodio.json', 'w'), ensure_ascii=False, indent=1)
print(len(planos), "planos:", [(round(p['inicio'], 2), round(p['fim'], 2)) for p in planos], DUR)
