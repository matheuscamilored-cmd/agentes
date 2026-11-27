#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GEPETO · conceitos.py · v1.0 (20/11/2026)

Três contas para o GEPETO não fazer de cabeça (regra 13.12 do DÉDALO). Python puro, sem bibliotecas de fora.

  sortear   caixa morfológica: junta, ao acaso mas repetível (com semente), um truque que só o 3D faz,
            um gesto da mão, um tema e um jeito de entregar (e, se pedir, uma restrição provocadora).
            Cada linha é uma PROVOCAÇÃO para a cabeça criar em cima, não uma ideia pronta (seção 9.2 do GEPETO).
  pontuar   a régua do 3D: dá a nota de 0 a 100 de um conceito pelos critérios da seção 11 do GEPETO,
            com as travas: peça chapada reprova; nenhum truque do 3D reprova; novidade sem busca de
            anterioridade não passa de "existe parecido"; sinal de risco manda à triagem do MURDOCK.
  mesa      quantas unidades cabem numa mesa da A1 ou da P1S (ou de uma mesa que você der), quantas mesas
            o pedido pede e se as cores cabem na impressora (A1 com AMS lite: até 4 por mesa; P1S sem AMS: 1,
            ou troca por altura com pausa).

Uso:
  python3 GEPETO/scripts/conceitos.py sortear --n 8 --semente 20261120 [--tipo brinde|brinquedo|objeto]
                                       [--restricao] [--dimensoes arq.json] [--evitar feitos.json] [--json]
  python3 GEPETO/scripts/conceitos.py pontuar GEPETO/exemplos/engrenagem_da_equipe.json [--json]
  python3 GEPETO/scripts/conceitos.py mesa --largura 60 --profundidade 40 --altura 25 --impressora A1
                                       --cores 3 [--pedido 200] [--min-mesa 180] [--impressoras 4] [--json]
  python3 GEPETO/scripts/conceitos.py --testar          (tem que terminar em "0 falhas")

