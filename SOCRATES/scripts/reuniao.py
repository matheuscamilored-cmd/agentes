#!/usr/bin/env python3
"""SÓCRATES e MIDAS · reuniao: a reunião gravada (o Markdown que o Yogurt exporta, ou outra transcrição) vira, por regra e
sem IA, o tamanho e quem falou, o texto enxuto para o Claude resumir, as decisões candidatas para o registro do SÓCRATES
e a conferência da ligação de venda pelo roteiro do MIDAS. Só lê o arquivo dado; não usa a internet; grava só o --saida.

  ler       título, data, quantas pessoas, duração, turnos, quanto cada um falou e perguntou, tokens inteiro e enxuto
  enxugar   o texto curto para o resumo: sem a linha de crédito, sem muleta ("hum", "ahn", "né"), sem palavra repetida,
            as falas seguidas da mesma pessoa juntas e sem dado pessoal (os nomes viram Pessoa 1, 2...; e-mail,
            telefone, CPF e CNPJ viram marcas). Diz quantos itens tirou, nunca quais
  decisoes  frases com cara de decisão ou de tarefa, com quem e o minuto, no formato do registro do SÓCRATES, todas
            "a confirmar" (o Matheus confirma cada uma; nenhuma entra sozinha)
  venda     a ligação de venda pelo roteiro do MIDAS (13.2 e 14.2): o pedido para gravar, quem falou mais, perguntas,
            maior fala, resumo, preço e parcela, objeções, próximo passo e a linha do registro (passo 9)
  --testar  confere o script

Formatos lidos: o Markdown exportado do Yogurt, em português ou inglês (título, data, "Com:", notas, "## Transcrição" e
cada fala como "**Nome** (m:ss)"); a transcrição copiada ("Nome (m:ss)" numa linha e o texto embaixo); e a transcrição
simples, uma fala por linha ("[m:ss] Nome: texto" ou "Nome: texto").

Cópia idêntica em SOCRATES/scripts/reuniao.py e MIDAS/scripts/reuniao.py: mudou numa, muda na outra (o --testar confere a
irmã quando as duas estão no repositório). Escrito na casa; nenhum código do Yogurt (FrigadeHQ/yogurt, MIT) foi copiado:
só o formato do arquivo que ele exporta foi lido (commit 7094faab, 25/11/2026).

uso:
  python3 -I reuniao.py ler reuniao.md [--manter-nomes]
  python3 -I reuniao.py enxugar reuniao.md [--saida curto.md] [--manter-nomes]
  python3 -I reuniao.py decisoes reuniao.md [--max 15] [--manter-nomes]
  python3 -I reuniao.py venda ligacao.md [--manter-nomes]
  python3 -I reuniao.py --testar
"""
import hashlib, os, re, sys

