#!/usr/bin/env python3
"""ZÊUXIS · acervo.py — o acervo de referências da casa: cada site, template, componente ou ferramenta que vale
a pena lembrar vira um cartão em Markdown, com a licença dita em palavras e a receita de fazer do nosso jeito.

Uso:
  python3 ZEUXIS/scripts/acervo.py novo --nome "Morrow" --fonte https://morrow.aura.build/ --tipo template \
          --licenca so-ideia --categoria landing-produto --tags "3d,rolagem,linha-do-tempo" [--pasta ZEUXIS/acervo]
  python3 ZEUXIS/scripts/acervo.py listar [--licenca livre] [--tag rolagem] [--tipo componente]
  python3 ZEUXIS/scripts/acervo.py buscar "linha do tempo"
  python3 ZEUXIS/scripts/acervo.py conferir      (confere todos os cartões e regera o INDICE.md)
  python3 ZEUXIS/scripts/acervo.py --testar

Licença (o campo que decide o que dá para fazer com a referência):
  livre        código aberto que permite uso comercial (MIT, Apache-2.0, ISC, BSD, CC0): pode usar, guardando o aviso
  credito      pode usar com o crédito escrito (CC BY, HTML5 UP): o cartão diz como dar o crédito
  so-ideia     só o padrão (estrutura, ritmo, truque de movimento), refeito do zero; nada de código, texto ou imagem
  pago         licença paga: só com o OK do Matheus e UM número de custo
  desconhecida ninguém achou a licença: trata como so-ideia até achar
O que o "conferir" confere (A1 a A9): campos do cabeçalho, licença válida, livre com o nome da licença,
crédito com o texto do crédito, fonte https, data que não é do futuro, cartão vencido (180 dias: rever),
fonte repetida, e "so-ideia" e "desconhecida" com a seção "Não copiar". Biblioteca padrão do Python, sem rede.
"""
import argparse, datetime, os, re, sys, tempfile

LICENCAS = ("livre", "credito", "so-ideia", "pago", "desconhecida")
TIPOS = ("template", "componente", "site", "galeria", "ferramenta", "biblioteca", "fonte", "icones", "peca")
CAMPOS = ("nome", "fonte", "visto", "tipo", "licenca", "licenca_texto", "categoria", "tags")
LIVRES = re.compile(r"\b(MIT|Apache|ISC|BSD|CC0|OFL|Unlicense|MPL)\b", re.I)
VENCE_DIAS = 180


def slug(t):
    t = t.lower()
    for a, b in (("áàâã", "a"), ("éê", "e"), ("í", "i"), ("óôõ", "o"), ("ú", "u"), ("ç", "c")):
        for ch in a:
            t = t.replace(ch, b)
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:60]


