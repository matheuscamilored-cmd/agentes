#!/usr/bin/env python3
"""ATENA · montar_ebook.py — monta o e-book a partir do manuscrito em Markdown: EPUB 3 e HTML para imprimir em PDF.

Uso:
  python3 ATENA/scripts/montar_ebook.py livro.md --saida pasta/ [--pagina A5|A4|6x9] [--pdf]
                                        [--declarar-conformidade]
  python3 ATENA/scripts/montar_ebook.py --testar

- Só biblioteca padrão (o Pandoc faz o mesmo e mais, mas nem todo computador tem; este roda em qualquer Python 3).
- Um capítulo por título de nível 2 (##), sumário navegável (nav) com os ### dentro, marcos (landmarks),
  idioma em todo arquivo, capa opcional (campo "capa:" no bloco de dados) e os metadados de acessibilidade
  do schema.org que a EPUB Accessibility 1.1 pede (accessMode, accessModeSufficient, accessibilityFeature,
  accessibilityHazard, accessibilitySummary).
- "Está conforme a WCAG" (dcterms:conformsTo) só sai com --declarar-conformidade, e só depois de o Ace by DAISY
  passar: declarar sem conferir é mentir para quem usa leitor de tela.
- --pdf usa o Chromium/Chrome do computador (modo sem tela) para imprimir o HTML; sem ele, abra o .html no navegador
  e use Imprimir > Salvar como PDF.
- Conferir depois, sempre: epubcheck (W3C, BSD-3) e, para acessibilidade, Ace by DAISY (MIT). Ver LEIA-ME.

Ideia da estrutura (sem copiar código): o formato de pasta e a semântica do Standard Ebooks (folha de rosto,
créditos, capítulos com epub:type, notas, colofão), lidos no repositório standardebooks/marcus-aurelius_meditations
em 23/12/2026.
"""
import datetime
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
import uuid
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _atena import sem_acento  # noqa: E402

PAGINAS = {"A5": "148mm 210mm", "A4": "210mm 297mm", "6x9": "6in 9in"}
EPUB_TIPO = {"introducao": "introduction", "prefacio": "preface", "conclusao": "conclusion",
             "referencias": "bibliography", "fontes": "bibliography", "glossario": "glossary",
             "sobre o autor": "appendix", "sobre a autora": "appendix", "agradecimentos": "acknowledgments"}

CSS = """body { font-family: Georgia, "Times New Roman", serif; line-height: 1.55; margin: 0 5%; }
h1, h2, h3 { font-family: "Helvetica Neue", Arial, sans-serif; line-height: 1.2; }
h1 { font-size: 1.9em; margin-top: 2em; } h2 { font-size: 1.5em; margin-top: 1.6em; }
h3 { font-size: 1.15em; margin-top: 1.4em; }
p { margin: 0 0 0.9em 0; }
blockquote { margin: 1em 0; padding: 0.6em 1em; border-left: 4px solid #0F9D74; background: #F4FBF8; }
img { max-width: 100%; height: auto; }
figure { margin: 1em 0; text-align: center; } figcaption { font-size: 0.9em; }
table { border-collapse: collapse; width: 100%; } th, td { border: 1px solid #999; padding: 0.3em 0.5em; }
code { font-family: "Courier New", monospace; font-size: 0.92em; }
.folha-de-rosto { text-align: center; margin-top: 25%; } .subtitulo { font-size: 1.2em; }
.faca-agora { border: 2px solid #0F9D74; padding: 0.4em 1em; border-radius: 6px; }
"""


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


