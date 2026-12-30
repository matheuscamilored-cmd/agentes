#!/usr/bin/env python3
"""ZÊUXIS · conferir_template.py — confere uma página ou peça em HTML antes de abrir no navegador.

Uso:
  python3 ZEUXIS/scripts/conferir_template.py pagina.html [--tipo site|app|post] [--final] [--autonomo] [--json]
  python3 ZEUXIS/scripts/conferir_template.py --testar

--tipo site (padrão): site, landing page, página de captura.   --tipo app: tela de software (regras do Thomas 16.1).
--tipo post: peça de rede social em HTML (slides com class "slide"); o texto segue a receita 13.14 do FLASH.
--final: marcadores ([PREENCHER], [CONFERIR], TODO, {{ }}) viram FALHA.   --autonomo: nenhum arquivo de fora.

Nota = 100 − 15 por FALHA − 4 por AVISO (mínimo 0). Pronto para entregar = 0 FALHA.
O que confere (T1 a T26):
  T1  <html lang>                         T13 "cara de IA": frase pronta, degradê roxo-azul, texto em degradê
  T2  viewport (sem travar o zoom)        T14 marcadores esquecidos
  T3  um h1 só                            T15 campo de formulário sem rótulo
  T4  imagem sem alt                      T16 <title> e descrição
  T5  alert, confirm, prompt              T17 outline: none sem :focus-visible
  T6  lorem ipsum                         T18 peso das imagens locais
  T7  emoji (site e app: nunca; post: em toda linha, FLASH 13.14)
  T8  movimento sem prefers-reduced-motion T19 zoom travado (user-scalable=no, maximum-scale=1)
  T9  contraste dos pares declarados      T20 campo com letra menor que 16 px (o iPhone dá zoom)
  T10 famílias de letra (mais de 2)       T21 link ou botão sem nome (só ícone, sem aria-label)
  T11 arquivos de fora e http sem s       T22 target=_blank sem rel="noopener"
  T12 formulário mandando por http        T23 número de vitrine sem fonte (99%, 10x, +500)
                                          T24 depoimento sem data-real="sim" (depoimento inventado não entra)
  T25 visual genérico: rótulo em caixa alta espaçada, numeração 01/02/03, palavra colorida no título (v1.1)
  T26 site ou peça sem imagem com profundidade (foto, imagem gerada hiper-realista, vídeo, sequência em <canvas>);
      desenho chapado em SVG e lugar de foto vago não contam
      (v1.1). Com --final é FALHA; página que não pede imagem escreve o motivo em <meta name="zeuxis:imagem" content="...">
A nota é PISO, não aprovação: 100 quer dizer que nada básico falhou, não que ficou bonito. Quem aprova é o olho, com a
folha lado a lado (lado_a_lado.mjs) contra duas referências.
Pares de contraste: <meta name="zeuxis:pares" content="var(--tinta)/var(--fundo); grande:#fff/var(--marca)">
("grande:" = letra de 24 px ou mais, ou 19 px em negrito: basta 3:1). Biblioteca padrão do Python, sem rede.
"""
import argparse, json, os, re, sys
from html.parser import HTMLParser

FONTES_LIVRES = ("fonts.googleapis.com", "fonts.gstatic.com")
CLICHES = [
    "unleash", "elevate your", "supercharge", "revolutionize", "cutting-edge", "game-changer", "seamless",
    "next level", "take your business", "all-in-one solution", "unlock the power", "the future of",
    "leve seu negócio", "próximo nível", "revolucione", "transforme seu negócio", "solução completa",
    "de ponta", "inovador", "sem complicação", "o futuro é agora", "potencialize", "alavanque",
    "experiência única", "eleve sua", "desbloqueie",
]
MARCADORES = re.compile(r"\[(PREENCHER|CONFERIR|MURDOCK)(?::[^\]]*)?\]|\bTODO\b|\{\{[^}]*\}\}")
EMOJI_FIXOS = set("☔☕♈♉♊♋♌♍♎♏♐♑♒♓♿⚓⚡⚪⚫⚽⚾⛄⛅⛎⛔⛪⛲⛳⛵⛺⛽✅✊✋✨❌❎❓❔❕❗➕➖➗➰➿⭐⭕⌚⌛⏩⏪⏫⏬⏰⏳")
VAZIOS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
NOMES_COR = {"white": (255, 255, 255), "black": (0, 0, 0), "transparent": None}


