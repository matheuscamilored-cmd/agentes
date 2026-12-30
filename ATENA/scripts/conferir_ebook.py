#!/usr/bin/env python3
"""ATENA · conferir_ebook.py — confere o manuscrito de um e-book em Markdown antes de montar o EPUB ou o PDF.

Uso:
  python3 ATENA/scripts/conferir_ebook.py livro.md [--json] [--tipo isca|pago|livro] [--alvo-flesch 50]
  python3 ATENA/scripts/conferir_ebook.py --testar

Formato do manuscrito (o mesmo do montar_ebook.py):
  ---                      bloco de dados opcional no topo (titulo, subtitulo, autor, idioma, tipo, publico)
  # Título do livro
  ## Introdução            capítulos são títulos de nível 2; "Introdução" precisa da promessa
  ### Em uma frase         partes fixas de cada capítulo (os nomes aceitos estão em PARTES)
  ### Faça agora
  ### Teste-se

O que confere:
  E1  estrutura: título, introdução com a promessa e "como usar", e em cada capítulo a abertura curta,
      o "Faça agora" (aplicar) e o fecho ("Em uma frase" ou "Resumo")
  E2  legibilidade (Flesch adaptado ao português, Martins et al. 1996): abaixo de 50 avisa, abaixo de 25 reprova
  E3  frase longa: acima de 25 palavras avisa; acima de 40 reprova
  E4  parágrafo longo: mais de 6 frases ou de 120 palavras avisa
  E5  imagem sem texto alternativo reprova (EPUB Accessibility 1.1 / WCAG)
  E6  títulos que pulam nível (## para ####) reprovam (navegação para leitor de tela e sumário)
  E7  tamanho: capítulo acima de 20 min de leitura avisa; isca digital acima de 30 min no total avisa
  E8  voz: capítulo sem "você" avisa (princípio da personalização de Mayer, mediana d = 1,00)
  E9  capítulo sem pergunta para a pessoa responder sem olhar ("Teste-se") avisa (prática de recuperação)
  E10 link vazio reprova; link http (sem s) avisa
  E11 muletas de texto de máquina ("vale ressaltar", "no mundo atual"...) avisam
  E12 número ou "estudo" sem fonte por perto vira [CONFERIR] (aviso)
  (v1.1, da revisão com a pesquisa de 30/12/2026)
  E13 mito de aprendizagem no texto reprova (estilos VAK, pirâmide da aprendizagem, "atenção de 8 segundos")
  E14 sigla sem o nome por extenso na primeira vez avisa (Lei 15.263/2025, art. 5, VIII; siglas que o leitor já
      conhece vão no cabeçalho: "siglas: MEI, DAS")
  E15 voz passiva em mais de 15% das frases avisa (Lei 15.263/2025, art. 5, XII; ISO 24495-1:2023)

Nota: 100 - 12 por falha - 3 por aviso (mínimo 0). Pronto para montar = 0 falhas.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _atena import (flesch, frases, palavras, sem_acento, minutos_de_leitura, achar_mitos,  # noqa: E402
                    frases_passivas, siglas_sem_explicacao)

PARTES = {
    "fecho": ("em uma frase", "resumo", "o que fica", "para lembrar", "recapitulando"),
    "aplicar": ("faca agora", "aplique", "na pratica", "exercicio", "maos a obra", "tarefa"),
    "teste": ("teste-se", "teste se", "responda sem olhar", "perguntas", "confira o que ficou"),
}
FORA_DOS_CAPITULOS = ("introducao", "sobre o autor", "sobre a autora", "referencias", "fontes", "agradecimentos",
                      "proximo passo", "proximos passos", "conclusao", "creditos", "sumario", "licenca", "glossario")
MULETAS = ("vale ressaltar", "e importante ressaltar", "e importante notar", "vale destacar", "no mundo atual",
           "nos dias de hoje", "mergulhar fundo", "mergulhe fundo", "em suma", "desvendar", "jornada transformadora",
           "potencializar", "alavancar", "no cenario atual", "cabe destacar", "e fundamental compreender",
           "nao e apenas", "imagine so")
NUMERO_FATO = re.compile(r"\d+([.,]\d+)?\s?%|\bR\$\s?\d|\b(estudo|pesquisa|segundo dados|levantamento)\b", re.I)
TEM_FONTE = re.compile(r"\]\(https?://|\(fonte|fonte:|\[\^|\(\w[^()]{0,60}\b(19|20)\d\d\)|\[CONFERIR\]|\(exemplo\)", re.I)


def ler_md(texto):
    meta = {}
    m = re.match(r"^---\n(.*?)\n---\n", texto, re.S)
    if m:
        for linha in m.group(1).splitlines():
            if ":" in linha:
                k, v = linha.split(":", 1)
                meta[k.strip()] = v.strip().strip('"')
        texto = texto[m.end():]
    return meta, texto


def blocos(texto):
    """Separa o corpo em capítulos (##); devolve título do livro, lista de (titulo, corpo) e os títulos com nível."""
    titulo, caps, atual, corpo = None, [], None, []
    niveis = []
    em_codigo = False
    for linha in texto.splitlines():
        if linha.strip().startswith("```"):
            em_codigo = not em_codigo
        h = None if em_codigo else re.match(r"^(#{1,6})\s+(.+?)\s*#*\s*$", linha)
        if h:
            niveis.append((len(h.group(1)), h.group(2)))
        if h and len(h.group(1)) == 1 and titulo is None:
            titulo = h.group(2)
            continue
        if h and len(h.group(1)) == 2:
            if atual is not None:
                caps.append((atual, "\n".join(corpo)))
            atual, corpo = h.group(2), []
            continue
        corpo.append(linha)
    if atual is not None:
        caps.append((atual, "\n".join(corpo)))
    return titulo, caps, niveis


def texto_corrido(md):
    """Só a prosa: sem títulos, código, imagens, tabelas e marcação."""
    md = re.sub(r"```.*?```", " ", md, flags=re.S)
    linhas = []
    for l in md.splitlines():
        if re.match(r"^\s*(#|\||!\[|<!--)", l):
            continue
        l = re.sub(r"^\s*([-*+]|\d+[.)])\s+", "", l)
        l = re.sub(r"^\s*>\s?", "", l)
        linhas.append(l)
    t = "\n".join(linhas)
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"[*_`]", "", t)
    return t