O que o script NÃO diz: se a ideia encanta. A nota é ponto de partida para comparar conceitos entre si;
quem diz se a ideia é boa é o protótipo na mão de gente (seção 16 do GEPETO). Tempo de impressão, gramas,
folga e custo são do 3D MAKER; purga e cor por parte, da ARACNE; preço, do MIDAS.
"""

import argparse
import itertools
import json
import math
import random
import sys

VERSAO = "1.0 (20/11/2026)"


class ErroConceito(Exception):
    pass


# ----------------------------------------------------------------------------------------------
# Dimensões da caixa morfológica (seção 8 e 9.2 do GEPETO). Podem ser trocadas por --dimensoes arq.json.
# ----------------------------------------------------------------------------------------------

TRUQUES = [
    "articulação impressa pronta (sai da mesa mexendo)",
    "dobradiça impressa",
    "mola de plástico (clique, trava, botão que volta)",
    "encaixe sem cola (pressão, cauda de andorinha, baioneta)",
    "peça presa dentro de outra (não dá para montar de outro jeito)",
    "rosca e tampa",
    "engrenagem, came ou catraca (movimento)",
    "cor com função no AMS (a cor conta alguma coisa)",
    "troca de cor por altura (faixas; funciona na P1S com pausa)",
    "relevo e textura para o dedo",
    "luz atravessando (litofania, translúcido)",
    "sombra que desenha (a sombra projetada vira a imagem)",
    "vista que muda (mostra uma coisa de um lado e outra do outro)",
    "cada unidade diferente (nome, número, data de cada pessoa)",
    "forma orgânica de escultura",
    "vazado, trama ou colmeia",
    "módulo que encaixa no do outro (empilha, junta, completa)",
    "dobra e vira outra coisa (transforma)",
    "som (clique, chocalho com a peça presa dentro)",
    "compartimento escondido ou segredo",
    "quebra-cabeça de encaixe 3D",
    "equilíbrio ou pêndulo (fica em pé de um jeito surpreendente)",
]

GESTOS = [
    "girar", "apertar", "encaixar", "abrir", "empilhar", "rolar", "equilibrar", "revelar",
    "puxar", "dobrar", "balançar", "montar", "trocar de lugar", "esconder", "clicar", "virar ao contrário",
]

TEMAS = {
    "brinde": [
        "o produto que a empresa faz", "o setor da empresa", "um valor da empresa",
        "a data (fim de ano, aniversário da empresa, convenção)", "a cidade ou a sede da empresa",
        "o mascote próprio da empresa", "a ferramenta de trabalho de quem recebe",
        "a equipe como um todo (cada um é uma parte)", "o número que a empresa comemora",
    ],
    "brinquedo": [
        "bicho do Brasil", "criatura inventada", "veículo inventado", "natureza (semente, concha, folha)",
        "profissões", "espaço e planetas", "folclore brasileiro (como tradição, sem a versão de uma série)",
        "fundo do mar", "dinossauros e fósseis", "frutas do Brasil com cara",
    ],
    "objeto": [
        "mesa de trabalho", "casa e parede", "planta e vaso", "carro (longe do sol direto)", "pet",
        "estante e coleção", "cabo, fone e carregador", "chave e porta", "livro e leitura", "jardim",
    ],
}

ENTREGAS = [
    "peça única", "kit para montar (a pessoa termina o objeto)", "série para colecionar (escolha à vista, sem sorte para criança)",
    "peça que se encaixa na do colega", "a embalagem vira parte do objeto", "par: uma para dar, uma para ficar",
    "muda com o uso (revela algo aos poucos)", "cada pessoa recebe uma parte de um todo",
]

RESTRICOES = [
    "sem nenhuma cola nem montagem", "uma cor só", "cabe no bolso", "pesa menos de 10 g",
    "sem nenhuma letra escrita", "funciona de cabeça para baixo", "precisa de duas pessoas",
    "sai inteira em menos de 30 minutos de mesa", "a marca não aparece de frente",
    "faz barulho", "fica em pé sozinha num jeito impossível",
]


def dimensoes_padrao(tipo):
    if tipo not in TEMAS:
        raise ErroConceito(f"tipo '{tipo}' não existe: use brinde, brinquedo ou objeto")
    return {"truque": TRUQUES, "gesto": GESTOS, "tema": TEMAS[tipo], "entrega": ENTREGAS}


def sortear(n, semente, tipo="brinde", restricao=False, dimensoes=None, evitar=None):
    """Combinações sem repetir, repetíveis pela semente. `evitar` é uma lista de combinações já exploradas
    (cada uma um dicionário com as mesmas chaves) que não podem voltar."""
    dims = dict(dimensoes) if dimensoes else dimensoes_padrao(tipo)
    if restricao and "restricao" not in dims:
        dims["restricao"] = RESTRICOES
    chaves = list(dims.keys())
    for k in chaves:
        if not isinstance(dims[k], list) or not dims[k]:
            raise ErroConceito(f"a dimensão '{k}' precisa ser uma lista com pelo menos uma opção")
    feitas = set()
    for e in (evitar or []):
        try:
            feitas.add(tuple(e[k] for k in chaves))
        except (KeyError, TypeError):
            raise ErroConceito("cada item de --evitar precisa ter as chaves: " + ", ".join(chaves))
    total = 1
    for k in chaves:
        total *= len(dims[k])
    livres = total - len(feitas & set(itertools.product(*[dims[k] for k in chaves]))) if total <= 200000 else total - len(feitas)
    if n < 1:
        raise ErroConceito("--n precisa ser 1 ou mais")
    if n > livres:
        raise ErroConceito(f"pediu {n} combinações, mas só há {livres} ainda não exploradas: diminua --n ou acrescente opções")
    rnd = random.Random(semente)
    saida, vistas = [], set(feitas)
    tentativas = 0
    while len(saida) < n:
        tentativas += 1
        if tentativas > 200000:
            raise ErroConceito("não achei combinações novas suficientes; acrescente opções às dimensões")
        combo = tuple(rnd.choice(dims[k]) for k in chaves)
        if combo in vistas:
            continue
        vistas.add(combo)
        saida.append(dict(zip(chaves, combo)))
    return saida


# ----------------------------------------------------------------------------------------------
# Régua do 3D (seção 11 do GEPETO)
# ----------------------------------------------------------------------------------------------

CRITERIOS = [
    # chave, peso, o que é 0, 1, 2 e 3
    ("volume", 20, ["chapada (contorno 2D extrudado, placa com logo)", "relevo sobre placa",
                    "forma no espaço (cada lado mostra outra coisa)", "forma que só existe em 3D"]),
    ("truque", 20, ["nenhum truque do 3D", "1 truque", "2 truques que conversam", "3 ou mais truques que formam uma ideia só"]),
    ("interacao", 15, ["nada a fazer", "olhar", "mexer ou usar", "descobrir, transformar ou montar"]),
    ("novidade", 15, ["existe igual à venda", "existe parecido", "as partes existem, a junção não achei",
                      "não achei nada parecido"]),
    ("valor", 10, ["vai para a gaveta", "enfeite", "uso de vez em quando ou guarda por afeto", "uso todo dia ou coleção"]),
    ("marca", 10, ["sem marca nem personalização", "logo ou nome só colado por cima (placa, adesivo, etiqueta)", "marca ou série integrada à forma",
                   "a marca vira o mecanismo, o segredo, ou cada unidade é de uma pessoa"]),
    ("fabricacao", 10, ["não sai nas impressoras da casa", "sai com suporte, montagem ou acabamento pesado",
                        "sai com pouco acabamento", "sai pronta da mesa, sem suporte"]),
]

RISCOS = {
    "crianca": "parece brinquedo ou é para menos de 14 anos: Inmetro (Portaria 302/2021) e peça pequena",
    "alimento": "encosta em comida, bebida ou boca",
    "terceiro": "personagem, marca, time ou desenho reconhecível de outro dono",
    "eletrico": "LED, pilha, bateria ou USB",
    "peca_pequena": "peça que solta e cabe na boca de criança pequena",
    "ima": "ímã que pode soltar",
    "calor": "fica perto de calor (carro ao sol, fogão, luminária)",
    "dados_pessoais": "nome, foto ou data de cada pessoa (lista de funcionários é dado pessoal)",
    "sorte": "coleção ou entrega por sorte (caixa surpresa paga, cápsula)",
}

NOTA_FORTE, NOTA_BOA, NOTA_FRACA = 75, 55, 40


def pontuar(conceito):
    if not isinstance(conceito, dict):
        raise ErroConceito("o conceito precisa ser um objeto JSON")
    notas = conceito.get("notas")
    if not isinstance(notas, dict):
        raise ErroConceito("falta o objeto 'notas' com: " + ", ".join(c[0] for c in CRITERIOS))
    avisos, travas = [], []
    usadas = {}
    for chave, peso, _ in CRITERIOS:
        if chave not in notas:
            raise ErroConceito(f"falta a nota '{chave}' (0 a 3)")
        v = notas[chave]
        if not isinstance(v, int) or isinstance(v, bool) or v < 0 or v > 3:
            raise ErroConceito(f"a nota '{chave}' precisa ser um número inteiro de 0 a 3 (veio {v!r})")
        usadas[chave] = v
    truques = conceito.get("truques", [])
    if not isinstance(truques, list):
        raise ErroConceito("'truques' precisa ser uma lista")
    # A nota de truque não pode passar do número de truques escritos (cada truque com nome).
    teto_truque = min(3, len(truques))
    if usadas["truque"] > teto_truque:
        avisos.append(f"nota de truque baixada de {usadas['truque']} para {teto_truque}: só {len(truques)} truque(s) com nome em 'truques'")
        usadas["truque"] = teto_truque
    # Novidade sem busca de anterioridade não passa de "existe parecido" (1).
    busca = conceito.get("anterioridade", [])
    if not isinstance(busca, list):
        raise ErroConceito("'anterioridade' precisa ser uma lista de buscas ({onde, termos, data, achado})")
    busca_valida = [b for b in busca if isinstance(b, dict) and b.get("onde") and b.get("data")]
    if usadas["novidade"] > 1 and len(busca_valida) < 3:
        avisos.append(f"novidade baixada de {usadas['novidade']} para 1: a busca de anterioridade tem {len(busca_valida)} "
                      "lugar(es) com data; são pelo menos 3 (seção 10.3)")
        usadas["novidade"] = 1
    total = 0.0
    detalhe = []
    for chave, peso, escala in CRITERIOS:
        v = usadas[chave]
        pts = peso * v / 3
        total += pts
        detalhe.append({"criterio": chave, "nota": v, "peso": peso, "pontos": round(pts, 1), "leitura": escala[v]})
    total = round(total)
    if usadas["volume"] == 0:
        travas.append("REPROVADO: peça chapada (regra do Matheus: nada de coisa de duas dimensões sem graça)")
    if usadas["truque"] == 0:
        travas.append("REPROVADO: não usa nada que só o 3D faz")
    riscos = conceito.get("riscos", [])
    if not isinstance(riscos, list):
        raise ErroConceito("'riscos' precisa ser uma lista")
    desconhecidos = [r for r in riscos if r not in RISCOS]
    if desconhecidos:
        raise ErroConceito("risco desconhecido: " + ", ".join(map(str, desconhecidos)) + ". Use: " + ", ".join(RISCOS))
    triagem = [f"{r}: {RISCOS[r]}" for r in riscos]
    if travas:
        veredito = "reprovado"
    elif total >= NOTA_FORTE:
        veredito = "forte"
    elif total >= NOTA_BOA:
        veredito = "bom"
    elif total >= NOTA_FRACA:
        veredito = "fraco: volte à geração"
    else:
        veredito = "descartar"
    if triagem and not travas:
        veredito += " (parado na triagem do MURDOCK até a resposta)"
    return {"nome": conceito.get("nome", "(sem nome)"), "total": total, "veredito": veredito, "travas": travas,
            "avisos": avisos, "triagem": triagem, "detalhe": detalhe}


# ----------------------------------------------------------------------------------------------
# Mesa da impressora (seção 12 do GEPETO). Números das máquinas na base, parte C.
# ----------------------------------------------------------------------------------------------

IMPRESSORAS = {
    # x, y, z em mm (volume de impressão do fabricante); cores por mesa sem pausa
    "A1": {"x": 256, "y": 256, "z": 256, "cores": 4, "nome": "Bambu Lab A1 com AMS lite (fábrica do sócio)", "exclusao": None},
    # P1S: área de exclusão no canto da frente à esquerda, 0-18 x 0-28 mm, e a peça a 12 mm dela
    # (3D MAKER v1.21, lista de conferência da mesa montada)
    "P1S": {"x": 256, "y": 256, "z": 256, "cores": 1, "nome": "Bambu Lab P1S sem AMS (Matheus)", "exclusao": (18, 28, 12)},
}
MARGEM_PADRAO = 5      # mm em cada borda [CONFERIR no Bambu Studio]
VAO_PADRAO = 5         # mm entre peças [CONFERIR no Bambu Studio]
TORRE_PADRAO = 45      # mm de lado reservados no canto para a torre de limpeza quando há troca de cor [CONFERIR]


def _cabe(util_x, util_y, w, d, vao):
    nx = int((util_x + vao) // (w + vao)) if w <= util_x else 0
    ny = int((util_y + vao) // (d + vao)) if d <= util_y else 0
    return nx, ny


def _melhor_encosto(nx, ny, w, d, vao, util_x, util_y, torre, exclusao, margem):
    """A grade pode encostar em qualquer canto da área útil (a sobra fica do outro lado). Para cada um dos 4 encostos,
    tira as células que encostam na torre de limpeza (canto de trás à direita) e na área de exclusão da máquina
    (canto da frente à esquerda, já com o afastamento); devolve (tiradas pela torre, tiradas pela exclusão) do melhor."""
    if nx * ny == 0:
        return 0, 0
    sobra_x = util_x - (nx * w + (nx - 1) * vao)
    sobra_y = util_y - (ny * d + (ny - 1) * vao)
    tx0, ty0 = util_x - torre, util_y - torre
    ex = ey = None
    if exclusao:
        ex = exclusao[0] + exclusao[2] - margem
        ey = exclusao[1] + exclusao[2] - margem
    melhor = None
    for ox in (0, sobra_x):
        for oy in (0, sobra_y):
            na_torre = na_exclusao = 0
            for i in range(nx):
                for j in range(ny):
                    x0, y0 = ox + i * (w + vao), oy + j * (d + vao)
                    x1, y1 = x0 + w, y0 + d
                    if torre > 0 and x1 > tx0 and y1 > ty0:
                        na_torre += 1
                    elif ex is not None and x0 < ex and y0 < ey:
                        na_exclusao += 1
            if melhor is None or na_torre + na_exclusao < sum(melhor):
                melhor = (na_torre, na_exclusao)
    return melhor


def mesa(largura, profundidade, altura, impressora="A1", cores=1, pedido=None, min_mesa=None, impressoras=1,
         mesa_x=None, mesa_y=None, mesa_z=None, max_cores=None, margem=MARGEM_PADRAO, vao=VAO_PADRAO, torre=TORRE_PADRAO):
    for nome, v in (("largura", largura), ("profundidade", profundidade), ("altura", altura)):
        if not isinstance(v, (int, float)) or v <= 0:
            raise ErroConceito(f"--{nome} precisa ser um número maior que zero (em mm)")
    if not isinstance(cores, int) or cores < 1:
        raise ErroConceito("--cores precisa ser um número inteiro, 1 ou mais")
    if impressora not in IMPRESSORAS and impressora != "outra":
        raise ErroConceito(f"impressora '{impressora}' não conhecida: use A1, P1S ou outra (com --mesa-x, --mesa-y, --mesa-z e --max-cores)")
    base = dict(IMPRESSORAS.get(impressora, {"x": None, "y": None, "z": None, "cores": None, "nome": "outra"}))
    if mesa_x: base["x"] = mesa_x
    if mesa_y: base["y"] = mesa_y
    if mesa_z: base["z"] = mesa_z
    if max_cores: base["cores"] = max_cores
    if None in (base["x"], base["y"], base["z"], base["cores"]):
        raise ErroConceito("impressora 'outra' precisa de --mesa-x, --mesa-y, --mesa-z e --max-cores")
    util_x, util_y = base["x"] - 2 * margem, base["y"] - 2 * margem
    avisos = []
    troca = cores > 1
    reserva = torre if (troca and base["cores"] > 1) else 0
    exclusao = base.get("exclusao")
    melhor = None
    for (w, d, giro) in ((largura, profundidade, "como veio"), (profundidade, largura, "girada 90 graus")):
        nx, ny = _cabe(util_x, util_y, w, d, vao)
        bruto = nx * ny
        na_torre, na_exclusao = _melhor_encosto(nx, ny, w, d, vao, util_x, util_y, reserva, exclusao, margem)
        n = max(0, bruto - na_torre - na_exclusao)
        if melhor is None or n > melhor["por_mesa"]:
            melhor = {"por_mesa": n, "grade": f"{nx} x {ny}", "giro": giro, "tirado_pela_torre": na_torre,
                      "tirado_pela_exclusao": na_exclusao}
    cabe_altura = altura <= base["z"]
    if not cabe_altura:
        avisos.append(f"não cabe na altura: {altura} mm passa dos {base['z']} mm da máquina; corte em partes com encaixe (3D MAKER)")
        melhor["por_mesa"] = 0
    if exclusao:
        avisos.append(f"a {impressora} tem área de exclusão no canto da frente à esquerda ({exclusao[0]} x {exclusao[1]} mm) e a peça "
                      f"fica a {exclusao[2]} mm dela (3D MAKER v1.21); a grade já foge dela"
                      + (f", e mesmo assim perdeu {melhor['tirado_pela_exclusao']} lugar(es)" if melhor["tirado_pela_exclusao"] else ""))
    if melhor["por_mesa"] == 0 and cabe_altura:
        if melhor["tirado_pela_exclusao"] and not melhor["tirado_pela_torre"]:
            avisos.append("só não cabe por causa da área de exclusão da máquina: diminua a peça (3D MAKER)")
        elif melhor["tirado_pela_torre"]:
            avisos.append("só não cabe por causa da torre de limpeza da troca de cor: diminua a peça, use uma cor só "
                          "ou troque por altura com pausa (ARACNE e 3D MAKER)")
        else:
            avisos.append("não cabe na mesa nem girada: diminua a peça ou corte em partes com encaixe (3D MAKER)")
    if cores > base["cores"]:
        if base["cores"] == 1:
            avisos.append(f"{cores} cores numa máquina sem AMS: só se as cores mudarem por altura (faixas), com pausa para trocar "
                          "o filamento; senão, mande para a A1 com AMS (ARACNE) ou pinte uma cor por peça e encaixe")
        else:
            avisos.append(f"{cores} cores passam das {base['cores']} do AMS: a ARACNE decide entre cortar a peça com encaixe "
                          "e pausar para trocar (preferência: cortar)")
    if reserva:
        avisos.append(f"reservei {reserva} x {reserva} mm no canto para a torre de limpeza da troca de cor [CONFERIR no Bambu Studio]; "
                      "com troca de cor, mesa cheia divide a purga por mais peças (a conta da purga é da ARACNE)")
    res = {"impressora": base["nome"], "mesa_util_mm": f"{util_x} x {util_y}", "peca_mm": f"{largura} x {profundidade} x {altura}",
           "por_mesa": melhor["por_mesa"], "grade": melhor["grade"], "giro": melhor["giro"],
           "tirado_pela_torre": melhor["tirado_pela_torre"], "tirado_pela_exclusao": melhor["tirado_pela_exclusao"], "cores": cores, "cores_da_maquina": base["cores"],
           "margem_mm": margem, "vao_mm": vao, "avisos": avisos}
    if pedido is not None:
        if not isinstance(pedido, int) or pedido < 1:
            raise ErroConceito("--pedido precisa ser um número inteiro, 1 ou mais")
        if melhor["por_mesa"] > 0:
            mesas = math.ceil(pedido / melhor["por_mesa"])
            res["mesas"] = mesas
            res["sobra_na_ultima_mesa"] = mesas * melhor["por_mesa"] - pedido
            if min_mesa is not None:
                if min_mesa <= 0:
                    raise ErroConceito("--min-mesa precisa ser maior que zero")
                if not isinstance(impressoras, int) or impressoras < 1:
                    raise ErroConceito("--impressoras precisa ser um número inteiro, 1 ou mais")
                horas = mesas * min_mesa / 60
                res["horas_de_maquina"] = round(horas, 1)
                res["horas_de_relogio"] = round(math.ceil(mesas / impressoras) * min_mesa / 60, 1)
                res["impressoras"] = impressoras
                avisos.append("tempo por mesa é [ESTIMATIVA] até o 3D MAKER fatiar; troca de mesa e falha não estão na conta")
    return res


# ----------------------------------------------------------------------------------------------
# Saída em texto
# ----------------------------------------------------------------------------------------------

def texto_sorteio(lista):
    linhas = []
    for i, c in enumerate(lista, 1):
        partes = [f"{k}: {v}" for k, v in c.items()]
        linhas.append(f"Provocação {i}. " + " · ".join(partes))
    linhas.append("Cada linha é provocação, não ideia pronta: crie em cima, misture duas, ou descarte (seção 9.2).")
    return "\n".join(linhas)


def texto_pontuar(r):
    l = [f"Conceito: {r['nome']}", f"Nota: {r['total']} de 100 · {r['veredito']}"]
    for d in r["detalhe"]:
        l.append(f"  {d['criterio']:<11} {d['nota']}/3 × peso {d['peso']:>2} = {d['pontos']:>5} · {d['leitura']}")
    for t in r["travas"]:
        l.append("TRAVA: " + t)
    for a in r["avisos"]:
        l.append("Aviso: " + a)
    for t in r["triagem"]:
        l.append("Triagem (MURDOCK): " + t)
    l.append(f"Faixas: forte a partir de {NOTA_FORTE}, bom a partir de {NOTA_BOA}, fraco a partir de {NOTA_FRACA}; "
             "a nota compara conceitos, quem decide é o teste na mão (seção 16).")
    return "\n".join(l)


def texto_mesa(r):
    l = [f"{r['impressora']} · mesa útil {r['mesa_util_mm']} mm (margem {r['margem_mm']} mm, vão {r['vao_mm']} mm)",
         f"Peça {r['peca_mm']} mm · {r['cores']} cor(es), a máquina faz {r['cores_da_maquina']} sem pausa",
         f"Por mesa: {r['por_mesa']} (grade {r['grade']}, {r['giro']}"
         + (f", {r['tirado_pela_torre']} lugar(es) para a torre" if r['tirado_pela_torre'] else "")
         + (f", {r['tirado_pela_exclusao']} lugar(es) pela área de exclusão" if r['tirado_pela_exclusao'] else "") + ")"]
    if "mesas" in r:
        l.append(f"Pedido: {r['mesas']} mesa(s), sobram {r['sobra_na_ultima_mesa']} lugar(es) na última")
    if "horas_de_maquina" in r:
        l.append(f"Horas de máquina: {r['horas_de_maquina']} · de relógio com {r['impressoras']} impressora(s): {r['horas_de_relogio']}")
    for a in r["avisos"]:
        l.append("Aviso: " + a)
    return "\n".join(l)


# ----------------------------------------------------------------------------------------------
# Testes do próprio script
# ----------------------------------------------------------------------------------------------

def testar():
    falhas, total = [], 0

    def confere(nome, cond):
        nonlocal total
        total += 1
        if not cond:
            falhas.append(nome)

    def erro(nome, f):
        nonlocal total
        total += 1
        try:
            f()
            falhas.append(nome + " (devia dar erro)")
        except ErroConceito:
            pass

    # mesa
    r = mesa(50, 50, 20, "A1", 1)
    confere("A1 50x50 uma cor: 16 por mesa", r["por_mesa"] == 16 and r["grade"] == "4 x 4")
    r = mesa(50, 50, 20, "A1", 2)
    confere("A1 50x50 duas cores: a torre tira 1 lugar (15)", r["por_mesa"] == 15 and r["tirado_pela_torre"] == 1)
    r = mesa(50, 50, 20, "P1S", 1)
    confere("P1S 50x50 uma cor: 16 (a grade encosta do outro lado e foge da área de exclusão)",
            r["por_mesa"] == 16 and r["tirado_pela_exclusao"] == 0 and any("exclusão" in a for a in r["avisos"]))
    r = mesa(60, 60, 20, "P1S", 1)
    confere("P1S 60x60: 3x3 com sobra, foge da exclusão: 9", r["por_mesa"] == 9 and r["tirado_pela_exclusao"] == 0)
    r = mesa(240, 240, 10, "P1S", 1)
    confere("P1S peça de 240 mm: a área de exclusão não deixa (0)", r["por_mesa"] == 0 and r["tirado_pela_exclusao"] == 1
            and any("área de exclusão da máquina" in a for a in r["avisos"]))
    r = mesa(240, 240, 10, "A1", 1)
    confere("A1 peça de 240 mm: 1 (a A1 não tem a mesma área de exclusão nesta conta)", r["por_mesa"] == 1)
    r = mesa(50, 50, 20, "P1S", 3)
    confere("P1S três cores: aviso de pausa ou A1", any("sem AMS" in a for a in r["avisos"]) and r["tirado_pela_torre"] == 0)
    r = mesa(50, 50, 300, "A1", 1)
    confere("altura 300 não cabe", r["por_mesa"] == 0 and any("altura" in a for a in r["avisos"]))
    r = mesa(300, 50, 20, "A1", 1)
    confere("300 mm de largura não cabe nem girada", r["por_mesa"] == 0 and any("nem girada" in a for a in r["avisos"]))
    r = mesa(90, 60, 10, "outra", 1, mesa_x=310, mesa_y=210, mesa_z=200, max_cores=1)
    confere("mesa 310x210 com peça 90x60: 9 (melhor sem girar)", r["por_mesa"] == 9 and r["giro"] == "como veio")
    r = mesa(60, 90, 10, "outra", 1, mesa_x=310, mesa_y=210, mesa_z=200, max_cores=1)
    confere("mesma peça de lado: girar dá 9", r["por_mesa"] == 9 and r["giro"] == "girada 90 graus")
    r = mesa(50, 50, 20, "A1", 5)
    confere("cinco cores na A1: aviso da ARACNE", any("ARACNE decide" in a for a in r["avisos"]))
    r = mesa(50, 50, 20, "A1", 1, pedido=200)
    confere("pedido 200 com 16 por mesa: 13 mesas, sobram 8", r["mesas"] == 13 and r["sobra_na_ultima_mesa"] == 8)
    r = mesa(50, 50, 20, "A1", 1, pedido=200, min_mesa=180, impressoras=4)
    confere("13 mesas de 180 min: 39 h de máquina; 4 impressoras: 12 h de relógio",
            r["horas_de_maquina"] == 39.0 and r["horas_de_relogio"] == 12.0)
    r = mesa(246, 246, 10, "A1", 1)
    confere("peça do tamanho da mesa útil: 1", r["por_mesa"] == 1)
    r = mesa(246, 246, 10, "A1", 2)
    confere("peça do tamanho da mesa útil com troca de cor: a torre não deixa (0) e o aviso diz isso",
            r["por_mesa"] == 0 and any("torre de limpeza da troca" in a for a in r["avisos"]))
    erro("largura zero dá erro", lambda: mesa(0, 10, 10))
    erro("impressora desconhecida dá erro", lambda: mesa(10, 10, 10, "X9"))
    erro("outra sem medidas dá erro", lambda: mesa(10, 10, 10, "outra"))
    erro("pedido zero dá erro", lambda: mesa(10, 10, 10, "A1", 1, pedido=0))
    erro("cores zero dá erro", lambda: mesa(10, 10, 10, "A1", 0))

    # pontuar
    cheio = {"nome": "t", "notas": {c[0]: 3 for c in CRITERIOS}, "truques": ["a", "b", "c"],
             "anterioridade": [{"onde": "x", "data": "2026-11-20"}, {"onde": "y", "data": "2026-11-20"},
                               {"onde": "z", "data": "2026-11-20"}]}
    r = pontuar(cheio)
    confere("tudo 3 com busca: 100 e forte", r["total"] == 100 and r["veredito"] == "forte" and not r["avisos"])
    sem_busca = dict(cheio, anterioridade=[])
    r = pontuar(sem_busca)
    confere("sem busca: novidade cai para 1 (nota 90)", r["total"] == 90 and any("anterioridade" in a for a in r["avisos"]))
    chapada = json.loads(json.dumps(cheio)); chapada["notas"]["volume"] = 0
    r = pontuar(chapada)
    confere("chapada reprova mesmo com nota alta", r["veredito"] == "reprovado" and r["total"] == 80)
    sem_truque = json.loads(json.dumps(cheio)); sem_truque["truques"] = []
    r = pontuar(sem_truque)
    confere("truque 3 sem nome cai para 0 e reprova", r["veredito"] == "reprovado" and r["detalhe"][1]["nota"] == 0)
    um_truque = json.loads(json.dumps(cheio)); um_truque["truques"] = ["a"]
    r = pontuar(um_truque)
    confere("um truque com nome: nota de truque 1", r["detalhe"][1]["nota"] == 1)
    risco = dict(cheio, riscos=["crianca", "ima"])
    r = pontuar(risco)
    confere("risco manda à triagem", "triagem do MURDOCK" in r["veredito"] and len(r["triagem"]) == 2)
    media = {"nome": "m", "notas": {"volume": 2, "truque": 2, "interacao": 2, "novidade": 1, "valor": 2, "marca": 2,
                                    "fabricacao": 2}, "truques": ["a", "b"]}
    r = pontuar(media)
    confere("conceito médio: 62 e bom", r["total"] == 62 and r["veredito"] == "bom")
    fraco = {"nome": "f", "notas": {"volume": 1, "truque": 1, "interacao": 1, "novidade": 1, "valor": 1, "marca": 1,
                                    "fabricacao": 3}, "truques": ["a"]}
    r = pontuar(fraco)
    confere("conceito fraco: 40 e fraco", r["total"] == 40 and r["veredito"].startswith("fraco"))
    erro("nota 4 dá erro", lambda: pontuar({"notas": dict(cheio["notas"], volume=4)}))
    erro("nota faltando dá erro", lambda: pontuar({"notas": {"volume": 1}}))
    erro("risco desconhecido dá erro", lambda: pontuar(dict(cheio, riscos=["vento"])))
    erro("nota em texto dá erro", lambda: pontuar({"notas": dict(cheio["notas"], volume="3")}))

    # sortear
    a = sortear(8, 7)
    b = sortear(8, 7)
    confere("mesma semente, mesmo sorteio", a == b)
    confere("8 combinações diferentes", len({tuple(x.values()) for x in a}) == 8)
    c = sortear(8, 8)
    confere("outra semente, outro sorteio", a != c)
    d = sortear(5, 7, evitar=a[:3])
    confere("evitar não deixa voltar o que já foi explorado", not any(x in a[:3] for x in d))
    e = sortear(3, 1, tipo="brinquedo", restricao=True)
    confere("brinquedo com restrição: tema de brinquedo e restrição presente",
            all(x["tema"] in TEMAS["brinquedo"] and "restricao" in x for x in e))
    pequeno = {"truque": ["a", "b"], "gesto": ["g"]}
    f = sortear(2, 3, dimensoes=pequeno)
    confere("dimensões próprias: as 2 combinações possíveis", sorted(x["truque"] for x in f) == ["a", "b"])
    erro("pedir mais do que existe dá erro", lambda: sortear(3, 3, dimensoes=pequeno))
    erro("tipo desconhecido dá erro", lambda: sortear(2, 1, tipo="foguete"))
    erro("dimensão vazia dá erro", lambda: sortear(1, 1, dimensoes={"truque": []}))
    erro("evitar sem as chaves dá erro", lambda: sortear(1, 1, evitar=[{"truque": "x"}]))

    # exemplos da pasta (o exemplo do prompt passa pelo script antes de entrar; DÉDALO v1.19)
    import os
    pasta = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "exemplos")
    esperado = {"engrenagem_da_equipe.json": ("bom", 70), "chaveiro_chapado.json": ("reprovado", 35),
                "tatu_bola_do_cerrado.json": ("forte", 77), "conteiner_com_segredo.json": ("bom", 65),
                "brasil_da_equipe.json": ("bom", 73)}
    for nome, (vered, nota) in esperado.items():
        caminho = os.path.join(pasta, nome)
        if not os.path.exists(caminho):
            confere(f"exemplo {nome} existe", False)
            continue
        with open(caminho, encoding="utf-8") as fh:
            r = pontuar(json.load(fh))
        confere(f"exemplo {nome}: {vered} com {nota}", r["veredito"].startswith(vered) and r["total"] == nota)

    print(f"{total} conferências, {len(falhas)} falhas")
    for f in falhas:
        print("FALHOU:", f)
    return 0 if not falhas else 1


# ----------------------------------------------------------------------------------------------

def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv and argv[0] == "--testar":
        return testar()
    p = argparse.ArgumentParser(prog="conceitos.py", description="GEPETO · contas dos conceitos · v" + VERSAO)
    sub = p.add_subparsers(dest="cmd")
    s = sub.add_parser("sortear")
    s.add_argument("--n", type=int, default=8)
    s.add_argument("--semente", type=int, required=True)
    s.add_argument("--tipo", default="brinde")
    s.add_argument("--restricao", action="store_true")
    s.add_argument("--dimensoes")
    s.add_argument("--evitar")
    s.add_argument("--json", action="store_true")
    q = sub.add_parser("pontuar")
    q.add_argument("arquivo")
    q.add_argument("--json", action="store_true")
    m = sub.add_parser("mesa")
    m.add_argument("--largura", type=float, required=True)
    m.add_argument("--profundidade", type=float, required=True)
    m.add_argument("--altura", type=float, required=True)
    m.add_argument("--impressora", default="A1")
    m.add_argument("--cores", type=int, default=1)
    m.add_argument("--pedido", type=int)
    m.add_argument("--min-mesa", type=float, dest="min_mesa")
    m.add_argument("--impressoras", type=int, default=1)
    m.add_argument("--mesa-x", type=float, dest="mesa_x")
    m.add_argument("--mesa-y", type=float, dest="mesa_y")
    m.add_argument("--mesa-z", type=float, dest="mesa_z")
    m.add_argument("--max-cores", type=int, dest="max_cores")
    m.add_argument("--margem", type=float, default=MARGEM_PADRAO)
    m.add_argument("--vao", type=float, default=VAO_PADRAO)
    m.add_argument("--torre", type=float, default=TORRE_PADRAO)
    m.add_argument("--json", action="store_true")
    a = p.parse_args(argv)
    try:
        if a.cmd == "sortear":
            dims = evitar = None
            if a.dimensoes:
                with open(a.dimensoes, encoding="utf-8") as fh:
                    dims = json.load(fh)
            if a.evitar:
                with open(a.evitar, encoding="utf-8") as fh:
                    evitar = json.load(fh)
            r = sortear(a.n, a.semente, a.tipo, a.restricao, dims, evitar)
            print(json.dumps(r, ensure_ascii=False, indent=1) if a.json else texto_sorteio(r))
        elif a.cmd == "pontuar":
            with open(a.arquivo, encoding="utf-8") as fh:
                r = pontuar(json.load(fh))
            print(json.dumps(r, ensure_ascii=False, indent=1) if a.json else texto_pontuar(r))
        elif a.cmd == "mesa":
            r = mesa(a.largura, a.profundidade, a.altura, a.impressora, a.cores, a.pedido, a.min_mesa, a.impressoras,
                     a.mesa_x, a.mesa_y, a.mesa_z, a.max_cores, a.margem, a.vao, a.torre)
            print(json.dumps(r, ensure_ascii=False, indent=1) if a.json else texto_mesa(r))
        else:
            p.print_help()
            return 2
    except ErroConceito as e:
        print("ERRO:", e)
        return 2
    except (OSError, json.JSONDecodeError) as e:
        print("ERRO ao ler o arquivo:", e)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