def tem_emoji(texto):
    for i, ch in enumerate(texto):
        o = ord(ch)
        if 0x1F000 <= o <= 0x1FAFF or ch in EMOJI_FIXOS:
            return True
        if 0x2600 <= o <= 0x27BF and texto[i + 1:i + 2] == "\ufe0f":
            return True
    return False


def comeca_com_emoji(texto):
    t = texto.strip()
    # número em tecla (1️⃣ 2️⃣ 3️⃣, # e *): dígito + U+FE0F opcional + U+20E3, o dicionário do FLASH usa para passos
    if re.match(r"[0-9#*]\ufe0f?\u20e3", t):
        return True
    return bool(t) and tem_emoji(t[:3])


class Leitor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags = []          # (tag, attrs dict)
        self.textos = []        # texto visível
        self.scripts = []       # conteúdo de <script> sem src
        self.css = []           # conteúdo de <style> e style=""
        self.pilha = []         # (tag, attrs)
        self.slides = []        # [(tag, texto)] por elemento de texto dentro de .slide
        self.title = ""
        self._buf = None        # texto do elemento de texto atual dentro de slide
        self._ancora = []       # [attrs, texto, tem_svg] de <a> e <button> abertos

    def _no_slide(self):
        return any("slide" in (a.get("class") or "").split() for _, a in self.pilha)

    def handle_starttag(self, tag, attrs):
        a = {k: (v if v is not None else "") for k, v in attrs}
        self.tags.append((tag, a))
        if "style" in a:
            self.css.append("x{" + a["style"] + "}")
        if tag in ("a", "button"):
            self._ancora.append([a, "", False])
        if tag == "svg" and self._ancora:
            self._ancora[-1][2] = True
        if tag in ("p", "li", "h1", "h2", "h3") and self._no_slide() and "data-sem-emoji" not in a:
            self._buf = [tag, ""]
        if tag not in VAZIOS:
            self.pilha.append((tag, a))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VAZIOS and self.pilha and self.pilha[-1][0] == tag:
            self.pilha.pop()

    def handle_endtag(self, tag):
        if self._buf and tag == self._buf[0]:
            self.slides.append(tuple(self._buf))
            self._buf = None
        if tag in ("a", "button") and self._ancora:
            self.tags.append(("_fim_" + tag, {"_texto": self._ancora[-1][1].strip(),
                                              "_svg": self._ancora[-1][2], **self._ancora[-1][0]}))
            self._ancora.pop()
        for i in range(len(self.pilha) - 1, -1, -1):
            if self.pilha[i][0] == tag:
                del self.pilha[i:]
                break

    def handle_data(self, data):
        atual = self.pilha[-1][0] if self.pilha else ""
        if atual == "script":
            self.scripts.append(data)
        elif atual == "style":
            self.css.append(data)
        elif atual == "title":
            self.title += data
        else:
            if data.strip():
                self.textos.append(data)
            if self._buf is not None:
                self._buf[1] += data
            for anc in self._ancora:
                anc[1] += data


def variaveis(css):
    v = {}
    for bloco in re.findall(r"(?::root|html)\s*\{([^}]*)\}", css):
        for nome, valor in re.findall(r"(--[\w-]+)\s*:\s*([^;]+)", bloco):
            v.setdefault(nome.strip(), valor.strip())
    return v


def cor(txt, vars_, prof=0):
    t = txt.strip().lower()
    m = re.fullmatch(r"var\(\s*(--[\w-]+)\s*(?:,\s*(.+))?\)", t)
    if m:
        if prof > 8:
            return None
        if m.group(1) in vars_:
            return cor(vars_[m.group(1)], vars_, prof + 1)
        return cor(m.group(2), vars_, prof + 1) if m.group(2) else None
    if t in NOMES_COR:
        return NOMES_COR[t]
    m = re.fullmatch(r"#([0-9a-f]{3,8})", t)
    if m:
        h = m.group(1)
        if len(h) in (3, 4):
            if len(h) == 4 and h[3] != "f":
                return None
            return tuple(int(c * 2, 16) for c in h[:3])
        if len(h) in (6, 8):
            if len(h) == 8 and h[6:] != "ff":
                return None
            return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
        return None
    m = re.fullmatch(r"rgba?\(\s*([\d.]+)[ ,]+([\d.]+)[ ,]+([\d.]+)(?:\s*[,/]\s*([\d.]+%?))?\s*\)", t)
    if m:
        if m.group(4) and m.group(4) not in ("1", "100%", "1.0"):
            return None
        return tuple(int(float(m.group(i))) for i in (1, 2, 3))
    return None


