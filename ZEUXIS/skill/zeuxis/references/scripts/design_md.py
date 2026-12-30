#!/usr/bin/env python3
"""ZÊUXIS · design_md.py — monta, confere e exporta o DESIGN.md de um projeto (formato aberto do Google Labs).

Uso:
  python3 ZEUXIS/scripts/design_md.py montar --css estilo.css --nome "Holofote" [--descricao "..."]
          [--mapa primary=--luz,surface=--palco,on-surface=--tinta,on-primary=#1a1206] [--saida DESIGN.md]
  python3 ZEUXIS/scripts/design_md.py conferir DESIGN.md [--final] [--json]
  python3 ZEUXIS/scripts/design_md.py css DESIGN.md            (os tokens viram variáveis CSS num :root)
  python3 ZEUXIS/scripts/design_md.py --testar

O DESIGN.md é um arquivo na raiz do projeto: em cima, os tokens em YAML (cores, letras, cantos, espaços,
movimento, componentes); embaixo, o texto que explica como usar, nas 10 seções na ordem do formato
(Overview, Colors, Typography, Layout, Elevation & Depth, Shapes, Motion & Micro-interaction,
Voice & Content Strategy, Components, Do's and Don'ts). O Thomas e qualquer IA leem antes de mexer na tela.
Formato: github.com/google-labs-code/design.md (Apache-2.0), versão "alpha", lido em 30/12/2026.

O que o "conferir" confere (D1 a D15; o lint oficial do Google é a segunda opinião, ver LEIA-ME):
  D1 bloco de tokens no topo (--- ... ---)      D7  referência {a.b} que não existe
  D2 YAML que dá para ler                         D8  seção repetida, fora de ordem ou faltando
  D3 name                                         D9  contraste dos pares on-X sobre X (4,5:1; 3:1 é FALHA)
  D4 colors.primary                               D10 chave de topo repetida (topo e bloco ```yaml)
  D5 cor que não é cor CSS                        D11 marcador [PREENCHER] (com --final vira FALHA)
  D6 medida sem px, em ou rem; lineHeight errado  D12 duração de movimento sem "ms"
  D13 contraste de texto e fundo de cada componente, com a transparência misturada ao surface
  D14 cor que nenhum componente usa (só quando o arquivo tem components)
  D15 curva de movimento fora do formato (linear() com pontos não passa no lint 0.5.0: vira cubic-bezier)
Biblioteca padrão do Python, sem rede. O YAML lido é o subconjunto que o formato usa (mapas, textos, listas).
"""
import argparse, json, os, re, sys

SECOES = ["Overview", "Colors", "Typography", "Layout", "Elevation & Depth", "Shapes",
          "Motion & Micro-interaction", "Voice & Content Strategy", "Components", "Do's and Don'ts"]
APELIDOS = {"brand & style": "Overview", "layout & spacing": "Layout", "elevation": "Elevation & Depth",
            "motion & micro-interactions": "Motion & Micro-interaction", "motion": "Motion & Micro-interaction"}
SECAO_TOKEN = {"Colors": "colors", "Typography": "typography", "Layout": "spacing", "Shapes": "rounded",
               "Motion & Micro-interaction": "motion", "Components": "components"}
NOMEADAS = {"white", "black", "transparent", "red", "green", "blue", "gray", "grey", "orange", "purple",
            "yellow", "pink", "currentcolor", "cornflowerblue", "navy", "teal", "silver", "maroon", "olive"}


# ---------- YAML mínimo ----------
def _escalar(v):
    v = v.strip()
    if not v:
        return {}
    if (v[0] == v[-1] == '"') or (v[0] == v[-1] == "'"):
        return v[1:-1].replace('\\"', '"')
    if re.fullmatch(r"-?\d+", v):
        return int(v)
    if re.fullmatch(r"-?\d*\.\d+", v):
        return float(v)
    return v


