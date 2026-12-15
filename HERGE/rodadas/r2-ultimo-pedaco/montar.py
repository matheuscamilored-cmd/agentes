#!/usr/bin/env python3
# R2 · "O último pedaço" · mini-história com diálogo, campo/contracampo e laço perfeito
import json

FJ = json.load(open('falas.json'))
F = FJ['falas']
def palavra(i, txt):
    for p in F[i]['palavras']:
        if p['texto'].lower().strip(',.?!:…').startswith(txt): return p['t']
    raise KeyError(txt)
def falas_de(quem):
    return [[f['t'], f['fim']] for f in F if f.get('quem') == quem]

FIM_VOZ = F[-1]['fim']
DUR = round(FIM_VOZ + 1.6, 2)   # depois de "Vinte minutos depois..." fica o quadro que emenda no começo

# rostos: Duda à esquerda, Bia à direita, atrás do balcão (pernas escondidas)
DX, BX, PY, ESC = -300, 300, 260, 1.9
def duda(**k):
    d = {"tipo": "personagem", "quem": "duda", "x": DX, "y": PY, "escala": ESC, "vista": 0.45, "fala": falas_de('duda')}
    d.update(k); return d
def bia(**k):
    d = {"tipo": "personagem", "quem": "bia", "x": BX, "y": PY, "escala": ESC, "vista": -0.45, "fala": falas_de('bia')}
    d.update(k); return d
def fatia(x, y, esc, giro=0, **k):
    d = {"tipo": "prefab", "nome": "pizza", "x": x, "y": y, "escala": esc, "giro": giro, "corRecheio": "apoio2"}
    d.update(k); return d

BALCAO_Y = 120
cenas = {
    "cozinha": {"fundo": "fundo", "camadas": [
        {"prof": 0.3, "itens": [
            {"tipo": "poli", "pontos": [[-90, -960], [90, -960], [420, 0], [-420, 0]], "cor": "parede2", "traco": False},  # cone da luz (chapado)
            {"tipo": "ret", "x": 0, "y": -900, "l": 14, "a": 200, "cor": "tinta", "traco": False},
            {"tipo": "poli", "pontos": [[-90, -800], [90, -800], [130, -720], [-130, -720]], "cor": "destaque"},          # luminária
            {"tipo": "prefab", "nome": "janela", "x": -380, "y": -560, "escala": 0.9, "cor": "noite"},
        ]},
    ]},
}
balcao = [{"tipo": "poli", "pontos": [[-260, BALCAO_Y - 20], [260, BALCAO_Y - 20], [300, BALCAO_Y - 230], [-220, BALCAO_Y - 230]], "cor": "papelao"},   # tampa da caixa aberta
          {"tipo": "ret", "x": 0, "y": BALCAO_Y - 30, "l": 540, "a": 40, "cor": "papelao", "raio": 6},
          {"tipo": "ret", "x": 0, "y": BALCAO_Y + 520, "l": 1300, "a": 1040, "cor": "madeira", "raio": 0},
          {"tipo": "ret", "x": 0, "y": BALCAO_Y, "l": 1300, "a": 40, "cor": "madeira.luz", "raio": 0},
          {"tipo": "elipse", "x": 0, "y": BALCAO_Y - 18, "rx": 170, "ry": 26, "cor": "papel"}]
OLHAR_FATIA_D = [{"t": 0, "x": 0.8, "y": 0.6}]
OLHAR_FATIA_B = [{"t": 0, "x": -0.8, "y": 0.6}]
FATIA0 = fatia(0, BALCAO_Y - 110, 1.0)

def quadro_inicial(t0, t1, extra_cam=None):
    """O plano 1 e o último são o mesmo quadro: é isso que faz o vídeo recomeçar sem emenda."""
    cam = extra_cam or [{"t": t0, "zoom": 1.12, "y": 40}, {"t": t1, "zoom": 1.22, "y": 40}]
    return {"inicio": t0, "fim": t1, "cena": "cozinha", "camera": cam, "camadas": [{"prof": 1, "itens": [
        duda(expr=[{"t": 0, "e": "pensativo"}], olhar=OLHAR_FATIA_D),
        bia(expr=[{"t": 0, "e": "pensativo"}], olhar=OLHAR_FATIA_B),
    ] + balcao + [FATIA0]}]}

