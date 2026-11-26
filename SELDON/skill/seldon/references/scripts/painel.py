"""SELDON · painel de personas e contagem das rodadas (sem dependências, só a biblioteca do Python).

uso:
  python3 painel.py montar <publico.json> [--n 24] [--semente 7]   > painel.json
  python3 painel.py contar <reacoes.json>                           > contagem (texto)
  python3 painel.py semear <lista_da_artemis.json>                  > publico.json (rascunho com a semente real)
  python3 painel.py --testar

publico.json (o que o Matheus ou o dono do assunto sabe do público, com a fonte de cada traço):
  {"nome": "Compradoras de vela aromática em Atibaia",
   "fonte": "pedidos da MACAJU de out/2026 + conversa com 5 clientes",
   "eixos": {"idade": {"25-34": 0.4, "35-49": 0.45, "50+": 0.15},
             "renda": {"até R$ 3 mil": 0.3, "R$ 3 a 8 mil": 0.5, "mais de R$ 8 mil": 0.2}}}

O script reparte as N personas pelas cotas de cada eixo (maior resto, sem sorteio no tamanho das cotas),
cruza os eixos com semente fixa (o mesmo público e a mesma semente dão o mesmo painel) e IMPÕE o temperamento:
pelo menos 30% céticas, 10% do contra e 30% indiferentes (a maioria real rola a tela sem parar).
A IA escreve depois a vida de cada persona em cima desse esqueleto; o esqueleto não é dela.

semear: a lista conferida da ÁRTEMIS (clientes com sinal público e fonte) vira o rascunho do publico.json. Os eixos
estágio, frente e tipo saem da proporção real da lista; cada cliente vira um "sinal" (C01, C02...) com o texto do
sinal e a fonte, e o montar dá um sinal a cada persona. Nome, abertura e contato do cliente NÃO entram (persona
nunca é gente de verdade). Idade, renda e região não estão na lista: o rascunho avisa em "faltam".

reacoes.json: lista de {"id": "P01", "rodada": 1..5, "parou": bool, "entendeu": bool,
  "intencao": 0..4 (0 nem a pau, 2 talvez, 4 compraria hoje), "objecao": "texto curto ou vazio",
  "mudou_por": "id de outra persona ou vazio"}  + opcional "versao": "A"|"B" no modo Comparar.
"""
import json, random, sys
from collections import Counter, defaultdict

TEMPERAMENTOS = [("cética", 0.30), ("do contra", 0.10), ("indiferente", 0.30), ("aberta", 0.30)]


def cotas(pesos, n):
    """Maior resto: soma exata n, cada fatia o mais perto possível do peso."""
    total = sum(pesos.values())
    if total <= 0:
        raise ValueError("pesos somam zero")
    bruto = {k: v / total * n for k, v in pesos.items()}
    base = {k: int(b) for k, b in bruto.items()}
    falta = n - sum(base.values())
    for k in sorted(bruto, key=lambda k: (-(bruto[k] - base[k]), k))[:falta]:
        base[k] += 1
    return base


def montar(publico, n=24, semente=7):
    if not 6 <= n <= 60:
        raise ValueError("painel entre 6 e 60 personas (mais que isso só repete gente e gasta token)")
    rnd = random.Random(semente)
    colunas = {}
    for eixo, pesos in publico.get("eixos", {}).items():
        valores = [v for v, q in sorted(cotas(pesos, n).items()) for _ in range(q)]
        rnd.shuffle(valores)
        colunas[eixo] = valores
    temp = [t for t, q in sorted(cotas(dict(TEMPERAMENTOS), n).items()) for _ in range(q)]
    rnd.shuffle(temp)
    sinais = [x["id"] for x in publico.get("sinais", []) if x.get("id")]
    ordem_sinais = rnd.sample(sinais, len(sinais)) if sinais else []
    painel = []
    for i in range(n):
        p = {"id": f"P{i + 1:02d}", "temperamento": temp[i]}
        for eixo, vals in colunas.items():
            p[eixo] = vals[i]
        if ordem_sinais:  # a persona nasce em cima de um sinal real (semente da ÁRTEMIS)
            p["sinal"] = ordem_sinais[i % len(ordem_sinais)]
        painel.append(p)
    return {"publico": publico.get("nome", "?"), "fonte": publico.get("fonte", "SEM FONTE: avisar"),
            "semente": semente, "n": n, "personas": painel}


