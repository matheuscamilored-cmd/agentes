"""SELDON · rede: quem vê o quê em cada rodada (o "feed"), por script, sem IA e sem dependências.

Ideia e partes adaptadas do OASIS (camel-ai/oasis, Apache-2.0, oasis/social_platform/recsys.py, cópia da
licença em LICENCA-oasis-apache-2.0.txt): a nota "quente" do Reddit (calculate_hot_score: o sinal vezes o log
do saldo, mais o quanto é recente) e a troca de parte do feed por itens ao acaso (swap_random_posts).
Mudanças da casa: sem banco, sem modelo de linguagem e sem torch; a rede de quem segue quem sai do painel por
parecença (homofilia) e com semente fixa; a peça chega por alcance inicial e por compartilhamento; o "saldo" de
uma reação é a força da opinião (nota longe do meio, objeção escrita) mais os seguidores de quem reagiu.

uso:
  python3 rede.py montar <painel.json> [--segue 4] [--semente 7]                       > rede.json
  python3 rede.py rodada <rede.json> <reacoes.json> --rodada 2 [--alcance 1] [--k 3] [--semente 7]  > feed.json
  python3 rede.py --testar

rede.json: quem cada persona segue (segue 4 por padrão), escolhido com peso maior para quem é parecida nos eixos
  do painel (mesma idade, renda, região...). O temperamento não conta: a cética segue gente aberta também.
rodada: para a rodada N, diz a cada persona se ela vê a peça (alcance inicial na rodada 1; depois, também quando
  alguém que ela segue compartilhou) e quais k reações de outras personas aparecem no feed dela (de quem ela segue
  primeiro, pela nota quente, com 1 troca ao acaso de fora da bolha quando k >= 3).
  --alcance 1 = todo mundo vê a peça na rodada 1 (o ensaio da v1.0). Menos que 1 = modo Espalhar: só uma parte vê
  de saída, e o resto só vê se a peça chegar por compartilhamento.
reacoes.json: o mesmo do painel.py, com o campo opcional "compartilhou": true.
"""
import json, math, random, sys

NAO_E_EIXO = {"id", "temperamento", "sinal"}


def _eixos(p):
    return {k: v for k, v in p.items() if k not in NAO_E_EIXO}


def montar(painel, segue=4, semente=7):
    pessoas = painel.get("personas", [])
    n = len(pessoas)
    if n < 6:
        raise ValueError("rede com pelo menos 6 personas (monte o painel antes, com o painel.py)")
    if not 1 <= segue <= min(12, n - 1):
        raise ValueError("cada persona segue de 1 a 12 outras (e menos que o painel inteiro)")
    rnd = random.Random(semente)
    segue_quem = {}
    for p in pessoas:
        outras = [q for q in pessoas if q["id"] != p["id"]]
        e = _eixos(p)
        pesos = [1 + 2 * sum(1 for k, v in _eixos(q).items() if e.get(k) == v) for q in outras]
        escolhidas = []
        while len(escolhidas) < segue:
            i = rnd.choices(range(len(outras)), weights=pesos)[0]
            escolhidas.append(outras[i]["id"])
            pesos[i] = 0
        segue_quem[p["id"]] = sorted(escolhidas)
    seguidores = {p["id"]: [] for p in pessoas}
    for quem, lista in segue_quem.items():
        for alvo in lista:
            seguidores[alvo].append(quem)
    return {"semente": semente, "segue": segue, "segue_quem": segue_quem,
            "seguidores": {k: sorted(v) for k, v in seguidores.items()}}


def nota_quente(saldo, rodada):
    """A nota "quente" do OASIS/Reddit, com a rodada no lugar da data: sinal * log10(|saldo|) + recência."""
    sinal = 1 if saldo > 0 else -1 if saldo < 0 else 0
    return round(sinal * math.log10(max(abs(saldo), 1)) + rodada, 7)


def _a_favor(r):
    return r.get("intencao", 0) >= 3


def rodada(rede, reacoes, numero, alcance=1.0, k=3, semente=7):
    if numero < 1:
        raise ValueError("rodada começa em 1")
    if not 0 < alcance <= 1:
        raise ValueError("alcance entre 0 (exclusive) e 1")
    if not 1 <= k <= 6:
        raise ValueError("feed de 1 a 6 reações (mais que isso ninguém lê)")
    segue_quem, seguidores = rede["segue_quem"], rede["seguidores"]
    ids = sorted(segue_quem)
    rnd = random.Random(semente * 1000 + numero)
    # Quem vê a peça de saída (o alcance pago ou orgânico da rodada 1): sempre o mesmo grupo para a mesma semente.
    de_saida = set(random.Random(semente).sample(ids, max(1, round(alcance * len(ids)))))
    anteriores = [r for r in reacoes if r.get("rodada", 1) < numero]
    compartilharam = {r["id"] for r in anteriores if r.get("compartilhou")}
    ja_viram = {r["id"] for r in anteriores}
    # Cada reação vira um item do feed (a mais recente de cada persona).
    ultima = {}
    for r in anteriores:
        if r.get("parou", True) and (r["id"] not in ultima or r["rodada"] >= ultima[r["id"]]["rodada"]):
            ultima[r["id"]] = r
    saida, por_compartilhamento, bolha = {}, 0, 0
    for p in ids:
        por_amigo = any(a in compartilharam for a in segue_quem[p])
        ve = p in de_saida or por_amigo or p in ja_viram
        if ve and p not in de_saida and p not in ja_viram:
            por_compartilhamento += 1
        itens = []
        if numero >= 2:
            candidatos = []
            for autor, r in ultima.items():
                if autor == p:
                    continue
                forca = abs(r.get("intencao", 2) - 2) + (1 if str(r.get("objecao", "")).strip() else 0)
                saldo = (forca + len(seguidores.get(autor, []))) * (1 if _a_favor(r) else -1 if r.get("intencao", 2) <= 1 else 0)
                quente = abs(nota_quente(saldo if saldo else forca, r["rodada"]))
                candidatos.append((quente * (2 if autor in segue_quem[p] else 1), autor))
            candidatos.sort(key=lambda x: (-x[0], x[1]))
            itens = [a for _, a in candidatos[:k]]
            fora = [a for _, a in candidatos[k:] if a not in segue_quem[p]]
            if k >= 3 and fora:  # a troca ao acaso do OASIS: um item de fora da bolha
                itens[-1] = rnd.choice(fora)
            lados = {_a_favor(ultima[a]) for a in itens}
            if len(itens) >= 2 and len(lados) == 1:
                bolha += 1
        saida[p] = {"ve_peca": ve, "primeira_vez": ve and p not in ja_viram, "reacoes_no_feed": itens}
    resumo = {
        "rodada": numero, "personas": len(ids), "viram_peca": sum(1 for v in saida.values() if v["ve_peca"]),
        "de_saida": len(de_saida), "por_compartilhamento": por_compartilhamento,
        "feeds_so_de_um_lado": bolha,
    }
    return {"resumo": resumo, "personas": saida}


