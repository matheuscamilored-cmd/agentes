#!/usr/bin/env python3
"""MACGYVER v1.0, seção 12: gera a skill de um agente EM CAMADAS e confere que nada se perdeu.

O núcleo (as seções em XML e as que valem em toda tarefa) fica no SKILL.md; as
outras seções vão, palavra por palavra, para references/secoes/, e uma marca
no lugar de cada uma diz o arquivo. O mapa no cabeçalho diz quando ler cada uma.
O prompt inteiro continua na pasta do agente (fonte). A lista de camadas de cada
agente é um JSON (exemplo: camadas_macgyver.json, o piloto de 22/11/2026).

Uso (da raiz do repositório agentes):
  python3 -I MACGYVER/scripts/camadas.py LISTA.json SAIDA            gera SAIDA/<slug>/ e confere
  python3 -I MACGYVER/scripts/camadas.py LISTA.json SAIDA --conferir só confere a skill gravada
  python3 -I MACGYVER/scripts/camadas.py --testar                    conferências do próprio script

Conferência (sempre, depois de gerar): o texto do SKILL.md depois do cabeçalho,
com cada marca trocada pela referência que ela aponta, refaz o prompt BYTE A BYTE.
Também confere que cada referência copiada (base, preços, script) é igual à fonte.
Sai com código 1 se faltar ou sobrar qualquer coisa.
"""
import json
import os
import re
import shutil
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
SENTINELA = "<!-- núcleo do agente a partir daqui (cabeçalho da skill em camadas acima) -->"
RE_MARCA = re.compile(r"^> \*\*\[Camada: references/(secoes/[0-9a-z_]+\.md)\]\*\*.*$")
RE_ARQUIVO = re.compile(r"^secoes/[0-9a-z_]+\.md$")
CAB_REF = "<!-- {nome} v{v} em camadas: cópia exata de `{pasta}/{prompt}` ({titulo}). O núcleo está no SKILL.md. -->\n\n"


def _ler(caminho):
    if os.path.islink(caminho) or not os.path.isfile(caminho):
        raise ValueError(f"não é arquivo comum: {caminho}")
    with open(caminho, encoding="utf-8", newline="") as f:
        return f.read()


def fatiar(texto, camadas):
    """Corta o prompt nos inícios da lista. Devolve [(arquivo ou None, texto)] na ordem."""
    linhas = texto.splitlines(keepends=True)
    for i, l in enumerate(linhas):
        if RE_MARCA.match(l.rstrip("\n")) or l.rstrip("\n") == SENTINELA:
            raise ValueError(f"linha {i + 1} do prompt parece marca ou sentinela da skill em camadas")
    cortes = []
    for c in camadas:
        arq = c.get("arquivo")
        if arq is not None and not RE_ARQUIVO.match(arq):
            raise ValueError(f"nome de referência fora do padrão secoes/xx.md: {arq}")
        achou = [i for i, l in enumerate(linhas) if l.startswith(c["inicio"])]
        if len(achou) != 1:
            raise ValueError(f"o início {c['inicio']!r} aparece {len(achou)} vezes (precisa ser 1)")
        cortes.append((achou[0], arq))
    if [i for i, _ in cortes] != sorted(i for i, _ in cortes):
        raise ValueError("os inícios da lista não estão na ordem do prompt")
    arquivos = [a for _, a in cortes if a]
    if len(arquivos) != len(set(arquivos)):
        raise ValueError("duas camadas com o mesmo arquivo")
    pedacos = []
    pontos = [(0, None)] + cortes + [(len(linhas), None)]
    for (ini, arq), (fim, _) in zip(pontos, pontos[1:]):
        if fim > ini:
            pedacos.append((arq, "".join(linhas[ini:fim])))
        elif arq is not None:
            raise ValueError(f"camada vazia: {arq}")
    return pedacos


