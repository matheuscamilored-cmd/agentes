#!/usr/bin/env python3
# R3 · piloto do canal "Camada por Camada" · ep. 1 "Como a impressora 3D faz um brinquedo"
import json

FJ = json.load(open('falas.json')); F = FJ['falas']
def palavra(i, txt):
    for p in F[i]['palavras']:
        if p['texto'].lower().strip(',.?!:…').startswith(txt): return p['t']
    raise KeyError(txt)
DUR = round(F[-1]['fim'] + 0.55, 2)

PERFIL = [0.95, 1.0, 0.9, 0.55, 0.55, 0.55, 0.55, 0.55, 0.55, 0.55, 0.52, 0.46, 0.36, 0.22, 0.08]
CORES = [("apoio1" if i < 7 else "quente" if i >= 31 else "destaque") + ("" if i % 2 else ".luz") for i in range(40)]  # aletas, corpo, ponta
def foguete(x, y, esc, janela_ate=None, **k):
    d = {"tipo": "prefab", "nome": "camadas", "x": x, "y": y, "escala": esc, "n": 40, "passo": 12, "largura": 220, "perfil": PERFIL, "cores": CORES}
    d.update(k)
    if k.get("abrir") or k.get("abrirMov") or k.get("alturaMov"):
        return d
    jan = {"tipo": "circ", "x": 0, "y": -300, "r": 30, "cor": "azul.luz"}
    if janela_ate: jan["ate"] = janela_ate
    g = {"tipo": "grupo", "x": x, "y": y, "escala": esc, "itens": [dict(d, x=0, y=0, escala=1), jan]}
    for chave in ("mov", "entrada", "som", "de", "ate"):
        if chave in d: g[chave] = d[chave]; g["itens"][0].pop(chave, None)
    return g
def txt(t, texto, x, y, tam=110, cor="papel", ef="pop", **k):
    d = {"tipo": "texto", "texto": texto, "x": x, "y": y, "tamanho": tam, "cor": cor, "entrada": {"t": t, "efeito": ef}}
    d.update(k); return d
def fio(x, y, esc, **k):  # mascote Fio: carretel com olhos no anel; o furo do meio é a boca (sempre "Ó")
    d = {"tipo": "grupo", "x": x, "y": y, "escala": esc, "itens": [
        {"tipo": "prefab", "nome": "carretel", "cor": "destaque", "corLado": "tinta.luz"},
        {"tipo": "circ", "x": 0, "y": 0, "r": 24, "cor": "tinta", "traco": False},
        {"tipo": "elipse", "x": -26, "y": -40, "rx": 15, "ry": 19, "cor": "papel"}, {"tipo": "elipse", "x": 26, "y": -40, "rx": 15, "ry": 19, "cor": "papel"},
        {"tipo": "circ", "x": -22, "y": -37, "r": 8, "cor": "tinta", "traco": False}, {"tipo": "circ", "x": 30, "y": -37, "r": 8, "cor": "tinta", "traco": False}]}
    d.update(k); return d

grade = [{"tipo": "linha", "pontos": [[-700, y], [700, y]], "largura": 4, "cor": "grade", "traco": False} for y in range(-1000, 1001, 80)] + \
        [{"tipo": "linha", "pontos": [[x, -1100], [x, 1100]], "largura": 4, "cor": "grade", "traco": False} for x in range(-680, 681, 80)]
cenas = {
    "oficina": {"fundo": "fundo", "camadas": [{"prof": 0.4, "itens": grade}]},
    "tela": {"fundo": "noite", "camadas": []},
    "bancada": {"fundo": "fundo", "camadas": [{"prof": 0.4, "itens": grade}, {"prof": 1, "itens": [{"tipo": "ret", "x": 0, "y": 900, "l": 3000, "a": 700, "cor": "cinza", "traco": False}]}]},
}
ROCKET_Y = 0
ESC_F = 1.45
def mao(t_keys, **k):  # mão segurando pelo lado, punho girado, manga saindo para baixo e à direita
    d = {"tipo": "grupo", "x": 150, "y": ROCKET_Y - 170, "giro": -35, "mov": t_keys, "itens": [{"tipo": "prefab", "nome": "mao", "fechada": True, "manga": "azul", "escala": 1.25}]}
    d.update(k); return d