RAZAO = 3.5  # caracteres por token (a mesma do medir_tokens.py do MACGYVER)
MAX_BYTES = 5_000_000
PALAVRAS_POR_SEGUNDO = 2.5  # ~150 por minuto, para a fala sem marca de tempo
T = r"\d{1,2}(?::\d{2}){1,2}"
TURNO_YOGURT = re.compile(rf"^\*\*(?P<quem>[^*]{{1,80}})\*\*\s*\((?P<t>{T})\)\s*$")
TURNO_COPIA = re.compile(rf"^(?P<quem>[^()\[\]:]{{1,40}}?)\s+\((?P<t>{T})\)\s*$")
TURNO_SIMPLES = re.compile(rf"^(?:\[(?P<t>{T})\]\s*-?\s*)?(?P<quem>[A-Za-zÀ-ÿ][\wÀ-ÿ .'-]{{0,39}}?)\s*:\s+(?P<txt>\S.*)$")
TITULO_TRANSCRICAO = re.compile(r"^##\s+(transcrição|transcricao|transcript)\s*$", re.I)
CREDITO = re.compile(r"\s*·\s*(gravado com|recorded with)\b.*$", re.I)
COM = re.compile(r"^(com|with)\s*:\s*(.+)$", re.I)
VOCE = {"você", "voce", "you", "eu"}
GENERICO = {"outros": "Outros", "them": "Outros", "áudio": "Áudio", "audio": "Áudio"}
MESES = {m: i + 1 for i, m in enumerate("janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split())}
MESES.update({m: i + 1 for i, m in enumerate("january february march april may june july august september october november december".split())})

EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
EMAIL_FALADO = re.compile(r"\b[\w.-]+\s+arroba\s+[\w-]+(?:\s+ponto\s+[a-z]{2,4})+\b", re.I)
NUMERO = re.compile(r"(?<![\w/,.])(?:\+|\()?\d[\d\s().-]{7,}\d(?![\w/])")
CELULAR_CURTO = re.compile(r"(?<!\d)9\d{4}[-\s]\d{4}(?!\d)")
MULETAS = re.compile(r"(?i)(?<![\wÀ-ÿ])(?:hum+|hm+|ahn+|ãh+|é{2,}|eh+|ah+|uhm+|tipo assim)(?![\wÀ-ÿ])[,.…]*\s*")
NE = re.compile(r"(?i),?\s*(?<![\wÀ-ÿ])né(?![\wÀ-ÿ])\??,?")
REPETIDA = re.compile(r"(?i)(?<![\wÀ-ÿ])([\wÀ-ÿ]+)(?:\s+\1(?![\wÀ-ÿ]))+")

DECISAO = ["decidimos", "decidido", "decidiu", "fechado", "fechamos", "combinado", "combinamos", "fica assim", "ficou assim",
           "ficou definido", "definimos", "vamos fazer", "vamos com", "vamos usar", "vamos começar", "vamos lançar",
           "vamos de", "a gente vai", "não vamos", "nao vamos", "pode seguir", "aprovado", "aprovei", "pode fechar",
           "we decided", "let's go with", "agreed", "we will", "we won't"]
TAREFA = ["vou te mandar", "vou mandar", "vou enviar", "vou fazer", "vou ver", "vou verificar", "vou conferir", "vou ligar",
          "vou falar", "te mando", "te envio", "eu faço", "eu mando", "fica comigo", "fica com você", "fica contigo",
          "você manda", "você faz", "me manda", "pode me mandar", "até amanhã", "até segunda", "até terça", "até quarta",
          "até quinta", "até sexta", "até sábado", "até o dia", "até dia", "prazo", "i'll send", "will send", "by friday"]
QUANDO = re.compile(r"(?i)(?<![\wÀ-ÿ])(amanhã|hoje|segunda|terça|quarta|quinta|sexta|sábado|domingo|semana que vem|próxima semana|"
                    r"mês que vem|dia \d{1,2}|\d{1,2}/\d{1,2}(?:/\d{2,4})?|às \d{1,2}(?:h|:\d{2})|\d{1,2}h\d{0,2})(?![\wÀ-ÿ])")
GRAVAR = re.compile(r"(?i)grav(ar|ando|ação|acao|o|ei)\b|\brecord")
RESUMO = ["pelo que entendi", "pelo que eu entendi", "se eu entendi", "deixa eu ver se entendi", "então você precisa",
          "então o que você precisa", "resumindo", "recapitulando", "só pra confirmar", "só para confirmar"]
PRECO = re.compile(r"(?i)R\$\s?\d|\d+\s*reais\b|\bpor mês\b|\bmensalidade\b|\bpreço\b|\binvestimento\b")
PARCELA = re.compile(r"(?i)\b\d+\s*(x|vezes)\b|\bparcela")
TOTAL = re.compile(r"(?i)\btotal\b|\bao todo\b")
OBJECOES = [("Tá caro", r"\bcar[oa]\b|salgad|fora do (meu )?orçamento|preço alto|muito dinheiro"),
            ("Vou pensar", r"vou pensar|deixa eu pensar|preciso pensar|vou ver (direitinho|com calma)?"),
            ("Não conheço vocês", r"não conheço|nunca ouvi|é confiável|é seguro|golpe"),
            ("Achei mais barato", r"mais barato|por menos|concorrente|outra empresa"),
            ("Não preciso agora", r"agora não|mais pra frente|mais para frente|ano que vem|não preciso|não é prioridade"),
            ("Preciso falar com X", r"falar com (o|a|meu|minha)|minha esposa|meu marido|meu sócio|minha sócia|consultar|ver com (o|a|meu|minha)")]


def tok(n):
    return round(n / RAZAO)


def seg(t):
    p = [int(x) for x in t.split(":")]
    return p[0] * 3600 + p[1] * 60 + p[2] if len(p) == 3 else p[0] * 60 + p[1]


def relogio(s):
    s = int(s)
    return f"{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d}" if s >= 3600 else f"{s // 60}:{s % 60:02d}"


def palavras(s):
    return len(re.findall(r"[\wÀ-ÿ]+", s))


def ler_texto(caminho):
    if os.path.islink(caminho) or not os.path.isfile(caminho):
        raise SystemExit(f"não li {caminho}: precisa ser um arquivo comum (não pasta, não link)")
    if os.path.getsize(caminho) > MAX_BYTES:
        raise SystemExit(f"não li {caminho}: maior que 5 MB")
    return open(caminho, encoding="utf-8", errors="replace").read()


def interpretar(texto):
    """O arquivo vira {titulo, data, pessoas, notas, turnos[{quem, t, texto}], formato}."""
    linhas = texto.replace("\r\n", "\n").split("\n")
    r = {"titulo": "", "data": "", "pessoas": [], "notas": [], "turnos": [], "formato": "simples"}
    idx = next((i for i, l in enumerate(linhas) if TITULO_TRANSCRICAO.match(l.strip())), None)
    cab, corpo = (linhas[:idx], linhas[idx + 1:]) if idx is not None else ([], linhas)
    if idx is None and linhas and linhas[0].startswith("# ") and not any(TURNO_SIMPLES.match(l.strip()) for l in linhas[:3]):
        cab, corpo = linhas, []  # só as notas, sem transcrição
    i = 0
    while i < len(cab) and not cab[i].strip():
        i += 1
    if i < len(cab) and cab[i].startswith("# "):
        r["titulo"] = cab[i][2:].strip().replace("\\", ""); i += 1
        while i < len(cab) and not cab[i].strip():
            i += 1
        if i < len(cab) and not COM.match(cab[i].strip()):
            r["data"] = CREDITO.sub("", cab[i].strip()); i += 1
    for l in cab[i:]:
        m = COM.match(l.strip())
        if m and not r["pessoas"]:
            r["pessoas"] = [p.strip() for p in m.group(2).split(",") if p.strip()]
        elif l.strip():
            r["notas"].append(l.rstrip())
    cabecalhos = [l for l in corpo if TURNO_YOGURT.match(l.strip()) or TURNO_COPIA.match(l.strip())]
    atual = None
    if cabecalhos:
        r["formato"] = "yogurt"
        for l in corpo:
            s = l.strip()
            m = TURNO_YOGURT.match(s) or TURNO_COPIA.match(s)
            if m:
                atual = {"quem": m["quem"].strip(), "t": seg(m["t"]), "texto": ""}
                r["turnos"].append(atual)
            elif s and atual is not None:
                atual["texto"] = (atual["texto"] + " " + s).strip()
    else:
        for l in corpo:
            s = l.strip()
            m = TURNO_SIMPLES.match(s)
            if m:
                atual = {"quem": m["quem"].strip(), "t": seg(m["t"]) if m["t"] else None, "texto": m["txt"].strip()}
                r["turnos"].append(atual)
            elif s and atual is not None:
                atual["texto"] = (atual["texto"] + " " + s).strip()
    tempos(r["turnos"])
    return r


def tempos(turnos):
    """Começo e duração de cada fala; sem marca de tempo, pelo número de palavras."""
    t = 0.0
    for i, x in enumerate(turnos):
        if x["t"] is None:
            x["t"] = t
        t = x["t"] + palavras(x["texto"]) / PALAVRAS_POR_SEGUNDO
    for i, x in enumerate(turnos):
        prox = turnos[i + 1]["t"] if i + 1 < len(turnos) else None
        x["dur"] = max(prox - x["t"], 0) if prox is not None and prox > x["t"] else palavras(x["texto"]) / PALAVRAS_POR_SEGUNDO


def eh_voce(quem):
    return quem.strip().lower() in VOCE


def rotulos(r, manter=False):
    """Nome de cada pessoa → o rótulo da saída (Pessoa 1, 2... na ordem em que aparecem)."""
    mapa, n = {}, 0
    for q in [t["quem"] for t in r["turnos"]] + r["pessoas"]:
        k = q.strip()
        if k in mapa:
            continue
        if eh_voce(k):
            mapa[k] = "Você"
        elif k.lower() in GENERICO:
            mapa[k] = GENERICO[k.lower()]
        elif manter:
            mapa[k] = k
        else:
            n += 1; mapa[k] = f"Pessoa {n}"
    return mapa


def trocar_nomes(s, mapa):
    """Os nomes no meio do texto viram o rótulo: o nome inteiro e cada parte com 3 letras ou mais, com maiúscula."""
    n = 0
    for nome, rot in sorted(mapa.items(), key=lambda kv: -len(kv[0])):
        if nome == rot or rot in ("Você", "Outros", "Áudio"):
            continue
        s, k = re.subn(rf"(?i)(?<![\wÀ-ÿ]){re.escape(nome)}(?![\wÀ-ÿ])", rot, s); n += k
        for parte in nome.split():
            if len(parte) >= 3 and parte[0].isupper():
                s, k = re.subn(rf"(?<![\wÀ-ÿ]){re.escape(parte)}(?![\wÀ-ÿ])", rot, s); n += k
    return s, n


def tirar_dados(s, conta):
    """E-mail, telefone, CPF e CNPJ viram marcas; o preço (R$) e a data ficam."""
    s, k = EMAIL.subn("[e-mail]", s); conta["e-mail"] += k
    s, k = EMAIL_FALADO.subn("[e-mail]", s); conta["e-mail"] += k

    def num(m):
        antes = s_atual[max(0, m.start() - 3):m.start()]
        dig = sum(c.isdigit() for c in m.group(0))
        if "R$" in antes or not 10 <= dig <= 14:
            return m.group(0)
        conta["número"] += 1
        return "[número]"
    s_atual = s
    s = NUMERO.sub(num, s)
    s, k = CELULAR_CURTO.subn("[número]", s); conta["número"] += k
    return s


def limpar(s):
    s = MULETAS.sub("", s)
    s = NE.sub("", s)
    s = REPETIDA.sub(r"\1", s)
    s = re.sub(r"\s+([,.?!])", r"\1", s)
    s = re.sub(r"([,.?!])\1+", r"\1", s)
    s = re.sub(r"^[,.\s]+", "", s)
    return re.sub(r"\s{2,}", " ", s).strip()


def enxugar(r, manter=False):
    """O texto curto para o Claude resumir e quantos itens saíram."""
    mapa = rotulos(r, manter)
    conta = {"e-mail": 0, "número": 0, "nome": 0}

    def limpo(s, muleta=True):
        s = tirar_dados(s, conta)
        if not manter:
            s, k = trocar_nomes(s, mapa); conta["nome"] += k
        return limpar(s) if muleta else s
    out = []
    titulo = limpo(r["titulo"], False) if r["titulo"] else ""
    if titulo or r["data"]:
        out.append(f"# {titulo}" + (f" · {r['data']}" if r["data"] else ""))
    if r["pessoas"]:
        out.append("Com: " + ", ".join(mapa.get(p, p) for p in r["pessoas"]))
    notas = [limpo(l, False) for l in r["notas"]]
    if notas:
        out += ["", "## Notas"] + notas
    juntos = []
    for t in r["turnos"]:
        quem = mapa.get(t["quem"].strip(), t["quem"])
        if juntos and juntos[-1][0] == quem:
            juntos[-1][2] += " " + t["texto"]
        else:
            juntos.append([quem, t["t"], t["texto"]])
    if juntos:
        out += ["", "## Transcrição"]
        for quem, t, txt in juntos:
            txt = limpo(txt)
            if txt:
                out.append(f"{quem} [{relogio(t)}]: {txt}")
    return "\n".join(out).strip() + "\n", conta


def data_curta(d):
    m = re.search(r"(\d{1,2}) de (\w+) de (\d{4})", d, re.I)
    if m and m.group(2).lower() in MESES:
        return f"{int(m.group(1)):02d}/{MESES[m.group(2).lower()]:02d}/{m.group(3)}"
    m = re.search(r"(\w+) (\d{1,2}), (\d{4})", d)
    if m and m.group(1).lower() in MESES:
        return f"{int(m.group(2)):02d}/{MESES[m.group(1).lower()]:02d}/{m.group(3)}"
    m = re.search(r"\d{1,2}/\d{1,2}/\d{2,4}", d)
    return m.group(0) if m else d.strip()


def frases(s):
    return [f.strip() for f in re.split(r"(?<=[.!?])\s+", s) if f.strip()]


def tem(s, lista):
    b = s.lower()
    return next((m for m in lista if re.search(rf"(?<![\wÀ-ÿ]){re.escape(m)}(?![\wÀ-ÿ])", b)), None)


def decisoes(r, maximo=15, manter=False):
    mapa = rotulos(r, manter)
    conta = {"e-mail": 0, "número": 0, "nome": 0}

    def limpo(s):
        s = tirar_dados(s, conta)
        if not manter:
            s = trocar_nomes(s, mapa)[0]
        return limpar(s).replace("|", "/")[:200]
    dec, tar, vistos = [], [], set()
    for l in r["notas"]:
        f = re.sub(r"^\s*[-*]\s*", "", l)
        for lista, destino in ((DECISAO, dec), (TAREFA, tar)):
            if tem(f, lista) and f.lower() not in vistos:
                vistos.add(f.lower()); destino.append(("notas", "—", limpo(f), QUANDO.search(f))); break
    anterior = ""
    for t in r["turnos"]:
        for f in frases(t["texto"]):
            chave = re.sub(r"\W+", " ", f.lower()).strip()
            for lista, destino in ((DECISAO, dec), (TAREFA, tar)):
                if chave not in vistos and tem(f, lista):
                    vistos.add(chave)
                    # frase curta ("Combinado.") leva a frase de antes, que diz o quê
                    texto = f if palavras(f) >= 5 or not anterior else f"{f} (sobre: {anterior[:120]})"
                    destino.append((relogio(t["t"]), mapa.get(t["quem"].strip(), t["quem"]), limpo(texto), QUANDO.search(f)))
                    break
            anterior = f
    data = data_curta(r["data"]) if r["data"] else "<data>"
    out = ["Decisões candidatas (a confirmar com o Matheus; nenhuma entra sozinha no registro):", "",
           "| # | Decisão | Por quê | Descartado | Depende de | Quem | Data | Tipo |",
           "| :-- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |"]
    for i, (quando, quem, f, _) in enumerate(dec[:maximo], 1):
        out.append(f"| C{i} | {f} [{quando}] | a perguntar | | — | {quem} | {data} | a confirmar |")
    if not dec:
        out.append("| — | nenhuma frase com cara de decisão | | | | | | |")
    out += ["", "Tarefas candidatas (quem, o quê e quando, a confirmar):"]
    for i, (quando, quem, f, q) in enumerate(tar[:maximo], 1):
        out.append(f"- T{i} [{quando}] {quem}: {f}" + (f" (quando: {q.group(0)})" if q else " (sem prazo dito)"))
    if not tar:
        out.append("- nenhuma")
    sobra = max(len(dec) - maximo, 0) + max(len(tar) - maximo, 0)
    if sobra:
        out.append(f"(mais {sobra} fora da lista; --max para ver)")
    return "\n".join(out), dec, tar


def falas(r):
    """Por rótulo: palavras, segundos, perguntas e a maior fala."""
    d = {}
    for t in r["turnos"]:
        x = d.setdefault(t["quem"].strip(), {"palavras": 0, "seg": 0.0, "perguntas": 0, "maior": (0, 0, 0)})
        p = palavras(t["texto"])
        x["palavras"] += p; x["seg"] += t["dur"]
        x["perguntas"] += sum(1 for f in frases(t["texto"]) if f.endswith("?"))
        if t["dur"] > x["maior"][0]:
            x["maior"] = (t["dur"], t["t"], p)
    return d


def ler(r, manter=False, texto=""):
    mapa = rotulos(r, manter)
    d = falas(r)
    total = sum(x["palavras"] for x in d.values()) or 1
    fim = max((t["t"] + t["dur"] for t in r["turnos"]), default=0)
    curto, conta = enxugar(r, manter)
    titulo = trocar_nomes(r["titulo"], mapa)[0] if r["titulo"] and not manter else r["titulo"]
    out = [f"Reunião: {titulo or '(sem título)'}" + (f" · {r['data']}" if r["data"] else ""),
           f"Formato: {r['formato']} · pessoas: {len(set(mapa.values()))} ({', '.join(dict.fromkeys(mapa.values()))})",
           f"Duração: ~{round(fim / 60)} min · falas: {len(r['turnos'])} · notas: {len(r['notas'])} linha(s)"]
    for q, x in sorted(d.items(), key=lambda kv: -kv[1]["palavras"]):
        m = x["maior"]
        out.append(f"  {mapa.get(q, q)}: {round(100 * x['palavras'] / total)}% das palavras ({x['palavras']}), "
                   f"{x['perguntas']} pergunta(s), maior fala ~{round(m[0])} s em {relogio(m[1])}")
    a, b = tok(len(texto)), tok(len(curto))
    out.append(f"Tokens: arquivo ~{a}; enxuto ~{b} ({round(100 * (1 - b / a)) if a else 0}% menos; "
               f"tirados: {conta['nome']} nome(s), {conta['e-mail']} e-mail(s), {conta['número']} número(s))")
    return "\n".join(out)


def venda(r, manter=False):
    mapa = rotulos(r, manter)
    eu = [t for t in r["turnos"] if eh_voce(t["quem"])]
    eles = [t for t in r["turnos"] if not eh_voce(t["quem"])]
    fim = max((t["t"] + t["dur"] for t in r["turnos"]), default=0)
    d = falas(r)
    pe = sum(x["palavras"] for q, x in d.items() if eh_voce(q))
    po = sum(x["palavras"] for q, x in d.items() if not eh_voce(q))
    titulo = trocar_nomes(r["titulo"], mapa)[0] if r["titulo"] and not manter else r["titulo"]
    out = [f"Ligação de venda: {titulo or '(sem título)'} · ~{round(fim / 60)} min · {len(r['turnos'])} falas", ""]
    alertas = 0
    if not eu:
        out.append("AVISO: não achei falas suas (\"Você\"); a conferência abaixo trata todos como o outro lado.")
    inicio = [t for t in (eu or r["turnos"]) if t["t"] <= 180 and GRAVAR.search(t["texto"])]
    if inicio:
        out.append(f"Pedido para gravar (13.4): ok, em {relogio(inicio[0]['t'])}.")
    else:
        alertas += 1
        out.append("ALERTA, pedido para gravar (13.4): não achei nos 3 primeiros minutos. Gravar só com o OK da pessoa, "
                   "pedido no começo; sem o OK, a gravação não se usa.")
    if pe + po:
        pct = round(100 * pe / (pe + po))
        nota = "ok: o cliente falou mais" if pct <= 50 else "aviso: você falou mais que o cliente; no passo 2 (Entender) quem fala é o cliente"
        out.append(f"Quem falou (13.2, passo 2): você {pct}% · o outro lado {100 - pct}% das palavras ({nota}).")
    perg = sum(x["perguntas"] for q, x in d.items() if eh_voce(q))
    out.append(f"Perguntas suas (13.2, passo 2): {perg} (conta só frase com '?'; referência da seção: 11 a 14 numa "
               f"conversa longa, 2 a 4 no WhatsApp).")
    if eu:
        m = max(eu, key=lambda t: t["dur"])
        out.append(f"Maior fala sua: ~{round(m['dur'])} s em {relogio(m['t'])} ({palavras(m['texto'])} palavras).")
    res = next(((t, f) for t in eu for f in frases(t["texto"]) if tem(f, RESUMO)), None)
    out.append(f"Resumo (passo 3): ok, em {relogio(res[0]['t'])}." if res else
               "Resumo (passo 3): não achei (\"pelo que entendi, você precisa de X para Y, certo?\").")
    preco = next((t for t in eu if PRECO.search(t["texto"])), None)
    parcela = [t for t in eu if PARCELA.search(t["texto"])]
    if preco:
        linha = f"Preço (passo 5): dito em {relogio(preco['t'])}"
        if parcela and not any(TOTAL.search(t["texto"]) for t in eu):
            alertas += 1
            linha += f"; ALERTA: parcela em {relogio(parcela[0]['t'])} sem o total dito (parcelas sempre com o total)."
        out.append(linha if linha.endswith(".") else linha + ".")
    else:
        out.append("Preço (passo 5): não achei preço dito por você.")
    achadas = []
    for t in eles:
        for nome, padrao in OBJECOES:
            if re.search(padrao, t["texto"], re.I) and nome not in [a[0] for a in achadas]:
                achadas.append((nome, relogio(t["t"])))
    if achadas:
        out.append("Objeções (14.2; o caminho honesto de cada uma está na tabela): " +
                   "; ".join(f"\"{n}\" em {q}" for n, q in achadas) + ".")
    else:
        out.append("Objeções (14.2): nenhuma achada pelas palavras.")
    corte = fim * 0.7
    passo = next(((t, q) for t in r["turnos"] if t["t"] >= corte for q in [QUANDO.search(t["texto"])] if q), None)
    if passo:
        out.append(f"Próximo passo (passo 8): ok, em {relogio(passo[0]['t'])} (\"{passo[1].group(0)}\").")
    else:
        alertas += 1
        out.append("ALERTA, próximo passo (passo 8): não achei dia nem hora no fim da ligação (o quê, quando, e se a "
                   "pessoa quer que você volte a chamar).")
    out += ["", "Registro (passo 9), sem nome nem telefone do cliente: "
            f"quer: <do resumo> · objeção: {', '.join(n for n, _ in achadas) or 'nenhuma'} · próximo passo: "
            f"{passo[1].group(0) if passo else '<a combinar>'} · data: {data_curta(r['data']) if r['data'] else '<data>'}",
            f"({alertas} alerta(s); o resumo da ligação é do Claude, sobre o arquivo do 'enxugar')"]
    return "\n".join(out), alertas, achadas


def dentro_de_repositorio(caminho):
    d = os.path.dirname(os.path.abspath(caminho))
    while True:
        if os.path.exists(os.path.join(d, ".git")):
            return d
        pai = os.path.dirname(d)
        if pai == d:
            return None
        d = pai


def gravar(caminho, texto):
    if os.path.exists(caminho):
        raise SystemExit(f"não gravei: {caminho} já existe (escolha outro nome)")
    repo = dentro_de_repositorio(caminho)
    if repo:
        raise SystemExit(f"não gravei: {caminho} fica dentro de um repositório ({repo}); dado de reunião fica fora de repositório")
    with open(caminho, "x", encoding="utf-8") as f:
        f.write(texto)


def _testar():
    import tempfile
    ok = 0

    def conf(cond, nome):
        nonlocal ok
        if not cond:
            raise SystemExit(f"FALHOU: {nome}")
        ok += 1

    yog = """# Reunião com Carla Mendes

26 de novembro de 2026 às 14:30 · Gravado com [Yogurt](https://yogurt.so)

Com: Carla Mendes, Roberto Lima

- Fechado: piloto de 30 dias na loja da Carla
- Roberto vai mandar o contrato até sexta

## Transcrição

**Você** (0:00)

Oi, Carla! Hum, antes de começar, posso gravar a conversa para não perder nada?

**Carla Mendes** (0:08)

Pode sim, né. Meu e-mail é carla.mendes@exemplo.com e o celular (11) 91234-5678.

**Você** (0:20)

Ótimo. O que te fez procurar a gente agora? Quantos pedidos vocês têm por mês?

**Você** (0:31)

E eu eu queria entender o que acontece hoje quando o pedido atrasa.

**Carla Mendes** (0:40)

Ahn, hoje é tudo no papel, o Roberto anota e perde. O CPF da loja é 123.456.789-09, quer dizer, o CNPJ. Achei um pouco caro, vou pensar. Em 2026-2027 a gente cresce.

**Roberto Lima** (1:30)

Eu preciso falar com o meu sócio também. Me manda por carla arroba exemplo ponto com.

**Você** (2:00)

Pelo que entendi, vocês precisam parar de perder pedido no papel, certo? O plano custa R$ 1.200 por mês, ou 12x de R$ 100. Vamos começar pelo plano básico.

**Carla Mendes** (2:40)

Combinado. Fica melhor terça às 10h para a próxima conversa?

**Você** (2:50)

Terça às 10h, fechado. Vou te mandar a proposta até sexta.
"""
    with tempfile.TemporaryDirectory() as tmp:
        p = os.path.join(tmp, "r.md"); open(p, "w", encoding="utf-8").write(yog)
        r = interpretar(ler_texto(p))
        conf(r["formato"] == "yogurt" and r["titulo"] == "Reunião com Carla Mendes" and r["data"] == "26 de novembro de 2026 às 14:30",
             "Yogurt: título e data, sem a linha de crédito")
        conf(r["pessoas"] == ["Carla Mendes", "Roberto Lima"] and len(r["notas"]) == 2 and len(r["turnos"]) == 9,
             "Yogurt: pessoas, notas e falas")
        conf(r["turnos"][4]["t"] == 40 and r["turnos"][4]["dur"] == 50, "tempo e duração de cada fala")
        curto, conta = enxugar(r)
        conf("Carla" not in curto and "Roberto" not in curto and "Mendes" not in curto and "Pessoa 1" in curto
             and "# Reunião com Pessoa 1" in curto, "enxugar: nomes viram Pessoa N, no título e no texto")
        conf("@" not in curto and "91234" not in curto and "([número]" not in curto and "123.456" not in curto and "arroba" not in curto
             and conta["e-mail"] == 2 and conta["número"] == 2, "enxugar: e-mail (escrito e falado), telefone e CPF saem, contados")
        conf("R$ 1.200" in curto and "2026-2027" in curto and "12x de R$ 100" in curto, "enxugar: preço e ano ficam")
        conf(" Hum" not in curto and "Ahn" not in curto and " né" not in curto and "eu eu" not in curto, "enxugar: muletas e repetição saem")
        conf(len([l for l in curto.splitlines() if l.startswith("Você [0:20]")]) == 1 and "Você [0:31]" not in curto,
             "enxugar: falas seguidas da mesma pessoa juntas")
        conf(len(curto) < len(yog), "enxugar: o texto fica menor")
        manter, _ = enxugar(r, manter=True)
        conf("Carla Mendes [0:08]" in manter and "@" not in manter, "--manter-nomes guarda nomes, nunca e-mail")
        txt, dec, tar = decisoes(r)
        conf(any("piloto de 30 dias" in f for _, _, f, _ in dec) and any("plano básico" in f for _, _, f, _ in dec),
             "decisoes: das notas e das falas")
        conf(all("a confirmar" in l for l in txt.splitlines() if l.startswith("| C"))
             and "| # | Decisão | Por quê | Descartado | Depende de | Quem | Data | Tipo |" in txt and "26/11/2026" in txt,
             "decisoes: formato do registro do SÓCRATES, todas a confirmar, com a data")
        conf(any("proposta" in f and q and q.group(0) == "sexta" for _, _, f, q in tar), "decisoes: tarefa com o prazo")
        conf(any(f.startswith("Combinado. (sobre: Vamos começar pelo plano básico") for _, _, f, _ in dec),
             "decisoes: frase curta leva o que foi combinado")
        conf("Carla" not in txt and "@" not in txt, "decisoes: sem nome nem e-mail")
        rel, alertas, obj = venda(r)
        nomes = [n for n, _ in obj]
        conf("Pedido para gravar (13.4): ok, em 0:00" in rel and "Resumo (passo 3): ok" in rel, "venda: pedido para gravar e resumo")
        conf(nomes[:3] == ["Tá caro", "Vou pensar", "Preciso falar com X"], "venda: objeções da tabela 14.2")
        conf("parcela em 2:00 sem o total" in rel and "Próximo passo (passo 8): ok" in rel and alertas == 1,
             "venda: parcela sem total e próximo passo")
        conf("Perguntas suas (13.2, passo 2): 4" in rel and "Carla" not in rel, "venda: perguntas e sem nome")
        sem = yog.replace("posso gravar a conversa para não perder nada?", "tudo bem?")
        rel2, alertas2, _ = venda(interpretar(sem))
        conf("ALERTA, pedido para gravar" in rel2 and alertas2 == 2, "venda: sem o pedido para gravar vira alerta")
        en = "# Call\n\nNovember 26, 2026 at 2:30 PM · Recorded with [Yogurt](https://yogurt.so)\n\nWith: Ann Lee\n\n## Transcript\n\n" \
             "**You** (0:00)\n\nCan I record this?\n\n**Ann Lee** (0:05)\n\nSure. We decided to start in January.\n"
        re_ = interpretar(en)
        conf(re_["pessoas"] == ["Ann Lee"] and len(re_["turnos"]) == 2 and data_curta(re_["data"]) == "26/11/2026", "Yogurt em inglês")
        simples = interpretar("[0:05] João: Bom dia, posso gravar?\n[0:12] Maria: Pode. Vamos fechar amanhã.\ncontinua a fala dela\n")
        conf([t["quem"] for t in simples["turnos"]] == ["João", "Maria"] and simples["turnos"][1]["texto"].endswith("dela"),
             "transcrição simples, com a linha que continua")
        copia = interpretar("Você (0:00)\nOi, tudo bem?\n\nOutros (0:04)\nTudo. Combinado então.\n")
        conf(copia["formato"] == "yogurt" and [t["quem"] for t in copia["turnos"]] == ["Você", "Outros"], "transcrição copiada do Yogurt")
        sem_tempo = interpretar("Ana: " + "palavra " * 25 + "\nBia: outra fala aqui\n")
        conf(sem_tempo["turnos"][1]["t"] == 10 and sem_tempo["turnos"][0]["dur"] == 10, "sem marca de tempo: pelo número de palavras")
        conf("|" not in decisoes(interpretar("Ana: Fechado: plano A | plano B.\n"))[1][0][2], "decisoes: barra vertical não quebra a tabela")
        os.makedirs(os.path.join(tmp, "repo", ".git"))
        try:
            gravar(os.path.join(tmp, "repo", "curto.md"), "x"); conf(False, "recusa gravar dentro de repositório")
        except SystemExit:
            ok += 1
        fora = os.path.join(tmp, "curto.md"); gravar(fora, "x")
        try:
            gravar(fora, "y"); conf(False, "recusa sobrescrever")
        except SystemExit:
            ok += 1
        os.symlink(p, os.path.join(tmp, "link.md"))
        try:
            ler_texto(os.path.join(tmp, "link.md")); conf(False, "recusa link")
        except SystemExit:
            ok += 1
    aqui = os.path.abspath(__file__)
    for dono in ("SOCRATES", "MIDAS"):
        irma = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(aqui))), dono, "scripts", "reuniao.py")
        if os.path.isfile(irma) and os.path.abspath(irma) != aqui:
            h = lambda c: hashlib.sha256(open(c, "rb").read()).hexdigest()
            conf(h(irma) == h(aqui), f"a cópia em {dono}/scripts é igual a esta")
    print(f"reuniao.py: {ok} conferências, todas passaram")