def _testar():
    ok = 0

    def conf(cond, nome):
        nonlocal ok
        if not cond:
            raise SystemExit(f"FALHOU: {nome}")
        ok += 1

    painel = {"personas": [{"id": f"P{i:02d}", "temperamento": "cética", "idade": "jovem" if i < 12 else "velha",
                            "regiao": "A" if i % 2 else "B"} for i in range(24)]}
    r1, r2 = montar(painel, 4, 3), montar(painel, 4, 3)
    conf(r1 == r2, "mesma semente, mesma rede")
    conf(montar(painel, 4, 9) != r1, "semente muda a rede")
    conf(all(len(v) == 4 and k not in v for k, v in r1["segue_quem"].items()), "segue 4, nunca a si mesma")
    mesma = sum(1 for k, v in r1["segue_quem"].items() for a in v if (k < "P12") == (a < "P12"))
    conf(mesma / (24 * 4) > 0.55, "segue mais quem é parecida (homofilia)")
    for ruim in (0, 13):
        try:
            montar(painel, ruim); conf(False, f"segue={ruim} recusado")
        except ValueError:
            ok += 1
    tudo = rodada(r1, [], 1)
    conf(tudo["resumo"]["viram_peca"] == 24 and not any(v["reacoes_no_feed"] for v in tudo["personas"].values()),
         "alcance 1: todo mundo vê, rodada 1 sem feed")
    meio = rodada(r1, [], 1, alcance=0.25)
    conf(meio["resumo"]["viram_peca"] == 6, "alcance 0,25 de 24 = 6 veem de saída")
    vistas = [p for p, v in meio["personas"].items() if v["ve_peca"]]
    reac = [{"id": p, "rodada": 1, "parou": True, "entendeu": True, "intencao": 4 if i % 2 else 0,
             "objecao": "" if i % 2 else "caro", "compartilhou": i == 0} for i, p in enumerate(vistas)]
    seg = rodada(r1, reac, 2, alcance=0.25)
    quem_segue = set(r1["seguidores"][vistas[0]])
    conf(all(seg["personas"][q]["ve_peca"] for q in quem_segue), "compartilhou: quem segue passa a ver")
    conf(seg["resumo"]["por_compartilhamento"] == len(quem_segue - set(vistas)), "conta quem chegou por compartilhamento")
    conf(all(len(v["reacoes_no_feed"]) <= 3 and p not in v["reacoes_no_feed"] for p, v in seg["personas"].items()),
         "feed com até 3 reações e nunca a própria")
    conf(rodada(r1, reac, 2, alcance=0.25) == seg, "mesma semente, mesmo feed")
    conf(nota_quente(10, 2) > nota_quente(10, 1) and nota_quente(100, 1) > nota_quente(10, 1), "nota quente: mais recente e mais forte sobem")
    for args in ({"alcance": 0}, {"k": 0}, {"alcance": 1.5}):
        try:
            rodada(r1, reac, 2, **args); conf(False, f"{args} recusado")
        except ValueError:
            ok += 1
    print(f"rede.py: {ok} conferências, todas passaram")


def _arg(a, nome, tipo, padrao):
    return tipo(a[a.index(nome) + 1]) if nome in a else padrao


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--testar"]:
        _testar()
    elif a[:1] == ["montar"] and len(a) >= 2:
        r = montar(json.load(open(a[1], encoding="utf-8")), _arg(a, "--segue", int, 4), _arg(a, "--semente", int, 7))
        print(json.dumps(r, ensure_ascii=False, indent=1))
    elif a[:1] == ["rodada"] and len(a) >= 3:
        r = rodada(json.load(open(a[1], encoding="utf-8")), json.load(open(a[2], encoding="utf-8")),
                   _arg(a, "--rodada", int, 2), _arg(a, "--alcance", float, 1.0), _arg(a, "--k", int, 3),
                   _arg(a, "--semente", int, 7))
        print(json.dumps(r, ensure_ascii=False, indent=1))
    else:
        print(__doc__)
        sys.exit(2)