def mao_com_foguete(t0, abrir=None, solido=True, mov_mao=None):
    itens = [foguete(0, ROCKET_Y, 1.25, abrirMov=abrir) if abrir else foguete(0, ROCKET_Y, 1.25),
             {"tipo": "prefab", "nome": "mao", "x": 0, "y": ROCKET_Y + 40, "escala": 1.15, "fechada": True, "manga": "azul", "mov": mov_mao or [{"t": t0, "y": ROCKET_Y + 40}]}]
    return itens

planos = []
# P1 · gancho: a mão sobe com o foguete; riscos de corte atravessam; as fatias se afastam em "mil camadas"
t_fat = palavra(0, 'fatiar'); t_mil = palavra(0, 'mil'); t1 = F[1]['t'] - 0.12
cortes = [{"tipo": "linha", "pontos": [[-260, ROCKET_Y - 80 - k * 120], [260, ROCKET_Y - 80 - k * 120]], "largura": 8, "cor": "papel", "comprimento": 520,
           "entrada": {"t": t_fat + 0.05 + k * 0.07, "efeito": "desenhar", "dur": 0.18}, "ate": t_mil, "som": ("risco" if k == 0 else "nenhum")} for k in range(5)]
planos.append({"inicio": 0, "fim": t1, "cena": "oficina", "camera": [{"t": 0, "zoom": 1.0, "y": -150}, {"t": t1, "zoom": 1.06, "y": -170}], "camadas": [{"prof": 1, "itens":
    [foguete(0, ROCKET_Y, ESC_F, mov=[{"t": 0, "y": ROCKET_Y + 260}, {"t": 0.45, "y": ROCKET_Y, "curva": "sai"}], ate=t_mil),
     foguete(0, ROCKET_Y, ESC_F, de=t_mil, abrirMov=[{"t": t_mil, "v": 0}, {"t": t_mil + 0.6, "v": 6, "curva": "mola"}], mov=[{"t": t_mil, "y": ROCKET_Y}, {"t": t_mil + 0.6, "y": ROCKET_Y + 120, "curva": "mola"}]),
     mao([{"t": 0, "y": ROCKET_Y - 170 + 260}, {"t": 0.45, "y": ROCKET_Y - 170, "curva": "sai"}, {"t": t_mil, "y": ROCKET_Y - 170}, {"t": t_mil + 0.45, "y": ROCKET_Y + 1400, "curva": "entra"}])]
    + cortes + [txt(t_mil + 0.1, "1000", 300, -700, 130, cor="apoio2", ef="carimbo")]}]})
# P2 · "Parece mágica, mas é plástico derretido." · brilhos; no "mas", corta para o bico pingando
t0 = t1; t_mas = palavra(1, 'mas'); t1 = F[2]['t'] - 0.12
planos.append({"inicio": t0, "fim": t_mas - 0.05, "cena": "oficina", "camera": [{"t": t0, "zoom": 1.08, "y": -10}], "camadas": [{"prof": 1, "itens":
    [foguete(0, ROCKET_Y + 120, ESC_F, abrir=6)] + [{"tipo": "prefab", "nome": "brilho", "x": x, "y": y, "escala": 0.9, "cor": "apoio2", "girar": 60, "entrada": {"t": t0 + 0.1 + k * 0.15, "efeito": "pop"}, "som": ("plim" if k == 0 else "nenhum")}
                                                 for k, (x, y) in enumerate([(-300, -500), (310, -380), (-280, 60), (300, 180)])]}]})
BICO = [{"tipo": "ret", "x": 0, "y": -420, "l": 260, "a": 240, "cor": "cinza", "raio": 30},
        {"tipo": "ret", "x": 0, "y": -250, "l": 120, "a": 120, "cor": "destaque", "raio": 14},
        {"tipo": "poli", "pontos": [[-50, -190], [50, -190], [0, -110]], "cor": "apoio2"}]
planos.append({"inicio": t_mas - 0.05, "fim": t1, "cena": "oficina", "camera": [{"t": t_mas, "zoom": 1.0, "y": -60}, {"t": t1, "zoom": 1.1, "y": -60}], "camadas": [{"prof": 1, "itens": BICO + [
    {"tipo": "prefab", "nome": "raios", "x": 0, "y": -250, "n": 8, "r0": 120, "r1": 175, "cor": "quente", "largura": 10, "pulsar": 0.06, "pulsarVel": 3, "entrada": {"t": t_mas, "efeito": "pop"}, "som": "nenhum"},
    {"tipo": "prefab", "nome": "gota", "x": 0, "y": -40, "escala": 0.9, "cor": "destaque", "entrada": {"t": palavra(1, 'derretido'), "efeito": "cair"}, "mov": [{"t": palavra(1, 'derretido') + 0.3, "y": -40}, {"t": t1, "y": 150}]},
    txt(palavra(1, 'plástico'), "PLÁSTICO", 0, -640, 120, cor="destaque")]}]})