def ler_yaml(texto):
    """Lê mapas aninhados por espaço, textos, números e listas simples (- item ou - chave: valor)."""
    raiz = {}
    pilha = [(-1, raiz)]
    linhas = [l for l in texto.split("\n") if l.strip() and not l.strip().startswith("#")]
    i = 0
    while i < len(linhas):
        l = linhas[i]
        recuo = len(l) - len(l.lstrip(" "))
        if "\t" in l[:recuo + 1]:
            raise ValueError("tabulação no recuo do YAML (use espaços)")
        s = l.strip()
        while pilha and recuo <= pilha[-1][0]:
            pilha.pop()
        if not pilha:
            raise ValueError(f"recuo errado na linha: {s}")
        pai = pilha[-1][1]
        if s.startswith("- "):
            if not isinstance(pai, list):
                raise ValueError(f"item de lista fora de lista: {s}")
            item = s[2:]
            if re.match(r"^[\w-]+\s*:", item):
                k, _, v = item.partition(":")
                d = {k.strip(): _escalar(v)}
                pai.append(d)
                pilha.append((recuo + 1, d))
            else:
                pai.append(_escalar(item))
            i += 1
            continue
        m = re.match(r'^("[^"]+"|[^:#]+?)\s*:(\s+(.*))?$', s)
        if not m:
            raise ValueError(f"linha que não é chave: valor: {s}")
        chave = m.group(1).strip('"')
        valor = (m.group(3) or "").strip()
        if not isinstance(pai, dict):
            raise ValueError(f"chave dentro de lista sem '-': {s}")
        if chave in pai:
            raise ValueError(f"chave repetida: {chave}")
        if valor and not valor.startswith("#"):
            pai[chave] = _escalar(re.sub(r"\s+#.*$", "", valor) if not valor.startswith(('"', "'")) else valor)
        else:
            prox = linhas[i + 1] if i + 1 < len(linhas) else ""
            novo = [] if prox.strip().startswith("- ") else {}
            pai[chave] = novo
            pilha.append((recuo, novo))
        i += 1
    return raiz


def escrever_yaml(d, recuo=0):
    out = []
    pad = " " * recuo
    for k, v in d.items():
        if isinstance(v, dict):
            out.append(f"{pad}{k}:")
            out.append(escrever_yaml(v, recuo + 2))
        elif isinstance(v, list):
            out.append(f"{pad}{k}:")
            for item in v:
                if isinstance(item, dict):
                    primeira = True
                    for kk, vv in item.items():
                        out.append(f"{pad}  {'- ' if primeira else '  '}{kk}: {_fmt(vv)}")
                        primeira = False
                else:
                    out.append(f"{pad}  - {_fmt(item)}")
        else:
            out.append(f"{pad}{k}: {_fmt(v)}")
    return "\n".join(x for x in out if x != "")


def _fmt(v):
    if isinstance(v, (int, float)):
        return str(v)
    s = str(v)
    if re.search(r'[:#{}\[\],&*?|<>=!%@`"]|^\s|\s$', s) or s == "" or re.fullmatch(r"-?[\d.]+", s):
        return '"' + s.replace('"', '\\"') + '"'
    return s


# ---------- cor ----------
def rgb_de(c):
    c = str(c).strip().lower()
    m = re.fullmatch(r"#([0-9a-f]{3,8})", c)
    if m:
        h = m.group(1)
        if len(h) in (3, 4):
            return tuple(int(x * 2, 16) for x in h[:3]), (int(h[3] * 2, 16) / 255 if len(h) == 4 else 1)
        if len(h) in (6, 8):
            return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)), (int(h[6:], 16) / 255 if len(h) == 8 else 1)
        return None, None
    m = re.fullmatch(r"rgba?\(\s*([\d.]+)[ ,]+([\d.]+)[ ,]+([\d.]+)(?:\s*[,/]\s*([\d.]+)(%?))?\s*\)", c)
    if m:
        a = float(m.group(4)) / (100 if m.group(5) else 1) if m.group(4) else 1
        return tuple(int(float(m.group(i))) for i in (1, 2, 3)), a
    if c == "white":
        return (255, 255, 255), 1
    if c == "black":
        return (0, 0, 0), 1
    return None, None


def e_cor(c):
    c = str(c).strip().lower()
    return bool(rgb_de(c)[0]) or c in NOMEADAS or bool(re.fullmatch(
        r"(hsla?|hwb|oklch|oklab|lch|lab|color-mix|color)\(.+\)", c))


def contraste(a, b):
    def lum(rgb):
        def f(x):
            x /= 255
            return x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4
        r, g, bb = (f(x) for x in rgb)
        return 0.2126 * r + 0.7152 * g + 0.0722 * bb
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def plano(d, prefixo=""):
    out = {}
    for k, v in d.items():
        p = f"{prefixo}.{k}" if prefixo else k
        if isinstance(v, dict):
            out[p] = v
            out.update(plano(v, p))
        else:
            out[p] = v
    return out


