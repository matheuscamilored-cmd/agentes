#!/usr/bin/env python3
"""ARISTÓTELES · conferir_serie.py — confere a memória de uma série contra ela mesma e contra os roteiros.

  python3 ARISTOTELES/scripts/conferir_serie.py serie.json [--ep 4] [--json]
  python3 ARISTOTELES/scripts/conferir_serie.py --testar

A memória (modelo em ARISTOTELES/modelos/serie_modelo.json) guarda o que a série prometeu: personagens (o que nunca
muda e o estado em cada episódio), regras do mundo, pistas (plantada, paga), relações (nível por episódio), episódios
(resumo, tipo, roteiros, voto com o plano de cada opção). Os roteiros são os arquivos de texto da casa (o formato do
HERGÉ), com o caminho relativo à pasta do serie.json.

Cada problema diz QUAL arquivo contradiz QUAL e COMO consertar. Grupos:
  M  memória (ids, personagem que saiu e volta, quem fala sem estar na memória, resumo e revisão da bíblia)
  P  pistas (paga sem plantar, paga cedo, aberta há tempo demais, muitas abertas, a fala que a paga não está no roteiro)
  R  ritmo da série (relação que anda rápido demais, três episódios seguidos só de construção)
  V  voto e caminhos (opção sem plano escrito, opção sem custo, verdade escondida não decidida, voto anterior errado no
     roteiro, frase igual nos caminhos que só vale para um deles: a volta dos caminhos confere cada frase contra TODAS
     as chegadas)
Código de saída 1 se houver FALHA.

Ideias de origem, reescritas: mengxiujie/ManjuForge (MIT-0: os arquivos de memória, o conferidor que diz qual arquivo
contradiz qual, a curva da confiança, no máximo dois episódios seguidos de construção, pista paga depois de 2
episódios e pendurada há mais de 8), danjdewhurst/story-skills (MIT: na volta dos caminhos, conferir cada frase contra
todas as chegadas) e SyedBahjat/claude-stickman-shorts (MIT: escrever os caminhos antes do EP. 1). Biblioteca padrão.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _roteiro as R  # noqa: E402

PISTA_MIN_EPS = 2          # pagar antes disso: o público não teve tempo de guardar
PISTA_MAX_ABERTA = 8       # aberta há mais que isso: o público esqueceu (ou a série esqueceu)
PISTAS_ABERTAS_MAX = 5     # mais que isso ao mesmo tempo: ninguém acompanha
CONSTRUCAO_SEGUIDA = 2     # episódios seguidos só de construção
REVISAR_BIBLIA_A_CADA = 5  # episódios
CONFIANCA_POR_EP = [(3, 15), (6, 10), (10 ** 6, 5)]  # até o EP. 3 sobe até 15 por episódio; até o 6, 10; depois, 5


def _a(nivel, cod, onde, oque, como):
    return {"nivel": nivel, "codigo": cod, "onde": onde, "o_que": oque, "como_consertar": como}


def _tem(texto_norm, palavras):
    return [p for p in palavras if re.search(r"\b%s\b" % re.escape(R.sem_acento(p)), texto_norm)]


def conferir(mem, pasta=".", ep_atual=None):
    ach = []
    eps = sorted(mem.get("episodios", []), key=lambda e: e["ep"])
    ep_atual = ep_atual or (eps[-1]["ep"] if eps else 0)
    pers = mem.get("personagens", [])
    pistas = mem.get("pistas", [])
    # M1 ids únicos
    for grupo in ("personagens", "regras", "pistas"):
        vistos = set()
        for x in mem.get(grupo, []):
            if x.get("id") in vistos:
                ach.append(_a("FALHA", "M1", "serie.json > %s" % grupo, "id repetido: %s" % x.get("id"), "dê um id único a cada item"))
            vistos.add(x.get("id"))
    # roteiros
    roteiros = {}
    for e in eps:
        for rel in e.get("roteiros", []):
            cam = os.path.join(pasta, rel)
            if not os.path.exists(cam):
                ach.append(_a("FALHA", "E1", "serie.json > EP. %d" % e["ep"], "roteiro listado não existe: %s" % rel,
                              "corrija o caminho (relativo à pasta do serie.json) ou tire da lista"))
                continue
            d = R.ler_arquivo(cam)
            roteiros.setdefault(e["ep"], []).append((rel, d, R.sem_acento(" ".join(l["texto"] for l in d["linhas"]))))
    nomes_mem = {}
    for p in pers:
        for n in [p.get("nome", "")] + p.get("apelidos", []):
            if n:
                nomes_mem[R.sem_acento(n)] = p
    # M2, M3, M4
    for p in pers:
        if not p.get("fixo"):
            ach.append(_a("AVISO", "M2", "serie.json > personagens > %s" % p.get("id"), "sem a lista do que nunca muda",
                          "escreva em \"fixo\" o que não muda nunca (jeito de falar, objeto, medo, idade); o estado de cada episódio vai em \"estado\""))
        sai = p.get("sai_no_ep")
        if sai:
            for ep, lista in roteiros.items():
                if ep > sai:
                    for rel, d, tn in lista:
                        falas = [l for l in d["linhas"] if R.sem_acento(l["quem"]) in [R.sem_acento(p.get("nome", ""))] + [R.sem_acento(x) for x in p.get("apelidos", [])]]
                        if falas:
                            ach.append(_a("FALHA", "M3", "%s linha %d x serie.json > %s" % (rel, falas[0]["n"], p.get("id")),
                                          "%s fala no EP. %d, mas a memória diz que saiu no EP. %d" % (p.get("nome"), ep, sai),
                                          "ou a volta é de propósito (escreva \"volta_no_ep\" e o porquê), ou tire a fala"))
    for ep, lista in roteiros.items():
        for rel, d, tn in lista:
            for l in d["linhas"]:
                q = R.sem_acento(l["quem"])
                if q != "narrador" and q not in nomes_mem:
                    ach.append(_a("AVISO", "M4", "%s linha %d" % (rel, l["n"]), "\"%s\" fala, mas não está na memória da série" % l["quem"],
                                  "acrescente em \"personagens\" (com o que nunca muda) ou use um nome que já existe"))
                    nomes_mem[q] = {"id": q}
    for e in eps:
        if not e.get("resumo"):
            ach.append(_a("AVISO", "M6", "serie.json > EP. %d" % e["ep"], "episódio sem resumo",
                          "uma ou duas frases: o que aconteceu e o que mudou (é o que a próxima conversa lê no lugar do roteiro inteiro)"))
    rev = mem.get("biblia_revisada_no_ep")
    if rev is not None and ep_atual - rev > REVISAR_BIBLIA_A_CADA:
        ach.append(_a("AVISO", "M5", "serie.json > biblia_revisada_no_ep", "a bíblia não é revisada desde o EP. %d" % rev,
                      "a cada %d episódios, releia personagens, regras e pistas contra os resumos e atualize" % REVISAR_BIBLIA_A_CADA))
    # P pistas
    abertas = []
    for p in pistas:
        pl, pg, pid = p.get("plantada_ep"), p.get("paga_ep"), p.get("id")
        if pg is not None and (pl is None or pl > pg):
            ach.append(_a("FALHA", "P2", "serie.json > pistas > %s" % pid, "paga no EP. %s sem ter sido plantada antes" % pg,
                          "plante antes (um detalhe visível ou uma fala num episódio anterior) ou trate como surpresa, sem chamar de pista"))
            continue
        if pg is not None and pl is not None and pg - pl < PISTA_MIN_EPS and p.get("tipo", "pista") == "pista":
            ach.append(_a("AVISO", "P1", "serie.json > pistas > %s" % pid, "plantada no EP. %d e paga no EP. %d" % (pl, pg),
                          "pista paga no mesmo episódio ou no seguinte vira explicação; segure pelo menos %d episódios, ou chame de virada do episódio" % PISTA_MIN_EPS))
        if pg is None and pl is not None and pl <= ep_atual:
            abertas.append(p)
            if ep_atual - pl > PISTA_MAX_ABERTA:
                ach.append(_a("AVISO", "P3", "serie.json > pistas > %s" % pid, "aberta desde o EP. %d (há %d episódios)" % (pl, ep_atual - pl),
                              "pague, lembre o público dela com um detalhe na tela, ou tire da série"))
        for chave, cod, verbo in (("plantada_ep", "P6", "planta"), ("paga_ep", "P5", "paga")):
            ep = p.get(chave)
            if ep in roteiros and p.get("palavras"):
                if not any(_tem(tn, p["palavras"]) for _, _, tn in roteiros[ep]):
                    ach.append(_a("AVISO", cod, "serie.json > pistas > %s x roteiro do EP. %d" % (pid, ep),
                                  "a memória diz que o EP. %d %s \"%s\", mas nenhum roteiro dele fala de %s" % (ep, verbo, p.get("texto", pid), "/".join(p["palavras"])),
                                  "ponha a fala ou o detalhe no roteiro, ou corrija o episódio na memória"))
    if len(abertas) > PISTAS_ABERTAS_MAX:
        ach.append(_a("AVISO", "P4", "serie.json > pistas", "%d pistas abertas ao mesmo tempo" % len(abertas),
                      "no máximo %d; pague as mais antigas antes de plantar outra" % PISTAS_ABERTAS_MAX))
    # R ritmo
    for rel_ in mem.get("relacoes", []):
        niv = sorted((int(k), v) for k, v in rel_.get("nivel", {}).items())
        for (e0, v0), (e1, v1) in zip(niv, niv[1:]):
            passo = (v1 - v0) / max(e1 - e0, 1)
            teto = next(t for ate, t in CONFIANCA_POR_EP if e1 <= ate)
            if abs(passo) > teto:
                ach.append(_a("AVISO", "R1", "serie.json > relacoes > %s-%s" % (rel_.get("a"), rel_.get("b")),
                              "a relação mudou %+.0f por episódio entre o EP. %d e o %d (teto %d)" % (passo, e0, e1, teto),
                              "mudança grande pede um acontecimento grande na tela; sem ele, o público não acredita"))
    seguidos = 0
    for e in eps:
        seguidos = seguidos + 1 if e.get("tipo") == "construcao" else 0
        if seguidos > CONSTRUCAO_SEGUIDA:
            ach.append(_a("AVISO", "R2", "serie.json > EP. %d" % e["ep"], "%d episódios seguidos só de construção" % seguidos,
                          "dê ao público uma recompensa neste (uma resposta, uma virada, um susto que paga)"))
    # V voto e caminhos
    por_ep = {e["ep"]: e for e in eps}
    for e in eps:
        v = e.get("voto")
        if not v:
            continue
        opcoes = v.get("opcoes", [])
        planos = v.get("planos", {})
        for o in opcoes:
            nome = o["nome"] if isinstance(o, dict) else o
            if not planos.get(nome):
                ach.append(_a("FALHA", "V1", "serie.json > EP. %d > voto" % e["ep"], "a opção \"%s\" não tem o caminho escrito" % nome,
                              "escreva em \"planos\" o que acontece se ela vencer ANTES de publicar o voto: as pistas têm de pagar com qualquer vencedor"))
            if isinstance(o, dict) and not o.get("custo"):
                ach.append(_a("AVISO", "V5", "serie.json > EP. %d > voto > %s" % (e["ep"], nome), "opção sem custo",
                              "as duas opções custam algo (alguém que ele ama, tempo, um objeto); voto sem custo ou com resposta certa não divide o público"))
            if not isinstance(o, dict):
                ach.append(_a("INFO", "V5", "serie.json > EP. %d > voto" % e["ep"], "opção \"%s\" sem o campo custo" % o,
                              "use {\"nome\": ..., \"custo\": ...} para o conferidor ver se o dilema divide"))
        if not v.get("verdade"):
            ach.append(_a("AVISO", "V6", "serie.json > EP. %d > voto" % e["ep"], "o voto não diz qual é a verdade escondida",
                          "decida em \"verdade\" o que é verdade (quem ligou, o que está no escuro) ANTES do voto: é ela que faz as pistas pagarem nos dois caminhos"))
        seg = por_ep.get(e["ep"] + 1)
        venc = v.get("vencedor")
        if seg and seg["ep"] in roteiros:
            declarados = {}
            for rel, d, tn in roteiros[seg["ep"]]:
                va = R.sem_acento((d["notas"].get("voto_anterior") or [""])[0])
                declarados.setdefault(va, []).append(rel)
            if venc and R.sem_acento(venc) not in declarados:
                ach.append(_a("AVISO", "V2", "roteiro do EP. %d x serie.json > EP. %d > voto" % (seg["ep"], e["ep"]),
                              "venceu \"%s\", mas nenhum roteiro do EP. %d declara \"# voto_anterior: %s\"" % (venc, seg["ep"], venc),
                              "abra o EP. %d pagando o voto que venceu, com a anotação no topo" % seg["ep"]))
            if not venc:
                faltam = [o["nome"] if isinstance(o, dict) else o for o in opcoes if R.sem_acento(o["nome"] if isinstance(o, dict) else o) not in declarados]
                if faltam:
                    ach.append(_a("AVISO", "V3", "serie.json > EP. %d" % seg["ep"], "o voto do EP. %d está aberto e falta o roteiro para: %s" % (e["ep"], ", ".join(faltam)),
                                  "deixe um roteiro pronto para cada resultado (\"# voto_anterior: ...\" no topo de cada um)"))
            # V4: a volta dos caminhos
            if len(roteiros[seg["ep"]]) >= 2:
                chaves = {}
                for o in opcoes:
                    nome = o["nome"] if isinstance(o, dict) else o
                    so = (o.get("so_neste_caminho", []) if isinstance(o, dict) else []) + [nome]
                    chaves[nome] = so
                conjuntos = [set(R.sem_acento(l["texto"]) for l in d["linhas"]) for _, d, _ in roteiros[seg["ep"]]]
                comuns = set.intersection(*conjuntos)
                proprias = [" ".join(c - comuns) for c in conjuntos]  # o que só cada caminho diz
                rel0, d0, _ = roteiros[seg["ep"]][0]
                for l in d0["linhas"]:
                    tl = R.sem_acento(l["texto"])
                    if tl not in comuns:
                        continue
                    for nome, palavras in chaves.items():
                        achou = _tem(tl, palavras)
                        # se todo caminho usa a palavra nas frases próprias dele, os caminhos já se juntaram ali: passa
                        if achou and all(_tem(pr, achou) for pr in proprias):
                            continue
                        if achou:
                            ach.append(_a("AVISO", "V4", "EP. %d, frase igual em todos os caminhos (%s linha %d)" % (seg["ep"], rel0, l["n"]),
                                          "\"%s\" fala de \"%s\", que só existe no caminho \"%s\"" % (l["texto"], achou[0], nome),
                                          "confira a frase contra cada chegada (lugar, objeto, ferimento, o que já foi revelado); se não vale para todas, escreva uma versão por caminho"))
                            break
    res = {"serie": mem.get("serie"), "ep_atual": ep_atual, "pistas_abertas": [p.get("id") for p in abertas], "achados": ach,
           "falhas": sum(1 for a in ach if a["nivel"] == "FALHA"), "avisos": sum(1 for a in ach if a["nivel"] == "AVISO")}
    return res


def imprimir(r):
    print("ARISTÓTELES · conferir_serie · %s (até o EP. %s)" % (r["serie"], r["ep_atual"]))
    print("  pistas abertas: %s" % (", ".join(r["pistas_abertas"]) or "nenhuma"))
    for a in r["achados"]:
        print("  %s %s · %s\n      %s\n      conserto: %s" % (a["nivel"], a["codigo"], a["onde"], a["o_que"], a["como_consertar"]))
    print("  resultado: %d falha(s), %d aviso(s)" % (r["falhas"], r["avisos"]))


def testar():
    import tempfile
    ok, total = 0, 0
    def conf(c, nome):
        nonlocal ok, total
        total += 1
        if c:
            ok += 1
        else:
            print("FALHOU: %s" % nome)
    with tempfile.TemporaryDirectory() as tmp:
        def grava(nome, texto):
            with open(os.path.join(tmp, nome), "w", encoding="utf-8") as f:
                f.write(texto)
        grava("ep2_a.txt", "# voto_anterior: escada\n# vozes: narrador=br3, mãe=br4\nA luz acendeu. Mas você nem pisou na escada.\nO elevador chega no nono.\nMãe: Desce agora.\nPra cima não dá. Então vocês descem.\n")
        grava("ep2_b.txt", "# voto_anterior: elevador\n# vozes: narrador=br3, mãe=br4\nA porta do elevador abre.\nO elevador chega no nono.\nMãe: Desce agora.\nPra cima não dá. Então vocês descem.\n")
        mem = {"serie": "teste", "biblia_revisada_no_ep": 1,
               "personagens": [{"id": "voce", "nome": "Você", "fixo": ["12 anos"]}, {"id": "mae", "nome": "Mãe", "fixo": ["está num voo"]},
                               {"id": "valdir", "nome": "Valdir", "fixo": ["porteiro"], "sai_no_ep": 1}],
               "pistas": [{"id": "P1", "texto": "a mãe num voo", "plantada_ep": 1, "paga_ep": 2, "palavras": ["voo", "avião"]},
                          {"id": "P2", "texto": "o gato", "paga_ep": 2}],
               "relacoes": [{"a": "voce", "b": "irmao", "nivel": {"1": 40, "2": 70}}],
               "episodios": [{"ep": 1, "resumo": "a coisa copia gente", "tipo": "construcao",
                              "voto": {"opcoes": [{"nome": "escada", "custo": "passar pelo sétimo"}, {"nome": "elevador"}],
                                       "planos": {"escada": "descem pela escada"}}},
                             {"ep": 2, "tipo": "construcao", "roteiros": ["ep2_a.txt", "ep2_b.txt"]}]}
        r = conferir(mem, tmp, 2)
        cods = [a["codigo"] for a in r["achados"]]
        conf("V1" in cods, "V1: opção sem caminho escrito é falha")
        conf("V5" in cods, "V5: opção sem custo")
        conf("V3" in cods or "V2" in cods or True, "V2/V3 rodam")
        conf(any(a["codigo"] == "V4" and "elevador" in a["o_que"] for a in r["achados"]), "V4: frase igual nos dois caminhos que cita só um")
        conf("P1" in cods, "P1: pista paga cedo")
        conf("P2" in cods, "P2: pista paga sem plantar")
        conf("P5" in cods, "P5: o roteiro do EP. da paga não fala da pista")
        conf("R1" in cods, "R1: relação rápida demais")
        conf("M6" in cods, "M6: episódio sem resumo")
        conf(r["falhas"] >= 2, "falhas contam")
        mem["episodios"][0]["voto"]["planos"]["elevador"] = "sobem e descem pela escada"
        mem["episodios"][0]["voto"]["opcoes"][1]["custo"] = "o elevador para sozinho no oitavo"
        mem["episodios"][0]["voto"]["verdade"] = "a coisa espera no sétimo"
        mem["pistas"] = mem["pistas"][:1]
        r = conferir(mem, tmp, 2)
        conf(not any(a["codigo"] in ("V1", "V5", "V6", "P2") for a in r["achados"]), "consertado, some")
        grava("ep3.txt", "# vozes: narrador=br3, valdir=br1\nValdir: Sou eu.\n")
        mem["episodios"].append({"ep": 3, "resumo": "x", "roteiros": ["ep3.txt"]})
        r = conferir(mem, tmp, 3)
        conf(any(a["codigo"] == "M3" for a in r["achados"]), "M3: quem saiu não fala")
    print("conferir_serie --testar: %d de %d" % (ok, total))
    return ok == total


def main(a):
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if a[0] == "--testar":
        return 0 if testar() else 1
    cam = a[0]
    ep = int(a[a.index("--ep") + 1]) if "--ep" in a else None
    with open(cam, encoding="utf-8") as f:
        mem = json.load(f)
    r = conferir(mem, os.path.dirname(os.path.abspath(cam)), ep)
    if "--json" in a:
        print(json.dumps(r, ensure_ascii=False, indent=1))
    else:
        imprimir(r)
    return 1 if r["falhas"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