planos = []
# P1 · gancho: os dois encarando a última fatia; câmera aperta devagar (duelo)
t1 = F[1]['t'] - 0.12
p = quadro_inicial(0, t1)
p["camadas"][0]["itens"][0]["olhar"] = [{"t": 0, "x": 0.8, "y": 0.6}, {"t": palavra(0, 'vocês'), "x": 1, "y": 0.1}]   # cruzam o olhar
p["camadas"][0]["itens"][1]["olhar"] = [{"t": 0, "x": -0.8, "y": 0.6}, {"t": palavra(0, 'vocês') + 0.15, "x": -1, "y": 0.1}]
p["camadas"][0]["itens"][0]["cabecaMov"] = [{"t": 0, "giro": 0}, {"t": palavra(0, 'dois'), "giro": 4}]
p["camadas"][0]["itens"][1]["cabecaMov"] = [{"t": 0, "giro": 0}, {"t": palavra(0, 'dois'), "giro": -4}]
planos.append(p)
# P2 · campo: Duda (close) "Eu vi primeiro!"
t0, t1 = t1, F[2]['t'] - 0.12
FACE_D = (DX, -330); FACE_B = (BX, -330)
def close(face, t0, t1, z=2.1, lado=1):
    return [{"t": t0, "x": face[0] + 60 * lado, "y": face[1] + 150, "zoom": z}, {"t": t1, "x": face[0] + 50 * lado, "y": face[1] + 140, "zoom": z * 1.05}]
planos.append({"inicio": t0, "fim": t1, "cena": "cozinha", "respirar": False, "camera": close(FACE_D, t0, t1, lado=1), "camadas": [{"prof": 1, "itens": [
    duda(expr=[{"t": 0, "e": "bravo"}], poses=[{"t": t0 + 0.05, "pose": "apontar"}], olhar=[{"t": 0, "x": 1, "y": 0.2}]),
    bia(expr=[{"t": 0, "e": "pensativo"}], olhar=OLHAR_FATIA_B)] + balcao + [FATIA0]}]})
# P3 · contracampo: Bia (close) "Mas eu paguei."
t0, t1 = t1, F[3]['t'] - 0.12
planos.append({"inicio": t0, "fim": t1, "cena": "cozinha", "respirar": False, "camera": close(FACE_B, t0, t1, lado=-1), "camadas": [{"prof": 1, "itens": [
    duda(expr=[{"t": 0, "e": "bravo"}], olhar=OLHAR_FATIA_D),
    bia(expr=[{"t": 0, "e": "convencido"}], poses=[{"t": t0 + 0.05, "pose": "maos_na_cintura"}], olhar=[{"t": 0, "x": -1, "y": 0.2}])] + balcao + [FATIA0]}]})
# P4 · "Então vocês dividem no meio." · risco na fatia, as metades se afastam: uma maior
t0, t1 = t1, F[4]['t'] - 0.12
t_mei = palavra(3, 'meio')
corte = t_mei - 0.15
def metades(t_sep, a=0.62, b=0.82):
    return [fatia(0, BALCAO_Y - 110, 1.0, ate=t_sep),
            {"tipo": "linha", "pontos": [[0, BALCAO_Y - 200], [0, BALCAO_Y - 20]], "largura": 10, "cor": "papel", "comprimento": 180, "entrada": {"t": t_sep - 0.25, "efeito": "desenhar", "dur": 0.2}, "ate": t_sep},
            fatia(-90, BALCAO_Y - 95, a, de=t_sep, mov=[{"t": t_sep, "x": -20}, {"t": t_sep + 0.3, "x": -110, "curva": "sai"}], giro=-8, som="nenhum"),
            fatia(90, BALCAO_Y - 110, b, de=t_sep, mov=[{"t": t_sep, "x": 20}, {"t": t_sep + 0.3, "x": 120, "curva": "sai"}], giro=8, entrada={"t": t_sep, "efeito": "pop"}, som="pop")]