# P3 · "Primeiro, o computador corta o desenho em camadas." · tela do fatiador com a linha varrendo
t0 = t1; t1 = F[3]['t'] - 0.12
t_cor = palavra(2, 'corta'); t_cam = palavra(2, 'camadas')
varre = [{"t": t_cor, "y": -560}, {"t": t_cam + 0.5, "y": 120, "curva": "linear"}]
linhas = [{"tipo": "linha", "pontos": [[-200, 100 - k * 60], [200, 100 - k * 60]], "largura": 5, "cor": "apoio1", "traco": False, "comprimento": 400,
           "entrada": {"t": t_cor + (t_cam + 0.5 - t_cor) * (1 - (k * 60 + 20) / 680), "efeito": "desenhar", "dur": 0.15}, "som": "nenhum"} for k in range(11)]
planos.append({"inicio": t0, "fim": t1, "cena": "tela", "camera": [{"t": t0, "zoom": 1.0, "y": -150}, {"t": t1, "zoom": 1.06, "y": -150}], "camadas": [{"prof": 1, "itens": [
    {"tipo": "ret", "x": 0, "y": -200, "l": 860, "a": 860, "cor": "tinta.luz", "raio": 40},
    {"tipo": "ret", "x": 0, "y": -200, "l": 780, "a": 780, "cor": "azul.sombra", "raio": 20, "traco": False},
    {"tipo": "poli", "pontos": [[-120, 100], [120, 100], [70, -40], [70, -330], [0, -480], [-70, -330], [-70, -40]], "cor": "azul.luz", "entrada": {"t": t0 + 0.05, "efeito": "pop"}, "flutuar": 14, "flutuarVel": 0.7},
    {"tipo": "ret", "x": 300, "y": 120, "l": 16, "a": 44, "cor": "apoio2", "raio": 4, "traco": False, "pulsar": 0.5, "pulsarVel": 2},
    ] + linhas + [{"tipo": "linha", "pontos": [[-380, 0], [380, 0]], "largura": 10, "cor": "apoio2", "traco": False, "mov": varre, "de": t_cor, "ate": t_cam + 0.55}]}, {"hud": True, "itens": [txt(t0 + 0.2, "FATIADOR", 0, -760, 110, cor="apoio1")]}]})
# P4 · "Cada uma tem a espessura de duas folhas de papel." · comparação lado a lado, com zoom
t0 = t1; t1 = F[4]['t'] - 0.12
t_duas = palavra(3, 'duas'); t_pap = palavra(3, 'papel')
planos.append({"inicio": t0, "fim": t1, "cena": "oficina", "camera": [{"t": t0, "zoom": 1.55, "y": -260}, {"t": t1, "zoom": 1.7, "y": -260}], "camadas": [{"prof": 1, "itens": [
    {"tipo": "ret", "x": -175, "y": -200, "l": 230, "a": 60, "cor": "destaque", "raio": 12, "entrada": {"t": t0 + 0.05, "efeito": "deslizar-direita"}, "flutuar": 10, "flutuarVel": 0.9},
    txt(t_duas - 0.1, "=", 0, -200, 150, cor="tinta", sombra=False, contorno=False),
    {"tipo": "ret", "x": 175, "y": -230, "l": 230, "a": 30, "cor": "papel", "raio": 4, "entrada": {"t": t_duas, "efeito": "cair"}, "flutuar": 8, "flutuarVel": 0.9, "fase": 1.5},
    {"tipo": "ret", "x": 183, "y": -170, "l": 230, "a": 30, "cor": "papel", "raio": 4, "entrada": {"t": t_duas + 0.2, "efeito": "cair"}, "som": "nenhum", "flutuar": 8, "flutuarVel": 0.9, "fase": 1.5},
    txt(t_pap + 0.1, "0,2 mm", 0, -460, 110, cor="apoio2", ef="carimbo")]}]})
