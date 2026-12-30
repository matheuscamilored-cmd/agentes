#!/usr/bin/env python3
"""ATENA · conferir_curso.py — confere o plano de um curso (curso.json) antes de gravar qualquer aula.

Uso:
  python3 ATENA/scripts/conferir_curso.py curso.json [--json] [--publico iniciante|intermediario|avancado]
  python3 ATENA/scripts/conferir_curso.py --testar

O que confere (cada regra diz de onde veio; detalhe no prompt da ATENA, seções 8 e 9):
  C1  promessa e transformação escritas (o que a pessoa faz no fim que não fazia antes)
  C2  objetivo com verbo que se observa (Bloom revisado); "entender", "saber", "conhecer" reprovam
  C3  alinhamento nos dois sentidos: objetivo -> aula/atividade -> avaliação, e nada solto (alinhamento construtivo)
  C4  vídeo curto: acima de 6 min avisa, acima de 12 min reprova (Guo, Kim e Rubin, 2014, 6,9 milhões de sessões)
  C5  carga: no máximo 3 conceitos novos por aula (4 avisa, 5 ou mais reprova) (carga cognitiva)
  C6  prática de recuperação em todo módulo e retorno explicado, não só certo/errado (Dunlosky 2013; Yang 2021)
  C7  revisão espaçada: o que um módulo ensina volta em módulo seguinte (Cepeda 2008)
  C8  pré-requisitos existem, vêm antes e não andam em círculo
  C9  primeira vitória nos primeiros 15 minutos do curso (o que segura quem começa; MOOCs: 3,13% terminam)
  C10 truque de atenção só se carrega o conteúdo (detalhe sedutor atrapalha: 58 estudos, Sundararajan e Adesope 2020)
  C11 toda aula tem gancho (pergunta, previsão, caso) e o curso fecha com projeto ou tarefa real (Merrill 2002)
  C12 duração total perto da prometida (até 25% de diferença)
  C13 não é só vídeo: tem prática feita pela pessoa (Merrill: aplicação; Mayer: atividade gerativa)
  (v1.1, da revisão com a pesquisa de 30/12/2026)
  C14 mito de aprendizagem no texto do curso reprova (estilos VAK, Pashler 2008; pirâmide; "atenção de 8 s")
  C15 domínio antes de seguir: quiz do módulo com nota mínima e nova tentativa com outras perguntas
      (Kulik, Kulik e Bangert-Drowns 1990: 108 avaliações, ~0,52 DP; mais forte em quem está atrás)
  C16 exemplo resolvido antes da prática nos objetivos de aplicar para cima (Barbieri e colegas 2023: g = 0,48);
      para público avançado não se pede (reversão de expertise)
  C17 aula de vídeo fecha com pergunta sem olhar (Szpunar, Khan e Schacter 2013: mente vagando 19% contra 41%)
  C18 análise de tarefa com quem faz: passos, decisões e erros comuns (o especialista esquece ~70% das decisões
      quando explica; Sullivan e colegas 2014; Tofel-Grehl e Feldon 2013: g = 0,87)
  C19 teste com gente antes de gravar tudo: aula 1 e quiz com 3 a 5 pessoas do público (avaliação formativa;
      Lei 15.263/2025, art. 5, XVIII: testar com o público se a mensagem é entendida)

Nota: 100 - 12 por falha - 3 por aviso (mínimo 0). Pronto para gravar = 0 falhas.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _atena import nivel_bloom, ORDEM_BLOOM, achar_mitos  # noqa: E402

TIPOS_TRUQUE = {"previsao", "revelacao_atrasada", "lacuna", "contraste", "historia", "desafio", "erro_plantado",
                "pergunta_antes", "mistério", "misterio", "demonstracao"}
TIPOS_RECUPERACAO = {"recuperacao", "quiz", "teste", "flashcards", "explicar_sem_olhar"}
TIPOS_PRATICA = {"pratica", "projeto", "tarefa", "exercicio", "estudo_de_caso", "simulacao"} | TIPOS_RECUPERACAO


def _lista(x):
    return x if isinstance(x, list) else ([] if x in (None, "") else [x])


def conferir(curso, publico=None):
    falhas, avisos, notas = [], [], []

    def F(cod, msg):
        falhas.append(f"[{cod}] {msg}")

    def A(cod, msg):
        avisos.append(f"[{cod}] {msg}")

    publico = publico or (curso.get("publico") or {}).get("nivel", "iniciante")

    # C1 promessa
    if not (curso.get("promessa") or "").strip():
        F("C1", "sem promessa: escreva em uma frase o que a pessoa consegue fazer no fim")
    if not (curso.get("transformacao") or "").strip():
        A("C1", "sem 'transformacao': antes x depois, do jeito que o comprador diria")

    # C2 objetivos
    objetivos = {o.get("id"): o for o in curso.get("objetivos", [])}
    if not objetivos:
        F("C2", "nenhum objetivo de aprendizagem")
    niveis = {}
    for oid, o in objetivos.items():
        v, nivel, vago = nivel_bloom(o.get("texto", ""))
        if vago:
            F("C2", f"{oid}: '{o.get('texto','')}' usa '{v}', que não se observa; troque pelo que a pessoa FAZ "
                    f"(ex.: calcular, preencher, decidir)")
        elif nivel is None:
            A("C2", f"{oid}: verbo '{v}' fora da lista de Bloom da casa; confira se dá para observar")
        niveis[oid] = nivel
    if niveis and all(n in ("lembrar", "entender", None) for n in niveis.values()):
        A("C2", "todos os objetivos param em lembrar/entender: curso pago precisa de pelo menos um 'aplicar' ou acima")

    # percorrer módulos e aulas
    modulos = curso.get("modulos", [])
    ids_mod = [m.get("id") for m in modulos]
    ensinado_em = {}  # aula id -> índice do módulo
    cobre_aula, cobre_ativ, cobre_aval = set(), set(), set()
    minutos_total, minuto_corrido = 0.0, 0.0
    formatos = set()
    sem_gancho = []
    aulas_todas = {}
    for i, m in enumerate(modulos):
        tem_recup = False
        for a in m.get("aulas", []):
            aid = a.get("id")
            aulas_todas[aid] = i
            ensinado_em[aid] = i
            mins = float(a.get("minutos", 0) or 0)
            minutos_total += mins
            formatos.add(a.get("formato", "video"))
            for oid in _lista(a.get("objetivos")):
                if oid not in objetivos:
                    F("C3", f"{aid}: aponta para o objetivo '{oid}', que não existe")
                cobre_aula.add(oid)
            if not _lista(a.get("objetivos")) and not a.get("abertura"):
                A("C3", f"{aid} '{a.get('titulo','')}': aula sem objetivo (conteúdo sem destino; corte ou ligue)")
            # C4
            if a.get("formato", "video") == "video":
                if mins > 12:
                    F("C4", f"{aid}: vídeo de {mins:g} min; parta em pedaços de até 6 min")
                elif mins > 6:
                    A("C4", f"{aid}: vídeo de {mins:g} min; o engajamento mediano para em ~6 min")
            # C5
            n_conc = len(_lista(a.get("conceitos_novos")))
            lim = 3 if publico == "iniciante" else 4
            if n_conc >= lim + 2:
                F("C5", f"{aid}: {n_conc} conceitos novos numa aula; no máximo {lim} (divida ou ensine antes os nomes)")
            elif n_conc > lim:
                A("C5", f"{aid}: {n_conc} conceitos novos; o teto da casa é {lim} para público {publico}")
            # C10 truques
            for t in _lista(a.get("truques")):
                tipo = (t.get("tipo") if isinstance(t, dict) else str(t)) or ""
                liga = t.get("liga_ao_conteudo") if isinstance(t, dict) else None
                if liga is not True:
                    F("C10", f"{aid}: truque '{tipo}' sem 'liga_ao_conteudo': true; se não carrega o conteúdo, é "
                             f"detalhe sedutor e atrapalha (corte ou amarre ao objetivo)")
                if tipo and tipo not in TIPOS_TRUQUE:
                    A("C10", f"{aid}: truque '{tipo}' fora da lista da casa ({', '.join(sorted(TIPOS_TRUQUE))})")
            # C11 gancho
            if not (a.get("gancho") or "").strip():
                sem_gancho.append(aid)
            # atividade
            ativ = a.get("atividade")
            if ativ:
                tipo = ativ.get("tipo", "")
                if tipo in TIPOS_RECUPERACAO:
                    tem_recup = True
                if tipo in TIPOS_PRATICA:
                    formatos.add("pratica")
                for oid in _lista(ativ.get("objetivos")) or _lista(a.get("objetivos")):
                    cobre_ativ.add(oid)
            # primeira vitória
            minuto_corrido += mins
            a["_fim_min"] = minuto_corrido
        # avaliação do módulo
        av = m.get("avaliacao")
        if av:
            if av.get("tipo") in TIPOS_RECUPERACAO:
                tem_recup = True
            if av.get("feedback", "elaborado") == "certo_errado":
                A("C6", f"{m.get('id')}: retorno só certo/errado; explique por que (o retorno explicado ensina mais)")
            for oid in _lista(av.get("objetivos")):
                if oid not in objetivos:
                    F("C3", f"{m.get('id')}: avaliação aponta para '{oid}', que não existe")
                cobre_aval.add(oid)
            for q in av.get("questoes", []):
                if q.get("objetivo") and q["objetivo"] not in objetivos:
                    F("C3", f"{m.get('id')}: questão aponta para '{q['objetivo']}', que não existe")
                if q.get("objetivo"):
                    cobre_aval.add(q["objetivo"])
        if m.get("aulas") and not tem_recup and not m.get("sem_pratica_motivo"):
            F("C6", f"{m.get('id')} '{m.get('titulo','')}': módulo sem prática de recuperação (quiz, explicar sem "
                    f"olhar, cartões); reler não fixa")
        # C8 pré-requisitos
        for p in _lista(m.get("pre")):
            if p not in ids_mod:
                F("C8", f"{m.get('id')}: pré-requisito '{p}' não existe")
            elif ids_mod.index(p) >= i:
                F("C8", f"{m.get('id')}: pré-requisito '{p}' vem depois (ou é ele mesmo)")

    # projeto final
    pf = curso.get("projeto_final")
    if pf:
        formatos.add("pratica")
        for oid in _lista(pf.get("objetivos")):
            cobre_aval.add(oid)
            cobre_ativ.add(oid)
    else:
        A("C11", "sem projeto final ou tarefa real que junte os objetivos (integração, Merrill)")

    # C3 alinhamento ida
    for oid in objetivos:
        if oid not in cobre_aula and oid not in cobre_ativ:
            F("C3", f"{oid}: nenhum lugar do curso ensina ou pratica este objetivo")
        if oid not in cobre_aval:
            F("C3", f"{oid}: nenhuma avaliação mede este objetivo (sem medir, não se sabe se aprendeu)")

    # C7 espaçamento
    revisado = set()
    for i, m in enumerate(modulos):
        for a in m.get("aulas", []):
            for r in _lista(a.get("revisa")):
                if r in ensinado_em and ensinado_em[r] < i:
                    revisado.add(ensinado_em[r])
                elif r not in aulas_todas:
                    A("C7", f"{a.get('id')}: revisa '{r}', que não existe")
        for r in _lista((m.get("avaliacao") or {}).get("revisa")):
            if r in ensinado_em and ensinado_em[r] < i:
                revisado.add(ensinado_em[r])
    for i, m in enumerate(modulos[:-1]):
        if i not in revisado and m.get("aulas"):
            A("C7", f"{m.get('id')}: o que este módulo ensina não volta depois (ponha uma revisão curta "
                    f"num módulo seguinte)")

    # C9 primeira vitória
    pv = curso.get("primeira_vitoria") or {}
    if not pv:
        F("C9", "sem primeira vitória: algo que a pessoa consegue fazer nos primeiros 15 minutos")
    else:
        aid = pv.get("aula")
        fim = None
        for m in modulos:
            for a in m.get("aulas", []):
                if a.get("id") == aid:
                    fim = a["_fim_min"]
        if fim is None:
            F("C9", f"primeira vitória aponta para a aula '{aid}', que não existe")
        elif fim > 15:
            F("C9", f"primeira vitória só aos {fim:g} min; traga para os primeiros 15 min")

    # C11 gancho
    if sem_gancho:
        A("C11", f"{len(sem_gancho)} aula(s) sem gancho: {', '.join(sem_gancho[:8])}"
                 f"{' ...' if len(sem_gancho) > 8 else ''}")

    # C12 duração
    alvo = curso.get("duracao_alvo_min")
    if alvo:
        dif = abs(minutos_total - alvo) / alvo
        if dif > 0.25:
            A("C12", f"duração somada {minutos_total:g} min contra {alvo} prometidos ({dif:.0%} de diferença)")

    # C13 formatos
    if formatos <= {"video"}:
        F("C13", "o curso é só vídeo: ponha prática feita pela pessoa (tarefa, quiz, projeto)")

    for m in modulos:
        for a in m.get("aulas", []):
            a.pop("_fim_min", None)

    # C14 mitos de aprendizagem em qualquer texto do curso
    for trecho, msg in achar_mitos(json.dumps(curso, ensure_ascii=False)):
        F("C14", f"mito de aprendizagem ('{trecho}'): {msg}")

    # C15 domínio antes de seguir
    sem_dominio = []
    for m in modulos:
        av = m.get("avaliacao") or {}
        if av.get("tipo") in TIPOS_RECUPERACAO and av.get("tipo") != "explicar_sem_olhar":
            if not av.get("minimo") or not av.get("nova_tentativa"):
                sem_dominio.append(m.get("id"))
    if sem_dominio:
        A("C15", f"quiz sem nota mínima ou sem nova tentativa com outras perguntas em {', '.join(sem_dominio)}: "
                 f"peça ~80% para seguir e dê outra chance com perguntas novas (domínio antes de seguir)")

    # C16 exemplo resolvido antes de pedir que faça (não para o avançado)
    if publico != "avancado":
        sem_exemplo = []
        for m in modulos:
            for a in m.get("aulas", []):
                ativ = a.get("atividade") or {}
                sobe = any(niveis.get(o) in ("aplicar", "analisar", "avaliar", "criar")
                           for o in _lista(a.get("objetivos")))
                if sobe and ativ.get("tipo") in (TIPOS_PRATICA - TIPOS_RECUPERACAO) and \
                        not (a.get("exemplo_resolvido") or "").strip():
                    sem_exemplo.append(a.get("id"))
        if sem_exemplo:
            A("C16", f"prática sem exemplo resolvido antes em {', '.join(sem_exemplo[:8])}: mostre um caso feito "
                     f"passo a passo e depois peça um parecido")

    # C17 pergunta no fim da aula de vídeo
    sem_pergunta = []
    for m in modulos:
        for a in m.get("aulas", []):
            ativ = a.get("atividade") or {}
            if a.get("formato", "video") == "video" and float(a.get("minutos", 0) or 0) >= 3 \
                    and ativ.get("tipo") not in TIPOS_RECUPERACAO and not (a.get("pergunta_fim") or "").strip():
                sem_pergunta.append(a.get("id"))
    if sem_pergunta:
        A("C17", f"aula de vídeo sem pergunta sem olhar no fim ({', '.join(sem_pergunta[:8])}): a pergunta entre "
                 f"os pedaços segura a atenção e o que vem depois")

    # C18 análise de tarefa com quem faz
    at = curso.get("analise_tarefa") or {}
    if not at:
        A("C18", "sem análise de tarefa: entreviste quem faz bem (modelos/entrevista_especialista.md); quem sabe "
                 "esquece a maior parte das decisões quando explica")
    elif at.get("situacao") == "rascunho":
        A("C18", "análise de tarefa em rascunho: falta conferir os passos, as decisões e os erros com quem faz bem")
    elif not _lista(at.get("decisoes")) or not _lista(at.get("erros_comuns")):
        A("C18", "análise de tarefa sem 'decisoes' ou sem 'erros_comuns': são as partes que o especialista mais "
                 "esquece e o que o iniciante mais erra")

    # C19 teste com gente antes de gravar tudo
    tp = curso.get("teste_piloto") or {}
    try:
        n_pessoas = int(tp.get("pessoas", 0) or 0)
    except (TypeError, ValueError):
        n_pessoas = 0
    if not tp:
        A("C19", "sem teste com gente: antes de gravar o resto, passe a aula 1 e o quiz por 3 a 5 pessoas do "
                 "público (modelos/teste_piloto.md)")
    elif n_pessoas == 0:
        A("C19", "teste com gente planejado e ainda não feito: grave só a aula 1 até passar pelas 3 a 5 pessoas")
    elif n_pessoas < 3:
        A("C19", f"teste com {n_pessoas} pessoa(s): o mínimo da casa é 3")

    dist = {n: sum(1 for v in niveis.values() if v == n) for n in ORDEM_BLOOM}
    notas.append("objetivos por nível de Bloom: " + ", ".join(f"{k} {v}" for k, v in dist.items() if v))
    notas.append(f"duração somada: {minutos_total:g} min em {sum(len(m.get('aulas', [])) for m in modulos)} aulas "
                 f"e {len(modulos)} módulos")
    nota = max(0, 100 - 12 * len(falhas) - 3 * len(avisos))
    return {"nota": nota, "falhas": falhas, "avisos": avisos, "notas": notas,
            "pronto_para_gravar": not falhas}


def imprimir(r, titulo=""):
    print(f"ATENA · conferir_curso · {titulo}".rstrip(" ·"))
    print(f"nota {r['nota']}/100 · {len(r['falhas'])} falha(s) · {len(r['avisos'])} aviso(s) · "
          f"{'PRONTO PARA GRAVAR' if r['pronto_para_gravar'] else 'NÃO GRAVE AINDA'}")
    for f in r["falhas"]:
        print("  FALHA ", f)
    for a in r["avisos"]:
        print("  aviso ", a)
    for n in r["notas"]:
        print("  ·", n)


# ---------------------------------------------------------------- testes
def _base():
    return {
        "titulo": "Teste", "promessa": "Você emite a primeira nota.", "transformacao": "de perdido a emitindo",
        "duracao_alvo_min": 12, "publico": {"nivel": "iniciante"},
        "objetivos": [{"id": "O1", "texto": "Emitir uma nota fiscal de serviço"},
                      {"id": "O2", "texto": "Calcular o DAS do mês"}],
        "primeira_vitoria": {"aula": "A1"},
        "analise_tarefa": {"quem": "contadora", "passos": ["abrir", "preencher"], "decisoes": ["qual serviço"],
                           "erros_comuns": ["tomador errado"]},
        "teste_piloto": {"pessoas": 4, "achados": ["travaram no tomador"]},
        "modulos": [
            {"id": "M1", "titulo": "Nota", "aulas": [
                {"id": "A1", "titulo": "Primeira nota", "minutos": 5, "objetivos": ["O1"], "gancho": "E se...?",
                 "conceitos_novos": ["nota", "tomador"],
                 "truques": [{"tipo": "previsao", "liga_ao_conteudo": True}],
                 "exemplo_resolvido": "a nota da Ana, campo por campo", "pergunta_fim": "Quem é o tomador?",
                 "atividade": {"tipo": "pratica"}}],
             "avaliacao": {"tipo": "quiz", "objetivos": ["O1"], "feedback": "elaborado", "minimo": 0.8,
                           "nova_tentativa": True}},
            {"id": "M2", "titulo": "DAS", "pre": ["M1"], "aulas": [
                {"id": "A2", "titulo": "DAS", "minutos": 6, "objetivos": ["O2"], "gancho": "Quanto?",
                 "revisa": ["A1"], "atividade": {"tipo": "recuperacao"}}],
             "avaliacao": {"tipo": "quiz", "objetivos": ["O2"], "minimo": 0.8, "nova_tentativa": True}}],
        "projeto_final": {"objetivos": ["O1", "O2"]},
    }


def testar():
    import copy
    ok = 0
    casos = []

    def caso(nome, mexe, espera_cod, espera_falha=True):
        c = copy.deepcopy(_base())
        mexe(c)
        r = conferir(c)
        lista = r["falhas"] if espera_falha else r["avisos"]
        achou = any(x.startswith(f"[{espera_cod}]") for x in lista) if espera_cod else (not r["falhas"]
                                                                                         and not r["avisos"])
        casos.append((nome, achou, r))

    caso("base limpa", lambda c: None, None)
    caso("objetivo vago reprova", lambda c: c["objetivos"][0].update(texto="Entender a nota fiscal"), "C2")
    caso("'saber o que é' reprova", lambda c: c["objetivos"][0].update(texto="Saber o que é DAS"), "C2")
    caso("'ser capaz de calcular' passa",
         lambda c: c["objetivos"][1].update(texto="Ser capaz de calcular o DAS"), None)
    caso("vídeo de 15 min reprova", lambda c: c["modulos"][0]["aulas"][0].update(minutos=15), "C4")
    caso("vídeo de 8 min avisa", lambda c: c["modulos"][0]["aulas"][0].update(minutos=8), "C4", False)
    caso("5 conceitos reprova",
         lambda c: c["modulos"][0]["aulas"][0].update(conceitos_novos=list("abcde")), "C5")
    caso("módulo sem recuperação reprova",
         lambda c: (c["modulos"][1]["aulas"][0].update(atividade={"tipo": "leitura"}),
                    c["modulos"][1].update(avaliacao={"tipo": "tarefa", "objetivos": ["O2"]})), "C6")
    caso("retorno certo/errado avisa", lambda c: c["modulos"][0]["avaliacao"].update(feedback="certo_errado"),
         "C6", False)
    caso("objetivo sem avaliação reprova", lambda c: (c["modulos"][1].update(avaliacao={"tipo": "quiz"}),
                                                       c.update(projeto_final={"objetivos": ["O1"]})), "C3")
    caso("objetivo inexistente reprova", lambda c: c["modulos"][0]["aulas"][0].update(objetivos=["O9"]), "C3")
    caso("pré-requisito depois reprova", lambda c: c["modulos"][0].update(pre=["M2"]), "C8")
    caso("sem revisão espaçada avisa", lambda c: c["modulos"][1]["aulas"][0].pop("revisa"), "C7", False)
    caso("primeira vitória tarde reprova", lambda c: c["modulos"][0]["aulas"][0].update(minutos=16, formato="texto"),
         "C9")
    caso("truque solto reprova",
         lambda c: c["modulos"][0]["aulas"][0].update(truques=[{"tipo": "historia"}]), "C10")
    caso("aula sem gancho avisa", lambda c: c["modulos"][0]["aulas"][0].pop("gancho"), "C11", False)
    caso("duração longe da promessa avisa", lambda c: c.update(duracao_alvo_min=200), "C12", False)
    caso("só vídeo reprova", lambda c: (c.pop("projeto_final"),
                                        [a.pop("atividade") for m in c["modulos"] for a in m["aulas"]],
                                        [m["avaliacao"].update(tipo="nenhum") for m in c["modulos"]]), "C13")
    caso("sem promessa reprova", lambda c: c.update(promessa=""), "C1")
    caso("mito do estilo visual reprova",
         lambda c: c["modulos"][0]["aulas"][0].update(gancho="Para o aluno visual: veja a nota."), "C14")
    caso("mito desmentido passa",
         lambda c: c["modulos"][0]["aulas"][0].update(gancho="Estilo de aprendizagem é mito: todos fazem."), None)
    caso("quiz sem mínimo avisa", lambda c: c["modulos"][0]["avaliacao"].pop("minimo"), "C15", False)
    caso("prática sem exemplo resolvido avisa", lambda c: c["modulos"][0]["aulas"][0].pop("exemplo_resolvido"),
         "C16", False)
    caso("avançado sem exemplo resolvido passa",
         lambda c: (c["publico"].update(nivel="avancado"), c["modulos"][0]["aulas"][0].pop("exemplo_resolvido")),
         None)
    caso("vídeo sem pergunta no fim avisa", lambda c: c["modulos"][0]["aulas"][0].pop("pergunta_fim"), "C17", False)
    caso("sem análise de tarefa avisa", lambda c: c.pop("analise_tarefa"), "C18", False)
    caso("teste com 1 pessoa avisa", lambda c: c["teste_piloto"].update(pessoas=1), "C19", False)
    caso("análise de tarefa em rascunho avisa", lambda c: c["analise_tarefa"].update(situacao="rascunho"), "C18",
         False)
    for nome, achou, r in casos:
        print(("ok   " if achou else "FALHOU"), nome, "" if achou else f"-> {r}")
        ok += achou
    print(f"{ok}/{len(casos)} testes passaram")
    return ok == len(casos)


def main(argv):
    if "--testar" in argv:
        return 0 if testar() else 1
    args = [a for a in argv if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 2
    publico = None
    if "--publico" in argv:
        publico = argv[argv.index("--publico") + 1]
        args = [a for a in args if a != publico]
    with open(args[0], encoding="utf-8") as fh:
        curso = json.load(fh)
    r = conferir(curso, publico)
    if "--json" in argv:
        print(json.dumps(r, ensure_ascii=False, indent=1))
    else:
        imprimir(r, curso.get("titulo", ""))
    return 0 if r["pronto_para_gravar"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