def semear(lista):
    """Lista conferida da ÁRTEMIS -> rascunho do publico.json, só com o que a lista prova."""
    clientes = [c for c in lista.get("clientes", []) if isinstance(c, dict)]
    if not clientes:
        raise ValueError("a lista da ÁRTEMIS não tem clientes")
    eixos = {}
    for campo, nome in (("estagio", "estágio"), ("frente", "frente"), ("tipo", "tipo")):
        conta = Counter(str(c.get(campo) or "não disse") for c in clientes)
        if len(conta) > 1:
            eixos[nome] = {k: round(v / len(clientes), 3) for k, v in sorted(conta.items())}
    sinais = []
    for i, c in enumerate(clientes):
        fonte = c.get("fonte") if isinstance(c.get("fonte"), dict) else {}
        sinais.append({"id": f"C{i + 1:02d}", "sinal": str(c.get("sinal", ""))[:400], "estagio": c.get("estagio"),
                       "frente": c.get("frente"), "fonte": fonte.get("url", ""), "aberta": fonte.get("aberta") is True,
                       "data": fonte.get("data", "")})
    abertas = sum(1 for x in sinais if x["aberta"])
    return {
        "nome": f"{lista.get('cliente_ideal', 'público')} (lista da ÁRTEMIS de {lista.get('data', '?')})",
        "fonte": f"ÁRTEMIS, {len(sinais)} clientes com sinal público, {abertas} com fonte aberta; produto: {lista.get('produto', '?')}",
        "eixos": eixos,
        "sinais": sinais,
        "faltam": "idade, renda e região não vêm da lista: acrescente com a fonte ou marque [SUPOSTO] no relatório",
    }


def contar(reacoes):
    """Números da última rodada de cada persona (por versão), e os alertas que o SELDON tem de mostrar."""
    ultima = {}
    for r in reacoes:
        chave = (r.get("versao", "-"), r["id"])
        if chave not in ultima or r["rodada"] >= ultima[chave]["rodada"]:
            ultima[chave] = r
    por_versao = defaultdict(list)
    for (v, _), r in ultima.items():
        por_versao[v].append(r)
    saida = {}
    for v, rs in sorted(por_versao.items()):
        n = len(rs)
        intencoes = Counter(r["intencao"] for r in rs)
        alta = sum(1 for r in rs if r["intencao"] >= 3)
        moda = intencoes.most_common(1)[0][1] / n
        mudaram = sum(1 for r in reacoes if r.get("mudou_por") and r.get("versao", "-") == v)
        alertas = []
        if moda > 0.8:
            alertas.append("CONCORDÂNCIA DEMAIS: mais de 80% deram a mesma nota; painel de IA tende a concordar. Ler como sinal fraco.")
        if alta / n > 0.6:
            alertas.append("OTIMISMO DEMAIS: mais de 60% com intenção alta; na vida real a maioria nem para. Desconfiar.")
        if n < 12:
            alertas.append("PAINEL PEQUENO: menos de 12 personas; serve para achar objeção, não para comparar números.")
        objecoes = Counter(r["objecao"].strip().lower() for r in rs if r.get("objecao", "").strip())
        saida[v] = {
            "personas": n,
            "pararam": round(sum(r["parou"] for r in rs) / n, 2),
            "entenderam": round(sum(r["entendeu"] for r in rs) / n, 2),
            "intencao_alta": round(alta / n, 2),
            "intencao_media": round(sum(r["intencao"] for r in rs) / n, 2),
            "mudancas_por_influencia": mudaram,
            "objecoes": objecoes.most_common(5),
            "alertas": alertas,
        }
    return saida