# ---------- conferir ----------
def separar(texto):
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", texto, re.S)
    if not m:
        return None, texto
    return m.group(1), m.group(2)


def conferir(texto, final=False):
    falhas, avisos = [], []
    F = lambda c, m: falhas.append(f"[{c}] {m}")
    A = lambda c, m: avisos.append(f"[{c}] {m}")
    topo, corpo = separar(texto)
    tokens = {}
    if topo is None:
        F("D1", "não há bloco de tokens no topo (linha '---', o YAML, linha '---')")
    else:
        try:
            tokens = ler_yaml(topo)
        except ValueError as e:
            F("D2", f"YAML que não dá para ler: {e}")
    for bloco in re.findall(r"```yaml\n(.*?)```", corpo, re.S):
        try:
            extra = ler_yaml(bloco)
        except ValueError as e:
            F("D2", f"bloco yaml no texto que não dá para ler: {e}")
            continue
        for k, v in extra.items():
            if k in tokens:
                F("D10", f"a chave de topo '{k}' aparece duas vezes (no topo e num bloco yaml)")
            else:
                tokens[k] = v
    if tokens and not tokens.get("name"):
        F("D3", "falta 'name' (o nome do projeto)")
    cores = tokens.get("colors") if isinstance(tokens.get("colors"), dict) else {}
    if tokens and "primary" not in cores:
        A("D4", "falta colors.primary (a cor de ação principal; o lint oficial cobra)")
    tudo = plano(tokens)
    # D5
    for caminho, v in plano(cores, "colors").items():
        if not isinstance(v, dict) and not str(v).startswith("{") and not e_cor(v):
            F("D5", f"{caminho} = {v} não é cor CSS")
    # D6
    medida = re.compile(r"^-?\d*\.?\d+(px|em|rem)$")
    for nome, t in (tokens.get("typography") or {}).items():
        if not isinstance(t, dict):
            continue
        for campo in ("fontSize", "letterSpacing"):
            if campo in t and not str(t[campo]).startswith("{") and not medida.match(str(t[campo])):
                F("D6", f"typography.{nome}.{campo} = {t[campo]} (use px, em ou rem; clamp() vai no texto)")
        if "lineHeight" in t and not (isinstance(t["lineHeight"], (int, float)) or medida.match(str(t["lineHeight"]))):
            F("D6", f"typography.{nome}.lineHeight = {t['lineHeight']} (número sem unidade ou px/em/rem)")
        if "fontWeight" in t and not re.fullmatch(r"\d{3}", str(t["fontWeight"])):
            F("D6", f"typography.{nome}.fontWeight = {t['fontWeight']} (número: 400, 700...)")
    for grupo in ("rounded", "spacing"):
        for caminho, v in plano(tokens.get(grupo) or {}, grupo).items():
            if isinstance(v, dict) or str(v).startswith("{"):
                continue
            if grupo == "spacing" and isinstance(v, (int, float)):
                continue
            if grupo == "rounded" and (isinstance(v, (int, float)) or not medida.match(str(v))):
                F("D6", f"{caminho} = {v} (use px, em ou rem)")
    # D7
    for caminho, v in tudo.items():
        for ref in re.findall(r"\{([\w.-]+)\}", str(v)) if not isinstance(v, dict) else []:
            if ref not in tudo:
                F("D7", f"{caminho} aponta para {{{ref}}}, que não existe")
            elif isinstance(tudo[ref], dict) and not caminho.startswith("components."):
                F("D7", f"{caminho} aponta para um grupo ({{{ref}}}); fora de components, aponte para um valor")
    # D12
    for nome, m in (tokens.get("motion") or {}).items():
        if isinstance(m, dict):
            for campo in ("duration", "delay"):
                if campo in m and not re.fullmatch(r"\d+ms", str(m[campo])):
                    F("D12", f"motion.{nome}.{campo} = {m[campo]} (use ms, ex.: 250ms)")
    # D15 curva de movimento que o formato aceita (o lint 0.5.0 recusa linear() com pontos)
    curva_ok = re.compile(r"(linear|ease|ease-in|ease-out|ease-in-out|step-start|step-end|steps\([^)]*\)|"
                          r"cubic-bezier\(\s*[\d.]+\s*,\s*-?[\d.]+\s*,\s*[\d.]+\s*,\s*-?[\d.]+\s*\))")
    for nome, m in (tokens.get("motion") or {}).items():
        if isinstance(m, dict) and "timingFunction" in m and not curva_ok.fullmatch(str(m["timingFunction"]).strip()):
            F("D15", f"motion.{nome}.timingFunction não é aceita pelo formato (use cubic-bezier; mola: mola.py --bezier)")
    # D9
    planas = {k: v for k, v in plano(cores).items() if not isinstance(v, dict)}

    def resolve(v, n=0):
        m = re.fullmatch(r"\{colors\.([\w.-]+)\}", str(v))
        return resolve(planas.get(m.group(1), ""), n + 1) if m and n < 8 else v
    for nome, v in planas.items():
        base = re.sub(r"(^|\.)on-", r"\1", nome)
        if base != nome and base in planas:
            (ct, at), (cf, af) = rgb_de(resolve(v)), rgb_de(resolve(planas[base]))
            if not ct or not cf or at < 1 or af < 1:
                continue
            r = contraste(ct, cf)
            if r < 3:
                F("D9", f"colors.{nome} sobre colors.{base}: {r:.2f}:1 (mínimo 4,5:1 para texto)")
            elif r < 4.5:
                A("D9", f"colors.{nome} sobre colors.{base}: {r:.2f}:1 (só serve para letra grande)")
    # D13 contraste de cada componente (texto sobre fundo), com a transparência misturada ao surface
    comps = tokens.get("components") or {}
    fundo_base = rgb_de(resolve(planas.get("surface", "#ffffff")))[0] or (255, 255, 255)

    def solido(v, base):
        rgb, a = rgb_de(resolve(v))
        if not rgb:
            return None
        return tuple(round(base[i] + (rgb[i] - base[i]) * a) for i in range(3))
    for nome, c in comps.items():
        if not isinstance(c, dict) or "textColor" not in c or "backgroundColor" not in c:
            continue
        fd = solido(c["backgroundColor"], fundo_base)
        tx = solido(c["textColor"], fd) if fd else None
        if not fd or not tx:
            continue
        r = contraste(tx, fd)
        if r < 3:
            F("D13", f"components.{nome}: texto sobre fundo com {r:.2f}:1 (mínimo 4,5:1)")
        elif r < 4.5:
            A("D13", f"components.{nome}: texto sobre fundo com {r:.2f}:1 (só letra grande ou texto que não precisa ser lido)")
    # D14 cor que nenhum componente usa (só quando há components); os papéis do formato ficam de fora
    if comps:
        usadas = set(re.findall(r"\{colors\.([\w.-]+)\}", str(comps)))
        papeis = {"primary", "secondary", "tertiary", "neutral", "surface", "error", "background"}
        sobra = [k for k in planas if k not in usadas and k not in papeis and not k.startswith("on-")]
        if sobra:
            A("D14", f"{len(sobra)} cor(es) que nenhum componente usa: {', '.join(sobra[:8])} (use ou tire)")
    # D8
    titulos = [t.strip() for t in re.findall(r"^## (.+)$", corpo, re.M)]
    vistos, ordem = set(), []
    for t in titulos:
        canon = APELIDOS.get(t.lower(), t)
        if canon in vistos:
            F("D8", f"seção repetida: ## {t}")
        vistos.add(canon)
        if canon in SECOES:
            ordem.append(SECOES.index(canon))
    if ordem != sorted(ordem):
        F("D8", "as seções do formato estão fora de ordem (Overview, Colors, Typography, Layout, ...)")
    omitidas = {str(o.get("section") if isinstance(o, dict) else o).lower() for o in (tokens.get("omitted") or [])}
    for s in SECOES:
        if s not in vistos and SECAO_TOKEN.get(s, s).lower() not in omitidas and s.lower() not in omitidas:
            A("D8", f"falta a seção ## {s} (ou declare em omitted:)")
    # D11
    n = len(re.findall(r"\[PREENCHER\]", texto))
    if n:
        (F if final else A)("D11", f"{n} [PREENCHER] no arquivo")
    nota = max(0, 100 - 15 * len(falhas) - 4 * len(avisos))
    return {"nota": nota, "falhas": falhas, "avisos": avisos, "tokens": len([1 for v in tudo.values() if not isinstance(v, dict)])}


