#!/usr/bin/env python3
# R1 · decupagem do "Se você engolir um chiclete" em episodio.json (gerado a partir dos tempos da voz)
import json, sys

F = json.load(open('falas.json'))['falas']
def fala(i): return F[i]['t'], F[i]['fim']
def palavra(i, txt):
    for p in F[i]['palavras']:
        if p['texto'].lower().strip(',.?!:…').startswith(txt): return p['t']
    raise KeyError(txt)
DUR = round(json.load(open('falas.json'))['duracao'] + 0.35, 2)

def duda(**k):
    d = {"tipo": "personagem", "quem": "duda", "x": 0, "y": 600, "escala": 2.7, "vista": 0.15}
    d.update(k); return d
def txt(t, texto, x, y, tam=120, cor="papel", ef="pop", ate=None, **k):
    d = {"tipo": "texto", "texto": texto, "x": x, "y": y, "tamanho": tam, "cor": cor, "entrada": {"t": t, "efeito": ef}}
    if ate: d["ate"] = ate; d["saida"] = {"efeito": "encolher", "dur": 0.2}
    d.update(k); return d
def pre(nome, t, x, y, esc=1, ef="pop", ate=None, **k):
    d = {"tipo": "prefab", "nome": nome, "x": x, "y": y, "escala": esc}
    if t is not None: d["entrada"] = {"t": t, "efeito": ef}
    if ate: d["ate"] = ate; d["saida"] = {"efeito": "encolher", "dur": 0.2}
    d.update(k); return d
def goma(x, y, esc, olhos=True, **k):  # o chiclete com carinha (personagem-objeto)
    itens = [{"tipo": "prefab", "nome": "chiclete"}]
    if olhos:
        itens += [{"tipo": "circ", "x": -18, "y": -2, "r": 7, "cor": "tinta", "traco": False}, {"tipo": "circ", "x": 18, "y": -2, "r": 7, "cor": "tinta", "traco": False}]
    d = {"tipo": "grupo", "x": x, "y": y, "escala": esc, "itens": itens}; d.update(k); return d

cenas = {
    "quarto": {"fundo": "fundo", "camadas": [
        {"prof": 0.35, "itens": [pre("janela", None, -300, -430, 1.3), pre("planta", None, 360, 300, 1.4)]},
        {"prof": 1, "itens": [{"tipo": "ret", "x": 0, "y": 900, "l": 3000, "a": 600, "cor": "madeira", "traco": False}]},
    ]},
    "rua": {"fundo": "ceu", "camadas": [
        {"prof": 0.3, "itens": [pre("nuvem", None, -280, -620, 1.4, flutuar=12), pre("nuvem", None, 320, -480, 1.1, flutuar=10, fase=2), pre("sol", None, 330, -760, 1.1)]},
        {"prof": 1, "itens": [{"tipo": "ret", "x": 0, "y": 680, "l": 3000, "a": 700, "cor": "folha", "traco": False}]},
    ]},
    "dentro": {"fundo": "interior", "camadas": [
        {"prof": 0.4, "itens": [{"tipo": "circ", "x": x, "y": y, "r": r, "cor": "interior.luz", "traco": False, "flutuar": 14, "fase": i} for i, (x, y, r) in enumerate([(-380, -700, 60), (360, -520, 40), (-300, 620, 50), (390, 700, 70), (0, -820, 30)])]},
    ]},
    "parede": {"fundo": "parede", "camadas": [
        {"prof": 0.5, "itens": [{"tipo": "elipse", "x": x, "y": y, "rx": 90, "ry": 50, "cor": "parede.sombra", "traco": False} for x, y in [(-360, -600), (300, -300), (-200, 500), (380, 760), (0, 0)]]},
    ]},
}

