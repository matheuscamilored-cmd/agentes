#!/usr/bin/env python3
"""Nota de viabilidade de um jogo digital (PALAMEDES v1.2, seção 22.1), a começar pelo Roblox.

Responde a uma pergunta só, antes de gastar com construção: "este jogo tem chance de segurar gente?".
A nota vai de 0 a 100, em dez pesos que somam 100, e cai para um TETO quando há falha fatal
(nenhuma soma de pontos compensa um jogo que não dá para jogar sozinho, por exemplo).

Ideia adaptada da skill "game-feasibility" do pacote grátis Roblox AI Skills, de SyphoDev
(youtube.com/@SyphoDev), lido em 29/12/2026 (commit cf6891a). Código e texto reescritos pela casa.

O arquivo de entrada (JSON) tem:
  "jogo": nome curto
  "notas": {dimensão: {"nota": 0 a 10, "prova": "de onde saiu"}}   (as 10 dimensões abaixo)
  "tetos": ["codigo_do_teto", ...]                                   (falhas fatais encontradas)
  "mudancas": [{"nome": ..., "sobe": {dimensão: nota nova}, "tira_tetos": [...], "custo": "P|M|G"}]

Regras que o script cobra (erro = código de saída 2, com o que corrigir):
  - nota 6 ou mais sem "prova" é recusada: sem prova, a nota é 3 ou menos, nunca 5;
  - teto desconhecido, dimensão desconhecida ou faltando, nota fora de 0 a 10;
  - mudança que tira um teto que não estava marcado.

Uso, da raiz do repositório agentes (Python 3, sem instalar nada):
  python3 PALAMEDES/scripts/nota_jogo.py PALAMEDES/exemplos/nota_jogo_exemplo.json
  python3 PALAMEDES/scripts/nota_jogo.py PALAMEDES/exemplos/nota_jogo_exemplo.json --json
  python3 PALAMEDES/scripts/nota_jogo.py --testar
"""
import json
import sys

PESOS = {
    "procura": (10, "Procura: existe público provado para essa atividade ou fantasia"),
    "espaco": (12, "Espaço: um jogo novo consegue parte desse público (concorrentes e cópias)"),
    "primeiros_2_min": (15, "Primeiros 2 minutos: diversão e uma vitória sem precisar aprender antes"),
    "volta_dia_2": (12, "Motivo para voltar amanhã, mostrado já na primeira sessão"),
    "poucos_online": (10, "Funciona com 1 a 5 pessoas no servidor"),
    "profundidade": (10, "Profundidade: o que fazer do minuto 10 ao 30 e por que jogar outra rodada"),
    "escopo": (8, "Escopo: dá para fazer bem os primeiros 2 minutos com o que a casa já sabe construir"),
    "ser_achado": (8, "Ser achado: título e uma imagem explicam o jogo num relance"),
    "venda": (7, "Venda: o que a pessoa compra e quando quer comprar (dentro da lei e da regra do LUDO)"),
    "risco": (8, "Risco: regra da plataforma, classificação de idade, marca de outro, armadilha técnica"),
}

TETOS = {
    "regra_quebrada": (30, "O centro do jogo quebra regra da plataforma ou da lei, ou exige 18+"),
    "precisa_duas_pessoas": (45, "Não dá para jogar sem 2 ou mais pessoas de verdade online, e não há robô"),
    "copia_sem_diferenca": (50, "Cópia de um sucesso cujas cópias fracassaram, sem nada que elas não tinham"),
    "sem_vitoria_cedo": (55, "Quem chega não consegue vencer nada no primeiro minuto"),
    "exige_saber_antes": (55, "O centro exige um saber que a maioria não tem, sem jeito de jogar sem ele"),
    "sem_motivo_de_voltar": (60, "Nada traz a pessoa de volta amanhã"),
}

FAIXAS = [
    (85, "FORTE", "Construir. É raro: toda nota alta aqui tem número ao vivo ou lição medida por trás."),
    (70, "BOM", "Vale construir, consertando antes as dimensões baixas."),
    (55, "POSSÍVEL, COM RISCO", "Só com as mudanças da tabela. Como está, o mais provável é ir mal."),
    (40, "FRACO", "Não construir como está. As mudanças precisam vir antes."),
    (0, "RUIM", "Não construir. Falha no básico, não no detalhe."),
]