def inline(t, imagens):
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)

    def img(m):
        alt, src = m.group(1), m.group(2)
        nome = "images/" + os.path.basename(src)
        imagens.append((src, nome))
        return f'<img src="../{nome}" alt="{html.escape(alt)}"/>'
    t = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", img, t)
    def link(m):
        destino = m.group(2)
        # Só http(s), mailto, âncora e caminho relativo: "javascript:", "data:" e outros esquemas viram texto.
        if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", destino) and not re.match(r"^(https?|mailto):", destino, re.I):
            return m.group(1)
        return f'<a href="{html.escape(destino)}">{m.group(1)}</a>'
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?!\w)", r"<em>\1</em>", t)
    t = re.sub(r"(?<![\w_])_([^_\n]+)_(?![\w_])", r"<em>\1</em>", t)
    return t


def slug(t):
    s = re.sub(r"[^a-z0-9]+", "-", sem_acento(t)).strip("-")
    return s or "secao"


def md_para_xhtml(md, imagens, ids):
    """Converte o corpo de um capítulo em XHTML. Devolve (html, lista de subtítulos (nivel, texto, id))."""
    saida, subs = [], []
    linhas = md.splitlines()
    i = 0
    caixa_aberta = False
    while i < len(linhas):
        l = linhas[i]
        if not l.strip():
            i += 1
            continue
        if l.strip().startswith("```"):
            bloco = []
            i += 1
            while i < len(linhas) and not linhas[i].strip().startswith("```"):
                bloco.append(linhas[i])
                i += 1
            saida.append("<pre><code>" + html.escape("\n".join(bloco), quote=False) + "</code></pre>")
            i += 1
            continue
        h = re.match(r"^(#{3,6})\s+(.+?)\s*#*$", l)
        if h:
            if caixa_aberta:
                saida.append("</section>")
                caixa_aberta = False
            n, txt = len(h.group(1)), h.group(2)
            hid = slug(txt)
            while hid in ids:
                hid += "-x"
            ids.add(hid)
            subs.append((n, txt, hid))
            if sem_acento(txt).startswith(("faca agora", "aplique", "na pratica")):
                saida.append('<section class="faca-agora" aria-labelledby="%s">' % hid)
                caixa_aberta = True
            saida.append(f'<h{n} id="{hid}">{inline(txt, imagens)}</h{n}>')
            i += 1
            continue
        if re.match(r"^\s*([-*_])(\s*\1){2,}\s*$", l):
            saida.append("<hr/>")
            i += 1
            continue
        if l.lstrip().startswith(">"):
            bloco = []
            while i < len(linhas) and linhas[i].lstrip().startswith(">"):
                bloco.append(re.sub(r"^\s*>\s?", "", linhas[i]))
                i += 1
            saida.append("<blockquote><p>" + inline(" ".join(bloco), imagens) + "</p></blockquote>")
            continue
        if re.match(r"^\s*([-*+])\s+", l) or re.match(r"^\s*\d+[.)]\s+", l):
            ordenada = bool(re.match(r"^\s*\d+[.)]\s+", l))
            tag = "ol" if ordenada else "ul"
            itens = []
            while i < len(linhas) and (re.match(r"^\s*([-*+])\s+", linhas[i]) or
                                       re.match(r"^\s*\d+[.)]\s+", linhas[i])):
                itens.append(re.sub(r"^\s*([-*+]|\d+[.)])\s+", "", linhas[i]))
                i += 1
            saida.append(f"<{tag}>" + "".join(f"<li>{inline(x, imagens)}</li>" for x in itens) + f"</{tag}>")
            continue
        if l.strip().startswith("|") and i + 1 < len(linhas) and re.match(r"^\s*\|[\s:|-]+\|\s*$", linhas[i + 1]):
            cab = [c.strip() for c in l.strip().strip("|").split("|")]
            i += 2
            corpo = []
            while i < len(linhas) and linhas[i].strip().startswith("|"):
                corpo.append([c.strip() for c in linhas[i].strip().strip("|").split("|")])
                i += 1
            t = "<table><thead><tr>" + "".join(f"<th scope=\"col\">{inline(c, imagens)}</th>" for c in cab)
            t += "</tr></thead><tbody>"
            t += "".join("<tr>" + "".join(f"<td>{inline(c, imagens)}</td>" for c in r) + "</tr>" for r in corpo)
            saida.append(t + "</tbody></table>")
            continue
        m = re.match(r"^!\[([^\]]*)\]\(([^)\s]+)\)\s*$", l.strip())
        if m:
            fig = inline(l.strip(), imagens)
            leg = f"<figcaption>{html.escape(m.group(1))}</figcaption>" if m.group(1) else ""
            saida.append(f"<figure>{fig}{leg}</figure>")
            i += 1
            continue
        bloco = []
        while i < len(linhas) and linhas[i].strip() and not re.match(r"^(#{1,6}\s|```|\s*>|\s*[-*+]\s|\s*\d+[.)]\s|\|)",
                                                                       linhas[i]):
            bloco.append(linhas[i].strip())
            i += 1
        if bloco:
            saida.append("<p>" + inline(" ".join(bloco), imagens) + "</p>")
        else:
            i += 1
    if caixa_aberta:
        saida.append("</section>")
    return "\n".join(saida), subs


