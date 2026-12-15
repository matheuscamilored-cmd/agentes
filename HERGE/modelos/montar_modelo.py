#!/usr/bin/env python3
"""HERGÉ v1.0 · montar_modelo.py — o episódio modelo (3 planos, ~10 s) que roda de ponta a ponta.

Copie a pasta modelos/ para a pasta do episódio e rode, nesta ordem (passo a passo em kit/LEIA-ME.md):
  cp biblia_modelo.json biblia.json; cp personagem_modelo.json nina.json; cp roteiro_modelo.txt roteiro.txt
  python3 ../kit/voz.py guia roteiro.txt                   -> voz_guia.wav, falas.json, visemas.json
  python3 montar_modelo.py                                 -> episodio.json
  node ../kit/filmar.mjs folha episodio.json               -> folha de quadros (olhe antes de filmar)

O que este modelo mostra (seção 8 do prompt): o assunto em imagem no quadro 0 e algo mexendo antes de 0,5 s;
o rosto entre 25% e 40% da altura e o objeto entre 45% e 52%, com a faixa da legenda (52% a 70%) livre;
o rótulo que nomeia (não repete a frase); a entrada presa à palavra falada; algo vivo em todo plano; a saída
que sai inteira do quadro; e o laço: o último plano é o mesmo quadro do primeiro (mesma função).
Coordenadas: centro (0, 0), y cresce para baixo; a tela 9:16 vai de -540 a 540 (x) e de -960 a 960 (y).
Faixas em y: rosto de -480 a -192; objeto de -96 a 38; legenda de 38 a 384; plataforma abaixo de 384.
"""
import json

FJ = json.load(open('falas.json'))
F = FJ['falas']


def palavra(i, inicio):
    """Tempo da 1ª palavra da fala i que começa com `inicio` (sem pontuação, sem maiúscula)."""
    for p in F[i]['palavras']:
        if p['texto'].lower().strip(',.?!:…').startswith(inicio):
            return p['t']
    raise KeyError(inicio)


DUR = round(F[-1]['fim'] + 0.6, 2)  # o último plano segura o quadro do começo por ~0,6 s (laço)

grade = [{"tipo": "linha", "pontos": [[-700, y], [700, y]], "largura": 4, "cor": "grade", "traco": False} for y in range(-1000, 1001, 80)] + \
        [{"tipo": "linha", "pontos": [[x, -1100], [x, 1100]], "largura": 4, "cor": "grade", "traco": False} for x in range(-680, 681, 80)]
cenas = {
    # fundo claro com textura; o chão na faixa de baixo (só cenário: é a área dos botões da plataforma)
    "mesa": {"fundo": "fundo", "camadas": [
        {"prof": 0.4, "itens": grade},
    ]},
}

MESA_Y = 40   # tampo da mesa no topo da faixa da legenda: a legenda passa sobre a frente da mesa (cenário simples)
PECA_Y = MESA_Y  # o prefab camadas cresce para cima a partir da base: a peça (288 de altura) fica com o centro perto de 45%
PECA_MEIO = PECA_Y - 144
mesa = [{"tipo": "ret", "x": 0, "y": MESA_Y + 560, "l": 1500, "a": 1120, "cor": "madeira", "raio": 0},
        {"tipo": "ret", "x": 0, "y": MESA_Y + 12, "l": 1500, "a": 24, "cor": "madeira.luz", "raio": 0}]


def peca(**k):
    """A peça impressa: prefab camadas com perfil de vaso, 3 zonas de cor e contorno (silhueta forte)."""
    d = {"tipo": "prefab", "nome": "camadas", "x": 170, "y": PECA_Y, "escala": 1.0, "n": 24, "passo": 12, "largura": 170,
         "perfil": [0.7, 0.85, 0.95, 1.0, 0.95, 0.85, 0.7, 0.6, 0.55, 0.55, 0.6, 0.7],
         "cores": [("destaque" if i % 2 else "destaque.luz") for i in range(24)], "flutuar": 6}
    d.update(k)
    return d


