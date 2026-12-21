#!/usr/bin/env python3
"""ARISTÓTELES · nota_gancho.py — dá nota a ganchos em português e põe vários lado a lado.

  python3 ARISTOTELES/scripts/nota_gancho.py "Repara nos óculos da vó. Quantas cabeças você conta?" ["outro gancho" ...]
  python3 ARISTOTELES/scripts/nota_gancho.py --arquivo ganchos.txt     (um gancho por linha; "#" é comentário)
  python3 ARISTOTELES/scripts/nota_gancho.py --roteiro roteiro.txt     (a 1ª fala do roteiro da casa)
  python3 ARISTOTELES/scripts/nota_gancho.py ... --json
  python3 ARISTOTELES/scripts/nota_gancho.py --testar

Quatro propriedades, de 0 a 100: CONCRETO (número, nome, coisa que se vê), VOCÊ (fala com quem assiste), TENSÃO
(pergunta, contraste com "mas", algo a perder ou algo que parece errado) e CURTO (até 12 palavras = 100). A nota é
60% a média + 40% a PIOR propriedade: gancho vaza pelo elo mais fraco, então um gancho bom em três e zerado em uma
não passa. Em história contada em terceira pessoa (novela, conto), use --sem-voce: a propriedade VOCÊ sai da conta. Falhas cortam: saudação, promessa vazia, resumo de episódio anterior e palavra que derruba o alcance
(as mesmas do HERGÉ 8.24). A nota é um filtro para cortar os fracos ANTES de gravar; quem decide entre os finalistas
é o público (teste A/B ou o Reel de teste), nunca o script.

Ideia de origem, reescrita: Jakeschincariol/youtube-agent-skill (MIT, hookscore.py: cinco propriedades e o elo mais
fraco, com regex de inglês) e VincFreitas/projeto-canais (PolyForm Shield 1.0.0, só a ideia: até 12 a 14 palavras,
aberturas genéricas, tensão). Biblioteca padrão; nada de rede.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _roteiro as R  # noqa: E402

CORTE = 60  # abaixo disso o gancho não vai para o teste

VOCE = re.compile(r"\b(voce|voces|seu|sua|seus|suas|te|teu|tua|contigo|repara|olha|imagina|escuta|lembra|presta)\b")
RISCO = re.compile(r"\b(perde\w*|sum\w+|nunca|ninguem|sozinh\w+|tarde|ultim\w+|antes que|cuidado|perig\w+|erro|errad\w+|"
                   r"proibid\w+|medo|preso|presa|escuro|sangr\w+|dor|doi|machuc\w+|fica sem|vai pagar|custa|caro|"
                   r"nao (abre|olha|atende|vira|desliga|sai|responde)|levad\w+|nao voltou|alguem|atras de|sem barulho)\b")
LACUNA = re.compile(r"\?|\b(mas|so que|por que|porque ninguem|o que|quem|qual|quantas|quantos|como|ninguem sabe|"
                    r"segredo|na verdade|parece|deveria|nao era|ja tava|ja estava|sozinha|sozinho|de novo|ainda)\b")
CONCRETO_PALAVRAS = re.compile(r"\b(luz|porta|escada|elevador|espelho|tv|janela|celular|chinelo|oculos|sala|quarto|"
                               r"casa|carro|rua|predio|andar|mao|olho|rosto|boca|cama|telefone|foto|vidro|chave|copo|"
                               r"agua|pao|dinheiro|real|reais|minuto|segundo|hora|noite|dia|ano|metro|quilo|vo|mae|pai|irmao|irma|filho|filha)\b")
GENERICAS = ["oi", "ola", "fala galera", "e ai", "hoje eu", "hoje vamos", "hoje vou", "neste video", "nesse video",
             "no video de hoje", "voce sabia", "sabia que", "bem-vindo", "bem vindo", "vamos falar", "eu trago"]
VAZIAS = ["voce nao vai acreditar", "fica ate o final", "assista ate o final", "isso vai mudar sua vida", "ninguem fala disso"]
RESUMO = ["no episodio anterior", "na vespera", "parte dois", "parte 2", "continuando", "como eu disse"]
DERRUBA = re.compile(r"\b(morreu|morte|morto|morta|mortos|matou|matar|mataram|assassin\w*|cadaver\w*|suicid\w*|se matou)\b")


def nota(gancho, sem_voce=False):
    g = R.sem_acento(gancho)
    pw = R.palavras(gancho)
    n = len(pw)
    falhas = []
    if any(g.startswith(a) for a in GENERICAS):
        falhas.append("abre com saudação ou fórmula gasta")
    for v in VAZIAS:
        if v in g:
            falhas.append("promessa vazia (\"%s\")" % v)
    for r_ in RESUMO:
        if g.startswith(r_) or (" " + r_) in g[:40]:
            falhas.append("resumo no gancho (\"%s\"): a recompensa do voto vai na 2ª fala ou na tela" % r_)
    m = DERRUBA.search(g)
    if m:
        falhas.append("palavra que derruba o alcance: \"%s\" (troque por \"foi levado\", \"sumiu\", \"não voltou\")" % m.group(0))
    # CONCRETO: número, nome próprio no meio da frase, coisa que se vê
    numeros = len(re.findall(r"\d", gancho)) + len(re.findall(r"\b(dois|duas|tres|quatro|cinco|seis|sete|oito|nove|dez|onze|doze|cem|mil)\b", g))
    nomes = sum(1 for i, w in enumerate(pw) if i > 0 and w[:1].isupper() and not pw[i - 1].endswith(tuple(".?!")))
    coisas = len(CONCRETO_PALAVRAS.findall(g))
    concreto = min(100, 35 * min(numeros, 1) + 25 * min(nomes, 2) + 25 * min(coisas, 3))
    voce = 100 if VOCE.search(g[: max(1, len(g) // 2 + 20)]) else (60 if VOCE.search(g) else 0)
    riscos = len(RISCO.findall(g))
    lacunas = len(LACUNA.findall(g))
    tem_mas = bool(re.search(r"\b(mas|so que)\b", g))
    tensao = min(100, 75 * tem_mas + 50 * (lacunas - tem_mas) + 45 * riscos)
    if n <= 12:
        curto = 100
    elif n <= 14:
        curto = 75
    elif n <= 20:
        curto = 40
    else:
        curto = 10
    props = {"concreto": concreto, "voce": voce, "tensao": tensao, "curto": curto}
    if sem_voce:
        props.pop("voce")
    media = sum(props.values()) / float(len(props))
    pior = min(props, key=props.get)
    total = round(0.6 * media + 0.4 * props[pior])
    if falhas:
        total = min(total, 30)
    return {"gancho": gancho, "palavras": n, "propriedades": props, "pior": pior, "nota": total,
            "passa": total >= CORTE and not falhas, "falhas": falhas, "conserto": CONSERTO[pior]}


CONSERTO = {
    "concreto": "ponha uma coisa que se vê ou um número no gancho (\"os óculos da vó\", \"nono andar\", \"às onze\")",
    "voce": "fale com quem assiste: \"você\", \"repara\", \"olha\" na primeira metade da frase",
    "tensao": "abra uma pergunta ou um contraste que só o vídeo fecha (\"mas\", \"quantas cabeças?\", algo que não devia estar lá) ou diga o que se perde",
    "curto": "corte até 12 palavras: uma ideia só, o resto vai para a 2ª fala",
}


NOMES = {"concreto": "concreto", "voce": "você", "tensao": "tensão", "curto": "curto"}


def ler_lista(a):
    if a[0] == "--arquivo":
        with open(a[1], encoding="utf-8-sig") as f:
            return [l.strip() for l in f if l.strip() and not l.lstrip().startswith("#")], a[2:]
    if a[0] == "--roteiro":
        d = R.ler_arquivo(a[1])
        return [d["linhas"][0]["texto"]] if d["linhas"] else [], a[2:]
    resto = [x for x in a if not x.startswith("--")]
    return resto, [x for x in a if x.startswith("--")]


def imprimir(rs):
    rs = sorted(rs, key=lambda r: -r["nota"])
    print("ARISTÓTELES · nota_gancho (corte em %d; quem decide entre os finalistas é o público)" % CORTE)
    for i, r in enumerate(rs, 1):
        p = r["propriedades"]
        print("%d. %3d %s  \"%s\" (%d palavras)" % (i, r["nota"], "PASSA" if r["passa"] else "CORTA", r["gancho"], r["palavras"]))
        print("     " + " · ".join("%s %d" % (NOMES[k], v) for k, v in p.items()) + " · elo mais fraco: %s" % NOMES[r["pior"]])
        for f in r["falhas"]:
            print("     FALHA: %s" % f)
        if not r["passa"] or r["propriedades"][r["pior"]] < 50:
            print("     conserto: %s" % r["conserto"])


def testar():
    casos = [
        ("Oi gente, hoje eu vou contar uma história de terror.", lambda r: not r["passa"] and r["falhas"], "saudação corta"),
        ("Repara nos óculos da vó. Quantas cabeças você conta?", lambda r: r["passa"], "gancho do EP. 1 passa"),
        ("A luz lá de baixo acendeu. Mas você nem pisou na escada.", lambda r: r["passa"], "gancho do EP. 3 passa"),
        ("Ele morreu na escada do prédio.", lambda r: not r["passa"] and any("derruba" in f for f in r["falhas"]), "palavra que derruba"),
        ("No episódio anterior, a vó ligou.", lambda r: not r["passa"], "resumo corta"),
        ("A vó parou de sorrir. Mas não tem ninguém atrás dela.", lambda r: not r["passa"], "terceira pessoa sem --sem-voce cai no elo VOCÊ"),
        ("Isso é muito interessante e vai te ajudar bastante no seu dia a dia de várias formas diferentes.",
         lambda r: not r["passa"], "gancho mole e longo corta"),
    ]
    ok = 0
    for g, conf, nome in casos:
        r = nota(g)
        if conf(r):
            ok += 1
        else:
            print("FALHOU: %s -> %s" % (nome, json.dumps(r, ensure_ascii=False)))
    a, b = nota("Repara nos óculos da vó. Quantas cabeças você conta?"), nota("Você não vai acreditar no que aconteceu.")
    if a["nota"] > b["nota"]:
        ok += 1
    else:
        print("FALHOU: ordem")
    if nota("A vó parou de sorrir. Mas não tem ninguém atrás dela.", sem_voce=True)["passa"]:
        ok += 1
    else:
        print("FALHOU: --sem-voce")
    print("nota_gancho --testar: %d de %d" % (ok, len(casos) + 2))
    return ok == len(casos) + 2


def main(a):
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if a[0] == "--testar":
        return 0 if testar() else 1
    lista, resto = ler_lista(a)
    rs = [nota(g, "--sem-voce" in a) for g in lista]
    if "--json" in resto or "--json" in a:
        print(json.dumps(rs, ensure_ascii=False, indent=1))
    else:
        imprimir(rs)
    return 0 if any(r["passa"] for r in rs) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