def cabecalho(spec, v, camadas_ref, lista="LISTA.json"):
    mapa = "\n".join(
        f"> - `references/{c['arquivo']}` ({c['rotulo']}: {c['titulo']}). **Leia:** {c['quando']}"
        for c in camadas_ref)
    refs = ", ".join(f"`references/{r}`" for r in spec["refs"])
    return (
        f"---\nname: {spec['slug']}\ndescription: {spec['desc']}\n---\n\n"
        f"> **Esta skill é o {spec['nome']} v{v}, inteiro, em camadas.** Ao usá-la, você É o {spec['nome']}: siga o documento "
        f"como identidade operacional, com o núcleo em tags XML inegociável. Abaixo está o **núcleo** (as seções em XML e as que "
        f"valem em toda tarefa); as outras seções estão em `references/secoes/`, cópia palavra por palavra, e cada uma deixou no "
        f"lugar uma marca `[Camada: ...]`. Nada foi cortado nem resumido: o núcleo com cada marca trocada pela referência refaz "
        f"`{spec['pasta']}/{spec['prompt']}` byte a byte (conferência do `{spec['pasta']}/skill/gerar_skill.py`).\n>\n"
        f"> **Regra das camadas (vale como o núcleo):** antes de responder, confira o mapa abaixo. Se o pedido bate com um "
        f"\"leia quando\", leia a referência **inteira** antes de responder (cada uma é uma seção só). Na dúvida, leia. Nunca "
        f"responda sobre o assunto de uma referência sem tê-la lido, e diga quais leu quando isso importar para a prova "
        f"(inegociável 5). Referência lida é parte do documento, com o mesmo peso do núcleo.\n>\n"
        f"> **Mapa das referências (seções do documento):**\n{mapa}\n>\n"
        f"> **Outros arquivos de acompanhamento:** {refs}, nesta skill. Onde o documento fala nesses nomes, é o arquivo daqui; "
        f"leia cada um nos momentos que o documento manda (a base por partes: o índice primeiro).\n>\n"
        f"> **Versão nova:** quando o documento gerar uma versão nova, grave os arquivos em `{spec['pasta']}/` como sempre e gere "
        f"a skill nova em camadas com `MACGYVER/scripts/camadas.py {lista}` (não pelo gerador da forma inteira), "
        f"conferindo antes a lista de camadas.\n\n"
        f"{SENTINELA}\n\n")


def marca(c):
    return f"> **[Camada: references/{c['arquivo']}]** {c['rotulo']}: o gatilho de leitura está no mapa do começo.\n\n"


def gerar(spec, raiz_agente, saida, lista="LISTA.json"):
    v = re.search(r"_v(\d+)_(\d+)\.md$", spec["prompt"])
    v = f"{v.group(1)}.{v.group(2)}"
    texto = _ler(os.path.join(raiz_agente, spec["prompt"]))
    pedacos = fatiar(texto, spec["camadas"])
    por_arquivo = {c["arquivo"]: c for c in spec["camadas"] if c.get("arquivo")}
    d = os.path.join(saida, spec["slug"])
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(os.path.join(d, "references", "secoes"))
    corpo = []
    for arq, txt in pedacos:
        if arq is None:
            corpo.append(txt)
        else:
            c = por_arquivo[arq]
            corpo.append(marca(c))
            with open(os.path.join(d, "references", arq), "w", encoding="utf-8", newline="") as f:
                f.write(CAB_REF.format(nome=spec["nome"], v=v, pasta=spec["pasta"], prompt=spec["prompt"], titulo=c["rotulo"]) + txt)
    ordem = [por_arquivo[a] for a, _ in pedacos if a]
    with open(os.path.join(d, "SKILL.md"), "w", encoding="utf-8", newline="") as f:
        f.write(cabecalho(spec, v, ordem, lista) + "".join(corpo))
    for r in spec["refs"]:
        destino = os.path.join(d, "references", r)
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        shutil.copyfile(os.path.join(raiz_agente, r), destino)
    return d