def ler(caminho):
    texto = open(caminho, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", texto, re.S)
    if not m:
        return None, texto
    cab = {}
    for linha in m.group(1).split("\n"):
        if ":" in linha:
            k, _, v = linha.partition(":")
            v = v.strip().strip('"')
            if v.startswith("[") and v.endswith("]"):
                v = [x.strip().strip('"') for x in v[1:-1].split(",") if x.strip()]
            cab[k.strip()] = v
    return cab, m.group(2)


def cartoes(pasta):
    out = []
    for raiz, _, arqs in os.walk(pasta):
        for a in sorted(arqs):
            if a.endswith(".md") and a not in ("INDICE.md", "LEIA-ME.md"):
                c = os.path.join(raiz, a)
                cab, corpo = ler(c)
                out.append((c, cab, corpo))
    return sorted(out)


def novo(pasta, nome, fonte, tipo, licenca, categoria, tags, licenca_texto="", credito="", hoje=None):
    if licenca not in LICENCAS:
        raise ValueError(f"licença '{licenca}' não existe; use {', '.join(LICENCAS)}")
    if tipo not in TIPOS:
        raise ValueError(f"tipo '{tipo}' não existe; use {', '.join(TIPOS)}")
    hoje = hoje or datetime.date.today().isoformat()
    destino = os.path.join(pasta, slug(categoria))
    os.makedirs(destino, exist_ok=True)
    caminho = os.path.join(destino, slug(nome) + ".md")
    if os.path.exists(caminho):
        raise ValueError(f"já existe: {caminho} (versão nova de cartão = editar e mudar 'visto')")
    lista = ", ".join(t.strip() for t in tags.split(",") if t.strip())
    linhas = ["---", f"nome: {nome}", f"fonte: {fonte}", f"visto: {hoje}", f"tipo: {tipo}", f"licenca: {licenca}",
              f'licenca_texto: "{licenca_texto or "[PREENCHER] o que a licença ou os termos dizem, em palavras"}"']
    if licenca == "credito":
        linhas.append(f'credito: "{credito or "[PREENCHER] o texto do crédito, como a licença pede"}"')
    linhas += [f"categoria: {slug(categoria)}", f"tags: [{lista}]", "---", "", f"# {nome}", "",
               "## O que tem de bom", "", "[PREENCHER] o padrão em 3 a 5 linhas (estrutura, ritmo, movimento, letra, cor)", "",
               "## Como fazer do nosso jeito", "", "[PREENCHER] a receita: com que peças da casa (modelos/, ANIMACOES.md, mola.py) se chega lá", ""]
    if licenca in ("so-ideia", "desconhecida", "pago"):
        linhas += ["## Não copiar", "", "[PREENCHER] o que é do autor (código, texto, imagem, marca) e fica de fora", ""]
    open(caminho, "w", encoding="utf-8").write("\n".join(linhas))
    return caminho


def conferir(pasta, hoje=None):
    hoje = datetime.date.fromisoformat(hoje) if hoje else datetime.date.today()
    falhas, avisos = [], []
    fontes = {}
    lista = cartoes(pasta)
    for c, cab, corpo in lista:
        nome = os.path.relpath(c, pasta)
        if cab is None:
            falhas.append(f"[A1] {nome}: sem cabeçalho (--- ... ---)")
            continue
        faltam = [k for k in CAMPOS if not cab.get(k)]
        if faltam:
            falhas.append(f"[A1] {nome}: faltam {', '.join(faltam)}")
        lic = cab.get("licenca", "")
        if lic and lic not in LICENCAS:
            falhas.append(f"[A2] {nome}: licença '{lic}' não existe")
        if lic == "livre" and not LIVRES.search(str(cab.get("licenca_texto", ""))):
            falhas.append(f"[A3] {nome}: 'livre' sem o nome da licença (MIT, Apache-2.0, ISC, BSD, CC0, OFL)")
        if lic == "credito" and (not cab.get("credito") or "[PREENCHER]" in str(cab.get("credito"))):
            falhas.append(f"[A4] {nome}: 'credito' sem o texto do crédito")
        fonte = str(cab.get("fonte", ""))
        if fonte and not fonte.startswith("https://"):
            falhas.append(f"[A5] {nome}: fonte sem https: {fonte[:50]}")
        try:
            d = datetime.date.fromisoformat(str(cab.get("visto", "")))
            if d > hoje:
                falhas.append(f"[A6] {nome}: data do futuro ({d})")
            elif (hoje - d).days > VENCE_DIAS:
                avisos.append(f"[A7] {nome}: visto há {(hoje - d).days} dias; rever a licença e se ainda está no ar")
        except ValueError:
            falhas.append(f"[A6] {nome}: 'visto' não é data AAAA-MM-DD")
        chave = fonte.rstrip("/").lower()
        if chave in fontes:
            falhas.append(f"[A8] {nome}: mesma fonte de {fontes[chave]}")
        fontes[chave] = nome
        if lic in ("so-ideia", "desconhecida", "pago") and "## Não copiar" not in corpo:
            falhas.append(f"[A9] {nome}: '{lic}' sem a seção '## Não copiar'")
        if "[PREENCHER]" in corpo or "[PREENCHER]" in str(cab):
            avisos.append(f"[A1] {nome}: tem [PREENCHER]")
    return {"cartoes": len(lista), "falhas": falhas, "avisos": avisos}


def indice(pasta):
    lista = cartoes(pasta)
    por_cat = {}
    for c, cab, _ in lista:
        if cab:
            por_cat.setdefault(cab.get("categoria", "?"), []).append((c, cab))
    linhas = ["# Acervo do ZÊUXIS · índice", "",
              f"Gerado por `acervo.py conferir`. {len(lista)} cartões. Licença: livre (pode usar com o aviso), "
              "credito (pode usar com o crédito), so-ideia (só o padrão, refeito do zero), pago, desconhecida.", ""]
    for cat in sorted(por_cat):
        linhas += [f"## {cat}", "", "| Cartão | Tipo | Licença | Tags | Visto |", "| :-- | :-- | :-- | :-- | :-- |"]
        for c, cab in sorted(por_cat[cat], key=lambda x: x[1].get("nome", "")):
            tags = cab.get("tags", [])
            tags = ", ".join(tags) if isinstance(tags, list) else tags
            rel = os.path.relpath(c, pasta).replace(os.sep, "/")
            linhas.append(f"| [{cab.get('nome')}]({rel}) | {cab.get('tipo')} | {cab.get('licenca')} | {tags} | {cab.get('visto')} |")
        linhas.append("")
    open(os.path.join(pasta, "INDICE.md"), "w", encoding="utf-8").write("\n".join(linhas))


def filtrar(pasta, licenca=None, tag=None, tipo=None, termo=None):
    out = []
    for c, cab, corpo in cartoes(pasta):
        if not cab:
            continue
        tags = cab.get("tags", [])
        tags = tags if isinstance(tags, list) else [tags]
        if licenca and cab.get("licenca") != licenca:
            continue
        if tag and tag not in tags:
            continue
        if tipo and cab.get("tipo") != tipo:
            continue
        if termo and termo.lower() not in (str(cab) + corpo).lower():
            continue
        out.append((c, cab))
    return out


def testar():
    casos = []
    caso = lambda n, ok: casos.append((n, bool(ok)))
    with tempfile.TemporaryDirectory() as d:
        c = novo(d, "Morrow", "https://morrow.aura.build/", "template", "so-ideia", "landing produto", "3d, rolagem",
                 "Termos da Aura: o conteúdo é do autor; nenhuma licença para terceiros", hoje="2026-12-30")
        caso("novo cria o cartão na pasta da categoria", c.endswith(os.path.join("landing-produto", "morrow.md")))
        r = conferir(d, "2026-12-30")
        caso("cartão novo sem falha, com aviso de [PREENCHER]", not r["falhas"] and r["avisos"])
        try:
            novo(d, "Morrow", "https://x.com", "template", "so-ideia", "landing produto", "")
            caso("cartão repetido é recusado", False)
        except ValueError:
            caso("cartão repetido é recusado", True)
        try:
            novo(d, "X", "https://x.com", "template", "gratis", "a", "")
            caso("licença inventada é recusada", False)
        except ValueError:
            caso("licença inventada é recusada", True)
        novo(d, "Shadcn", "https://ui.shadcn.com/", "biblioteca", "livre", "componentes", "react", "dizem que é grátis",
             hoje="2026-12-30")
        caso("livre sem nome da licença reprova", any("[A3]" in f for f in conferir(d, "2026-12-30")["falhas"]))
        p = os.path.join(d, "componentes", "shadcn.md")
        t = open(p).read()
        open(p, "w").write(t.replace("dizem que é grátis", "MIT, github.com/shadcn-ui/ui/LICENSE.md"))
        r2 = conferir(d, "2026-12-30")["falhas"]
        caso("livre com MIT passa", not any("shadcn" in f for f in r2))
        novo(d, "HTML5 UP", "https://html5up.net/", "template", "credito", "templates", "html", "CC BY 3.0",
             hoje="2026-12-30")
        caso("crédito sem texto reprova", any("[A4]" in f for f in conferir(d, "2026-12-30")["falhas"]))
        novo(d, "Http", "http://exemplo.com/", "site", "so-ideia", "sites", "x", "t", hoje="2026-12-30")
        caso("fonte sem https reprova", any("[A5]" in f for f in conferir(d, "2026-12-30")["falhas"]))
        caso("cartão velho avisa para rever", any("[A7]" in a for a in conferir(d, "2027-09-01")["avisos"]))
        caso("data do futuro reprova", any("[A6]" in f for f in conferir(d, "2026-01-01")["falhas"]))
        m = os.path.join(d, "landing-produto", "morrow.md")
        t = open(m).read()
        open(m, "w").write(t.replace("## Não copiar", "## Outra"))
        caso("so-ideia sem 'Não copiar' reprova", any("[A9]" in f for f in conferir(d, "2026-12-30")["falhas"]))
        dup = os.path.join(d, "landing-produto", "morrow-2.md")
        t = open(m).read()
        open(dup, "w").write(t)
        caso("fonte repetida reprova", any("[A8]" in f for f in conferir(d, "2026-12-30")["falhas"]))
        indice(d)
        caso("índice lista os cartões", "Morrow" in open(os.path.join(d, "INDICE.md")).read())
        caso("buscar acha por texto", filtrar(d, termo="rolagem"))
        caso("filtro por licença", len(filtrar(d, licenca="livre")) == 1)
    ruins = [n for n, ok in casos if not ok]
    for n, ok in casos:
        print(("ok    " if ok else "FALHA ") + n)
    print(f"{len(casos) - len(ruins)} de {len(casos)} testes passaram")
    return 0 if not ruins else 1


def main():
    padrao = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "acervo")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("acao", nargs="?", choices=["novo", "listar", "buscar", "conferir"])
    ap.add_argument("termo", nargs="?")
    ap.add_argument("--pasta", default=padrao)
    for campo in ("nome", "fonte", "tipo", "licenca", "categoria", "tags", "licenca-texto", "credito", "tag"):
        ap.add_argument("--" + campo, default="")
    ap.add_argument("--testar", action="store_true")
    a = ap.parse_args()
    if a.testar:
        return testar()
    if a.acao == "novo":
        try:
            print(novo(a.pasta, a.nome, a.fonte, a.tipo, a.licenca, a.categoria, a.tags, a.licenca_texto, a.credito))
        except ValueError as e:
            print(f"FALHA: {e}")
            return 2
        return 0
    if a.acao in ("listar", "buscar"):
        for c, cab in filtrar(a.pasta, a.licenca or None, a.tag or None, a.tipo or None,
                              a.termo if a.acao == "buscar" else None):
            print(f"{cab.get('licenca'):12} {cab.get('tipo'):11} {cab.get('nome')}  ({os.path.relpath(c, a.pasta)})")
        return 0
    if a.acao == "conferir":
        r = conferir(a.pasta)
        indice(a.pasta)
        print(f"{r['cartoes']} cartões, {len(r['falhas'])} falha(s), {len(r['avisos'])} aviso(s); INDICE.md regerado")
        for x in r["falhas"]:
            print("FALHA " + x)
        for x in r["avisos"]:
            print("aviso " + x)
        return 1 if r["falhas"] else 0
    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