def nina(**k):
    """A protagonista à esquerda, rosto na faixa de 25% a 40%; boca só dentro das falas dela (aqui ela não fala)."""
    d = {"tipo": "personagem", "quem": "nina", "x": -200, "y": 230, "escala": 2.0, "vista": 0.35,
         "olhar": [{"t": 0, "x": 0.9, "y": 0.3}]}
    d.update(k)
    return d


def quadro_inicial(t0, t1, cam=None, extra=None, expr=None):
    """O plano 1 e o último saem desta função: é isso que faz o vídeo recomeçar sem emenda."""
    camera = cam or [{"t": t0, "zoom": 1.0, "x": 0, "y": 0}, {"t": t1, "zoom": 1.06, "x": 0, "y": -10}]
    return {"inicio": t0, "fim": t1, "cena": "mesa", "camera": camera, "camadas": [{"prof": 1, "itens": [
        nina(expr=expr or [{"t": 0, "e": "pensativo"}], poses=[{"t": 0, "pose": "pensar"}]),
    ] + mesa + [peca()] + (extra or [])}]}


planos = []
# P1 · gancho: a peça e a Nina já no quadro 0; a câmera aproxima devagar e a peça flutua (algo vivo antes de 0,5 s).
# Plano de 3,5 s pede batidas no meio (o conferir.py reprovou a 1ª versão deste modelo: 3,5 s sem nada novo):
# a seta aponta a peça em "peça" e a Nina se surpreende com um brilho em "listras".
t1 = F[1]['t'] - 0.1
t_peca, t_listras = palavra(0, 'peça'), palavra(0, 'listras')
# batida grande = mudança em mais de 3% da tela: o "soco" de câmera na peça em "listras" conta; seta e brilho sozinhos, não
# (toda chave repete x e y: a chave sem x segura o valor da próxima e o quadro 0 sairia deslocado, o que quebra o laço)
soco = [{"t": 0, "zoom": 1.0, "x": 0, "y": 0}, {"t": t_listras - 0.05, "zoom": 1.05, "x": 0, "y": -8},
        {"t": t_listras + 0.2, "zoom": 1.45, "x": 120, "y": PECA_Y + 15, "curva": "sai"}, {"t": t1, "zoom": 1.5, "x": 120, "y": PECA_Y + 15}]
planos.append(quadro_inicial(0, t1, cam=soco, expr=[{"t": 0, "e": "pensativo"}, {"t": t_listras, "e": "surpreso"}], extra=[
    {"tipo": "prefab", "nome": "seta", "x": 170, "y": PECA_MEIO - 250, "escala": 0.45, "giro": 90, "cor": "apoio1", "flutuar": 8,
     "entrada": {"t": t_peca, "efeito": "cair"}, "saida": {"t": t_listras - 0.05, "dur": 0.2, "efeito": "sumir"}},
    {"tipo": "prefab", "nome": "brilho", "x": 230, "y": PECA_MEIO - 60, "escala": 0.5, "cor": "apoio2", "girar": 60,
     "entrada": {"t": t_listras, "efeito": "pop"}, "som": "plim"},
]))

# P2 · "Parece defeito, mas cada listra é uma camada.": close na peça; as fatias se afastam em "listra" e o
# rótulo (o número, não a frase) carimba em "camada". A câmera fica abaixo do centro da peça para a base não
# entrar na faixa da legenda.
t0, t1 = t1, F[2]['t'] - 0.1
t_listra, t_cam = palavra(1, 'listra'), palavra(1, 'camada')
CAM2 = PECA_Y + 15
planos.append({"inicio": t0, "fim": t1, "cena": "mesa", "camera": [{"t": t0, "zoom": 1.45, "x": 170, "y": CAM2}, {"t": t1, "zoom": 1.55, "x": 170, "y": CAM2}],
               "camadas": [{"prof": 1, "itens": mesa + [
                   peca(abrirMov=[{"t": t_listra - 0.1, "v": 0}, {"t": t_listra + 0.4, "v": 4, "curva": "sai"}]),
                   # rótulo ao lado da peça (ela cresce para cima quando as fatias abrem), dentro da margem de 6%
                   {"tipo": "texto", "texto": "0,2 mm", "x": 380, "y": PECA_MEIO - 120, "tamanho": 54, "cor": "papel", "entrada": {"t": t_cam, "efeito": "carimbo"}},
               ]}]})