def remontar(dir_skill):
    """Refaz o prompt a partir da skill gravada (só dos arquivos, sem a lista de camadas)."""
    skill = _ler(os.path.join(dir_skill, "SKILL.md"))
    if skill.count(SENTINELA + "\n\n") != 1:
        raise ValueError("SKILL.md sem a sentinela do fim do cabeçalho")
    corpo = skill.split(SENTINELA + "\n\n", 1)[1]
    saida, usados = [], []
    linhas = corpo.splitlines(keepends=True)
    i = 0
    while i < len(linhas):
        m = RE_MARCA.match(linhas[i].rstrip("\n"))
        if m:
            if i + 1 >= len(linhas) or linhas[i + 1] != "\n":
                raise ValueError(f"marca sem a linha em branco depois: {m.group(1)}")
            ref = _ler(os.path.join(dir_skill, "references", m.group(1)))
            if not ref.startswith("<!-- ") or "-->\n\n" not in ref:
                raise ValueError(f"referência sem o cabeçalho de uma linha: {m.group(1)}")
            saida.append(ref.split("-->\n\n", 1)[1])
            usados.append(m.group(1))
            i += 2
        else:
            saida.append(linhas[i])
            i += 1
    existentes = sorted(os.path.join("secoes", n) for n in os.listdir(os.path.join(dir_skill, "references", "secoes")))
    if sorted(usados) != existentes or len(usados) != len(set(usados)):
        raise ValueError(f"referências sem marca ou marca repetida: {sorted(set(existentes) ^ set(usados))}")
    return "".join(saida), usados


def conferir(spec, raiz_agente, dir_skill):
    original = _ler(os.path.join(raiz_agente, spec["prompt"]))
    refeito, usados = remontar(dir_skill)
    erros = []
    if refeito != original:
        a, b = original.splitlines(), refeito.splitlines()
        faltam = [l for l in a if l.strip() and l not in set(b)]
        erros.append(f"o prompt refeito não é igual ao original ({len(faltam)} linha(s) não vazia(s) faltando)")
    for r in spec["refs"]:
        if _ler(os.path.join(raiz_agente, r)) != _ler(os.path.join(dir_skill, "references", r)):
            erros.append(f"referência diferente da fonte: {r}")
    skill = _ler(os.path.join(dir_skill, "SKILL.md"))
    nucleo = skill.split(SENTINELA + "\n\n", 1)[1]
    for tag in ("identidade", "inegociaveis", "ciclo", "abertura", "limites_autonomia", "regra_final"):
        if f"<{tag}>" in original and (f"<{tag}>" not in nucleo or f"</{tag}>" not in nucleo):
            erros.append(f"seção em XML fora do núcleo: <{tag}>")
    n_linhas = original.count("\n") + (0 if original.endswith("\n") else 1)
    return erros, {"linhas_prompt": n_linhas, "camadas": len(usados),
                   "skill_caracteres": len(skill), "prompt_caracteres": len(original)}


