#!/usr/bin/env python3
"""MACGYVER · mapa: o mapa da casa e a busca em 3 camadas, para achar o trecho certo sem ler o arquivo inteiro.
Só lê arquivos do repositório; não usa a internet, não roda o código que lê, não instala nada e não manda nada para fora.

  indexar   repositório → mapa.json: cada seção de Markdown, função e classe de Python, função de JS e tabela ou
            função de SQL, com o arquivo, a linha, um resumo de uma linha e o tamanho em tokens; e as ligações
            (quem importa, cita ou chama quem). --atualizar reaproveita o que não mudou (pelo sha256)
  resumo    o mapa da casa numa tela: uma linha por pasta (arquivos, tokens, prompt atual, scripts)
  buscar    camada 1: lista curta (id, arquivo:linha, nome, tokens); camada 2 (--id): o contexto (o caminho das
            seções, o começo do texto e as subseções); camada 3 (--id): o trecho inteiro. Cada saída diz quanto custa
  afeta     "se eu mudar isto, o que mais pode mudar?": quem cita o arquivo ou o nome, até 2 passos
  placar    casos com a resposta esperada → acerto no top 3 e tokens (3 camadas contra ler o arquivo inteiro)
  --testar  confere o script

Ideias, reescritas na casa (nenhum código copiado): do Graphify (Graphify-Labs/graphify, Apache-2.0), o mapa do código
pela árvore de sintaxe, local e sem IA, e o "o que esta mudança afeta"; do Claude-Mem (thedotmack/claude-mem,
Apache-2.0), a busca em 3 camadas, do índice curto ao detalhe, com o custo à vista antes de abrir. Mudanças da casa:
sem gancho, sem servidor, sem banco de vetores e sem nuvem; só a maior versão de cada prompt entra na busca (os
arquivos <AGENTE>_vX_Y); o registro das skills (_skills/agentes.json) liga cada agente aos arquivos dele; e o placar.

uso:
  python3 -I mapa.py indexar <repo> --saida mapa.json [--atualizar mapa.json]
  python3 -I mapa.py resumo mapa.json
  python3 -I mapa.py buscar mapa.json termo [termo ...] [--top 10] [--todas-versoes]
  python3 -I mapa.py buscar mapa.json --id M123 --camada 2|3
  python3 -I mapa.py afeta mapa.json <caminho ou nome> [--passos 2]
  python3 -I mapa.py placar mapa.json casos.json
  python3 -I mapa.py --testar
"""
import ast, hashlib, json, os, re, sys, unicodedata

RAZAO = 3.5  # caracteres por token (a mesma do medir_tokens.py)
MAX_BYTES = 2_000_000
PULAR = {".git", "node_modules", "__pycache__", ".next", "dist", "build", ".venv", "venv"}
TEXTO = {".md", ".py", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".sql", ".json", ".txt", ".html", ".css", ".sh", ".bat", ".yml", ".yaml", ".toml"}
VERSAO = re.compile(r"^(?P<pre>.+?)_v(?P<a>\d+)_(?P<b>\d+)(?P<suf>(_[a-z_]+)?)\.md$")
CAMINHO = re.compile(r"[\w./-]*[\w-]\.(?:md|py|mjs|cjs|js|ts|tsx|json|txt|html|sql|sh|css)\b")
JS_FUNC = [re.compile(r"^\s*(?:export\s+)?(?:default\s+)?(?:async\s+)?function\s*\*?\s*([A-Za-z_$][\w$]*)\s*\("),
           re.compile(r"^\s*(?:export\s+)?(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*(?:async\s*)?(?:function\b|\([^)]*\)\s*=>|[A-Za-z_$][\w$]*\s*=>)"),
           re.compile(r"^\s*(?:export\s+)?(?:default\s+)?class\s+([A-Za-z_$][\w$]*)")]
JS_IMPORT = re.compile(r"""(?:from\s+|require\(\s*|import\(\s*)['"](\.{1,2}/[^'"]+)['"]""")
SQL_OBJ = re.compile(r"(?i)^\s*create\s+(?:or\s+replace\s+)?(table|function|view|trigger|policy|index|type)\s+(?:if\s+not\s+exists\s+)?([\w.\"]+)")