# P3 · "Então o bico desenhou uma por uma.": a peça sendo impressa de baixo para cima; o bico (seta) sobe junto
t0 = t1
t_lembra = palavra(2, 'lembra')
t1 = t_lembra - 0.05
planos.append({"inicio": t0, "fim": t1, "cena": "mesa", "entrada": {"tipo": "chicote", "dur": 0.3},
               "camera": [{"t": t0, "zoom": 1.3, "x": 120, "y": PECA_Y + 20}, {"t": palavra(2, 'uma') - 0.05, "zoom": 1.33, "x": 120, "y": PECA_Y + 20},
                          {"t": palavra(2, 'uma') + 0.2, "zoom": 1.7, "x": 120, "y": PECA_Y - 60, "curva": "sai"}, {"t": t1, "zoom": 1.75, "x": 120, "y": PECA_Y - 60}],
               "camadas": [{"prof": 1, "itens": mesa + [
                   peca(x=120, alturaMov=[{"t": t0, "v": 0.05}, {"t": t1 - 0.3, "v": 1}], flutuar=0),
                   # o bico (seta para baixo) acompanha o topo do que já foi impresso: base - altura x 288
                   {"tipo": "prefab", "nome": "seta", "x": 120, "y": PECA_Y - 70, "escala": 0.45, "giro": 90, "cor": "apoio1",
                    "mov": [{"t": t0, "y": PECA_Y - 0.05 * 288 - 70}, {"t": t1 - 0.3, "y": PECA_Y - 288 - 70}]},
                   {"tipo": "texto", "texto": "1 por 1", "x": 120, "y": PECA_MEIO - 290, "tamanho": 76, "cor": "papel", "entrada": {"t": t0 + 0.3, "efeito": "pop"},
                    "saida": {"t": t1 - 0.35, "dur": 0.25, "efeito": "subir"}},
                   # batida no meio do plano: o brilho de acerto quando a peça fica pronta
                   {"tipo": "prefab", "nome": "brilho", "x": 210, "y": PECA_Y - 250, "escala": 0.45, "cor": "apoio2", "girar": 60,
                    "entrada": {"t": t1 - 0.3, "efeito": "pop"}, "som": "acerto"},
                   {"tipo": "prefab", "nome": "estrela", "x": -60, "y": PECA_Y - 120, "escala": 0.35, "cor": "apoio2",
                    "entrada": {"t": palavra(2, 'desenhou') + 0.1, "efeito": "pop"}, "saida": {"t": palavra(2, 'por') + 0.3, "dur": 0.2, "efeito": "encolher"}},
               ]}]})

# P4 · laço: "lembra:" volta ao quadro do começo, com a mesma função (e a fala recomeça o vídeo)
planos.append(quadro_inicial(t1, DUR, cam=[{"t": t1, "zoom": 1.0, "x": 0, "y": 0}, {"t": DUR, "zoom": 1.0, "x": 0, "y": 0}]))
planos[-1]["entrada"] = {"tipo": "corte"}

ep = {"nome": "Episódio modelo do HERGÉ", "formato": "9:16", "fps": 30, "duracao": DUR, "biblia": "biblia.json",
      "personagens": {"nina": "nina.json"}, "falas": "falas.json", "visemas": "visemas.json",
      "cenas": cenas, "planos": planos, "sons": []}
json.dump(ep, open('episodio.json', 'w'), ensure_ascii=False, indent=1)
print([(round(p['inicio'], 2), round(p['fim'], 2)) for p in planos], DUR)