planos.append({"inicio": t0, "fim": t1, "cena": "cozinha", "camera": [{"t": t0, "zoom": 1.5, "y": 50}, {"t": t1, "zoom": 1.6, "y": 50}], "camadas": [{"prof": 1, "itens": [
    duda(expr=[{"t": 0, "e": "pensativo"}], olhar=OLHAR_FATIA_D, poses=[{"t": t0, "pose": "segurar"}]),
    bia(expr=[{"t": 0, "e": "pensativo"}], olhar=OLHAR_FATIA_B)] + balcao + metades(corte)}]})
# P5 · campo: Duda "O seu ficou maior!" (aponta a metade da Bia, treme de raiva)
t0, t1 = t1, F[5]['t'] - 0.12
planos.append({"inicio": t0, "fim": t1, "cena": "cozinha", "respirar": False, "camera": close(FACE_D, t0, t1, z=2.3, lado=1), "tremores": [[palavra(4, 'maior'), 0.3, 10]], "camadas": [{"prof": 1, "itens": [
    duda(expr=[{"t": 0, "e": "bravo"}], poses=[{"t": t0 + 0.05, "pose": "apontar"}], olhar=[{"t": 0, "x": 1, "y": 0.5}], tremer=[[palavra(4, 'maior'), t1]]),
    bia(expr=[{"t": 0, "e": "envergonhado"}], olhar=OLHAR_FATIA_B)] + balcao + [
    fatia(-110, BALCAO_Y - 95, 0.62, giro=-8), fatia(120, BALCAO_Y - 110, 0.82, giro=8)]}]})
# P6 · "Então dividem de novo." "E de novo." "Até sobrar uma migalha." · plano de cima do balcão, a pizza encolhendo
t0, t1 = t1, F[8]['t'] - 0.25
t_nov1 = palavra(5, 'novo'); t_nov2 = palavra(6, 'novo'); t_mig = palavra(7, 'migalha')
itens = []
# 4 pedaços (de novo)
quatro = [(-150, 0.45, -10), (-55, 0.4, 6), (55, 0.5, -4), (150, 0.42, 12)]
oito = [(-210, 0.24), (-150, 0.2), (-90, 0.26), (-30, 0.22), (30, 0.25), (90, 0.2), (150, 0.27), (210, 0.21)]
itens += [fatia(-110, BALCAO_Y - 95, 0.62, giro=-8, ate=t_nov1 - 0.05), fatia(120, BALCAO_Y - 110, 0.82, giro=8, ate=t_nov1 - 0.05)]
itens += [fatia(x, BALCAO_Y - 70, e, giro=g, de=t_nov1 - 0.05, ate=t_nov2 - 0.05, entrada={"t": t_nov1 - 0.05, "efeito": "pop"}, som=("pop" if k == 0 else "nenhum")) for k, (x, e, g) in enumerate(quatro)]
itens += [fatia(x, BALCAO_Y - 45, e, giro=(k % 3 - 1) * 10, de=t_nov2 - 0.05, ate=t_mig - 0.1, entrada={"t": t_nov2 - 0.05, "efeito": "pop"}, som=("pop2" if k % 4 == 0 else "nenhum")) for k, (x, e) in enumerate(oito)]
itens += [{"tipo": "circ", "x": 0, "y": BALCAO_Y - 24, "r": 9, "cor": "queijo", "entrada": {"t": t_mig - 0.1, "efeito": "pop"}, "som": "plim"},
          {"tipo": "prefab", "nome": "brilho", "x": 16, "y": BALCAO_Y - 40, "escala": 0.12, "cor": "papel", "entrada": {"t": t_mig + 0.2, "efeito": "pop"}, "som": "nenhum", "girar": 40}]