# P5 · "Então o fio de plástico entra no bico, a duzentos graus." · o mascote Fio entrega o fio
t0 = t1; t1 = F[5]['t'] - 0.12
t_fio = palavra(4, 'fio'); t_bic = palavra(4, 'bico'); t_200 = palavra(4, 'duzentos')
IMP = (170, -170)
planos.append({"inicio": t0, "fim": t1, "cena": "bancada", "camera": [{"t": t0, "zoom": 1.3, "y": -260}, {"t": t1, "zoom": 1.36, "y": -260}], "camadas": [{"prof": 1, "itens": [
    {"tipo": "prefab", "nome": "impressora", "x": IMP[0], "y": IMP[1], "escala": 1.5, "cor": "apoio1", "corBico": "destaque", "bicoY": -60},
    {"tipo": "linha", "pontos": [[-190, -420], [-190, -620], [IMP[0], -620], [IMP[0], -320]], "largura": 10, "cor": "destaque", "comprimento": 1200, "entrada": {"t": t_fio + 0.1, "efeito": "desenhar", "dur": 0.8}, "som": "deslizar"},
    fio(-190, -330, 1.15, entrada={"t": t0 + 0.05, "efeito": "pop"}, mov=[{"t": t_fio, "giro": 0}, {"t": t_fio + 1.2, "giro": 360, "curva": "linear"}], som="pop"),
    {"tipo": "prefab", "nome": "raios", "x": IMP[0], "y": IMP[1] - 90, "n": 8, "r0": 70, "r1": 120, "cor": "quente", "largura": 9, "pulsar": 0.08, "pulsarVel": 3, "entrada": {"t": t_200, "efeito": "pop"}, "som": "nenhum"},
    txt(t_200, "200 °C", 140, -720, 110, cor="quente", ef="carimbo")]},
    {"hud": True, "itens": [txt(t_fio - 0.1, "Fio", -250, 40, 80, cor="destaque")]}]})
# P6 e P7 · "Derrete, e o bico desenha a primeira camada." / "Sobe um tiquinho e desenha a próxima."
t0 = t1; t_mid = F[6]['t'] - 0.12; t1 = F[7]['t'] - 0.12
t_des1 = palavra(5, 'desenha'); t_sob = palavra(6, 'sobe'); t_des2 = palavra(6, 'desenha')
MESA_Y = 230
bico = [{"t": t0, "x": 40, "y": MESA_Y - 260}, {"t": t_des1 - 0.1, "x": -150, "y": MESA_Y - 60, "curva": "suave"}, {"t": t_des1 + 1.0, "x": 150, "y": MESA_Y - 60, "curva": "linear"},
        {"t": t_sob, "x": 150, "y": MESA_Y - 60}, {"t": t_sob + 0.3, "x": 150, "y": MESA_Y - 110, "curva": "sai"}, {"t": t_des2, "x": 150, "y": MESA_Y - 110}, {"t": t_des2 + 1.0, "x": -150, "y": MESA_Y - 110, "curva": "linear"}]
planos.append({"inicio": t0, "fim": t1, "cena": "bancada", "respirar": False, "camera": [{"t": t0, "zoom": 1.9, "y": MESA_Y - 120}, {"t": t1, "zoom": 2.0, "y": MESA_Y - 130}], "camadas": [{"prof": 1, "itens": [
    {"tipo": "ret", "x": 0, "y": MESA_Y + 25, "l": 420, "a": 30, "cor": "tinta.luz", "raio": 6},
    {"tipo": "linha", "pontos": [[-150, MESA_Y], [150, MESA_Y]], "largura": 40, "cor": "destaque", "comprimento": 300, "entrada": {"t": t_des1, "efeito": "desenhar", "dur": 1.0}, "som": "risco"},
    {"tipo": "linha", "pontos": [[150, MESA_Y - 45], [-150, MESA_Y - 45]], "largura": 40, "cor": "destaque.luz", "comprimento": 300, "entrada": {"t": t_des2, "efeito": "desenhar", "dur": 1.0}, "som": "risco"},
    {"tipo": "grupo", "x": 0, "y": 0, "mov": [{"t": k["t"], "x": k["x"], "y": k["y"] - MESA_Y + 60} for k in bico], "itens": [
        {"tipo": "ret", "x": 0, "y": MESA_Y - 150, "l": 120, "a": 120, "cor": "destaque", "raio": 14},
        {"tipo": "poli", "pontos": [[-30, MESA_Y - 90], [30, MESA_Y - 90], [0, MESA_Y - 40]], "cor": "apoio2"}]}]},
    {"hud": True, "itens": [txt(t_des1, "CAMADA 1", 0, -760, 110, cor="apoio2", ate=t_des2 - 0.1), txt(t_des2, "CAMADA 2", 0, -760, 110, cor="apoio2", ef="carimbo")]}]})