class ErroDeDado(Exception):
    pass


def faixa(total):
    for piso, nome, quer_dizer in FAIXAS:
        if total >= piso:
            return nome, quer_dizer
    return FAIXAS[-1][1], FAIXAS[-1][2]


def conta(notas, tetos):
    """Soma ponderada (0 a 100) e o teto mais baixo que vale."""
    soma = sum(PESOS[d][0] * notas[d] / 10 for d in PESOS)
    limite = min((TETOS[t][0] for t in tetos), default=100)
    return round(soma, 1), round(min(soma, limite), 1), limite


def conferir(dado):
    erros = []
    notas_in = dado.get("notas", {})
    for d in notas_in:
        if d not in PESOS:
            erros.append(f"dimensão desconhecida '{d}' (conhecidas: {', '.join(PESOS)})")
    notas = {}
    for d in PESOS:
        item = notas_in.get(d)
        if item is None:
            erros.append(f"falta a dimensão '{d}'")
            continue
        n = item.get("nota")
        if not isinstance(n, (int, float)) or not 0 <= n <= 10:
            erros.append(f"'{d}': nota precisa ser de 0 a 10 (veio {n!r})")
            continue
        if n >= 6 and not str(item.get("prova", "")).strip():
            erros.append(f"'{d}': nota {n} sem prova; sem prova a nota é 3 ou menos")
        notas[d] = n
    tetos = dado.get("tetos", [])
    for t in tetos:
        if t not in TETOS:
            erros.append(f"teto desconhecido '{t}' (conhecidos: {', '.join(TETOS)})")
    for m in dado.get("mudancas", []):
        for t in m.get("tira_tetos", []):
            if t not in tetos:
                erros.append(f"a mudança '{m.get('nome')}' tira o teto '{t}', que não está marcado")
        for d, n in m.get("sobe", {}).items():
            if d not in PESOS:
                erros.append(f"a mudança '{m.get('nome')}' sobe a dimensão desconhecida '{d}'")
            elif not isinstance(n, (int, float)) or not 0 <= n <= 10:
                erros.append(f"a mudança '{m.get('nome')}': nota nova de '{d}' fora de 0 a 10")
    if erros:
        raise ErroDeDado("\n".join(erros))
    return notas, tetos


def avaliar(dado):
    notas, tetos = conferir(dado)
    soma, total, limite = conta(notas, tetos)
    depois = dict(notas)
    tirados = set()
    for m in dado.get("mudancas", []):
        depois.update(m.get("sobe", {}))
        tirados.update(m.get("tira_tetos", []))
    tetos_depois = [t for t in tetos if t not in tirados]
    soma2, total2, limite2 = conta(depois, tetos_depois)
    fraca = sorted(PESOS, key=lambda d: (notas[d] - 10) * PESOS[d][0])[:3]
    return {
        "jogo": dado.get("jogo", "(sem nome)"),
        "soma": soma, "nota": total, "teto": limite if tetos else None,
        "faixa": faixa(total)[0], "quer_dizer": faixa(total)[1],
        "tetos": [{"codigo": t, "limite": TETOS[t][0], "motivo": TETOS[t][1]} for t in tetos],
        "mais_pesam_contra": [{"dimensao": d, "nota": notas[d], "peso": PESOS[d][0],
                               "perde": round(PESOS[d][0] * (10 - notas[d]) / 10, 1)} for d in fraca],
        "com_as_mudancas": {"nota": total2, "faixa": faixa(total2)[0],
                            "tetos_que_ficam": tetos_depois} if dado.get("mudancas") else None,
    }