planos = []
# P1 · gancho: já mastigando no 1º quadro; glup em "engolir"; "7 anos" em "sete"
t_eng = palavra(0, 'engolir'); t_sete = palavra(0, 'sete'); t_barr = palavra(0, 'barriga')
p1_fim = F[1]['t'] - 0.08
# v3: abre colado na boca (corpo no 1º quadro, como 17 de 18 explicadores virais) e a câmera recua no "sete anos"
planos.append({"inicio": 0, "fim": p1_fim, "cena": "quarto", "respirar": False,
               "camera": [{"t": 0, "zoom": 2.6, "y": -20}, {"t": t_eng + 0.3, "zoom": 2.45, "y": -30}, {"t": t_sete - 0.1, "zoom": 1.1, "y": -40, "curva": "suave"}, {"t": p1_fim, "zoom": 1.16, "y": -10}], "camadas": [{"prof": 1, "itens": [
    duda(mastigar=[[0.6, t_eng - 0.1]], expr=[{"t": 0, "e": "feliz"}, {"t": t_eng + 0.25, "e": "surpreso"}, {"t": t_barr, "e": "medo"}],
         poses=[{"t": 0, "pose": "de_pe"}, {"t": t_eng + 0.25, "pose": "mao_na_barriga", "som": "glup"}], sustos=[t_eng + 0.25], olhar=[{"t": 0, "x": 0}, {"t": t_barr, "x": 0, "y": 4}]),
    pre("chiclete", None, 0, -40, 1, ate=t_eng + 0.18, mov=[{"t": 0, "escala": 0.45, "y": -55}, {"t": t_eng - 0.05, "escala": 1.5, "y": -5, "curva": "sai"}, {"t": t_eng + 0.15, "escala": 0.05, "y": -55, "curva": "entra"}], som="nenhum"),
    goma(0, -40, 0.45, olhos=False, de=t_eng + 0.2, ate=t_eng + 0.8, mov=[{"t": t_eng + 0.2, "y": -40}, {"t": t_eng + 0.8, "y": 160, "curva": "entra"}], som="nenhum"),
    pre("calendario", t_sete + 0.05, 290, -520, 1.35, texto="7 ANOS", tamanho=50, giro=8),
    pre("raios", t_eng + 0.12, 0, -40, 0.9, n=10, r0=110, r1=170, cor="tinta", ate=t_eng + 0.6, som="nenhum"),
    pre("interrogacao", t_barr, -340, -560, 1.0, cor="apoio1"),
]}]})
# P2 · "Todo mundo já ouviu isso": três pessoas repetindo o mito
t0, t1 = F[1]['t'] - 0.08, F[2]['t'] - 0.12
pessoas = []
for k, (q, x, pose) in enumerate([("bia", -330, "maos_na_cintura"), ("teo", 0, "apontar_cima"), ("lia", 330, "encolher")]):
    tk = t0 + 0.12 + k * 0.3
    pessoas.append({"tipo": "personagem", "quem": q, "x": x, "y": 330, "escala": 1.55, "vista": [0.4, 0, -0.4][k], "fala": [[F[1]["t"], F[1]["fim"]]], "expr": [{"t": 0, "e": "convencido"}], "poses": [{"t": tk, "pose": pose}]})
    pessoas.append(pre("balao", tk, x + 40, -590 - (k % 2) * 110, 0.78, ef="pop", texto="7 anos!", tamanho=64, l=320, a=150))
planos.append({"inicio": t0, "fim": t1, "cena": "rua", "camera": [{"t": t0, "zoom": 1.0}, {"t": t1, "zoom": 1.06}], "camadas": [{"prof": 1, "itens": pessoas}]})
# P3 · "Mas vem comigo, aqui pra dentro": volta na Duda, chama e a câmera entra pela barriga
t0, t1 = t1, F[3]['t'] - 0.1
t_vem = palavra(2, 'vem'); t_den = palavra(2, 'dentro')
planos.append({"inicio": t0, "fim": t1, "cena": "quarto", "respirar": False,
               "camera": [{"t": t0, "zoom": 1.08, "y": -40}, {"t": t_den - 0.3, "zoom": 1.15, "y": 0}, {"t": t1, "zoom": 3.6, "y": 140, "curva": "entra"}],
               "camadas": [{"prof": 1, "itens": [duda(expr=[{"t": 0, "e": "convencido"}], poses=[{"t": t_vem, "pose": "acenar"}, {"t": t_den - 0.2, "pose": "mao_na_barriga"}], vistaMov=[{"t": t0, "v": 0.15}, {"t": t_vem, "v": 0.35}])]}]})
