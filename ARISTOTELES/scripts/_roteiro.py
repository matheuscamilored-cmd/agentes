"""ARISTÓTELES · _roteiro.py — leitura comum dos roteiros (usada pelos outros scripts da pasta).

Aceita o formato da casa (o mesmo do HERGÉ): linhas com "#" são anotação ("# serie: ...", "# virada: ..."),
"[pausa 0.5]" é silêncio em segundos, "Nome: fala" é fala de personagem e o resto é narração.
Também lê .srt e .vtt (legenda com tempo) e texto corrido (.txt, .md: títulos e listas do Markdown são ignorados).
Só biblioteca padrão; nada de rede.
"""
import re
import unicodedata

PAUSA = re.compile(r"^\[\s*pausa\s+([0-9]+(?:[.,][0-9]+)?)\s*\]$", re.I)
FALA = re.compile(r"^([A-Za-zÀ-ÿ][\wÀ-ÿ.'-]{0,20}(?: [A-Za-zÀ-ÿ][\wÀ-ÿ.'-]{0,20})?):\s+(.+)$")
NAO_E_NOME = {"um", "dois", "tres", "quatro", "voce", "voces", "ele", "ela", "eles", "elas", "eu", "nos", "a", "o", "e",
              "regra", "pista", "dica", "resposta", "pergunta", "obs", "nota", "fonte", "http", "https", "agora", "depois"}
TEMPO = re.compile(r"(\d{1,2}):(\d{2}):(\d{2})[,.](\d{1,3})\s*-->\s*(\d{1,2}):(\d{2}):(\d{2})[,.](\d{1,3})")
TEMPO_CURTO = re.compile(r"(\d{1,2}):(\d{2})[,.](\d{1,3})\s*-->\s*(\d{1,2}):(\d{2})[,.](\d{1,3})")
PALAVRA = re.compile(r"[0-9A-Za-zÀ-ÿ]+(?:[-'][0-9A-Za-zÀ-ÿ]+)*")


def sem_acento(t):
    return "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn").lower()


def palavras(t):
    return PALAVRA.findall(t or "")


def _seg(h, m, s, ms):
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms.ljust(3, "0")) / 1000


def _quem(rotulo, vozes):
    """O rótulo antes dos dois-pontos é personagem? Com "# vozes:" declarado, só os nomes de lá contam."""
    r = sem_acento(rotulo.strip())
    if vozes:
        return r in vozes
    return r not in NAO_E_NOME and rotulo[:1].isupper()


def ler(texto, nome=""):
    """Devolve {"notas": {chave: [valores]}, "linhas": [{"n", "quem", "texto", "pausa", "ini", "fim", "notas"}]}.

    "notas" de cada linha são as anotações "# chave: valor" que vieram logo antes dela (como a "# virada:" do HERGÉ).
    """
    notas, linhas, pendentes = {}, [], []
    vozes = set()
    for m in re.finditer(r"^#\s*vozes\s*:\s*(.+)$", texto or "", re.M):
        for par in m.group(1).split(","):
            nomep = par.split("=")[0].strip()
            if nomep:
                vozes.add(sem_acento(nomep))
    eh_srt = nome.lower().endswith((".srt", ".vtt")) or bool(TEMPO.search(texto or "")) or bool(TEMPO_CURTO.search(texto or ""))
    if eh_srt:
        bloco_t, bloco = None, []

        def fecha():
            if bloco_t and bloco:
                t = " ".join(bloco).strip()
                t = re.sub(r"<[^>]+>", "", t)
                if t:
                    m = FALA.match(t)
                    m = m if m and _quem(m.group(1), set()) else None
                    linhas.append({"n": len(linhas) + 1, "quem": m.group(1).strip() if m else "narrador",
                                   "texto": m.group(2).strip() if m else t, "pausa": 0.0,
                                   "ini": bloco_t[0], "fim": bloco_t[1], "notas": {}})
        for bruta in (texto or "").splitlines():
            s = bruta.strip()
            m = TEMPO.search(s)
            mc = None if m else TEMPO_CURTO.search(s)
            if m or mc:
                fecha()
                g = m.groups() if m else ("0",) + mc.groups()[:3] + ("0",) + mc.groups()[3:]
                bloco_t, bloco = (_seg(*g[:4]), _seg(*g[4:])), []
            elif not s:
                fecha()
                bloco_t, bloco = None, []
            elif s.isdigit() and not bloco or s.upper().startswith("WEBVTT"):
                continue
            elif bloco_t is not None:
                bloco.append(s)
        fecha()
        return {"notas": notas, "linhas": linhas}
    for bruta in (texto or "").splitlines():
        s = bruta.strip()
        if not s or s.startswith("```") or re.match(r"^(-{3,}|\*{3,}|\|.*\|)$", s):
            continue
        if s.startswith("#"):
            corpo = s.lstrip("#").strip()
            m = re.match(r"^([\w_À-ÿ]+)\s*:\s*(.*)$", corpo)
            if m and bruta.lstrip().startswith("# "):
                chave, valor = sem_acento(m.group(1)), m.group(2).strip()
                notas.setdefault(chave, []).append(valor)
                pendentes.append((chave, valor))
            continue  # título do Markdown ou anotação: não é fala
        m = PAUSA.match(s)
        if m:
            p = float(m.group(1).replace(",", "."))
            if linhas:
                linhas[-1]["pausa"] += p
            continue
        s = re.sub(r"^([-*+]|\d+[.)])\s+", "", s)  # item de lista
        s = s.replace("**", "").replace("__", "")
        m = FALA.match(s)
        if m and _quem(m.group(1), vozes):
            quem, fala = m.group(1).strip(), m.group(2).strip()
        else:
            quem, fala = "narrador", s
        linhas.append({"n": len(linhas) + 1, "quem": quem, "texto": fala, "pausa": 0.0, "ini": None, "fim": None,
                       "notas": dict(pendentes)})
        pendentes = []
    return {"notas": notas, "linhas": linhas}


def ler_arquivo(caminho):
    with open(caminho, encoding="utf-8-sig", errors="replace") as f:
        return ler(f.read(), caminho)


def frases(texto):
    return [f.strip() for f in re.split(r"(?<=[.!?…])\s+", texto or "") if f.strip()]