# ---------- montar ----------
def _vars(css):
    v = {}
    for bloco in re.findall(r"(?::root|html)\s*\{([^}]*)\}", css):
        bloco = re.sub(r"/\*.*?\*/", "", bloco, flags=re.S)
        for nome, valor in re.findall(r"(--[\w-]+)\s*:\s*([^;]+)", bloco):
            v.setdefault(nome.strip(), valor.strip())
    return v


def _fonte_curta(valor):
    """font: [estilo] [peso] tamanho[/entrelinha] família  ->  propriedades separadas."""
    m = re.match(r"\s*(?:(italic|normal)\s+)?(?:(\d{3}|bold)\s+)?([\d.]+(?:px|em|rem))(?:\s*/\s*([\d.]+(?:px|em|rem)?))?\s+(.+)", valor)
    if not m:
        return {}
    out = {"font-size": m.group(3), "font-family": m.group(5).strip()}
    if m.group(2):
        out["font-weight"] = "700" if m.group(2) == "bold" else m.group(2)
    if m.group(4):
        out["line-height"] = m.group(4)
    return out


def _regra(css, seletor):
    """Junta, na ordem do arquivo, toda regra que vale para o seletor: ele sozinho, numa lista (h1,h2,h3) ou como
    descendente (.hero h1). A última declaração ganha, como no navegador para regras da mesma força."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"@media[^{]*\{(?:[^{}]*\{[^}]*\})*[^{}]*\}", "", css)   # tamanho do celular não vira token
    base, filho = {}, {}
    for sels, corpo in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        alvo = [x.strip() for x in sels.split(",")]
        if seletor in alvo:
            destino = base
        elif any(x.endswith(" " + seletor) for x in alvo):
            destino = filho      # .hero h1: só completa o que a regra do próprio elemento não diz
        else:
            continue
        for k, v in re.findall(r"([\w-]+)\s*:\s*([^;]+)", corpo):
            if k == "font":
                destino.update(_fonte_curta(v))
            elif k == "font-family" or k.startswith(("font-", "line-", "letter-")):
                destino[k] = v.strip()
    for k, v in filho.items():
        base.setdefault(k, v)
    return base


def _familia(valor, vars_):
    m = re.fullmatch(r"var\((--[\w-]+)\)", valor.strip())
    if m:
        valor = vars_.get(m.group(1), valor)
    return valor.split(",")[0].strip().strip("'\"")


def _maior_px(valor):
    nums = [float(x) for x in re.findall(r"([\d.]+)px", valor)]
    return f"{max(nums):g}px" if nums else None


def montar(css, nome, descricao="", mapa=""):
    vars_ = _vars(css)
    notas = []
    cores = {}
    for k, v in vars_.items():
        if e_cor(v):
            cores[k[2:]] = v
    for par in [p for p in mapa.split(",") if "=" in p]:
        alvo, origem = (x.strip() for x in par.split("=", 1))
        if origem.startswith("--"):
            if origem not in vars_:
                raise ValueError(f"--mapa: {origem} não existe no :root")
            cores[alvo] = "{colors." + origem[2:] + "}"
        else:
            cores[alvo] = origem
    tipo = {}
    for sel, token in (("h1", "headline-display"), ("h2", "headline-md"), ("h3", "label-lg"), ("body", "body-md")):
        r = _regra(css, sel)
        if not r:
            continue
        t = {}
        if "font-family" in r:
            t["fontFamily"] = _familia(r["font-family"], vars_)
        if "font-size" in r:
            px = _maior_px(r["font-size"])
            if px:
                t["fontSize"] = px
                if "clamp" in r["font-size"] or "vw" in r["font-size"]:
                    notas.append(f"{token}: no CSS o tamanho é {r['font-size'].strip()} (o token guarda o maior)")
        if "font-weight" in r and re.fullmatch(r"\d{3}", r["font-weight"].strip()):
            t["fontWeight"] = int(r["font-weight"])
        if "line-height" in r:
            lh = r["line-height"].strip()
            t["lineHeight"] = float(lh) if re.fullmatch(r"\d*\.?\d+", lh) else lh
        if "letter-spacing" in r and re.fullmatch(r"-?[\d.]+(px|em|rem)", r["letter-spacing"].strip()):
            t["letterSpacing"] = r["letter-spacing"].strip()
        if t:
            tipo[token] = t
    if "body-md" in tipo and "fontFamily" not in tipo["body-md"]:
        b = _regra(css, "body")
        if b.get("font-family"):
            tipo["body-md"]["fontFamily"] = _familia(b["font-family"], vars_)
    # título sem família própria herda a do body (como no navegador)
    fam_body = tipo.get("body-md", {}).get("fontFamily")
    for t in tipo.values():
        if fam_body and "fontFamily" not in t:
            t["fontFamily"] = fam_body
    cantos = {}
    for k, v in vars_.items():
        if re.search(r"raio|radius|rounded|canto", k) and re.fullmatch(r"[\d.]+(px|rem|em)", v):
            cantos["md" if not cantos else k[2:]] = v
    espacos = {k[2:]: v for k, v in vars_.items() if re.search(r"esp|space|gap|spacing", k)
               and re.fullmatch(r"[\d.]+(px|rem|em)", v)}
    mov = {}
    for k, v in vars_.items():
        m = re.fullmatch(r"--mola-([\w-]+)", k)
        if m and (k + "-dur") in vars_:
            curva = v
            if v.strip().startswith("linear(") and v.count(",") > 1:
                # o DESIGN.md 0.5.0 só aceita cubic-bezier, steps e as palavras: a mola vira a bezier mais próxima
                sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
                import mola as _mola
                curva, erro = _mola.ajustar_bezier(_mola.pontos_do_linear(v))
                notas.append(f"motion.{m.group(1)}: no CSS é a mola `var({k})` (linear(), mola.py); aqui vai a "
                             f"cubic-bezier mais próxima (erro máximo {erro})")
            mov[m.group(1)] = {"duration": vars_[k + "-dur"].replace(" ", ""), "timingFunction": curva}
    tokens = {"version": "alpha", "name": nome}
    if descricao:
        tokens["description"] = descricao
    tokens["colors"] = cores
    if tipo:
        tokens["typography"] = tipo
    if cantos:
        tokens["rounded"] = cantos
    if espacos:
        tokens["spacing"] = espacos
    if mov:
        tokens["motion"] = mov
    omit = []
    if not espacos:
        omit.append({"section": "spacing", "reason": "o CSS não tem escala de espaço em variável [PREENCHER]"})
    if not mov:
        omit.append({"section": "motion", "reason": "o CSS não tem token de movimento [PREENCHER]"})
    if omit:
        tokens["omitted"] = omit
    lista_cores = "\n".join(f"- **{k}** (`{v}`): [PREENCHER] para que serve" for k, v in cores.items())
    lista_tipo = "\n".join(f"- **{k}**: {t.get('fontFamily', '?')} {t.get('fontSize', '')} {t.get('fontWeight', '')}".rstrip()
                           for k, t in tipo.items())
    corpo = f"""