def pagina(titulo, corpo, idioma, tipo_body="bodymatter", css="../css/estilo.css"):
    return (f'<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n'
            f'<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" '
            f'xml:lang="{idioma}" lang="{idioma}">\n<head>\n<meta charset="utf-8"/>\n'
            f'<title>{html.escape(titulo)}</title>\n<link href="{css}" rel="stylesheet" type="text/css"/>\n'
            f'</head>\n<body epub:type="{tipo_body}">\n{corpo}\n</body>\n</html>\n')


def montar(caminho_md, saida, pagina_fmt="A5", pdf=False, declarar=False, agora=None):
    with open(caminho_md, encoding="utf-8") as fh:
        meta, corpo = ler_md(fh.read())
    pasta_md = os.path.dirname(os.path.abspath(caminho_md))
    idioma = meta.get("idioma", "pt-BR")
    m = re.search(r"^#\s+(.+)$", corpo, re.M)
    titulo = meta.get("titulo") or (m.group(1).strip() if m else "Sem título")
    autor = meta.get("autor", "")
    if m:
        corpo = corpo[:m.start()] + corpo[m.end():]
    partes = re.split(r"^##\s+(.+?)\s*#*$", corpo, flags=re.M)
    antes, caps = partes[0], list(zip(partes[1::2], partes[2::2]))
    ids, imagens = set(), []
    capitulos = []
    for n, (tit, md) in enumerate(caps, 1):
        cid = slug(tit)
        while cid in ids:
            cid += "-x"
        ids.add(cid)
        corpo_html, subs = md_para_xhtml(md, imagens, ids)
        tipo = next((v for k, v in EPUB_TIPO.items() if sem_acento(tit).startswith(k)), "chapter")
        capitulos.append({"n": n, "titulo": tit, "id": cid, "arquivo": f"text/{n:02d}-{cid}.xhtml",
                          "html": corpo_html, "subs": subs, "tipo": tipo})
    antes_html, _ = md_para_xhtml(antes, imagens, ids)
    faltando = [src for src, _ in imagens if not os.path.exists(os.path.join(pasta_md, src))]
    if faltando:
        raise SystemExit(f"imagens não achadas: {', '.join(faltando)}")
    alt_ok = all(re.search(r'alt="[^"]+"', c["html"]) for c in capitulos if "<img" in c["html"])

    os.makedirs(saida, exist_ok=True)
    base = re.sub(r"[^A-Za-z0-9_-]+", "_", sem_acento(titulo))[:60].strip("_") or "ebook"
    caminho_epub = os.path.join(saida, base + ".epub")
    ident = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, f"atena:{titulo}:{autor}"))
    agora = agora or datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    rosto = (f'<section epub:type="titlepage" class="folha-de-rosto" aria-label="Folha de rosto">'
             f'<h1 epub:type="title">{html.escape(titulo)}</h1>'
             + (f'<p class="subtitulo">{html.escape(meta["subtitulo"])}</p>' if meta.get("subtitulo") else "")
             + (f'<p class="autor">{html.escape(autor)}</p>' if autor else "") + "</section>")
    creditos = (f'<section epub:type="imprint" aria-label="Créditos"><h2>Créditos</h2>'
                f'<p>{html.escape(meta.get("direitos", "Todos os direitos reservados ao autor."))}</p>'
                + (f'<p>{html.escape(meta["edicao"])}</p>' if meta.get("edicao") else "")
                + (f"{antes_html}" if antes_html.strip() else "") + "</section>")

    itens_nav = []
    for c in capitulos:
        sub = "".join(f'<li><a href="{c["arquivo"]}#{h}">{inline(t, [])}</a></li>' for n, t, h in c["subs"] if n == 3)
        itens_nav.append(f'<li><a href="{c["arquivo"]}">{inline(c["titulo"], [])}</a>'
                         + (f"<ol>{sub}</ol>" if sub else "") + "</li>")
    primeiro = next((c for c in capitulos if c["tipo"] in ("chapter", "introduction")), capitulos[0] if capitulos
                    else None)
    nav = (f'<nav epub:type="toc" role="doc-toc" id="toc" aria-labelledby="titulo-sumario"><h2 id="titulo-sumario">Sumário</h2>'
           f'<ol>{"".join(itens_nav)}</ol></nav>'
           f'<nav epub:type="landmarks" id="marcos" hidden=""><h2>Marcos</h2><ol>'
           f'<li><a epub:type="toc" href="nav.xhtml">Sumário</a></li>'
           + (f'<li><a epub:type="bodymatter" href="{primeiro["arquivo"]}">Início</a></li>' if primeiro else "")
           + "</ol></nav>")

    capa = meta.get("capa")
    manifest = ['<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>',
                '<item id="css" href="css/estilo.css" media-type="text/css"/>',
                '<item id="rosto" href="text/00-rosto.xhtml" media-type="application/xhtml+xml"/>',
                '<item id="creditos" href="text/00-creditos.xhtml" media-type="application/xhtml+xml"/>']
    spine = ['<itemref idref="rosto"/>', '<itemref idref="creditos"/>', '<itemref idref="nav"/>']
    tipos_img = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".svg": "image/svg+xml",
                 ".webp": "image/webp", ".gif": "image/gif"}
    vistos = set()
    for k, (src, nome) in enumerate(imagens):
        if nome in vistos:
            continue
        vistos.add(nome)
        ext = os.path.splitext(nome)[1].lower()
        manifest.append(f'<item id="img{k}" href="{nome}" media-type="{tipos_img.get(ext, "image/png")}"/>')
    if capa:
        ext = os.path.splitext(capa)[1].lower()
        manifest.append(f'<item id="capa-img" href="images/capa{ext}" media-type="{tipos_img.get(ext, "image/jpeg")}" '
                        f'properties="cover-image"/>')
        manifest.append('<item id="capa" href="text/00-capa.xhtml" media-type="application/xhtml+xml"/>')
        spine.insert(0, '<itemref idref="capa" linear="yes"/>')
    for c in capitulos:
        manifest.append(f'<item id="c{c["n"]:02d}" href="{c["arquivo"]}" media-type="application/xhtml+xml"/>')
        spine.append(f'<itemref idref="c{c["n"]:02d}"/>')

    modos = ["textual"] + (["visual"] if (imagens or capa) else [])
    recursos = ["structuralNavigation", "tableOfContents", "readingOrder", "displayTransformability"]
    if imagens and alt_ok:
        recursos.append("alternativeText")
    a11y = "".join(f'<meta property="schema:accessMode">{x}</meta>' for x in modos)
    a11y += '<meta property="schema:accessModeSufficient">textual</meta>'
    a11y += "".join(f'<meta property="schema:accessibilityFeature">{x}</meta>' for x in recursos)
    a11y += '<meta property="schema:accessibilityHazard">none</meta>'
    resumo = ("Texto reflowable com sumário navegável, títulos em ordem e idioma marcado"
              + ("; toda imagem tem texto alternativo" if imagens and alt_ok else "") + ".")
    if declarar:
        a11y += ('<meta property="dcterms:conformsTo" id="conf">EPUB Accessibility 1.1 - WCAG 2.2 Level AA</meta>'
                 '<meta property="a11y:certifiedBy" refines="#conf">' + html.escape(autor or "autor") + '</meta>')
        resumo = "Esta publicação está conforme a WCAG 2.2 nível AA, conferida pelo Ace by DAISY. " + resumo
    a11y += f'<meta property="schema:accessibilitySummary">{html.escape(resumo)}</meta>'
    opf = (f'<?xml version="1.0" encoding="utf-8"?>\n<package xmlns="http://www.idpf.org/2007/opf" version="3.0" '
           f'unique-identifier="uid" xml:lang="{idioma}">\n<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">\n'
           f'<dc:identifier id="uid">{ident}</dc:identifier>\n<dc:title>{html.escape(titulo)}</dc:title>\n'
           f'<dc:language>{idioma}</dc:language>\n'
           + (f"<dc:creator>{html.escape(autor)}</dc:creator>\n" if autor else "")
           + (f"<dc:description>{html.escape(meta['descricao'])}</dc:description>\n" if meta.get("descricao") else "")
           + f'<meta property="dcterms:modified">{agora}</meta>\n{a11y}\n'
           + ('<meta name="cover" content="capa-img"/>\n' if capa else "")
           + "</metadata>\n<manifest>\n" + "\n".join(manifest) + "\n</manifest>\n<spine>\n" + "\n".join(spine)
           + "\n</spine>\n</package>\n")
    container = ('<?xml version="1.0" encoding="utf-8"?>\n<container version="1.0" '
                 'xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles>'
                 '<rootfile full-path="EPUB/content.opf" media-type="application/oebps-package+xml"/>'
                 '</rootfiles></container>\n')

    with zipfile.ZipFile(caminho_epub, "w") as z:
        z.writestr(zipfile.ZipInfo("mimetype"), "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        zd = lambda n, d: z.writestr(n, d, compress_type=zipfile.ZIP_DEFLATED)  # noqa: E731
        zd("META-INF/container.xml", container)
        zd("EPUB/content.opf", opf)
        zd("EPUB/css/estilo.css", CSS)
        zd("EPUB/nav.xhtml", pagina("Sumário", nav, idioma, "frontmatter", "css/estilo.css"))
        zd("EPUB/text/00-rosto.xhtml", pagina(titulo, rosto, idioma, "frontmatter"))
        zd("EPUB/text/00-creditos.xhtml", pagina("Créditos", creditos, idioma, "frontmatter"))
        if capa:
            ext = os.path.splitext(capa)[1].lower()
            z.write(os.path.join(pasta_md, capa), f"EPUB/images/capa{ext}", compress_type=zipfile.ZIP_DEFLATED)
            zd("EPUB/text/00-capa.xhtml", pagina("Capa", f'<section epub:type="cover" aria-label="Capa">'
                                                 f'<img role="doc-cover" src="../images/capa{ext}" alt="Capa: {html.escape(titulo)}"/>'
                                                 f"</section>", idioma, "frontmatter"))
        for src, nome in {n: (s, n) for s, n in imagens}.values():
            z.write(os.path.join(pasta_md, src), "EPUB/" + nome, compress_type=zipfile.ZIP_DEFLATED)
        for c in capitulos:
            tipo_body = "backmatter" if c["tipo"] in ("bibliography", "appendix", "glossary", "acknowledgments") \
                else "bodymatter"
            corpo_c = (f'<section epub:type="{c["tipo"]}" role="doc-{c["tipo"]}" id="{c["id"]}" '
                       f'aria-labelledby="{c["id"]}-t">'
                       f'<h2 id="{c["id"]}-t">{inline(c["titulo"], [])}</h2>\n{c["html"]}</section>')
            zd("EPUB/" + c["arquivo"], pagina(c["titulo"], corpo_c, idioma, tipo_body))

    # HTML único para imprimir em PDF
    caminho_html = os.path.join(saida, base + "_imprimir.html")
    sumario_html = "<nav><h2>Sumário</h2><ol>" + "".join(
        f'<li><a href="#{c["id"]}">{inline(c["titulo"], [])}</a></li>' for c in capitulos) + "</ol></nav>"
    corpo_html = "".join(f'<section id="{c["id"]}" class="capitulo"><h2>{inline(c["titulo"], [])}</h2>{c["html"]}'
                         f"</section>" for c in capitulos).replace('src="../images/', 'src="images/')
    css_print = CSS + (f"@page {{ size: {PAGINAS.get(pagina_fmt, PAGINAS['A5'])}; margin: 18mm 16mm; }}\n"
                       ".capitulo, nav { break-before: page; } .folha-de-rosto { break-after: page; }\n"
                       "h2, h3 { break-after: avoid; }\n"
                       "p { orphans: 2; widows: 2; } .faca-agora, figure, table { break-inside: avoid; }\n")
    with open(caminho_html, "w", encoding="utf-8") as fh:
        fh.write(f'<!DOCTYPE html><html lang="{idioma}"><head><meta charset="utf-8"/><title>{html.escape(titulo)}'
                 f"</title><style>{css_print}</style></head><body>{rosto}{creditos}{sumario_html}{corpo_html}"
                 f"</body></html>")
    if imagens or capa:
        os.makedirs(os.path.join(saida, "images"), exist_ok=True)
        for src, nome in imagens:
            shutil.copy(os.path.join(pasta_md, src), os.path.join(saida, nome))
    caminho_pdf = None
    if pdf:
        nav_bin = next((b for b in (os.environ.get("CHROME"), shutil.which("chromium"), shutil.which("chromium-browser"),
                                    shutil.which("google-chrome"), "/opt/pw-browsers/chromium") if b and
                        os.path.exists(b) and os.path.isfile(b)), None)
        if nav_bin:
            caminho_pdf = os.path.join(saida, base + ".pdf")
            subprocess.run([nav_bin, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                            f"--print-to-pdf={caminho_pdf}", "file://" + os.path.abspath(caminho_html)],
                           check=False, capture_output=True, timeout=180)
            if not os.path.exists(caminho_pdf):
                caminho_pdf = None
    return {"epub": caminho_epub, "html": caminho_html, "pdf": caminho_pdf, "capitulos": len(capitulos),
            "imagens": len({n for _, n in imagens}), "identificador": ident}


def testar():
    import xml.etree.ElementTree as ET
    ok, total = 0, 0

    def t(nome, cond):
        nonlocal ok, total
        total += 1
        ok += bool(cond)
        print(("ok   " if cond else "FALHOU"), nome)

    with tempfile.TemporaryDirectory() as d:
        md = os.path.join(d, "livro.md")
        with open(md, "w", encoding="utf-8") as fh:
            fh.write("---\ntitulo: Livro & Teste\nautor: Casa\n---\n# Livro & Teste\n\n## Introdução\n\nAo terminar, "
                     "você consegue. Como usar: na ordem.\n\n## Capítulo <um>\n\nTexto com **negrito**, *itálico* e "
                     "[link](https://exemplo.com) e [mau](javascript:void).\n\n- item 1\n- item 2\n\n| a | b |\n|---|---|\n| 1 | 2 |\n\n"
                     "### Faça agora\n\nFaça.\n\n### Em uma frase\n\nFeito.\n\n## Referências\n\n1. Fonte.\n")
        r = montar(md, os.path.join(d, "saida"), agora="2026-12-23T00:00:00Z")
        z = zipfile.ZipFile(r["epub"])
        nomes = z.namelist()
        t("mimetype é o primeiro e sem compressão", nomes[0] == "mimetype" and
          z.getinfo("mimetype").compress_type == zipfile.ZIP_STORED)
        t("mimetype certo", z.read("mimetype") == b"application/epub+zip")
        t("container aponta para o opf", b"EPUB/content.opf" in z.read("META-INF/container.xml"))
        opf = ET.fromstring(z.read("EPUB/content.opf"))
        ns = {"o": "http://www.idpf.org/2007/opf", "dc": "http://purl.org/dc/elements/1.1/"}
        t("opf com idioma pt-BR", opf.find(".//dc:language", ns).text == "pt-BR")
        t("opf com título escapado", opf.find(".//dc:title", ns).text == "Livro & Teste")
        props = [m.get("property") for m in opf.findall(".//o:meta", ns)]
        t("metadados de acessibilidade", {"schema:accessMode", "schema:accessModeSufficient",
                                          "schema:accessibilityFeature", "schema:accessibilityHazard",
                                          "schema:accessibilitySummary"} <= set(props))
        t("sem conformidade declarada sem pedir", "dcterms:conformsTo" not in props)
        hrefs = [i.get("href") for i in opf.findall(".//o:item", ns)]
        t("todo arquivo do manifesto existe", all("EPUB/" + h in nomes for h in hrefs))
        t("3 capítulos", r["capitulos"] == 3)
        bem_formados = True
        for n in nomes:
            if n.endswith(".xhtml"):
                try:
                    ET.fromstring(z.read(n))
                except ET.ParseError as e:
                    print("   ", n, e)
                    bem_formados = False
        t("todo XHTML bem formado (o '<um>' do título foi escapado)", bem_formados)
        nav = z.read("EPUB/nav.xhtml").decode()
        t("sumário com o subtítulo do capítulo", "faca-agora" in nav and 'epub:type="toc"' in nav)
        cap = [n for n in nomes if "capitulo" in n][0]
        t("link com esquema perigoso vira texto, o https fica", 'href="javascript' not in z.read(cap).decode()
          and 'href="https://exemplo.com"' in z.read(cap).decode())
        t("caixa do 'Faça agora'", 'class="faca-agora"' in z.read(cap).decode())
        ref = [n for n in nomes if "referencias" in n][0]
        t("referências como bibliografia, com o papel ARIA (o Ace cobra)",
          'epub:type="bibliography" role="doc-bibliography"' in z.read(ref).decode())
        t("HTML de impressão com @page", "@page" in open(r["html"], encoding="utf-8").read())
        r2 = montar(md, os.path.join(d, "saida2"), declarar=True, agora="2026-12-23T00:00:00Z")
        t("conformidade só com --declarar-conformidade",
          b"dcterms:conformsTo" in zipfile.ZipFile(r2["epub"]).read("EPUB/content.opf"))
        t("identificador estável entre montagens", r["identificador"] == r2["identificador"])
    print(f"{ok}/{total} testes passaram")
    return ok == total


def main(argv):
    if "--testar" in argv:
        return 0 if testar() else 1
    args = [a for a in argv if not a.startswith("--")]
    saida = argv[argv.index("--saida") + 1] if "--saida" in argv else "saida_ebook"
    pag = argv[argv.index("--pagina") + 1] if "--pagina" in argv else "A5"
    args = [a for a in args if a not in (saida, pag)]
    if not args:
        print(__doc__)
        return 2
    r = montar(args[0], saida, pag, "--pdf" in argv, "--declarar-conformidade" in argv)
    print(f"EPUB: {r['epub']}\nHTML para imprimir: {r['html']}\nPDF: {r['pdf'] or 'não gerado (use --pdf com Chrome)'}"
          f"\n{r['capitulos']} capítulo(s), {r['imagens']} imagem(ns)\nAgora: epubcheck {r['epub']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