def luminancia(rgb):
    def canal(c):
        c = c / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (canal(x) for x in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contraste(a, b):
    la, lb = sorted((luminancia(a), luminancia(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def matiz(rgb):
    r, g, b = (x / 255 for x in rgb)
    mx, mn = max(r, g, b), min(r, g, b)
    if mx == mn or mx - mn < 0.15:
        return None
    if mx == r:
        h = (g - b) / (mx - mn) % 6
    elif mx == g:
        h = (b - r) / (mx - mn) + 2
    else:
        h = (r - g) / (mx - mn) + 4
    return h * 60


def familias(css):
    nomes = set()
    genericas = {"serif", "sans-serif", "monospace", "system-ui", "ui-sans-serif", "ui-serif", "ui-monospace",
                 "cursive", "inherit", "initial", "unset", "-apple-system", "blinkmacsystemfont", "emoji"}
    for decl in re.findall(r"font-family\s*:\s*([^;}{]+)", css):
        primeira = decl.split(",")[0].strip().strip("'\"").lower()
        if primeira and primeira not in genericas and not primeira.startswith("var("):
            nomes.add(primeira)
    for valor in re.findall(r"--(?:f|font|fonte)-[\w-]*\s*:\s*([^;}{]+)", css):
        primeira = valor.split(",")[0].strip().strip("'\"").lower()
        if primeira and primeira not in genericas and not primeira.startswith("var("):
            nomes.add(primeira)
    return nomes


def conferir(html, tipo="site", final=False, autonomo=False, pasta="."):
    L = Leitor()
    L.feed(html)
    css = "\n".join(L.css)
    js = "\n".join(L.scripts)
    texto = " ".join(L.textos)
    vars_ = variaveis(css)
    falhas, avisos = [], []

    def f(cod, msg):
        falhas.append(f"[{cod}] {msg}")

    def a(cod, msg):
        avisos.append(f"[{cod}] {msg}")

    tags = L.tags
    def todas(nome):
        return [x for t, x in tags if t == nome]

    # T1
    htmls = todas("html")
    if not htmls or not htmls[0].get("lang"):
        f("T1", "falta o idioma em <html lang=\"pt-BR\"> (leitor de tela e tradutor usam)")
    # T2 / T19
    vp = [m for m in todas("meta") if m.get("name", "").lower() == "viewport"]
    if not vp and tipo != "post":
        f("T2", "falta <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\"> (no celular abre miniatura)")
    for m in vp:
        c = m.get("content", "").replace(" ", "").lower()
        if "user-scalable=no" in c or "user-scalable=0" in c or re.search(r"maximum-scale=1(\.0)?(,|$)", c):
            f("T19", "o zoom está travado no viewport (quem enxerga pouco precisa ampliar)")
    # T3
    h1 = todas("h1")
    if tipo != "post":
        if len(h1) == 0:
            f("T3", "a página não tem h1 (o título principal, para busca e leitor de tela)")
        elif len(h1) > 1:
            a("T3", f"{len(h1)} h1 na página; deixe um só")
    # T4
    sem_alt = [x.get("src", "?") for x in todas("img") if "alt" not in x]
    if sem_alt:
        f("T4", f"{len(sem_alt)} imagem(ns) sem alt (use alt=\"\" só na decorativa): {', '.join(sem_alt[:3])}")
    # T5
    eventos = " ".join(v for _, x in tags for k, v in x.items() if k.startswith("on"))
    if re.search(r"(?<![\w.])(?:window\.)?(alert|confirm|prompt)\s*\(", js + " " + eventos):
        f("T5", "usa alert, confirm ou prompt (janela nativa): use a janela da casa, que fecha no X, num botão ou no Esc")
    # T6
    if re.search(r"lorem ipsum|dolor sit amet", html, re.I):
        f("T6", "tem lorem ipsum: texto de verdade ou [PREENCHER] com o que falta")
    # T7
    if tipo in ("site", "app"):
        com = [t.strip()[:40] for t in L.textos if tem_emoji(t)]
        if com:
            f("T7", f"emoji em {tipo} ({len(com)} trecho(s), ex.: \"{com[0]}\"): ícone em SVG com a palavra ao lado")
    else:
        sem = [t.strip()[:40] for _, t in L.slides if t.strip() and not comeca_com_emoji(t)]
        if not L.slides:
            a("T7", "não achei texto dentro de elemento com class=\"slide\"")
        elif sem:
            f("T7", f"{len(sem)} linha(s) de slide sem emoji no começo (FLASH 13.14), ex.: \"{sem[0]}\"")
    # T8
    anima = re.search(r"@keyframes|animation\s*:|animation-name|transition\s*:|animation-timeline", css) or \
        re.search(r"\.animate\(|requestAnimationFrame|IntersectionObserver", js)
    if anima and "prefers-reduced-motion" not in (css + js):
        f("T8", "tem movimento e não respeita prefers-reduced-motion (quem enjoa com movimento pede para parar)")
    # T9
    pares = [m.get("content", "") for m in todas("meta") if m.get("name", "").lower() == "zeuxis:pares"]
    if not pares:
        a("T9", "declare os pares de cor de texto e fundo em <meta name=\"zeuxis:pares\"> para eu medir o contraste")
    for item in ";".join(pares).split(";"):
        item = item.strip()
        if not item:
            continue
        grande = item.startswith("grande:")
        item = item.replace("grande:", "", 1)
        if "/" not in item:
            a("T9", f"par mal escrito: \"{item}\" (use texto/fundo)")
            continue
        tx, fd = (p.strip() for p in item.rsplit("/", 1))
        ct, cf = cor(tx, vars_), cor(fd, vars_)
        if ct is None or cf is None:
            a("T9", f"não consegui ler a cor de \"{item}\" (transparência ou valor que não é cor sólida)")
            continue
        r = contraste(ct, cf)
        minimo = 3.0 if grande else 4.5
        if r < minimo:
            f("T9", f"contraste {r:.2f}:1 em {tx} sobre {fd} (mínimo {minimo}:1{' para letra grande' if grande else ''})")
    # T10
    fam = familias(css)
    if len(fam) > 3:
        f("T10", f"{len(fam)} famílias de letra ({', '.join(sorted(fam))}): até 2, e uma mono para número se precisar")
    elif len(fam) == 3:
        a("T10", f"3 famílias de letra ({', '.join(sorted(fam))}): confira se a terceira é a mono de dado")
    # T11
    externos = []
    for t, x in tags:
        url = x.get("src") if t in ("script", "img", "iframe", "video", "audio", "source") else \
            (x.get("href") if t == "link" else None)
        if not url:
            continue
        if url.startswith("http://"):
            f("T11", f"arquivo por http sem s: {url[:60]}")
        if url.startswith(("http://", "https://", "//")):
            host = re.sub(r"^(https?:)?//", "", url).split("/")[0]
            externos.append(host)
            if autonomo:
                f("T11", f"--autonomo e a página puxa {host}")
            elif t == "script" and "integrity" not in x:
                a("T11", f"script de fora sem integrity: {host} (se o servidor dele mudar, a página muda)")
            elif host not in FONTES_LIVRES and t == "link" and "stylesheet" in x.get("rel", ""):
                a("T11", f"CSS de fora: {host}")
    # T12
    for x in todas("form"):
        if x.get("action", "").startswith("http://"):
            f("T12", "formulário manda por http sem s (dado da pessoa vai aberto)")
    # T25 (v1.1): os sinais do visual genérico que a rodada 5 tirou
    for sel, corpo in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        esp = re.search(r"letter-spacing\s*:\s*(-?[\d.]+)(em|px)", corpo)
        largo = esp and float(esp.group(1)) >= (0.08 if esp.group(2) == "em" else 1.2)
        if largo and re.search(r"text-transform\s*:\s*uppercase", corpo):
            a("T25", f"rótulo em caixa alta espaçada ({sel.strip()[:40]}): use frase normal, ou tire o rótulo")
            break
    zeros = [x.strip()[:20] for x in L.textos if re.match(r"\s*0\d\s*(?:$|[/.·|–-])", x)]
    if zeros or "decimal-leading-zero" in css:
        a("T25", f"numeração 01/02/03 ({zeros[0] if zeros else 'contador do CSS'}): só numere o que tem ordem de verdade, e com 1, 2, 3")
    for sel, corpo in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        if re.search(r"(?:\bh1|\bh2|\.titulo)\b[^,{]*\s(?:strong|em|b|i|span)\b", sel) and re.search(r"(?:^|;|\s)color\s*:", corpo):
            a("T25", f"palavra colorida no título ({sel.strip()[:40]}): título de uma cor só; o destaque vem do peso")
            break
    # T26 (v1.1)
    if tipo in ("site", "post"):
        motivo = next((m.get("content", "").strip() for m in todas("meta") if m.get("name", "").lower() == "zeuxis:imagem"), "")
        fundo_foto = re.search(r"url\(\s*[\"']?(?!data:image/svg)[^)\"']+\.(?:jpe?g|png|webp|avif)", css + " ".join(x.get("style", "") for _, x in tags), re.I)
        fotos = [x for x in todas("img") if not re.search(r"^data:image/svg|\.svg$", x.get("src", "").lower().split("?")[0])]
        if not (fotos or todas("canvas") or todas("video") or fundo_foto or motivo):
            (f if final else a)("T26", "nenhuma imagem com profundidade (foto, imagem gerada hiper-realista ou vídeo): desenho chapado em SVG "
                                       "não segura a primeira tela; ponha a foto da cena (receita 8.3 do prompt) ou escreva o motivo em <meta name=\"zeuxis:imagem\">")
    # T13
    baixo = texto.lower()
    achados = [c for c in CLICHES if c in baixo]
    for g in re.findall(r"linear-gradient\(([^;{}]+)\)", css):
        cores = [cor(c, vars_) for c in re.findall(r"#[0-9a-fA-F]{3,8}|rgba?\([^)]*\)|var\(--[\w-]+\)", g)]
        hs = [matiz(c) for c in cores if c]
        if any(h is not None and 255 <= h <= 300 for h in hs) and any(h is not None and 190 <= h < 250 for h in hs):
            achados.append("degradê roxo-azul")
            break
    if re.search(r"background-clip\s*:\s*text", css) and "gradient" in css:
        achados.append("título em degradê")
    if achados:
        (f if len(achados) >= 3 else a)("T13", f"cara de IA: {', '.join(achados[:6])} (passaria pelo concorrente se trocasse o logo?)")
    # T14
    marc = MARCADORES.findall(html)
    if marc:
        (f if final else a)("T14", f"{len(marc)} marcador(es) esquecido(s) ([PREENCHER], [CONFERIR], TODO, {{{{ }}}})")
    # T15
    ids_rotulados = {x.get("for") for x in todas("label") if x.get("for")}
    campos = [x for t, x in tags if t in ("input", "select", "textarea")
              and x.get("type", "text") not in ("hidden", "submit", "button", "reset", "image")]
    sem_rotulo = [x.get("name") or x.get("id") or "?" for x in campos
                  if x.get("id") not in ids_rotulados and not x.get("aria-label") and not x.get("aria-labelledby")]
    # rótulo que envolve o campo
    envolvidos = len(re.findall(r"<label[^>]*>(?:(?!</label>).)*<(?:input|select|textarea)", html, re.S | re.I))
    if len(sem_rotulo) > envolvidos:
        f("T15", f"campo(s) sem rótulo: {', '.join(sem_rotulo[:4])} (placeholder não é rótulo)")
    # T16
    if not L.title.strip():
        f("T16", "falta <title> (o nome na aba e no resultado da busca)")
    if tipo == "site" and not any(m.get("name", "").lower() == "description" for m in todas("meta")):
        a("T16", "falta <meta name=\"description\"> (o texto embaixo do link no Google e no WhatsApp)")
    # T17
    if re.search(r"outline\s*:\s*(none|0)\b", css) and ":focus-visible" not in css:
        f("T17", "outline: none sem :focus-visible (quem usa teclado se perde)")
    # T18
    for x in todas("img"):
        src = x.get("src", "")
        if src and not re.match(r"^(https?:|//|data:)", src):
            caminho = os.path.join(pasta, src.split("?")[0])
            if os.path.isfile(caminho):
                kb = os.path.getsize(caminho) / 1024
                if kb > 1024:
                    f("T18", f"{src} tem {kb:.0f} KB (acima de 1 MB: a página demora no 4G)")
                elif kb > 300:
                    a("T18", f"{src} tem {kb:.0f} KB (passe para WebP ou AVIF e corte no tamanho de tela)")
            else:
                a("T18", f"imagem não achada: {src}")
    # T20
    for sel, corpo in re.findall(r"([^{}]+)\{([^}]*)\}", css):
        if re.search(r"\b(input|select|textarea)\b", sel):
            m = re.search(r"font-size\s*:\s*([\d.]+)px", corpo)
            if m and float(m.group(1)) < 16:
                a("T20", f"campo com letra de {m.group(1)} px em \"{sel.strip()[:40]}\" (abaixo de 16 px o iPhone dá zoom)")
    # T21
    for t, x in tags:
        if t in ("_fim_a", "_fim_button"):
            if not x["_texto"] and not x.get("aria-label") and not x.get("aria-labelledby") and not x.get("title"):
                f("T21", f"{t[5:]} sem nome (só ícone): ponha aria-label com o que ele faz")
                break
    # T22
    for x in todas("a"):
        if x.get("target") == "_blank" and "noopener" not in x.get("rel", "") and "noreferrer" not in x.get("rel", ""):
            a("T22", "link com target=_blank sem rel=\"noopener\"")
            break
    # T23
    for t in L.textos:
        if re.search(r"\b\d{2,3}([.,]\d+)?\s?%|\b\d+\s?x\b|\+\s?\d{2,}", t, re.I):
            perto = html[max(0, html.find(t) - 300):html.find(t) + len(t) + 300]
            if "data-fonte" not in perto and "[CONFERIR]" not in perto:
                a("T23", f"número de vitrine sem fonte: \"{t.strip()[:40]}\" (data-fonte=\"...\" ou [CONFERIR])")
                break
    # T24
    marcado = any((t == "blockquote" or "depoimento" in x.get("class", "")) and x.get("data-real") != "sim"
                  for t, x in tags)
    jeito = re.search(r"[\"“][^\"”]{8,}[\"”]\s*[—–-]\s*[A-ZÁÉÍÓÚ][a-záéíóúãõç]+", texto)
    if marcado or (jeito and 'data-real="sim"' not in html):
        a("T24", "depoimento sem data-real=\"sim\": só entra depoimento de cliente real, com autorização (MURDOCK)")

    nota = max(0, 100 - 15 * len(falhas) - 4 * len(avisos))
    return {"nota": nota, "falhas": falhas, "avisos": avisos, "familias": sorted(fam),
            "externos": sorted(set(externos)), "tipo": tipo}


BOM = """<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Sites que vendem para quem tem loja.">
<meta name="zeuxis:pares" content="var(--tinta)/var(--fundo); grande:var(--fundo)/var(--marca)">
<title>Digital Owl</title>
<style>:root{--fundo:#0f1412;--tinta:#eef5f1;--marca:#7fe0b4;--f-titulo:"Unbounded", sans-serif;--f-texto:system-ui, sans-serif}
body{font-family:var(--f-texto)} h1{font-family:var(--f-titulo)}
a:focus-visible{outline:2px solid var(--marca)} .bloco{transition:transform .3s}
input{font-size:16px}
@media (prefers-reduced-motion: reduce){.bloco{transition:none}}</style></head>
<body><header><a href="#contato" aria-label="Falar no WhatsApp"><svg aria-hidden="true"></svg></a></header>
<main><h1>Seu site pronto em poucos dias</h1><p>Você fala, a gente monta.</p>
<img src="https://exemplo.com/a.webp" alt="Loja no celular">
<form action="https://exemplo.com/f"><label for="nome">Nome</label><input id="nome" name="nome"></form>
</main></body></html>"""

POST = """<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>Carrossel</title>
<meta name="zeuxis:pares" content="#ffffff/#111111"></head><body>
<section class="slide"><img src="https://exemplo.com/cena.webp" alt="Loja acesa à noite"><h2>🛍️ Seu site em 7 dias</h2><p>👉 Chame no WhatsApp</p><p data-sem-emoji>@digitalowl</p></section>
</body></html>"""


def testar():
    casos = []

    def caso(nome, html, cod, falha=True, **kw):
        r = conferir(html, **kw)
        lista = r["falhas"] if falha else r["avisos"]
        if cod is None:
            ok = not r["falhas"] and not r["avisos"]
        else:
            ok = any(x.startswith(f"[{cod}]") for x in lista)
        casos.append((nome, ok, r))

    caso("página boa passa limpa", BOM, None)
    caso("sem lang reprova", BOM.replace(' lang="pt-BR"', ""), "T1")
    caso("sem viewport reprova", re.sub(r'<meta name="viewport"[^>]*>', "", BOM), "T2")
    caso("zoom travado reprova", BOM.replace("initial-scale=1", "initial-scale=1, maximum-scale=1"), "T19")
    caso("sem h1 reprova", BOM.replace("<h1>", "<h2>").replace("</h1>", "</h2>"), "T3")
    caso("imagem sem alt reprova", BOM.replace(' alt="Loja no celular"', ""), "T4")
    caso("alert reprova", BOM.replace("</body>", "<script>alert('oi')</script></body>"), "T5")
    caso("alert no onsubmit reprova", BOM.replace('<form action', '<form onsubmit="alert(1)" action'), "T5")
    caso("cor em --fundo não conta como família", BOM.replace("--fundo:#0f1412", "--fundo:#0f1412;--fundo-2:#111;--fundo-3:#222"), None)
    caso("lorem reprova", BOM.replace("Você fala", "Lorem ipsum dolor"), "T6")
    caso("emoji em site reprova", BOM.replace("Você fala", "🚀 Você fala"), "T7")
    caso("post bom passa limpo", POST, None, tipo="post")
    caso("passo com número em tecla passa", POST.replace("👉 Chame", "1️⃣ Chame"), None, tipo="post")
    caso("linha de slide sem emoji reprova", POST.replace("👉 Chame", "Chame"), "T7", tipo="post")
    caso("movimento sem reduced-motion reprova", re.sub(r"@media \(prefers-reduced-motion[^}]*\}\}", "", BOM), "T8")
    caso("contraste baixo reprova", BOM.replace("--tinta:#eef5f1", "--tinta:#334039"), "T9")
    caso("sem pares avisa", re.sub(r'<meta name="zeuxis:pares"[^>]*>', "", BOM), "T9", False)
    caso("quatro famílias reprova", BOM.replace("body{", "p{font-family:Lobster}div{font-family:Arial}span{font-family:Roboto}body{"), "T10")
    caso("script de fora por http reprova", BOM.replace("</body>", '<script src="http://cdn.x.com/a.js"></script></body>'), "T11")
    caso("--autonomo reprova arquivo de fora", BOM, "T11", autonomo=True)
    caso("form por http reprova", BOM.replace('action="https://', 'action="http://'), "T12")
    caso("três clichês reprova", BOM.replace("Você fala, a gente monta.", "Unleash o próximo nível com solução completa."), "T13")
    caso("degradê roxo-azul avisa", BOM.replace(".bloco{", ".hero{background:linear-gradient(90deg,#8b5cf6,#3b82f6)} .bloco{"), "T13", False)
    caso("marcador avisa", BOM.replace("Você fala", "[PREENCHER] Você fala"), "T14", False)
    caso("marcador com explicação reprova no --final", BOM.replace("Você fala", "[PREENCHER: a promessa] Você fala"), "T14", final=True)
    caso("marcador com --final reprova", BOM.replace("Você fala", "[PREENCHER] Você fala"), "T14", final=True)
    caso("campo sem rótulo reprova", BOM.replace('<label for="nome">Nome</label>', ""), "T15")
    caso("rótulo que envolve passa", BOM.replace('<label for="nome">Nome</label><input id="nome" name="nome">',
                                               '<label>Nome <input name="nome"></label>'), None)
    caso("sem title reprova", BOM.replace("<title>Digital Owl</title>", ""), "T16")
    caso("outline none sem focus-visible reprova", BOM.replace("a:focus-visible{outline:2px solid var(--marca)}", "a{outline:none}"), "T17")
    caso("campo com 14px avisa", BOM.replace("input{font-size:16px}", "input{font-size:14px}"), "T20", False)
    caso("botão só com ícone reprova", BOM.replace(' aria-label="Falar no WhatsApp"', ""), "T21")
    caso("número sem fonte avisa", BOM.replace("Você fala, a gente monta.", "Mais de 500 clientes, 99% felizes."), "T23", False)
    caso("depoimento sem data-real avisa", BOM.replace("</main>", "<blockquote>Ótimo</blockquote></main>"), "T24", False)
    caso("depoimento com aspas e nome avisa", BOM.replace("</main>", "<p>\"Melhor coisa que fiz\" — João S.</p></main>"), "T24", False)
    caso("depoimento real passa", BOM.replace("</main>", '<blockquote data-real="sim">Ótimo</blockquote></main>'), None)
    ESTILO = "body{"
    caso("caixa alta espaçada avisa", BOM.replace(ESTILO, ".rot{text-transform:uppercase;letter-spacing:.16em}body{", 1), "T25", False)
    caso("caixa alta sem espaço passa", BOM.replace(ESTILO, ".rot{text-transform:uppercase;letter-spacing:.02em}body{", 1), None)
    caso("numeração 01 avisa", BOM.replace("<p>Você fala", "<b>01</b><p>Você fala"), "T25", False)
    caso("contador com zero avisa", BOM.replace(ESTILO, "li::before{content:counter(p, decimal-leading-zero)}body{", 1), "T25", False)
    caso("horário no texto não é numeração", BOM.replace("Você fala", "Às 08h você fala"), None)
    caso("palavra colorida no título avisa", BOM.replace(ESTILO, ".hero h1 strong{font-weight:900;color:#7be3b5}body{", 1), "T25", False)
    caso("peso no título passa", BOM.replace(ESTILO, ".hero h1 strong{font-weight:900}body{", 1), None)
    SEM_FOTO = BOM.replace('<img src="https://exemplo.com/a.webp" alt="Loja no celular">', '<svg role="img" aria-label="Loja"></svg>')
    caso("só SVG chapado avisa", SEM_FOTO, "T26", False)
    caso("só SVG chapado reprova no --final", SEM_FOTO, "T26", final=True)
    caso("cena em canvas passa", SEM_FOTO.replace("<svg role=", "<canvas></canvas><svg role="), None)
    caso("lugar de foto vago (SVG embutido) avisa", BOM.replace("https://exemplo.com/a.webp", "data:image/svg+xml,%3Csvg/%3E"), "T26", False)
    caso("motivo escrito passa", SEM_FOTO.replace("</head>", '<meta name="zeuxis:imagem" content="página de termos, só texto"></head>'), None, final=True)
    caso("foto de fundo no CSS passa", SEM_FOTO.replace(ESTILO, ".topo{background:url(loja.webp)}body{", 1), None)
    ruins = [n for n, ok, _ in casos if not ok]
    for n, ok, r in casos:
        print(("ok    " if ok else "FALHA ") + n + ("" if ok else f"  -> {r['falhas'] + r['avisos']}"))
    print(f"{len(casos) - len(ruins)} de {len(casos)} testes passaram")
    return 0 if not ruins else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("arquivo", nargs="?")
    ap.add_argument("--tipo", choices=["site", "app", "post"], default="site")
    ap.add_argument("--final", action="store_true")
    ap.add_argument("--autonomo", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--testar", action="store_true")
    a = ap.parse_args()
    if a.testar:
        return testar()
    if not a.arquivo:
        ap.error("passe o arquivo HTML (ou --testar)")
    with open(a.arquivo, encoding="utf-8") as fh:
        html = fh.read()
    r = conferir(html, a.tipo, a.final, a.autonomo, os.path.dirname(os.path.abspath(a.arquivo)))
    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
    else:
        print(f"{os.path.basename(a.arquivo)} ({a.tipo}): nota {r['nota']}/100, "
              f"{len(r['falhas'])} falha(s), {len(r['avisos'])} aviso(s)")
        for x in r["falhas"]:
            print("FALHA " + x)
        for x in r["avisos"]:
            print("aviso " + x)
        if r["externos"]:
            print("de fora: " + ", ".join(r["externos"]))
    return 1 if r["falhas"] else 0


if __name__ == "__main__":
    sys.exit(main())