def paragrafos(md):
    t = texto_corrido(md)
    return [p.strip() for p in re.split(r"\n\s*\n", t) if p.strip()]


def subtitulos(corpo):
    return [sem_acento(m.group(1)) for m in re.finditer(r"^###+\s+(.+)$", corpo, re.M)]


def tem_parte(subs, tipo):
    return any(any(s.startswith(p) for p in PARTES[tipo]) for s in subs)


def conferir(texto, tipo=None, alvo_flesch=50):
    falhas, avisos, notas = [], [], []

    def F(c, m):
        falhas.append(f"[{c}] {m}")

    def A(c, m):
        avisos.append(f"[{c}] {m}")

    meta, corpo = ler_md(texto)
    tipo = tipo or meta.get("tipo", "pago")
    titulo, caps, niveis = blocos(corpo)

    # E1 estrutura
    if not titulo:
        F("E1", "sem título do livro (# Título)")
    intro = [c for c in caps if sem_acento(c[0]).startswith("introducao")]
    if not intro:
        F("E1", "sem '## Introdução' com a promessa (o que a pessoa consegue no fim) e como usar o livro")
    else:
        it = sem_acento(intro[0][1])
        if not re.search(r"(no fim|ao terminar|depois de ler|ao final|voce vai (conseguir|saber|ter|fazer)|"
                         r"voce consegue)", it):
            A("E1", "a introdução não diz o que a pessoa consegue no fim ('Ao terminar, você...')")
        if not re.search(r"(como usar|como ler|use este|leia (na ordem|um capitulo)|cada capitulo)", it):
            A("E1", "a introdução não diz como usar o livro (ordem, tempo por capítulo, o que fazer em cada um)")
    capitulos = [c for c in caps if not sem_acento(c[0]).startswith(FORA_DOS_CAPITULOS)]
    if not capitulos:
        F("E1", "nenhum capítulo (## Título do capítulo)")

    # E6 níveis de título
    ant = 1
    for n, t in niveis:
        if n > ant + 1:
            F("E6", f"o título '{t}' pula de nível {ant} para {n}")
        ant = n

    total_palavras = 0
    todo_texto = []
    for nome, c in caps:
        prosa = texto_corrido(c)
        n_pal = len(palavras(prosa))
        total_palavras += n_pal
        todo_texto.append(prosa)
    for nome, c in capitulos:
        subs = subtitulos(c)
        prosa = texto_corrido(c)
        n_pal = len(palavras(prosa))
        if not tem_parte(subs, "aplicar"):
            F("E1", f"'{nome}': sem '### Faça agora' (o que a pessoa faz com isso hoje)")
        if not tem_parte(subs, "fecho"):
            A("E1", f"'{nome}': sem fecho ('### Em uma frase' ou '### Resumo')")
        ps = paragrafos(c)
        if ps and len(palavras(ps[0])) > 70:
            A("E1", f"'{nome}': abertura com {len(palavras(ps[0]))} palavras; abra com um caso, uma pergunta ou "
                    f"uma cena em até 70")
        # E2
        fl = flesch(prosa)
        if fl["indice"] is not None:
            notas.append(f"'{nome}': Flesch {fl['indice']} ({fl['faixa']}), {fl['palavras_por_frase']} palavras por "
                         f"frase, {minutos_de_leitura(n_pal)} min de leitura")
            if fl["indice"] < 25:
                F("E2", f"'{nome}': Flesch {fl['indice']} (muito difícil); frases e palavras mais curtas")
            elif fl["indice"] < alvo_flesch:
                A("E2", f"'{nome}': Flesch {fl['indice']} ({fl['faixa']}); a meta deste livro é {alvo_flesch}")
        # E7
        if minutos_de_leitura(n_pal) > 20:
            A("E7", f"'{nome}': {minutos_de_leitura(n_pal)} min de leitura; divida em dois capítulos")
        # E8
        if not re.search(r"\b(voce|voces|seu|sua|seus|suas)\b", sem_acento(prosa)):
            A("E8", f"'{nome}': nenhum 'você'; escreva conversando com quem lê")
        # E9
        if not tem_parte(subs, "teste"):
            A("E9", f"'{nome}': sem '### Teste-se' (2 ou 3 perguntas para responder sem olhar)")

    # E3, E4 por parágrafo (livro inteiro)
    longas, muito = 0, []
    for nome, c in caps:
        for p in paragrafos(c):
            fs = frases(p)
            for f in fs:
                n = len(palavras(f))
                if n > 40:
                    muito.append((nome, n, f[:60]))
                elif n > 25:
                    longas += 1
            if len(fs) > 6 or len(palavras(p)) > 120:
                A("E4", f"'{nome}': parágrafo com {len(fs)} frases e {len(palavras(p))} palavras: '{p[:50]}...'")
    for nome, n, ini in muito:
        F("E3", f"'{nome}': frase de {n} palavras: '{ini}...'")
    if longas:
        A("E3", f"{longas} frase(s) entre 26 e 40 palavras; quebre as que puder")

    # E5 imagens
    for alt, src in re.findall(r"!\[([^\]]*)\]\(([^)]*)\)", corpo):
        if not alt.strip():
            F("E5", f"imagem '{src}' sem texto alternativo (diga o que a imagem mostra)")

    # E10 links
    for txt, url in re.findall(r"(?<!!)\[([^\]]*)\]\(([^)]*)\)", corpo):
        if not url.strip() or not txt.strip():
            F("E10", f"link vazio: [{txt}]({url})")
        elif url.startswith("http://"):
            A("E10", f"link sem https: {url}")

    # E11 muletas
    sa = sem_acento("\n".join(todo_texto))
    achadas = [m for m in MULETAS if m in sa]
    if achadas:
        A("E11", "muletas de texto de máquina: " + ", ".join(achadas))

    # E12 fato sem fonte
    sem_fonte = 0
    for nome, c in caps:
        if sem_acento(nome).startswith(("referencias", "fontes")):
            continue
        for p in re.split(r"\n\s*\n", c):
            if NUMERO_FATO.search(p) and not TEM_FONTE.search(p):
                sem_fonte += 1
    if sem_fonte:
        A("E12", f"{sem_fonte} parágrafo(s) com número, preço ou 'estudo' sem fonte por perto: ponha a fonte "
                 f"ou [CONFERIR]")

    # E13 mitos
    corrido = "\n".join(todo_texto)
    for trecho, msg in achar_mitos(corrido):
        F("E13", f"mito de aprendizagem ('{trecho}'): {msg}")

    # E14 siglas
    conhecidas = [x.strip() for x in str(meta.get("siglas", "")).split(",") if x.strip()]
    faltam = siglas_sem_explicacao(corrido, conhecidas)
    if faltam:
        A("E14", f"sigla sem o nome por extenso na primeira vez: {', '.join(faltam[:10])} (escreva 'nome (SIGLA)' "
                 f"ou ponha no cabeçalho 'siglas:' as que o leitor já conhece)")

    # E15 voz passiva
    todas = frases(corrido)
    passivas = frases_passivas(corrido)
    if len(passivas) >= 2 and todas and len(passivas) / len(todas) > 0.15:
        A("E15", f"{len(passivas)} de {len(todas)} frases na voz passiva ({len(passivas) / len(todas):.0%}): diga "
                 f"quem faz ('você paga o DAS', não 'o DAS é pago'). Ex.: '{passivas[0][:60]}'")

    # E7 isca
    total_min = minutos_de_leitura(total_palavras)
    if tipo == "isca" and total_min > 30:
        A("E7", f"isca digital com {total_min} min de leitura; isca boa resolve UM problema em até 30 min")
    geral = flesch("\n".join(todo_texto))
    notas.insert(0, f"tipo {tipo} · {len(capitulos)} capítulo(s) · {total_palavras} palavras · {total_min} min de "
                    f"leitura · Flesch geral {geral['indice']} ({geral['faixa']})")
    nota = max(0, 100 - 12 * len(falhas) - 3 * len(avisos))
    return {"nota": nota, "falhas": falhas, "avisos": avisos, "notas": notas, "meta": meta,
            "pronto_para_montar": not falhas}