def texto(r):
    linhas = [f"# Nota de viabilidade: {r['jogo']}", "",
              f"**{r['nota']:g} de 100 · {r['faixa']}.** {r['quer_dizer']}"]
    if r["tetos"]:
        if r["soma"] > r["teto"]:
            linhas.append(f"As dimensões somam {r['soma']:g}, mas há falha fatal, e a nota fica no teto de {r['teto']}:")
        else:
            linhas.append(f"As dimensões somam {r['soma']:g}, já abaixo do teto de {r['teto']}. Falha fatal encontrada também:")
        linhas += [f"- {t['motivo']} (teto {t['limite']})" for t in r["tetos"]]
    linhas += ["", "O que mais puxa a nota para baixo:"]
    linhas += [f"- {PESOS[x['dimensao']][1]}: nota {x['nota']:g} de 10, perde {x['perde']:g} pontos"
               for x in r["mais_pesam_contra"]]
    if r["com_as_mudancas"]:
        c = r["com_as_mudancas"]
        linhas += ["", f"Com as mudanças propostas: {c['nota']:g} de 100 · {c['faixa']}."]
        if c["tetos_que_ficam"]:
            linhas.append("Tetos que continuam: " + ", ".join(c["tetos_que_ficam"]))
    linhas += ["", "A nota é uma hipótese para decidir onde mexer; quem confirma é o teste com gente (seção 22.1)."]
    return "\n".join(linhas)


def _base(n=5, prova="teste"):
    return {"jogo": "t", "notas": {d: {"nota": n, "prova": prova} for d in PESOS}}


def testar():
    falhas = 0

    def checa(nome, cond):
        nonlocal falhas
        print(("ok    " if cond else "FALHA ") + nome)
        falhas += 0 if cond else 1

    checa("pesos somam 100", sum(p for p, _ in PESOS.values()) == 100)
    checa("tudo 10 dá 100 e FORTE", avaliar(_base(10))["nota"] == 100 and avaliar(_base(10))["faixa"] == "FORTE")
    checa("tudo 5 dá 50 e FRACO", avaliar(_base(5))["nota"] == 50 and avaliar(_base(5))["faixa"] == "FRACO")
    d = _base(10)
    d["tetos"] = ["precisa_duas_pessoas", "sem_motivo_de_voltar"]
    checa("o teto mais baixo vale (45)", avaliar(d)["nota"] == 45)
    d = _base(7, prova="")
    try:
        avaliar(d)
        checa("nota 7 sem prova é recusada", False)
    except ErroDeDado:
        checa("nota 7 sem prova é recusada", True)
    d = _base(3, prova="")
    checa("nota 3 sem prova passa", avaliar(d)["nota"] == 30)
    d = _base(5)
    d["mudancas"] = [{"nome": "x", "tira_tetos": ["regra_quebrada"]}]
    try:
        avaliar(d)
        checa("tirar teto que não está marcado é recusado", False)
    except ErroDeDado:
        checa("tirar teto que não está marcado é recusado", True)
    d = _base(8)
    d["tetos"] = ["sem_vitoria_cedo"]
    d["mudancas"] = [{"nome": "vitória em 30 s", "sobe": {"primeiros_2_min": 9}, "tira_tetos": ["sem_vitoria_cedo"]}]
    r = avaliar(d)
    checa("mudança tira o teto e a nota sobe", r["nota"] == 55 and r["com_as_mudancas"]["nota"] == 81.5)
    d = _base(5)
    del d["notas"]["risco"]
    try:
        avaliar(d)
        checa("dimensão faltando é recusada", False)
    except ErroDeDado:
        checa("dimensão faltando é recusada", True)
    checa("faixas nos pisos", [faixa(x)[0] for x in (85, 84.9, 70, 55, 40, 39.9)] ==
          ["FORTE", "BOM", "BOM", "POSSÍVEL, COM RISCO", "FRACO", "RUIM"])
    print(f"\n{10 - falhas} de 10 testes passaram")
    return 1 if falhas else 0


def main(argv):
    if "--testar" in argv:
        return testar()
    arquivos = [a for a in argv if not a.startswith("--")]
    if len(arquivos) != 1:
        print(__doc__)
        return 2
    try:
        with open(arquivos[0], encoding="utf-8") as f:
            r = avaliar(json.load(f))
    except (OSError, json.JSONDecodeError) as e:
        print(f"Não consegui ler o arquivo: {e}", file=sys.stderr)
        return 2
    except ErroDeDado as e:
        print("Corrija o arquivo:\n" + str(e), file=sys.stderr)
        return 2
    print(json.dumps(r, ensure_ascii=False, indent=2) if "--json" in argv else texto(r))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