def _testar():
    ok = 0
    def conf(cond, nome):
        nonlocal ok
        if not cond:
            raise SystemExit(f"FALHOU: {nome}")
        ok += 1
    c = cotas({"a": 0.4, "b": 0.45, "c": 0.15}, 24)
    conf(sum(c.values()) == 24, "cotas somam n")
    conf(c == {"a": 10, "b": 11, "c": 3}, "maior resto")
    pub = {"nome": "t", "fonte": "f", "eixos": {"idade": {"jovem": 1, "velha": 1}}}
    p1, p2 = montar(pub, 24, 3), montar(pub, 24, 3)
    conf(p1 == p2, "mesma semente, mesmo painel")
    conf(montar(pub, 24, 4) != p1, "semente muda o cruzamento")
    t = Counter(p["temperamento"] for p in p1["personas"])
    conf(t["cética"] >= 7 and t["do contra"] >= 2 and t["indiferente"] >= 7, "temperamentos impostos")
    conf(Counter(p["idade"] for p in p1["personas"]) == {"jovem": 12, "velha": 12}, "cota do eixo respeitada")
    conf(montar({"eixos": {}}, 6)["fonte"].startswith("SEM FONTE"), "sem fonte avisa")
    for ruim in (5, 61):
        try:
            montar(pub, ruim); conf(False, f"n={ruim} recusado")
        except ValueError:
            ok += 1
    rs = [{"id": f"P{i}", "rodada": 1, "parou": True, "entendeu": True, "intencao": 4, "objecao": ""} for i in range(20)]
    a = contar(rs)["-"]
    conf(any("CONCORDÂNCIA" in x for x in a["alertas"]), "alerta de concordância")
    conf(any("OTIMISMO" in x for x in a["alertas"]), "alerta de otimismo")
    rs2 = rs + [{"id": "P0", "rodada": 2, "parou": True, "entendeu": True, "intencao": 0, "objecao": "Caro", "mudou_por": "P3"}]
    b = contar(rs2)["-"]
    conf(b["intencao_media"] == round(19 * 4 / 20, 2), "vale a última rodada")
    conf(b["objecoes"] == [("caro", 1)] and b["mudancas_por_influencia"] == 1, "objeção e influência contadas")
    ab = contar([dict(r, versao="A") for r in rs[:6]] + [dict(r, versao="B", intencao=1) for r in rs[:6]])
    conf(set(ab) == {"A", "B"} and ab["B"]["intencao_media"] == 1, "comparar A e B")
    conf(any("PEQUENO" in x for x in ab["A"]["alertas"]), "alerta de painel pequeno")
    lista = {"produto": "X", "cliente_ideal": "dono de estúdio", "data": "2026-11-26", "clientes": [
        {"nome": "Estúdio Verdadeiro", "abertura": "Oi!", "tipo": "empresa", "estagio": "sabe da dor", "frente": "dor",
         "sinal": "remarca aulas à mão", "fonte": {"url": "https://f/1", "aberta": True, "data": "2026-11-05"}},
        {"nome": "Clínica Real", "tipo": "empresa", "estagio": "pronto para comprar", "frente": "troca",
         "sinal": "nota 1 para o concorrente", "fonte": {"url": "https://f/2", "aberta": False}}]}
    sem = semear(lista)
    conf(sem["eixos"]["estágio"] == {"pronto para comprar": 0.5, "sabe da dor": 0.5} and "tipo" not in sem["eixos"],
         "semear: eixos da proporção real (o que não varia fica de fora)")
    texto = json.dumps(sem, ensure_ascii=False)
    conf("Estúdio Verdadeiro" not in texto and "Oi!" not in texto, "semear: sem nome nem abertura do cliente")
    conf([x["id"] for x in sem["sinais"]] == ["C01", "C02"] and "1 com fonte aberta" in sem["fonte"], "semear: sinais e fonte")
    pn = montar(sem, 6, 7)
    conf(all(p.get("sinal") in ("C01", "C02") for p in pn["personas"]), "montar: cada persona nasce em cima de um sinal")
    try:
        semear({"clientes": []}); conf(False, "lista vazia recusada")
    except ValueError:
        ok += 1
    print(f"painel.py: {ok} conferências, todas passaram")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--testar"]:
        _testar()
    elif a[:1] == ["montar"] and len(a) >= 2:
        n = int(a[a.index("--n") + 1]) if "--n" in a else 24
        s = int(a[a.index("--semente") + 1]) if "--semente" in a else 7
        print(json.dumps(montar(json.load(open(a[1], encoding="utf-8")), n, s), ensure_ascii=False, indent=1))
    elif a[:1] == ["semear"] and len(a) >= 2:
        print(json.dumps(semear(json.load(open(a[1], encoding="utf-8"))), ensure_ascii=False, indent=1))
    elif a[:1] == ["contar"] and len(a) >= 2:
        print(json.dumps(contar(json.load(open(a[1], encoding="utf-8"))), ensure_ascii=False, indent=1))
    else:
        print(__doc__)
        sys.exit(2)