def tok(n_chars):
    return max(1, round(n_chars / RAZAO))


def norm(s):
    """Sem acento e em minúscula (o que não é letra latina some; para busca basta)."""
    return unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode("ascii").lower()


def _limpo(s, n=110):
    s = re.sub(r"[*`>#|_]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()[:n]


# ---------------------------------------------------------------- leitura de cada tipo

def itens_md(linhas):
    itens, cerca, cab = [], False, []
    for i, l in enumerate(linhas, 1):
        if l.lstrip().startswith("```"):
            cerca = not cerca
            continue
        m = re.match(r"^(#{1,6})\s+(.+?)\s*#*\s*$", l)
        if m and not cerca:
            cab.append((i, len(m.group(1)), m.group(2).strip()))
    for k, (ini, nivel, nome) in enumerate(cab):
        fim = len(linhas)
        for ini2, nivel2, _ in cab[k + 1:]:
            if nivel2 <= nivel:
                fim = ini2 - 1
                break
        proprio = cab[k + 1][0] - 1 if k + 1 < len(cab) else len(linhas)
        resumo = ""
        for l in linhas[ini:proprio]:
            if l.strip() and not l.lstrip().startswith(("```", "---", "|:", "| :")):
                resumo = _limpo(l)
                break
        pais = [n for (i2, nv, n) in cab[:k] if nv < nivel]
        pai = ""
        for i2, nv, n in reversed(cab[:k]):
            if nv < nivel:
                pai = n
                break
        itens.append({"tipo": "seção", "nome": _limpo(nome, 120), "linha": ini, "fim": fim, "fim_proprio": proprio,
                      "nivel": nivel, "pai": _limpo(pai, 120), "resumo": resumo})
    return itens


def itens_py(texto, linhas):
    itens, importa = [], []
    try:
        arv = ast.parse(texto)
    except (SyntaxError, ValueError):
        return [], []

    def chamadas(no):
        nomes = set()
        for x in ast.walk(no):
            if isinstance(x, ast.Call):
                f = x.func
                nomes.add(f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else "")
        return sorted(n for n in nomes if n)[:40]

    def doc(no):
        d = ast.get_docstring(no) or ""
        return _limpo(d.splitlines()[0]) if d.strip() else ""

    for no in arv.body:
        if isinstance(no, (ast.Import, ast.ImportFrom)):
            if isinstance(no, ast.ImportFrom) and no.module:
                importa.append(("." * no.level) + no.module)
            for a in no.names:
                importa.append(a.name if isinstance(no, ast.Import) else ("." * no.level) + (no.module + "." if no.module else "") + a.name)
        if isinstance(no, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            tipo = "classe" if isinstance(no, ast.ClassDef) else "função"
            itens.append({"tipo": tipo, "nome": no.name, "linha": no.lineno, "fim": no.end_lineno or no.lineno,
                          "resumo": doc(no), "chama": chamadas(no)})
            if isinstance(no, ast.ClassDef):
                for m in no.body:
                    if isinstance(m, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        itens.append({"tipo": "função", "nome": f"{no.name}.{m.name}", "linha": m.lineno,
                                      "fim": m.end_lineno or m.lineno, "resumo": doc(m), "chama": chamadas(m)})
    return itens, importa


def itens_js(linhas):
    itens, importa = [], []
    for i, l in enumerate(linhas, 1):
        for rx in JS_FUNC:
            m = rx.match(l)
            if m:
                itens.append({"tipo": "classe" if "class" in rx.pattern[:60] and "class" in l.split(m.group(1))[0] else "função",
                              "nome": m.group(1), "linha": i, "resumo": ""})
                break
        importa += JS_IMPORT.findall(l)
    for k, it in enumerate(itens):
        it["fim"] = (itens[k + 1]["linha"] - 1) if k + 1 < len(itens) else len(linhas)
    return itens, importa


def itens_sql(linhas):
    itens = []
    for i, l in enumerate(linhas, 1):
        m = SQL_OBJ.match(l)
        if m:
            itens.append({"tipo": m.group(1).lower(), "nome": m.group(2).strip('"'), "linha": i, "resumo": _limpo(l)})
    for k, it in enumerate(itens):
        it["fim"] = (itens[k + 1]["linha"] - 1) if k + 1 < len(itens) else len(linhas)
    return itens


# ---------------------------------------------------------------- indexar

def listar(raiz):
    raiz = os.path.realpath(raiz)
    for pasta, dirs, arqs in os.walk(raiz):
        dirs[:] = sorted(d for d in dirs if d not in PULAR and not os.path.islink(os.path.join(pasta, d)))
        for a in sorted(arqs):
            cam = os.path.join(pasta, a)
            if os.path.islink(cam) or not os.path.isfile(cam):
                continue
            if os.path.splitext(a)[1].lower() not in TEXTO:
                continue
            if not os.path.realpath(cam).startswith(raiz + os.sep):
                continue
            yield os.path.relpath(cam, raiz).replace(os.sep, "/")


def resolver(ref, origem, existe, por_nome):
    ref = ref.strip("./") if ref.startswith("./") else ref
    base = os.path.dirname(origem)
    topo = origem.split("/")[0] if "/" in origem else ""
    for cand in (ref, os.path.normpath(os.path.join(base, ref)).replace(os.sep, "/"),
                 os.path.normpath(os.path.join(topo, ref)).replace(os.sep, "/") if topo else ref):
        if cand in existe and cand != origem:
            return cand
    nome = os.path.basename(ref)
    if len(por_nome.get(nome, [])) == 1 and por_nome[nome][0] != origem:
        return por_nome[nome][0]
    return None


def indexar(raiz, anterior=None):
    raiz = os.path.realpath(raiz)
    antes = {a["caminho"]: a for a in (anterior or {}).get("arquivos", [])}
    caminhos = list(listar(raiz))
    existe = set(caminhos)
    por_nome = {}
    for c in caminhos:
        por_nome.setdefault(os.path.basename(c), []).append(c)
    arquivos, reaproveitados = [], 0
    for c in caminhos:
        dados = open(os.path.join(raiz, c), "rb").read(MAX_BYTES + 1)
        if len(dados) > MAX_BYTES or b"\x00" in dados[:4096]:
            continue
        h = hashlib.sha256(dados).hexdigest()[:16]
        if c in antes and antes[c]["sha"] == h:
            arquivos.append(antes[c]); reaproveitados += 1
            continue
        texto = dados.decode("utf-8", "replace")
        linhas = texto.splitlines()
        ext = os.path.splitext(c)[1].lower()
        itens, importa = [], []
        if ext == ".md":
            itens = itens_md(linhas)
        elif ext == ".py":
            itens, importa = itens_py(texto, linhas)
        elif ext in (".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx"):
            itens, importa = itens_js(linhas)
        elif ext == ".sql":
            itens = itens_sql(linhas)
        for it in itens:
            ini, fim = it["linha"], it.get("fim", it["linha"])
            it["tokens"] = tok(sum(len(l) + 1 for l in linhas[ini - 1:fim]))
        refs = set()
        for r in CAMINHO.findall(texto) if ext in (".md", ".txt", ".json", ".html", ".py", ".mjs", ".js", ".sh") else []:
            alvo = resolver(r, c, existe, por_nome)
            if alvo:
                refs.add(alvo)
        for imp in importa:
            if imp.startswith("."):
                cand = imp if "/" in imp else imp.lstrip(".").replace(".", "/")
                for ext2 in ("", ".js", ".mjs", ".ts", ".py", "/index.js"):
                    alvo = resolver(cand + ext2 if not cand.endswith(ext2) else cand, c, existe, por_nome) if "/" in imp else \
                        resolver(cand + ".py", c, existe, por_nome)
                    if alvo:
                        refs.add(alvo); break
            else:
                alvo = resolver(imp.split(".")[0] + ".py", c, existe, por_nome)
                if alvo and os.path.dirname(alvo) == os.path.dirname(c):
                    refs.add(alvo)
        if c.endswith("_skills/agentes.json"):
            refs |= _refs_registro(texto, existe)
        arquivos.append({"caminho": c, "sha": h, "tokens": tok(len(texto)), "linhas": len(linhas),
                         "itens": itens, "refs": sorted(refs)})
    n = 0
    for a in arquivos:
        for it in a["itens"]:
            n += 1
            it["id"] = f"M{n}"
    return {"raiz": os.path.basename(raiz), "arquivos": arquivos, "reaproveitados": reaproveitados}


def _refs_registro(texto, existe):
    refs = set()
    try:
        dados = json.loads(texto)
    except ValueError:
        return refs
    lista = dados.get("agentes", dados) if isinstance(dados, dict) else dados
    for ag in lista if isinstance(lista, list) else []:
        if isinstance(ag, dict) and ag.get("pasta"):
            for r in [ag.get("prompt", "")] + list(ag.get("refs", [])):
                cand = f"{ag['pasta']}/{r}"
                if cand in existe:
                    refs.add(cand)
    return refs


# ---------------------------------------------------------------- versões

def maiores(arquivos):
    """Só a maior versão de cada <AGENTE>_vX_Y[_sufixo].md por pasta, sem as cópias geradas da pasta skill/."""
    melhor = {}
    for a in arquivos:
        nome = os.path.basename(a["caminho"])
        m = VERSAO.match(nome)
        if m:
            chave = (os.path.dirname(a["caminho"]), m.group("pre"), m.group("suf"))
            v = (int(m.group("a")), int(m.group("b")))
            if chave not in melhor or v > melhor[chave][0]:
                melhor[chave] = (v, a["caminho"])
    fica = {c for _, c in melhor.values()}
    return [a for a in arquivos if (not VERSAO.match(os.path.basename(a["caminho"])) or a["caminho"] in fica)
            and "/skill/" not in a["caminho"]]  # a pasta skill/ é cópia gerada do prompt (gerar_skill.py)


# ---------------------------------------------------------------- buscar (3 camadas)

class Leitor:
    def __init__(self, raiz):
        self.raiz, self.cache = raiz, {}

    def normais(self, caminho):
        chave = ("n", caminho)
        if chave not in self.cache:
            self.cache[chave] = [norm(l) for l in self.linhas(caminho)]
        return self.cache[chave]

    def linhas(self, caminho):
        if caminho not in self.cache:
            cam = os.path.realpath(os.path.join(self.raiz, caminho))
            if not cam.startswith(os.path.realpath(self.raiz) + os.sep) or os.path.islink(os.path.join(self.raiz, caminho)):
                raise ValueError("fora do repositório")
            self.cache[caminho] = open(cam, encoding="utf-8", errors="replace").read().splitlines()
        return self.cache[caminho]


def buscar(mapa, leitor, termos, top=10, todas=False):
    termos = [norm(t) for t in termos if t.strip()]
    arqs = mapa["arquivos"] if todas else maiores(mapa["arquivos"])
    achados = []
    for a in arqs:
        if not a["itens"]:
            continue
        caminho_n = norm(a["caminho"])
        ls = leitor.normais(a["caminho"])
        inteiro = "\n".join(ls)
        if not any(t in inteiro for t in termos):
            continue
        for it in a["itens"]:
            nome_n, res_n = norm(it["nome"]), norm(it.get("resumo", ""))
            corpo = "\n".join(ls[it["linha"] - 1:it.get("fim_proprio", it["fim"])])
            tem = [t for t in termos if t in corpo or t in nome_n]
            if not tem:
                continue
            nota = 10 * len(tem) + 3 * sum(t in nome_n for t in termos) + 2 * sum(t in res_n for t in termos) \
                + sum(t in caminho_n for t in termos) + (5 if len(tem) == len(termos) else 0) \
                - min(6, it["tokens"] // 1500)  # entre iguais, o trecho menor (mais certeiro) vem antes
            achados.append((nota, -it["tokens"], a["caminho"], it, len(tem)))
    achados.sort(key=lambda x: (-x[0], -x[1], x[2]))
    return [(c, it, n) for _, _, c, it, n in achados[:top]], len(termos)


def camada1(res, n_termos):
    out = [f"{it['id']:>6}  {c}:{it['linha']}  {it['tipo']} {it['nome']}  ~{it['tokens']} tok  {n}/{n_termos}" +
           (f"  · {it['resumo'][:70]}" if it.get("resumo") else "") for c, it, n in res]
    return "\n".join(out)


def achar_id(mapa, ident):
    for a in mapa["arquivos"]:
        for it in a["itens"]:
            if it["id"] == ident:
                return a, it
    raise KeyError(f"id {ident} não está no mapa (o mapa mudou? indexe de novo)")


def camada2(mapa, leitor, ident, n=12):
    a, it = achar_id(mapa, ident)
    ls = leitor.linhas(a["caminho"])
    filhos = [x for x in a["itens"] if it["linha"] < x["linha"] <= it["fim"] and x.get("pai") == it["nome"]]
    trecho = ls[it["linha"] - 1:min(it.get("fim_proprio", it["fim"]), it["linha"] - 1 + n)]
    out = [f"{a['caminho']}:{it['linha']}-{it['fim']}  {it['tipo']} {it['nome']}" + (f"  (dentro de: {it['pai']})" if it.get("pai") else ""),
           *[l[:220] for l in trecho]]
    if filhos:
        out.append("subseções: " + "; ".join(f"{x['id']} {x['nome']} (~{x['tokens']} tok)" for x in filhos))
    if it.get("chama"):
        out.append("chama: " + ", ".join(it["chama"]))
    out.append(f"camada 3 (o trecho inteiro): ~{it['tokens']} tok")
    return "\n".join(out)


def camada3(mapa, leitor, ident, teto=400):
    a, it = achar_id(mapa, ident)
    ls = leitor.linhas(a["caminho"])
    fim = min(it["fim"], it["linha"] - 1 + teto)
    corpo = "\n".join(ls[it["linha"] - 1:fim])
    nota = f"\n[parou em {teto} linhas; o trecho vai até a linha {it['fim']}]" if fim < it["fim"] else ""
    return f"{a['caminho']}:{it['linha']}-{fim}\n{corpo}{nota}"


# ---------------------------------------------------------------- afeta

def afeta(mapa, leitor, alvo, passos=2):
    arqs = maiores(mapa["arquivos"])
    por_cam = {a["caminho"]: a for a in mapa["arquivos"]}
    eh_arquivo = alvo in por_cam
    entrada = {}
    for a in arqs:
        for r in a["refs"]:
            entrada[r] = entrada.get(r, 0) + 1
    camada, visto, saida = {alvo}, {alvo}, []
    for p in range(1, passos + 1):
        if p > 1:  # não segue pelos pontos centrais (a Central, o registro das skills): seriam meia casa de ruído
            centrais = sorted(x for x in camada if entrada.get(x, 0) > 15)
            for x in centrais:
                saida.append((p, x, f"ponto central: {entrada[x]} arquivos citam; não sigo por ele"))
            camada = {x for x in camada if x not in centrais}
        prox = set()
        for a in arqs:
            if a["caminho"] in visto:
                continue
            motivo = None
            if any(x in a["refs"] for x in camada if x in por_cam):
                motivo = "cita ou importa " + ", ".join(sorted(x for x in camada if x in a["refs"]))
            elif p == 1 and not eh_arquivo:
                quem = [it["nome"] for it in a["itens"] if alvo in it.get("chama", [])]
                if quem:
                    motivo = "chama " + alvo + " em " + ", ".join(quem[:4])
                elif re.search(r"(?<![\w.])" + re.escape(alvo) + r"(?![\w])", "\n".join(leitor.linhas(a["caminho"]))):
                    motivo = "menciona " + alvo
            if motivo:
                saida.append((p, a["caminho"], motivo))
                prox.add(a["caminho"])
        visto |= prox
        camada = prox
        if not camada:
            break
    return saida


# ---------------------------------------------------------------- placar

def placar(mapa, leitor, casos):
    linhas, ok, t3, tinteiro, tgrep = [], 0, 0, 0, 0
    por_cam = {a["caminho"]: a for a in mapa["arquivos"]}
    arqs = maiores(mapa["arquivos"])
    for c in casos:
        termos = c["termos"].split()
        res, n = buscar(mapa, leitor, termos, top=10)
        l1 = tok(len(camada1(res, n)))
        pos = next((i for i, (cam, it, _) in enumerate(res, 1)
                    if cam == c["arquivo"] and norm(it["nome"]).startswith(norm(c["trecho"]))), None)
        alvo_it = next((it for it in por_cam.get(c["arquivo"], {"itens": []})["itens"]
                        if norm(it["nome"]).startswith(norm(c["trecho"]))), None)
        custo3 = l1 + (alvo_it["tokens"] if alvo_it else 0)
        inteiro = por_cam[c["arquivo"]]["tokens"] if c["arquivo"] in por_cam else 0
        tn = [norm(t) for t in termos]
        grep = sum(a["tokens"] for a in arqs if a["itens"] and all(t in "\n".join(leitor.normais(a["caminho"])) for t in tn))
        acertou = pos is not None and pos <= 3
        ok += acertou
        t3, tinteiro, tgrep = t3 + custo3, tinteiro + inteiro, tgrep + grep
        linhas.append(f"{'ok ' if acertou else 'ERRO'} {c['termos'][:40]:<40} posição {pos or '-':>2}  3 camadas ~{custo3:>6}  "
                      f"arquivo inteiro ~{inteiro:>6}  grep e ler ~{grep:>7}")
    linhas.append(f"acerto no top 3: {ok} de {len(casos)}; tokens: 3 camadas ~{t3}, arquivo certo inteiro ~{tinteiro} "
                  f"({tinteiro / max(1, t3):.1f}x), grep e ler tudo ~{tgrep} ({tgrep / max(1, t3):.1f}x)")
    return "\n".join(linhas), ok


# ---------------------------------------------------------------- resumo

def resumo(mapa):
    pastas = {}
    for a in maiores(mapa["arquivos"]):
        topo = a["caminho"].split("/")[0] if "/" in a["caminho"] else "."
        p = pastas.setdefault(topo, {"n": 0, "tok": 0, "prompt": "", "scripts": []})
        p["n"] += 1; p["tok"] += a["tokens"]
        nome = os.path.basename(a["caminho"])
        m = VERSAO.match(nome)
        if m and m.group("suf") in ("", "_unificado") and a["caminho"].count("/") == 1 and \
                (not p["prompt"] or m.group("pre").upper() == topo.upper()):
            p["prompt"] = nome
        if "/scripts/" in a["caminho"] and a["caminho"].endswith((".py", ".mjs", ".js")) and a["caminho"].count("/") == 2:
            p["scripts"].append(nome)
    out = [f"{mapa['raiz']}: {sum(p['n'] for p in pastas.values())} arquivos de texto na maior versão, "
           f"~{sum(p['tok'] for p in pastas.values()):,} tokens".replace(",", ".")]
    for k in sorted(pastas):
        p = pastas[k]
        out.append(f"{k}/  {p['n']} arq  ~{p['tok'] // 1000} mil tok" + (f"  prompt {p['prompt']}" if p["prompt"] else "") +
                   (f"  scripts: {', '.join(sorted(p['scripts']))}" if p["scripts"] else ""))
    return "\n".join(out)


# ---------------------------------------------------------------- testes

def _testar():
    import tempfile
    ok = 0

    def conf(cond, nome):
        nonlocal ok
        if not cond:
            raise SystemExit(f"FALHOU: {nome}")
        ok += 1

    with tempfile.TemporaryDirectory() as tmp:
        def w(c, t):
            p = os.path.join(tmp, c); os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, "w", encoding="utf-8").write(t)
        w("ZEUS/ZEUS_v1_0.md", "# ZEUS\n## 1. Raio\nVelho.\n")
        w("ZEUS/ZEUS_v1_10.md", "# ZEUS\n## 1. Raio\nO raio cai na montanha.\n### 1.1 Trovão\nO trovão vem depois do raio, "
          "com `scripts/raio.py`.\n```\n## não é seção\n```\n## 2. Nuvem\nChuva.\n")
        w("ZEUS/ZEUS_v1_9.md", "# ZEUS\n## 1. Raio\nAntigo, com trovão.\n")
        w("ZEUS/ZEUS_v1_10_ficha.md", "# Ficha\n## 0. Mudou\nNada.\n")
        w("ZEUS/scripts/raio.py", '"""Raio."""\nimport os\nfrom ajuda import somar\n\ndef cair(x):\n    """Faz o raio cair."""\n'
          "    return somar(x, 1)\n\nclass Nuvem:\n    def chover(self):\n        return cair(2)\n")
        w("ZEUS/scripts/ajuda.py", "def somar(a, b):\n    return a + b\n")
        w("web/app.mjs", "import { x } from './util.mjs'\nexport function iniciar() {}\nconst parar = () => 1\n")
        w("web/util.mjs", "export const x = 1\n")
        w("banco/1.sql", "create table if not exists pessoas (id int);\ncreate or replace function contar() returns int;\n")
        w("_skills/agentes.json", '[{"pasta":"ZEUS","slug":"zeus","prompt":"ZEUS_v1_10.md","refs":["scripts/raio.py"]}]')
        os.symlink("/etc/passwd", os.path.join(tmp, "ZEUS", "link.md"))
        m = indexar(tmp)
        cams = [a["caminho"] for a in m["arquivos"]]
        conf("ZEUS/link.md" not in cams, "link simbólico fica de fora")
        z = next(a for a in m["arquivos"] if a["caminho"] == "ZEUS/ZEUS_v1_10.md")
        nomes = [it["nome"] for it in z["itens"]]
        conf(nomes == ["ZEUS", "1. Raio", "1.1 Trovão", "2. Nuvem"], "seções do Markdown, sem o que está dentro de ```")
        raio = next(it for it in z["itens"] if it["nome"] == "1. Raio")
        conf(raio["fim"] == 8 and raio["fim_proprio"] == 3, "fim da seção com as subseções e o texto próprio")
        conf("ZEUS/scripts/raio.py" in z["refs"], "cita o script pelo caminho da pasta do agente")
        r = next(a for a in m["arquivos"] if a["caminho"] == "ZEUS/scripts/raio.py")
        conf([it["nome"] for it in r["itens"]] == ["cair", "Nuvem", "Nuvem.chover"] and r["itens"][0]["resumo"] == "Faz o raio cair.",
             "funções, classe e método do Python com o resumo")
        conf("somar" in r["itens"][0]["chama"] and "ZEUS/scripts/ajuda.py" in r["refs"], "o que a função chama e o import local")
        js = next(a for a in m["arquivos"] if a["caminho"] == "web/app.mjs")
        conf([it["nome"] for it in js["itens"]] == ["iniciar", "parar"] and "web/util.mjs" in js["refs"], "funções e import do JS")
        sq = next(a for a in m["arquivos"] if a["caminho"] == "banco/1.sql")
        conf([(it["tipo"], it["nome"]) for it in sq["itens"]] == [("table", "pessoas"), ("function", "contar")], "tabela e função do SQL")
        reg = next(a for a in m["arquivos"] if a["caminho"] == "_skills/agentes.json")
        conf({"ZEUS/ZEUS_v1_10.md", "ZEUS/scripts/raio.py"} <= set(reg["refs"]), "o registro das skills liga o agente aos arquivos")
        vers = [a["caminho"] for a in maiores(m["arquivos"])]
        conf("ZEUS/ZEUS_v1_10.md" in vers and "ZEUS/ZEUS_v1_9.md" not in vers and "ZEUS/ZEUS_v1_10_ficha.md" in vers,
             "só a maior versão (v1.10 passa a v1.9), ficha à parte")
        lt = Leitor(tmp)
        res, n = buscar(m, lt, ["trovão"])
        conf(res and res[0][0] == "ZEUS/ZEUS_v1_10.md" and res[0][1]["nome"] == "1.1 Trovão", "busca acha a subseção certa, sem acento")
        conf(all(c != "ZEUS/ZEUS_v1_9.md" for c, _, _ in res), "versão velha fora da busca")
        conf(any(c == "ZEUS/ZEUS_v1_9.md" for c, _, _ in buscar(m, lt, ["trovao"], todas=True)[0]), "--todas-versoes inclui a velha")
        l1 = camada1(res, n)
        conf(res[0][1]["id"] in l1 and "tok" in l1 and len(l1.splitlines()) == len(res), "camada 1: uma linha por achado com o custo")
        c2 = camada2(m, lt, raio["id"])
        conf("1.1 Trovão" in c2 and "camada 3" in c2, "camada 2: contexto e as subseções")
        c3 = camada3(m, lt, raio["id"])
        conf("O trovão vem depois" in c3 and "2. Nuvem" not in c3, "camada 3: o trecho inteiro, só ele")
        af = afeta(m, lt, "ZEUS/scripts/raio.py")
        conf({c for _, c, _ in af} >= {"ZEUS/ZEUS_v1_10.md", "_skills/agentes.json"}, "afeta: quem cita o script")
        af2 = afeta(m, lt, "somar")
        conf(any(c == "ZEUS/scripts/raio.py" and "chama" in mo for _, c, mo in af2), "afeta: quem chama a função")
        txt, acertos = placar(m, lt, [{"termos": "trovão", "arquivo": "ZEUS/ZEUS_v1_10.md", "trecho": "1.1"}])
        conf(acertos == 1 and "acerto no top 3: 1 de 1" in txt, "placar: acerto e tokens")
        open(os.path.join(tmp, "ZEUS/scripts/ajuda.py"), "a").write("\ndef dobrar(a):\n    return 2 * a\n")
        m2 = indexar(tmp, m)
        conf(m2["reaproveitados"] == len(m["arquivos"]) - 1 and
             [it["nome"] for it in next(a for a in m2["arquivos"] if a["caminho"].endswith("ajuda.py"))["itens"]] == ["somar", "dobrar"],
             "--atualizar refaz só o que mudou")
        try:
            Leitor(tmp).linhas("../fora.md"); conf(False, "leitura fora do repositório recusada")
        except (ValueError, FileNotFoundError):
            ok += 1
        conf("ZEUS/" in resumo(m) and "prompt ZEUS_v1_10.md" in resumo(m) and "raio.py" in resumo(m), "resumo da casa por pasta")
    print(f"mapa.py: {ok} conferências, todas passaram")


# ---------------------------------------------------------------- linha de comando

def _arg(a, nome, padrao=None):
    return a[a.index(nome) + 1] if nome in a and a.index(nome) + 1 < len(a) else padrao


def main():
    a = sys.argv[1:]
    if a[:1] == ["--testar"]:
        _testar(); return
    if not a or a[0] not in ("indexar", "resumo", "buscar", "afeta", "placar"):
        print(__doc__); sys.exit(2)
    if a[0] == "indexar":
        saida = _arg(a, "--saida")
        if not saida or len(a) < 2:
            sys.exit("uso: indexar <repo> --saida mapa.json [--atualizar mapa.json]")
        ant = _arg(a, "--atualizar")
        m = indexar(a[1], json.load(open(ant, encoding="utf-8")) if ant and os.path.isfile(ant) else None)
        m["raiz_caminho"] = os.path.realpath(a[1])
        json.dump(m, open(saida, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
        n = sum(len(x["itens"]) for x in m["arquivos"])
        print(f"{len(m['arquivos'])} arquivos, {n} trechos ({m['reaproveitados']} arquivos reaproveitados) → {saida} "
              f"({os.path.getsize(saida) // 1024} KB)")
        return
    m = json.load(open(a[1], encoding="utf-8"))
    lt = Leitor(m["raiz_caminho"])
    if a[0] == "resumo":
        print(resumo(m))
    elif a[0] == "buscar":
        ident = _arg(a, "--id")
        if ident:
            camada = _arg(a, "--camada", "2")
            print(camada3(m, lt, ident) if camada == "3" else camada2(m, lt, ident))
            return
        opc = {"--top", "--camada", "--id"}
        termos = [x for i, x in enumerate(a[2:], 2) if not x.startswith("--") and a[i - 1] not in opc]
        res, n = buscar(m, lt, termos, int(_arg(a, "--top", 10)), "--todas-versoes" in a)
        saida = camada1(res, n) or "nada achado"
        print(saida)
        print(f"(esta lista: ~{tok(len(saida))} tok; abra com --id <id> --camada 2 ou 3)")
    elif a[0] == "afeta":
        r = afeta(m, lt, a[2], int(_arg(a, "--passos", 2)))
        for p, c, mo in r:
            print(f"{'  ' * (p - 1)}{c}  ({mo})" if not mo.startswith("ponto central") else f"  [{c}: {mo}]")
        n = sum(1 for _, _, mo in r if not mo.startswith("ponto central"))
        print(f"{n} arquivo(s) podem mudar junto" if n else "ninguém cita isto na maior versão de cada arquivo")
    elif a[0] == "placar":
        txt, _ = placar(m, lt, json.load(open(a[2], encoding="utf-8")))
        print(txt)


if __name__ == "__main__":
    main()