riscos = [{"t": t_nov1 - 0.25, "som": "risco"}, {"t": t_nov2 - 0.25, "som": "risco"}]
planos.append({"inicio": t0, "fim": t1, "cena": "cozinha", "respirar": False,
               "camera": [{"t": t0, "zoom": 1.55, "y": 50}, {"t": t_mig - 0.3, "zoom": 1.7, "y": 60}, {"t": t_mig + 0.15, "zoom": 4.5, "y": BALCAO_Y - 60, "curva": "sai"}, {"t": t1, "zoom": 4.7, "y": BALCAO_Y - 60}],
               "camadas": [{"prof": 1, "itens": [
    duda(expr=[{"t": 0, "e": "bravo"}, {"t": t_nov2, "e": "surpreso"}], olhar=OLHAR_FATIA_D, poses=[{"t": t0, "pose": "segurar"}], cabecaMov=[{"t": t_nov2, "giro": 0}, {"t": t_mig, "giro": 10}]),
    bia(expr=[{"t": 0, "e": "bravo"}, {"t": t_nov2, "e": "surpreso"}], olhar=OLHAR_FATIA_B, poses=[{"t": t0, "pose": "segurar"}], cabecaMov=[{"t": t_nov2, "giro": 0}, {"t": t_mig, "giro": -10}])] + balcao + itens}]})
# P7 · Bia "Pede outra?" · os dois, plano médio, ela dá de ombros; Duda topa
t0, t1 = t1, F[9]['t'] - 0.1
planos.append({"inicio": t0, "fim": t1, "cena": "cozinha", "camera": [{"t": t0, "zoom": 1.3, "y": -20}, {"t": t1, "zoom": 1.35, "y": -20}], "camadas": [{"prof": 1, "itens": [
    duda(expr=[{"t": 0, "e": "triste"}, {"t": F[8]['fim'] + 0.05, "e": "muito_feliz"}], olhar=[{"t": 0, "x": 1, "y": 0.1}], poses=[{"t": F[8]['fim'] + 0.05, "pose": "maos_na_cintura"}], pulos=[F[8]['fim'] + 0.1]),
    bia(expr=[{"t": 0, "e": "feliz"}], olhar=[{"t": 0, "x": -1, "y": 0.1}], poses=[{"t": t0, "pose": "encolher"}])] + balcao + [
    {"tipo": "circ", "x": 0, "y": BALCAO_Y - 24, "r": 9, "cor": "queijo"}]}]})
# P8 · cartela "Vinte minutos depois..." (íris), depois o mesmo quadro do começo, com caixa aberta ao fundo
t0, t1 = t1, F[9]['fim'] + 0.35
planos.append({"inicio": t0, "fim": t1, "cena": "cozinha", "entrada": {"tipo": "iris", "cor": "tinta", "dur": 0.4}, "respirar": False, "camera": [{"t": t0, "zoom": 1.0}],
               "camadas": [{"hud": True, "itens": [{"tipo": "ret", "x": 0, "y": 0, "l": 1200, "a": 2000, "cor": "noite", "traco": False, "raio": 0},
                                                   {"tipo": "prefab", "nome": "relogio", "x": 0, "y": -330, "escala": 1.6, "horas": 9, "minutos": 0, "entrada": {"t": t0 + 0.2, "efeito": "pop"}, "som": "tique", "pulsar": 0.03, "pulsarVel": 2}]}]})
t0 = t1
caixa = [{"tipo": "ret", "x": 0, "y": BALCAO_Y - 300, "l": 560, "a": 40, "cor": "papel", "giro": -12}]
p = quadro_inicial(t0, DUR, extra_cam=[{"t": t0, "zoom": 1.12, "y": 40}, {"t": DUR, "zoom": 1.12, "y": 40}])
p["entrada"] = {"tipo": "iris", "cor": "tinta", "dur": 0.4}
planos.append(p)

ep = {"nome": "R2 · O último pedaço", "formato": "9:16", "fps": 30, "duracao": DUR, "biblia": "biblia.json",
      "personagens": {"duda": "duda.json", "bia": "bia.json"}, "falas": "falas.json", "visemas": "visemas.json",
      "cenas": cenas, "planos": planos, "sons": riscos}
json.dump(ep, open('episodio.json', 'w'), ensure_ascii=False, indent=1)
print([(round(p['inicio'], 2), round(p['fim'], 2)) for p in planos], DUR)