def imprimir(r):
    print(f"ATENA · conferir_ebook · {r['meta'].get('titulo', '')}".rstrip(" ·"))
    print(f"nota {r['nota']}/100 · {len(r['falhas'])} falha(s) · {len(r['avisos'])} aviso(s) · "
          f"{'PRONTO PARA MONTAR' if r['pronto_para_montar'] else 'NÃO MONTE AINDA'}")
    for f in r["falhas"]:
        print("  FALHA ", f)
    for a in r["avisos"]:
        print("  aviso ", a)
    for n in r["notas"]:
        print("  ·", n)


BOM = """---
titulo: Teste
tipo: isca
siglas: MEI
---
# Primeira nota sem medo

## Introdução

Ao terminar, você consegue emitir a sua primeira nota. Como usar: leia na ordem, um capítulo por dia.

## A nota que assusta

Você abriu o MEI e travou na nota. Acontece com muita gente.

A nota é só um papel que diz o que você vendeu. Você preenche quem comprou, o que foi e quanto custou.

### Faça agora

Abra o emissor e preencha uma nota de teste.

### Teste-se

O que vai no campo do tomador?

### Em uma frase

A nota diz quem comprou, o quê e por quanto.
"""


def testar():
    casos = []

    def caso(nome, texto, cod, falha=True, **kw):
        r = conferir(texto, **kw)
        lista = r["falhas"] if falha else r["avisos"]
        ok = (not r["falhas"] and not r["avisos"]) if cod is None else any(x.startswith(f"[{cod}]") for x in lista)
        casos.append((nome, ok, r))

    caso("livro bom passa limpo", BOM, None)
    caso("sem introdução reprova", BOM.replace("## Introdução", "## Começo"), "E1")
    caso("capítulo sem 'Faça agora' reprova", BOM.replace("### Faça agora", "### Outra coisa"), "E1")
    caso("sem fecho avisa", BOM.replace("### Em uma frase", "### Fim"), "E1", False)
    longa = " ".join(["palavra"] * 45) + "."
    caso("frase de 45 palavras reprova", BOM.replace("Acontece com muita gente.", longa), "E3")
    caso("imagem sem alt reprova", BOM + "\n![](capa.png)\n", "E5")
    caso("título pulando nível reprova", BOM + "\n## Outro\n\n#### Detalhe\n", "E6")
    caso("sem 'você' avisa", BOM.replace("Você abriu o MEI e travou na nota. Acontece com muita gente.",
                                          "O MEI trava na nota.").replace(
        "A nota é só um papel que diz o que você vendeu. Você preenche quem comprou, o que foi e quanto custou.",
        "A nota diz o que foi vendido."), "E8", False)
    caso("sem 'Teste-se' avisa", BOM.replace("### Teste-se", "### Pergunte"), "E9", False)
    caso("link vazio reprova", BOM + "\nVeja [aqui]().\n", "E10")
    caso("muleta avisa", BOM.replace("Acontece com muita gente.", "Vale ressaltar que acontece."), "E11", False)
    caso("número sem fonte avisa", BOM.replace("Acontece com muita gente.", "Acontece com 40% das pessoas."),
         "E12", False)
    caso("número com fonte passa", BOM.replace("Acontece com muita gente.",
                                               "Acontece com 40% ([Sebrae](https://sebrae.com.br))."), None)
    dificil = ("A constitucionalidade infraconstitucional das responsabilidades administrativas extraordinárias "
               "caracteriza procedimentos interdisciplinares institucionalizados. ")
    caso("texto muito difícil reprova", BOM.replace("Acontece com muita gente.", dificil * 3), "E2")
    caso("isca longa avisa", BOM.replace("Acontece com muita gente.", ("Você lê. " * 3500)), "E7", False)
    caso("mito reprova", BOM.replace("Acontece com muita gente.", "Cada estilo de aprendizagem pede um formato."),
         "E13")
    caso("sigla sem nome avisa", BOM.replace("Acontece com muita gente.", "Pague o DAS todo mês."), "E14", False)
    caso("sigla explicada passa", BOM.replace("Acontece com muita gente.",
                                              "Pague o DAS (Documento de Arrecadação do Simples) todo mês."), None)
    caso("voz passiva avisa", BOM.replace("Acontece com muita gente.",
                                          "A nota foi emitida. O valor foi pago. O imposto é calculado."), "E15", False)
    ok = 0
    for nome, achou, r in casos:
        print(("ok   " if achou else "FALHOU"), nome, "" if achou else f"-> {r['falhas']} {r['avisos']}")
        ok += achou
    # a conta de sílabas e o Flesch
    from _atena import silabas
    conf = {"casa": 2, "saúde": 3, "país": 2, "coelho": 3, "pão": 1, "queijo": 2, "aula": 2, "leão": 2}
    s_ok = all(silabas(p) == n for p, n in conf.items())
    print(("ok   " if s_ok else "FALHOU"), "sílabas:", {p: silabas(p) for p in conf})
    ok += s_ok
    print(f"{ok}/{len(casos) + 1} testes passaram")
    return ok == len(casos) + 1


def main(argv):
    if "--testar" in argv:
        return 0 if testar() else 1
    args = [a for a in argv if not a.startswith("--")]
    tipo = argv[argv.index("--tipo") + 1] if "--tipo" in argv else None
    alvo = float(argv[argv.index("--alvo-flesch") + 1]) if "--alvo-flesch" in argv else 50
    args = [a for a in args if a not in (tipo, str(alvo)) and not re.match(r"^\d+(\.\d+)?$", a)]
    if not args:
        print(__doc__)
        return 2
    with open(args[0], encoding="utf-8") as fh:
        r = conferir(fh.read(), tipo, alvo)
    if "--json" in argv:
        print(json.dumps(r, ensure_ascii=False, indent=1))
    else:
        imprimir(r)
    return 0 if r["pronto_para_montar"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
