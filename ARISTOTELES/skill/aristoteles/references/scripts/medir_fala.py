#!/usr/bin/env python3
"""ARISTÓTELES · medir_fala.py — mede se o roteiro funciona falado, em português do Brasil.

  python3 ARISTOTELES/scripts/medir_fala.py roteiro.txt [--duracao 75] [--ritmo 2.6] [--pronuncia pronuncia.json] [--json]
      Palavras faladas (sem as anotações "#", as pausas e os nomes de quem fala), tempo estimado com as pausas,
      tempo por personagem, frase sem fôlego, número e sigla que a voz pode ler errado (sem leitura no mapa de
      pronúncia), vícios de texto de IA em pt-BR, conectivo de escrita, "não é X, é Y", trio forçado, palavra repetida
      perto (eco), travessão demais e abertura genérica. Com --duracao, diz quantas palavras cabem (orçamento).
  python3 ARISTOTELES/scripts/medir_fala.py --testar

Saída: FALHA (não grava assim), AVISO (olhe e decida) e INFO. Código de saída 1 se houver FALHA.
O que ele NÃO mede: se a frase é verdadeira, se soa como quem fala (voz do canal) e se "qualquer criador diria isso
sobre qualquer assunto" (o teste da troca): isso é leitura sua, em voz alta (ARISTÓTELES, seção 10).

Ideias de origem, reescritas: ThomasPraun/spoken-script (MIT: orçamento de palavras, passada oral, número como se fala,
vícios de IA em inglês) e VincFreitas/projeto-canais (PolyForm Shield 1.0.0, só a ideia: lista de vícios em pt-BR,
mapa de pronúncia). Biblioteca padrão; nada de rede.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _roteiro as R  # noqa: E402

RITMO = 2.6            # palavras por segundo de fala (≈156 por minuto; o HERGÉ aceita de 2,4 a 3,8)
FOLEGO = 18            # palavras sem vírgula nem ponto: acima disso, o narrador fica sem ar
FRASE_FALHA = 30
ECO_JANELA = 8         # a mesma palavra de conteúdo duas vezes em 8 palavras soa a tropeço
TRAVESSAO_POR_100 = 1.0

ABERTURAS = ["oi", "ola", "fala galera", "e ai galera", "hoje eu", "hoje vamos", "hoje vou", "neste video", "nesse video",
             "no video de hoje", "voce sabia", "sabia que", "bem-vindo", "bem vindo", "seja bem-vindo", "vamos falar",
             "eu trago", "trago pra voces", "antes de comecar"]
PROMESSA_VAZIA = ["voce nao vai acreditar", "fica ate o final", "assista ate o final", "isso vai mudar sua vida",
                  "ninguem esta falando sobre isso"]
# vícios de texto de IA em português (lista da casa; cada um denuncia texto genérico)
VICIOS = [
    (r"\bmergulh(e|ar|ando|emos|ou)\b", "mergulhar (no tema)"),
    (r"\bdesvend(e|ar|amos|ando|ou)\b", "desvendar"),
    (r"\bdesbrav(e|ar|amos|ando)\b", "desbravar"),
    (r"\bno (vasto |fascinante |incrivel |complexo )?(mundo|universo) d[aeo]s?\b", "\"no mundo de...\""),
    (r"\b(fascinante|intrigante|incrivel|verdadeira) jornada\b", "\"jornada fascinante\""),
    (r"\bprepare-se para\b", "\"prepare-se para\""),
    (r"\bvamos explorar\b", "\"vamos explorar\""),
    (r"\bem um mundo (onde|em que)\b", "\"em um mundo onde\""),
    (r"\b(e|se torna) crucial\b", "\"é crucial\""),
    (r"\bnos dias (de hoje|atuais)\b", "\"nos dias de hoje\""),
    (r"\bvale (a pena )?ressaltar\b", "\"vale ressaltar\""),
    (r"\b(e )?importante (destacar|lembrar|ressaltar|notar)\b", "\"é importante destacar\""),
    (r"\bem suma\b", "\"em suma\""),
    (r"\bem ultima analise\b", "\"em última análise\""),
    (r"\bnao e (apenas|so|somente) [^.?!]{1,60}?[,;:—-] ?(e|mas)\b", "\"não é apenas X, é Y\""),
    (r"\bmais do que (um|uma) [^.?!]{1,40}?, (e|um|uma)\b", "\"mais do que X, é Y\""),
    (r"\bcada vez mais\b", "\"cada vez mais\""),
    (r"\bsem sombra de duvida\b", "\"sem sombra de dúvida\""),
    (r"\bo segredo (esta|e)\b", "\"o segredo está em\""),
    (r"\b(potencializ|alavanc)\w+\b", "potencializar/alavancar"),
    (r"\bdelve|tapestry|in today's|it's not just\b", "clichê de IA em inglês"),
]
# conectivos de escrita: na fala, soam a texto lido
ESCRITA = ["porem", "todavia", "contudo", "no entanto", "alem disso", "ademais", "outrossim", "dessa forma", "desse modo",
           "sendo assim", "portanto", "por conseguinte", "conforme mencionado", "a fim de", "por sua vez", "haja vista"]
PARADAS = set("a o as os um uma uns umas de da do das dos e é em no na nos nas pra pro para por com que se seu sua não nao "
              "mais mas já ja tá ta tem foi era ser ter ele ela eles elas você voce vocês voces eu me te lhe isso isto esse essa "
              "aquele aquela aqui ali lá la então entao só so também tambem muito pouco quando onde como porque ao à às "
              "num numa sem até ate depois antes ainda vai vou vão vao está esta estão estao".split())
SIGLA = re.compile(r"\b[A-ZÁÉÍÓÚÂÊÔÃÕÇ]{2,6}\b")
NUMERO = re.compile(r"\d+(?:[.,:/]\d+)*\s?(?:%|km/h|km|kg|mg|ml|m|h|min|s|°c|°)?", re.I)


def _achado(nivel, linha, oque, como):
    return {"nivel": nivel, "linha": linha, "o_que": oque, "como_consertar": como}


def medir(dados, duracao=None, ritmo=RITMO, pronuncia=None):
    pronuncia = pronuncia or {}
    linhas = dados["linhas"]
    achados, por_quem, siglas = [], {}, {}
    total_palavras, total_pausa = 0, 0.0
    texto_todo = " ".join(l["texto"] for l in linhas)
    for l in linhas:
        t, n = l["texto"], l["n"]
        pw = R.palavras(t)
        total_palavras += len(pw)
        total_pausa += l.get("pausa") or 0.0
        q = por_quem.setdefault(l["quem"], {"falas": 0, "palavras": 0})
        q["falas"] += 1
        q["palavras"] += len(pw)
        tn = R.sem_acento(t)
        for f in R.frases(t):
            pedacos = re.split(r"[,;:—–()…]|\.\.\.", f)
            maior = max((len(R.palavras(p)) for p in pedacos), default=0)
            fp = len(R.palavras(f))
            if fp > FRASE_FALHA:
                achados.append(_achado("FALHA", n, "frase de %d palavras" % fp, "quebre em duas ou três; na fala, uma ideia por frase"))
            elif maior > FOLEGO:
                achados.append(_achado("AVISO", n, "%d palavras sem pausa (fôlego)" % maior, "ponha vírgula onde se respira, ou corte"))
        for m in NUMERO.finditer(t):
            alvo = m.group(0).strip()
            if alvo and alvo not in pronuncia and not any(alvo in k for k in pronuncia):
                achados.append(_achado("AVISO", n, "número em algarismo: \"%s\"" % alvo,
                                       "escreva como se fala (\"mil novecentos e setenta\") ou ponha a leitura no mapa de pronúncia"))
        for m in SIGLA.finditer(t):
            s = m.group(0)
            if s not in pronuncia and s not in ("EP", "OK"):
                siglas.setdefault(s, []).append(n)
        for padrao, nome in VICIOS:
            if re.search(padrao, tn):
                achados.append(_achado("AVISO", n, "vício de texto de IA: %s" % nome, "diga a coisa concreta que está por trás, com as suas palavras"))
        for c in ESCRITA:
            if re.search(r"\b%s\b" % re.escape(c), tn):
                achados.append(_achado("AVISO", n, "conectivo de escrita: \"%s\"" % c, "na fala: \"mas\", \"então\", \"só que\", \"e aí\""))
        trio = re.search(r"\b(\w{4,}), (\w{4,}) e (\w{4,})\b", tn)
        if trio and not re.search(r"\d", trio.group(0)):
            achados.append(_achado("INFO", n, "lista de três: \"%s\"" % trio.group(0),
                                   "trio de enfeite é marca de texto de IA; se os três não são necessários, fique com o mais forte"))
        conteudo = [w for w in (R.sem_acento(x) for x in pw) if w not in PARADAS and len(w) > 3]
        vistos = {}
        for i, w in enumerate(conteudo):
            if w in vistos and i - vistos[w] <= ECO_JANELA and w not in ("nada", "tudo", "nunca"):
                achados.append(_achado("INFO", n, "eco: \"%s\" duas vezes perto" % w,
                                       "repetição de propósito (ritmo) passa; sem propósito, troque uma"))
                break
            vistos[w] = i
    for s, ns in siglas.items():
        achados.append(_achado("INFO", ns[0], "sigla ou palavra em maiúsculas: \"%s\" (%d vez(es))" % (s, len(ns)),
                               "a voz lê letra por letra ou como palavra? diga no mapa de pronúncia (a legenda continua igual)"))
    if linhas:
        primeira = R.sem_acento(linhas[0]["texto"])
        for a in ABERTURAS:
            if primeira.startswith(a) or primeira.startswith(a + ","):
                achados.append(_achado("FALHA", 1, "abertura genérica: \"%s\"" % a, "comece pelo fato mais estranho ou pela quebra; nada de saudação"))
                break
        for p in PROMESSA_VAZIA:
            if p in R.sem_acento(" ".join(l["texto"] for l in linhas[:3])):
                achados.append(_achado("FALHA", 1, "promessa vazia: \"%s\"" % p, "troque pela promessa concreta: o que a pessoa vai ver ou saber"))
    trav = texto_todo.count("—") + texto_todo.count(" – ")
    if total_palavras and trav * 100.0 / total_palavras > TRAVESSAO_POR_100:
        achados.append(_achado("AVISO", None, "%d travessões em %d palavras" % (trav, total_palavras),
                               "travessão em excesso é marca de texto de IA e a voz não lê; use ponto ou vírgula"))
    fala_s = total_palavras / ritmo if ritmo else 0
    tempo = fala_s + total_pausa
    res = {"palavras": total_palavras, "ritmo_ps": ritmo, "fala_s": round(fala_s, 1), "pausas_s": round(total_pausa, 1),
           "tempo_estimado_s": round(tempo, 1), "por_quem": por_quem}
    if duracao:
        cabem = int((duracao - total_pausa) * ritmo)
        res["orcamento"] = {"duracao_s": duracao, "palavras_que_cabem": cabem, "sobra": cabem - total_palavras}
        if total_palavras > cabem * 1.10:
            achados.append(_achado("FALHA", None, "passou do tempo: %d palavras para %d que cabem em %d s" % (total_palavras, cabem, duracao),
                                   "corte %d palavras (ou fale mais rápido, o que atropela)" % (total_palavras - cabem)))
        elif total_palavras < cabem * 0.80:
            achados.append(_achado("AVISO", None, "sobra tempo: %d palavras para %d que cabem" % (total_palavras, cabem),
                                   "ou o vídeo fica arrastado (pausas demais), ou falta um passo da história"))
    res["achados"] = achados
    res["falhas"] = sum(1 for a in achados if a["nivel"] == "FALHA")
    res["avisos"] = sum(1 for a in achados if a["nivel"] == "AVISO")
    return res


def imprimir(res, nome=""):
    print("ARISTÓTELES · medir_fala · %s" % nome)
    print("  %d palavras faladas, %.1f s de fala a %.2f por segundo + %.1f s de pausa = %.1f s" % (
        res["palavras"], res["fala_s"], res["ritmo_ps"], res["pausas_s"], res["tempo_estimado_s"]))
    if "orcamento" in res:
        o = res["orcamento"]
        print("  orçamento para %d s: %d palavras (%+d)" % (o["duracao_s"], o["palavras_que_cabem"], o["sobra"]))
    for quem, q in res["por_quem"].items():
        print("  %s: %d falas, %d palavras (~%.0f s)" % (quem, q["falas"], q["palavras"], q["palavras"] / res["ritmo_ps"]))
    for a in res["achados"]:
        onde = "linha %d" % a["linha"] if a["linha"] else "geral"
        print("  %s (%s): %s. %s" % (a["nivel"], onde, a["o_que"], a["como_consertar"]))
    print("  resultado: %d falha(s), %d aviso(s)" % (res["falhas"], res["avisos"]))


def testar():
    ok = 0
    casos = [
        ("Oi, gente! Hoje eu vou falar de um tema fascinante.", lambda r: r["falhas"] >= 1, "abertura genérica é falha"),
        ("A luz acendeu. Mas você nem pisou na escada.", lambda r: r["falhas"] == 0 and r["avisos"] == 0, "frase limpa passa"),
        ("Vamos mergulhar no fascinante mundo dos polvos.", lambda r: any("IA" in a["o_que"] for a in r["achados"]), "vício de IA"),
        ("Não é apenas um prédio, é uma armadilha.", lambda r: any("não é apenas" in a["o_que"] for a in r["achados"]), "não é X, é Y"),
        ("Em 1970 a NASA mudou tudo.", lambda r: sum(1 for a in r["achados"] if "algarismo" in a["o_que"] or "sigla" in a["o_que"]) == 2, "número e sigla"),
        ("Porém, a mãe dela ligou.", lambda r: any("escrita" in a["o_que"] for a in r["achados"]), "conectivo de escrita"),
        ("# serie: teste\nVó: Reflexo não mente.\n[pausa 0.8]\nVocê solta o ar.",
         lambda r: r["por_quem"].get("Vó", {}).get("palavras") == 3 and r["pausas_s"] == 0.8 and r["palavras"] == 7, "nome, pausa e anotação fora da conta"),
        ("1\n00:00:00,000 --> 00:00:02,000\nRepara nos óculos.\n\n2\n00:00:02,000 --> 00:00:04,000\nQuantas cabeças?\n",
         lambda r: r["palavras"] == 5, "lê legenda .srt"),
        ("Essa frase vai seguindo sem parar nem respirar porque o narrador quis colocar tudo de uma vez só no mesmo fôlego até acabar.",
         lambda r: any("fôlego" in a["o_que"] for a in r["achados"]), "fôlego"),
    ]
    for texto, conf, nome in casos:
        r = medir(R.ler(texto, "teste.srt" if "-->" in texto else "teste.txt"))
        if conf(r):
            ok += 1
        else:
            print("FALHOU: %s -> %s" % (nome, json.dumps(r, ensure_ascii=False)[:400]))
    r = medir(R.ler("palavra " * 300), duracao=60)
    if any(a["nivel"] == "FALHA" and "passou do tempo" in a["o_que"] for a in r["achados"]):
        ok += 1
    else:
        print("FALHOU: orçamento")
    r = medir(R.ler("Em 1970 tudo mudou."), pronuncia={"1970": "mil novecentos e setenta"})
    if not any("algarismo" in a["o_que"] for a in r["achados"]):
        ok += 1
    else:
        print("FALHOU: mapa de pronúncia")
    total = len(casos) + 2
    print("medir_fala --testar: %d de %d" % (ok, total))
    return ok == total


def main(a):
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if a[0] == "--testar":
        return 0 if testar() else 1
    arq, dur, ritmo, pron, como_json = a[0], None, RITMO, {}, False
    i = 1
    while i < len(a):
        if a[i] == "--duracao":
            dur = float(a[i + 1]); i += 2
        elif a[i] == "--ritmo":
            ritmo = float(a[i + 1].replace(",", ".")); i += 2
        elif a[i] == "--pronuncia":
            with open(a[i + 1], encoding="utf-8") as f:
                pron = json.load(f)
            i += 2
        elif a[i] == "--json":
            como_json = True; i += 1
        else:
            print("opção desconhecida: %s" % a[i]); return 2
    res = medir(R.ler_arquivo(arq), dur, ritmo, pron)
    if como_json:
        print(json.dumps(res, ensure_ascii=False, indent=1))
    else:
        imprimir(res, os.path.basename(arq))
    return 1 if res["falhas"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