def testar():
    import tempfile
    ok = 0

    def confere(cond, msg):
        nonlocal ok
        if not cond:
            print("FALHOU:", msg)
            sys.exit(1)
        ok += 1

    prompt = ("# T\n\nnota\n\n<identidade>\n## 1. ID\nquem\n</identidade>\n\n---\n\n## 2. MÉTODO\nlonga\n\n"
              "---\n\n<regra_final>\n## 3. FIM\nfim\n</regra_final>\n")
    with tempfile.TemporaryDirectory() as d:
        open(os.path.join(d, "T_v1_0.md"), "w", encoding="utf-8").write(prompt)
        open(os.path.join(d, "base.md"), "w", encoding="utf-8").write("base\n")
        spec = {"nome": "T", "slug": "t", "pasta": "T", "prompt": "T_v1_0.md", "refs": ["base.md"], "desc": "teste",
                "camadas": [{"inicio": "## 2. MÉTODO", "arquivo": "secoes/02_metodo.md", "rotulo": "Seção 2", "titulo": "método",
                             "quando": "sempre que for usar o método."},
                            {"inicio": "<regra_final>", "arquivo": None}]}
        sk = gerar(spec, d, os.path.join(d, "saida"))
        erros, info = conferir(spec, d, sk)
        confere(not erros, f"skill gerada confere ({erros})")
        corpo = open(os.path.join(sk, "SKILL.md"), encoding="utf-8").read()
        confere("longa" not in corpo.split(SENTINELA)[1], "a seção em camada saiu do núcleo")
        confere("[Camada: references/secoes/02_metodo.md]" in corpo, "a marca ficou no lugar")
        confere("**Leia:** sempre que for usar o método." in corpo.split(SENTINELA)[0], "o mapa tem o gatilho")
        # tirar uma linha da referência tem de falhar
        r = os.path.join(sk, "references", "secoes", "02_metodo.md")
        sem_linha = open(r, encoding="utf-8").read().replace("longa\n", "")
        open(r, "w", encoding="utf-8").write(sem_linha)
        confere(conferir(spec, d, sk)[0], "linha tirada da referência é achada")
        # trocar a base copiada tem de falhar
        sk = gerar(spec, d, os.path.join(d, "saida"))
        open(os.path.join(sk, "references", "base.md"), "w").write("outra\n")
        confere(conferir(spec, d, sk)[0], "base diferente da fonte é achada")
        # referência a mais, sem marca, tem de falhar
        sk = gerar(spec, d, os.path.join(d, "saida"))
        open(os.path.join(sk, "references", "secoes", "99_extra.md"), "w").write("<!-- x -->\n\nx\n")
        try:
            conferir(spec, d, sk)
            confere(False, "referência sem marca deveria dar erro")
        except ValueError:
            ok += 1
        # XML em camada tem de falhar
        spec2 = json.loads(json.dumps(spec))
        spec2["camadas"] = [{"inicio": "<identidade>", "arquivo": "secoes/01_id.md", "rotulo": "Seção 1", "titulo": "id", "quando": "x"},
                            {"inicio": "## 2. MÉTODO", "arquivo": None}]
        sk = gerar(spec2, d, os.path.join(d, "saida2"))
        confere(any("XML" in e for e in conferir(spec2, d, sk)[0]), "seção em XML fora do núcleo é achada")
        # início que não existe, início repetido, ordem trocada, nome de arquivo perigoso
        for camadas, msg in (
            ([{"inicio": "## 9. NADA", "arquivo": "secoes/09.md", "titulo": "a", "quando": "b"}], "início que não existe"),
            ([{"inicio": "## ", "arquivo": "secoes/09.md", "titulo": "a", "quando": "b"}], "início repetido"),
            ([{"inicio": "<regra_final>", "arquivo": None}, {"inicio": "## 2. MÉTODO", "arquivo": "secoes/02.md", "titulo": "a", "quando": "b"}], "ordem trocada"),
            ([{"inicio": "## 2. MÉTODO", "arquivo": "../../fora.md", "titulo": "a", "quando": "b"}], "arquivo fora de secoes/"),
        ):
            try:
                fatiar(prompt, camadas)
                confere(False, msg + " deveria dar erro")
            except ValueError:
                ok += 1
        try:
            fatiar(prompt.replace("longa", "> **[Camada: references/secoes/x.md]** y"), spec["camadas"])
            confere(False, "prompt com linha igual a marca deveria dar erro")
        except ValueError:
            ok += 1
    print(f"{ok} conferências passaram")


def main():
    if "--testar" in sys.argv:
        testar()
        return 0
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 2:
        print(__doc__)
        return 2
    lista, saida = args
    spec = json.loads(_ler(lista))
    repo = os.path.dirname(os.path.dirname(AQUI))
    raiz_agente = os.path.join(repo, spec["pasta"])
    dir_skill = os.path.join(saida, spec["slug"])
    if "--conferir" not in sys.argv:
        gerar(spec, raiz_agente, saida, os.path.relpath(os.path.abspath(lista), repo))
    erros, info = conferir(spec, raiz_agente, dir_skill)
    print(f"{spec['slug']}: prompt {info['linhas_prompt']} linhas, {info['camadas']} camadas em references/secoes/, "
          f"SKILL.md com {info['skill_caracteres']} caracteres (o prompt tem {info['prompt_caracteres']})")
    for e in erros:
        print("ERRO:", e)
    print("conferência: " + ("prompt refeito byte a byte, 0 linhas perdidas" if not erros else f"{len(erros)} erro(s)"))
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