# {nome} · DESIGN.md

## Overview

[PREENCHER] Em 3 linhas: o que é o produto, para quem, e a sensação que a tela passa (3 palavras da marca, da EDNA).

## Colors

{lista_cores}

## Typography

{lista_tipo}
{chr(10).join('- Nota: ' + n for n in notas if not n.startswith('motion.'))}

## Layout

[PREENCHER] Grade, largura máxima do texto, espaço entre blocos, o que muda no celular (390 px) e no computador (1440 px).

## Elevation & Depth

[PREENCHER] Como a profundidade aparece (sombra, vidro, camadas) e o que fica por cima de quê.

## Shapes

{chr(10).join(f'- **{k}**: {v}' for k, v in cantos.items()) or '[PREENCHER]'}

## Motion & Micro-interaction

[PREENCHER] O que se mexe, quanto tempo e com que curva (mola da casa: `mola.py --css`); tudo para com prefers-reduced-motion.
{chr(10).join('- Nota: ' + n for n in notas if n.startswith('motion.'))}

## Voice & Content Strategy

[PREENCHER] Tom da marca (EDNA), como falam os botões, os erros e a tela vazia; texto ao público com a régua do FLASH.

## Components

[PREENCHER] Botão principal, botão secundário, campo, cartão, aviso: cor, canto, espaço e estados (passar o mouse, foco, desligado).