# P4 · estômago: rótulo, músculo, aperta, mistura, ácido
t0 = t1; t1 = F[5]['t'] - 0.1
t_est = palavra(3, 'estômago'); t_mus = palavra(3, 'músculo'); t_ape = palavra(4, 'aperta'); t_mis = palavra(4, 'mistura'); t_aci = palavra(4, 'ácido')
gx, gy = 70, 20
planos.append({"inicio": t0, "fim": t1, "cena": "dentro", "entrada": {"tipo": "mergulho", "cor": "interior", "dur": 0.5, "x": 0.5, "y": 0.5},
               "camera": [{"t": t0, "zoom": 1.0}, {"t": t1, "zoom": 1.08}], "camadas": [{"prof": 1, "itens": [
    pre("estomago", None, -40, -110, 2.6, mov=[{"t": t_ape - 0.05, "escala": 2.6}, {"t": t_ape + 0.15, "escala": 2.35, "curva": "sai"}, {"t": t_ape + 0.45, "escala": 2.6, "curva": "mola"}, {"t": t_mis + 0.1, "escala": 2.5}, {"t": t_mis + 0.4, "escala": 2.6, "curva": "mola"}]),
    goma(gx, gy, 1.15, mov=[{"t": t_mis, "x": gx, "y": gy}, {"t": t_mis + 0.25, "x": gx - 120, "y": gy - 80, "curva": "sai"}, {"t": t_mis + 0.5, "x": gx + 110, "y": gy + 40}, {"t": t_mis + 0.75, "x": gx, "y": gy}], de=t0),
    txt(t_est, "ESTÔMAGO", 0, -640, 124, cor="papel"),
    pre("seta", t_mus, -330, 180, 0.8, giro=-30), txt(t_mus + 0.05, "MÚSCULO", -280, 330, 84, cor="apoio1"),
] + [pre("gota", t_aci + k * 0.12, gx - 150 + k * 150, gy - 170, 0.85, ef="cair", cor="apoio1", ate=t1 - 0.05, som=("queda" if k == 0 else "nenhum")) for k in range(3)]}]})
# P5 · close no chiclete: não derrete, não gruda
t0 = t1; t1 = F[7]['t'] - 0.1
t_der = palavra(5, 'derrete'); t_gru = palavra(6, 'gruda'); t_so = palavra(6, 'só')
planos.append({"inicio": t0, "fim": t1, "cena": "parede", "camera": [{"t": t0, "zoom": 1.0}, {"t": t1, "zoom": 1.1}], "camadas": [{"prof": 1, "itens": [
    goma(0, -80, 3.2, mov=[{"t": t_so, "x": 0, "giro": 0}, {"t": t_gru - 0.1, "x": -40, "giro": -6}, {"t": t_gru + 0.5, "x": 60, "giro": 10, "curva": "sai"}]),
] + [pre("gota", t0 + 0.25 + k * 0.35, -220 + k * 220, -300, 0.9, ef="cair", cor="apoio1", ate=t0 + 0.75 + k * 0.35, som=("queda" if k == 0 else "nenhum")) for k in range(3)] + [
    txt(t_der, "NÃO DERRETE", 0, -560, 130, cor="apoio1", ef="carimbo", ate=t_so - 0.05),
    txt(t_gru, "NÃO GRUDA", 0, -560, 130, cor="apoio2", ef="carimbo"),
]}]})
# P6 · "Então o estômago faz o que faz com tudo: empurra."
t0 = t1; t1 = F[8]['t'] - 0.1
t_ent = palavra(7, 'então'); t_tud = palavra(7, 'tudo'); t_emp = palavra(7, 'empurra')
planos.append({"inicio": t0, "fim": t1, "cena": "dentro", "camera": [{"t": t0, "zoom": 1.05}, {"t": t1, "zoom": 1.0}], "tremores": [[t_emp, 0.4, 24]], "camadas": [{"prof": 1, "itens": [
    pre("estomago", None, -40, -110, 2.6, mov=[{"t": t_emp - 0.1, "escala": 2.6}, {"t": t_emp + 0.1, "escala": 2.2, "curva": "sai"}, {"t": t_emp + 0.6, "escala": 2.6, "curva": "mola"}]),
    goma(gx, gy, 1.15, mov=[{"t": t_emp, "x": gx, "y": gy, "escala": 1.15}, {"t": t_emp + 0.45, "x": 520, "y": 760, "escala": 0.6, "curva": "entra"}], som="nenhum"),
    pre("seta", t_tud, 330, 40, 0.9, giro=50),
    txt(t_emp, "EMPURRA!", 0, -640, 140, cor="apoio1", ef="carimbo"),
]}]})
H_extra = [{"t": t_emp + 0.05, "som": "zum"}]
# P7 · intestino: o caminho inteiro e "2 dias"
t0 = t1; t1 = F[9]['t'] - 0.45
t_int = palavra(8, 'intestino'); t_doi = palavra(8, 'dois'); t_sai = palavra(8, 'sai')
cantos = [(-200, -150), (200, -150), (200, -50), (-200, -50), (-200, 50), (200, 50), (200, 150), (-120, 150)]
dist = [0, 400, 500, 900, 1000, 1400, 1500, 1820]
ta, tb = t0 + 0.35, t_sai - 0.1
mov = [{"t": ta + (tb - ta) * d / 1820, "x": x, "y": y, "curva": "linear"} for (x, y), d in zip(cantos, dist)]
mov.append({"t": tb + 0.35, "x": -380, "y": 150, "curva": "sai"})
GX, GY, GE = 0, -180, 1.6
segue = [{"t": k["t"], "x": GX + GE * k["x"], "y": GY + GE * k["y"], "zoom": 1.9, "curva": "linear"} for k in mov[:-1]]
cam = [{"t": t0, "x": GX + GE * cantos[0][0], "y": GY + GE * cantos[0][1], "zoom": 1.9}] + segue + [{"t": t_doi - 0.05, "x": 0, "y": 60, "zoom": 1.0, "curva": "suave"}]
planos.append({"inicio": t0, "fim": t1, "cena": "dentro", "entrada": {"tipo": "chicote", "dur": 0.35, "direcao": 1}, "respirar": False, "camera": cam, "camadas": [
    {"prof": 1, "itens": [
        {"tipo": "grupo", "x": GX, "y": GY, "escala": GE, "itens": [
            {"tipo": "prefab", "nome": "tubo", "comprimento": 1820, "largura": 70, "progressoMov": [{"t": ta, "v": 0, "curva": "linear"}, {"t": tb, "v": 1, "curva": "linear"}]},
            goma(0, 0, 0.32, mov=mov, som="nenhum"),
        ]},
        pre("calendario", t_doi, 0, 560, 1.5, texto="2 DIAS", tamanho=56, corTopo="apoio2", som="ding"),
    ]},
    {"hud": True, "itens": [txt(t_int, "INTESTINO", 0, -650, 124, cor="papel")]},
]})
H_extra += [{"t": t_sai, "som": "plim"}]
# P8 · "Sete anos? Nem uma semana." de volta na Duda, aliviada; o 7 anos riscado
t0 = t1; t1 = F[10]['t'] - 0.1
t_7 = palavra(9, 'sete'); t_nem = palavra(9, 'nem')
planos.append({"inicio": t0, "fim": t1, "cena": "quarto", "entrada": {"tipo": "iris", "cor": "tinta", "dur": 0.45}, "camera": [{"t": t0, "zoom": 1.08, "y": -40}, {"t": t1, "zoom": 1.14, "y": -20}], "camadas": [{"prof": 1, "itens": [
    duda(expr=[{"t": 0, "e": "pensativo"}, {"t": t_nem, "e": "muito_feliz"}], poses=[{"t": t0, "pose": "pensar"}, {"t": t_nem, "pose": "comemorar"}], pulos=[t_nem + 0.1]),
    pre("calendario", None, 290, -520, 1.35, texto="7 ANOS", tamanho=50, giro=8),
    {"tipo": "linha", "pontos": [[180, -630], [400, -410]], "largura": 22, "cor": "destaque", "comprimento": 320, "entrada": {"t": t_7 + 0.15, "efeito": "desenhar", "dur": 0.25}},
    {"tipo": "linha", "pontos": [[400, -630], [180, -410]], "largura": 22, "cor": "destaque", "comprimento": 320, "entrada": {"t": t_7 + 0.4, "efeito": "desenhar", "dur": 0.25}, "som": "risco"},
    pre("calendario", t_nem, -330, -380, 1.35, texto="2 DIAS", tamanho=56, corTopo="apoio2", giro=-8, som="acerto"),
]}]})
# P9 · gancho de saída: "se você engolir dez de uma vez..." (mesmo enquadramento do 1º plano)
t0 = t1; t1 = DUR
t_dez = palavra(10, 'dez'); t_vez = palavra(10, 'vez')
ring = [(-400, -500), (-150, -700), (150, -700), (400, -500), (-460, -170), (460, -170), (-430, 180), (430, 180), (-260, 520), (260, 520)]
planos.append({"inicio": t0, "fim": t1, "cena": "quarto", "camera": [{"t": t0, "zoom": 1.08, "y": -40}, {"t": t1, "zoom": 1.2, "y": -20}], "camadas": [{"prof": 1, "itens": [
    duda(expr=[{"t": 0, "e": "feliz"}, {"t": t_dez + 0.1, "e": "surpreso"}, {"t": t_vez, "e": "medo"}], poses=[{"t": t0, "pose": "de_pe"}, {"t": t_dez + 0.1, "pose": "susto"}], sustos=[t_vez], tremer=[[t_vez + 0.3, t1]]),
] + [goma(x, y, 0.55, entrada={"t": t_dez + 0.05 + k * 0.09, "efeito": "pop"}, som=("pop2" if k % 2 == 0 else "nenhum"), girar=20 * (1 if k % 2 else -1)) for k, (x, y) in enumerate(ring)]}]})

ep = {"nome": "R1 · Se você engolir um chiclete", "formato": "9:16", "fps": 30, "duracao": DUR, "biblia": "biblia.json",
      "personagens": {"duda": "duda.json", "bia": "bia.json", "teo": "teo.json", "lia": "lia.json"},
      "falas": "falas.json", "visemas": "visemas.json", "cenas": cenas, "planos": planos, "sons": H_extra}
json.dump(ep, open('episodio.json', 'w'), ensure_ascii=False, indent=1)
print('planos', [(round(p['inicio'], 2), round(p['fim'], 2), p['cena']) for p in planos], 'dur', DUR)