def main(a):
    if a[:1] == ["--testar"]:
        _testar(); return
    if len(a) < 2 or a[0] not in ("ler", "enxugar", "decisoes", "venda"):
        print(__doc__); raise SystemExit(2)
    cmd, arq = a[0], a[1]
    manter = "--manter-nomes" in a
    texto = ler_texto(arq)
    r = interpretar(texto)
    if not r["turnos"] and not r["notas"]:
        raise SystemExit("não achei falas nem notas: confira se é o Markdown exportado do Yogurt ou uma transcrição")
    if dentro_de_repositorio(arq):
        print(f"(aviso: {arq} está dentro de um repositório; arquivo de reunião fica fora dele)", file=sys.stderr)
    if cmd == "ler":
        print(ler(r, manter, texto))
    elif cmd == "enxugar":
        curto, conta = enxugar(r, manter)
        if "--saida" in a:
            saida = a[a.index("--saida") + 1]
            gravar(saida, curto)
            print(f"gravado em {saida}")
        else:
            print(curto, end="")
        print(f"(enxuto: ~{tok(len(curto))} tokens contra ~{tok(len(texto))} do arquivo; tirados: {conta['nome']} nome(s), "
              f"{conta['e-mail']} e-mail(s), {conta['número']} número(s))", file=sys.stderr)
    elif cmd == "decisoes":
        mx = int(a[a.index("--max") + 1]) if "--max" in a else 15
        print(decisoes(r, mx, manter)[0])
    else:
        print(venda(r, manter)[0])


if __name__ == "__main__":
    main(sys.argv[1:])