## Do's and Don'ts

- Do: ícone em SVG com a palavra ao lado; nunca emoji na tela do software.
- Do: contraste de 4,5:1 no texto (3:1 na letra grande); cor com significado sempre com ícone e texto.
- Do: todo movimento para com prefers-reduced-motion.
- Don't: janela nativa (alert, confirm, prompt); o painel fecha no X, num botão ou no Esc.
- Don't: mais de 2 famílias de letra (mais uma mono para dado, se precisar).
"""
    return "---\n" + escrever_yaml(tokens) + "\n---\n" + corpo


def exportar_css(texto):
    topo, _ = separar(texto)
    tokens = ler_yaml(topo or "")
    linhas = [":root {"]
    planas = plano(tokens.get("colors") or {})
    for k, v in planas.items():
        if not isinstance(v, dict):
            m = re.fullmatch(r"\{colors\.([\w.-]+)\}", str(v))
            val = f"var(--color-{m.group(1).replace('.', '-')})" if m else v
            linhas.append(f"  --color-{k.replace('.', '-')}: {val};")
    for nome, t in (tokens.get("typography") or {}).items():
        if isinstance(t, dict):
            if "fontFamily" in t:
                linhas.append(f"  --font-{nome}: \"{t['fontFamily']}\";")
            if "fontSize" in t:
                linhas.append(f"  --text-{nome}: {t['fontSize']};")
    for grupo, pref in (("rounded", "rounded"), ("spacing", "spacing")):
        for k, v in plano(tokens.get(grupo) or {}).items():
            if not isinstance(v, dict):
                linhas.append(f"  --{pref}-{k.replace('.', '-')}: {v};")
    for nome, m in (tokens.get("motion") or {}).items():
        if isinstance(m, dict):
            if "duration" in m:
                linhas.append(f"  --motion-{nome}-duration: {m['duration']};")
            if "timingFunction" in m:
                linhas.append(f"  --motion-{nome}-easing: {m['timingFunction']};")
    linhas.append("}")
    return "\n".join(linhas) + "\n"


CSS_TESTE = """:root{--fundo:#0e0c12;--tinta:#f5eee6;--luz:#ffc561;--f-titulo:"Big Shoulders Display",sans-serif;
--f-texto:"Figtree",system-ui;--raio:18px;--mola-padrao:linear(0, 0.5 20%, 1);--mola-padrao-dur:744ms}
body{font-family:var(--f-texto);font-size:15px;line-height:1.5}
h1{font-family:var(--f-titulo);font-weight:800;font-size:clamp(38px,5.2vw,64px);line-height:.95}"""


def testar():
    casos = []

    def caso(nome, ok, extra=""):
        casos.append((nome, bool(ok), extra))

    md = montar(CSS_TESTE, "Teste", "Projeto de teste", "primary=--luz,surface=--fundo,on-surface=--tinta")
    r = conferir(md)
    caso("montado sai sem FALHA", not r["falhas"], r["falhas"])
    caso("montado avisa os [PREENCHER]", any(a.startswith("[D11]") for a in r["avisos"]))
    caso("com --final o [PREENCHER] reprova", any(f.startswith("[D11]") for f in conferir(md, final=True)["falhas"]))
    tk = ler_yaml(separar(md)[0])
    caso("clamp vira o maior px", tk["typography"]["headline-display"]["fontSize"] == "64px")
    css2 = ":root{--f-t:'Unbounded',sans-serif}body{font:17px/1.6 system-ui}h1,h2{font-family:var(--f-t);line-height:1}h2{font-size:40px}.hero h1{font-size:clamp(40px,6vw,80px);font-weight:300}.final h2{font-size:72px}"
    tk2 = ler_yaml(separar(montar(css2, "T"))[0])
    caso("regra em lista, descendente e font curto", tk2["typography"]["headline-display"].get("fontSize") == "80px"
         and tk2["typography"]["headline-md"].get("fontSize") == "40px" and tk2["typography"]["body-md"].get("fontSize") == "17px"
         and tk2["typography"]["headline-display"].get("fontFamily") == "Unbounded")
    caso("família sai da variável", tk["typography"]["body-md"]["fontFamily"] == "Figtree")
    caso("mola vira motion", tk["motion"]["padrao"]["duration"] == "744ms")
    caso("mola linear() vira cubic-bezier", str(tk["motion"]["padrao"]["timingFunction"]).startswith("cubic-bezier("))
    caso("linear() com pontos reprova", any(f.startswith("[D15]") for f in conferir(
        "---\nversion: alpha\nname: X\ncolors:\n  primary: \"#000000\"\nmotion:\n  a:\n    duration: 100ms\n    timingFunction: \"linear(0, 0.5 20%, 1)\"\n---\n\n## Overview\n\nx\n")["falhas"]))
    caso("mapa vira referência", tk["colors"]["primary"] == "{colors.luz}")
    caso("sem topo reprova", any(f.startswith("[D1]") for f in conferir("# só texto")["falhas"]))
    ruim = md.replace('primary: "{colors.luz}"', 'primary: "{colors.naoexiste}"')
    caso("referência quebrada reprova", any(f.startswith("[D7]") for f in conferir(ruim)["falhas"]))
    caso("cor inválida reprova", any(f.startswith("[D5]") for f in conferir(md.replace('luz: "#ffc561"', "luz: amarelinho"))["falhas"]))
    caso("medida sem unidade reprova", any(f.startswith("[D6]") for f in conferir(md.replace('md: 18px', 'md: 18'))["falhas"]))
    baixo = md.replace('tinta: "#f5eee6"', 'tinta: "#1a1820"')
    caso("contraste baixo reprova", any(f.startswith("[D9]") for f in conferir(baixo)["falhas"]))
    dup = md.replace("## Shapes", "## Colors")
    caso("seção repetida reprova", any(f.startswith("[D8]") for f in conferir(dup)["falhas"]))
    fora = md.replace("## Overview", "## Xtemp").replace("## Typography", "## Overview").replace("## Xtemp", "## Typography")
    caso("seção fora de ordem reprova", any("fora de ordem" in f for f in conferir(fora)["falhas"]))
    caso("duração sem ms reprova", any(f.startswith("[D12]") for f in conferir(md.replace("744ms", "0.7s"))["falhas"]))
    dupk = md + "\n```yaml\nname: Outro\n```\n"
    comp = md.replace("---\n\n#", "components:\n  botao:\n    backgroundColor: \"#ffffff\"\n    textColor: \"#eeeeee\"\n---\n\n#", 1)
    caso("componente com pouco contraste reprova", any(f.startswith("[D13]") for f in conferir(comp)["falhas"]))
    caso("cor sem componente avisa", any(a.startswith("[D14]") for a in conferir(comp)["avisos"]))
    caso("chave de topo repetida reprova", any(f.startswith("[D10]") for f in conferir(dupk)["falhas"]))
    c = exportar_css(md)
    caso("exporta variáveis CSS", "--color-primary: var(--color-luz);" in c and "--rounded-md: 18px;" in c)
    try:
        ler_yaml("a:\n\tb: 1")
        caso("tabulação no YAML é recusada", False)
    except ValueError:
        caso("tabulação no YAML é recusada", True)
    ruins = [n for n, ok, _ in casos if not ok]
    for n, ok, e in casos:
        print(("ok    " if ok else "FALHA ") + n + ("" if ok else f"  -> {e}"))
    print(f"{len(casos) - len(ruins)} de {len(casos)} testes passaram")
    return 0 if not ruins else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("acao", nargs="?", choices=["montar", "conferir", "css"])
    ap.add_argument("arquivo", nargs="?")
    ap.add_argument("--css", dest="css_in")
    ap.add_argument("--nome")
    ap.add_argument("--descricao", default="")
    ap.add_argument("--mapa", default="")
    ap.add_argument("--saida")
    ap.add_argument("--final", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--testar", action="store_true")
    a = ap.parse_args()
    if a.testar:
        return testar()
    if a.acao == "montar":
        if not a.css_in or not a.nome:
            ap.error("montar pede --css e --nome")
        md = montar(open(a.css_in, encoding="utf-8").read(), a.nome, a.descricao, a.mapa)
        if a.saida:
            open(a.saida, "w", encoding="utf-8").write(md)
            print(f"gravado: {a.saida}")
        else:
            sys.stdout.write(md)
        return 0
    if not a.arquivo:
        ap.error("passe o DESIGN.md")
    texto = open(a.arquivo, encoding="utf-8").read()
    if a.acao == "css":
        sys.stdout.write(exportar_css(texto))
        return 0
    r = conferir(texto, a.final)
    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
    else:
        print(f"{a.arquivo}: nota {r['nota']}/100, {r['tokens']} tokens, {len(r['falhas'])} falha(s), {len(r['avisos'])} aviso(s)")
        for x in r["falhas"]:
            print("FALHA " + x)
        for x in r["avisos"]:
            print("aviso " + x)
    return 1 if r["falhas"] else 0


if __name__ == "__main__":
    sys.exit(main())