# P8 · "Mil camadas mais tarde..." · acelerado: o foguete cresce na impressora, o relógio gira
t0 = t1; t1 = F[8]['t'] - 0.12
cresce = [{"t": t0 + 0.1, "v": 0.05, "curva": "linear"}, {"t": t1 - 0.1, "v": 1, "curva": "linear"}]
planos.append({"inicio": t0, "fim": t1, "cena": "bancada", "respirar": False, "camera": [{"t": t0, "zoom": 1.15, "y": -150}, {"t": t1, "zoom": 1.25, "y": -170}], "camadas": [{"prof": 1, "itens": [
    {"tipo": "prefab", "nome": "impressora", "x": 0, "y": -150, "escala": 1.9, "cor": "apoio1", "corBico": "destaque",
     "bicoMov": [{"t": t0 + 0.1 + k * 0.12, "x": (-60 if k % 2 else 60), "y": 80 - 202 * (k * 0.12) / (t1 - t0), "curva": "linear"} for k in range(int((t1 - t0 - 0.2) / 0.12))]},
    foguete(0, -150 + 1.9 * 122, 1.9 * 0.42, alturaMov=cresce),
    {"tipo": "prefab", "nome": "relogio", "x": 330, "y": -650, "escala": 0.9, "horas": 3, "minutos": 0, "girar": 720, "entrada": {"t": t0 + 0.05, "efeito": "pop"}, "som": "nenhum"}]},
    {"hud": True, "itens": [txt(t0 + 0.05, "× 1000", -260, -660, 120, cor="apoio2", ef="carimbo")]}]})
SONS = [{"t": t0 + 0.1 + k * 0.25, "som": "tique", "vol": 0.6} for k in range(int((t1 - t0 - 0.2) / 0.25))]
# P9 · "o brinquedo está pronto." · revelação com brilho
t0 = t1; t1 = F[9]['t'] - 0.12
planos.append({"inicio": t0, "fim": t1, "cena": "oficina", "entrada": {"tipo": "chicote", "dur": 0.3}, "camera": [{"t": t0, "zoom": 1.0, "y": -150}, {"t": t1, "zoom": 1.08, "y": -150}], "camadas": [{"prof": 1, "itens": [
    foguete(0, ROCKET_Y, ESC_F, entrada={"t": t0 + 0.05, "efeito": "pop"}, som="acerto")] + [
    {"tipo": "prefab", "nome": "brilho", "x": x, "y": y, "escala": 0.8, "cor": "apoio2", "girar": 60, "entrada": {"t": t0 + 0.25 + k * 0.1, "efeito": "pop"}, "som": "nenhum"} for k, (x, y) in enumerate([(-280, -560), (300, -400), (-300, -150)])]}]})
# P10 · "Tudo porque alguém pensou:" · volta ao quadro do começo (mão segurando o foguete) → laço
t0 = t1
FIMM = DUR - 0.12
planos.append({"inicio": t0, "fim": DUR, "cena": "oficina", "camera": [{"t": t0, "zoom": 1.0, "y": -150}], "respirar": False, "camadas": [{"prof": 1, "itens": [
    {"tipo": "grupo", "x": 0, "y": 0, "mov": [{"t": t0, "giro": 0}, {"t": t0 + 0.5, "giro": -5}, {"t": t0 + 0.9, "giro": 4}, {"t": t0 + 1.3, "giro": 0}], "itens": [
        foguete(0, ROCKET_Y, ESC_F, mov=[{"t": t0, "y": ROCKET_Y}, {"t": FIMM - 0.4, "y": ROCKET_Y}, {"t": FIMM, "y": ROCKET_Y + 260, "curva": "entra"}]),
        mao([{"t": t0, "y": ROCKET_Y + 600}, {"t": t0 + 0.4, "y": ROCKET_Y - 170, "curva": "sai"}, {"t": FIMM - 0.4, "y": ROCKET_Y - 170}, {"t": FIMM, "y": ROCKET_Y - 170 + 260, "curva": "entra"}])]}]}]})

ep = {"nome": "R3 · Camada por Camada #1", "formato": "9:16", "fps": 30, "duracao": DUR, "biblia": "biblia.json", "personagens": {},
      "falas": "falas.json", "visemas": "visemas.json", "cenas": cenas, "planos": planos, "sons": SONS}
json.dump(ep, open('episodio.json', 'w'), ensure_ascii=False, indent=1)
print([(round(p['inicio'], 2), round(p['fim'], 2), p['cena']) for p in planos], DUR)
