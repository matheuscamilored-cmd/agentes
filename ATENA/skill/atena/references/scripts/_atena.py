"""ATENA · _atena.py — leitura comum dos scripts da pasta (curso e e-book).

Só biblioteca padrão; nada de rede. Usado por conferir_curso.py, conferir_ebook.py, montar_ebook.py e revisar.py.

- Legibilidade em português: índice de Flesch adaptado por Martins et al. (1996),
  248,835 - 1,015 x (palavras por frase) - 84,6 x (sílabas por palavra), com as faixas
  75-100 muito fácil, 50-75 fácil, 25-50 difícil, 0-25 muito difícil.
  A conta de sílabas é heurística (grupos de vogais com quebra nos hiatos comuns), recriada a partir da ideia
  do readability-pt (Larissa Pellini, MIT, Ruby), sem copiar código.
- Verbos de objetivo pela taxonomia de Bloom revisada (Anderson e Krathwohl, 2001), em português, e a lista de
  verbos que não se medem ("entender", "saber", "conhecer"...).
"""
import re
import unicodedata

PALAVRA = re.compile(r"[0-9A-Za-zÀ-ÿ]+(?:[-'’][0-9A-Za-zÀ-ÿ]+)*")
VOGAIS = "aeiouáéíóúâêôãõàüy"
FORTES = "aeoáéóâêôãõà"


def sem_acento(t):
    return "".join(c for c in unicodedata.normalize("NFD", t or "") if unicodedata.category(c) != "Mn").lower()


def palavras(t):
    return [p for p in PALAVRA.findall(t or "") if not p.isdigit()]


def frases(t):
    t = re.sub(r"\s+", " ", t or "").strip()
    if not t:
        return []
    partes = re.split(r"(?<=[.!?…:;])\s+(?=[A-ZÀ-Ý0-9\"“(—-])", t)
    return [p for p in partes if palavras(p)]


def silabas(palavra):
    p = palavra.lower()
    p = re.sub(r"(?<=[qg])u(?=[eiéíê])", "", p)  # "que", "gui": o u não soa
    n, grupo = 0, ""
    for c in p + " ":
        if c in VOGAIS:
            grupo += c
            continue
        if grupo:
            n += 1
            for a, b in zip(grupo, grupo[1:]):
                if (a in FORTES and b in FORTES and a + b not in ("ão", "õe", "ãe")) or b in "íú":
                    n += 1
            grupo = ""
    return max(1, n)


FAIXAS = [(75, "muito fácil"), (50, "fácil"), (25, "difícil"), (0, "muito difícil")]


def flesch(texto):
    fs = frases(texto)
    ps = palavras(texto)
    if not fs or not ps:
        return {"indice": None, "faixa": "sem texto", "frases": 0, "palavras": 0, "palavras_por_frase": 0,
                "silabas_por_palavra": 0}
    sil = sum(silabas(p) for p in ps)
    ppf, spp = len(ps) / len(fs), sil / len(ps)
    ind = round(min(100.0, 248.835 - 1.015 * ppf - 84.6 * spp), 1)  # a fórmula passa de 100 com frase muito curta
    faixa = next(nome for lim, nome in FAIXAS if ind >= lim) if ind >= 0 else "muito difícil"
    return {"indice": ind, "faixa": faixa, "frases": len(fs), "palavras": len(ps),
            "palavras_por_frase": round(ppf, 1), "silabas_por_palavra": round(spp, 2)}


# Bloom revisado: o verbo diz o que a pessoa FAZ no fim, e isso se observa.
BLOOM = {
    "lembrar": "listar nomear definir identificar reconhecer citar localizar recordar repetir apontar",
    "entender": "explicar resumir classificar exemplificar interpretar descrever parafrasear ilustrar relacionar "
                "traduzir contar",
    "aplicar": "aplicar executar calcular preencher usar resolver emitir abrir cadastrar pagar gerar "
               "configurar demonstrar operar seguir fazer instalar medir montar declarar imprimir enviar",
    "analisar": "analisar diferenciar distinguir organizar diagnosticar comparar separar examinar investigar "
                "testar mapear",
    "avaliar": "avaliar julgar criticar decidir escolher justificar conferir defender priorizar revisar "
               "recomendar verificar",
    "criar": "criar planejar produzir projetar escrever gravar elaborar compor desenvolver inventar propor "
             "construir redigir",
}
NIVEL_DO_VERBO = {}
for _nivel, _vs in BLOOM.items():
    for _v in _vs.split():
        NIVEL_DO_VERBO.setdefault(sem_acento(_v), _nivel)
ORDEM_BLOOM = list(BLOOM)
VAGOS = {sem_acento(v) for v in ("entender compreender saber conhecer aprender dominar perceber ver apreciar "
                                  "familiarizar acreditar valorizar sentir descobrir").split()}
VAGOS_FRASE = ("ter nocao", "ter uma nocao", "ficar por dentro", "estar familiarizado", "ter consciencia")


def verbo_do_objetivo(texto):
    """Primeira palavra do objetivo (no infinitivo, como a casa escreve). Pula 'ser capaz de' e 'conseguir'."""
    t = sem_acento(texto)
    t = re.sub(r"^(o aluno|a aluna|a pessoa|voce)\s+(vai|ira|deve|devera)\s+", "", t)
    t = re.sub(r"^(ser capaz de|conseguir|saber)\s+(?=\w+ar\b|\w+er\b|\w+ir\b)", "", t)
    ps = PALAVRA.findall(t)
    return ps[0] if ps else ""


def nivel_bloom(texto):
    """Devolve (verbo, nível ou None, vago?)."""
    t = sem_acento(texto)
    v = verbo_do_objetivo(texto)
    vago = v in VAGOS or any(t.startswith(f) for f in VAGOS_FRASE)
    return v, NIVEL_DO_VERBO.get(v), vago


def minutos_de_leitura(n_palavras, ppm=200):
    """200 palavras por minuto: ritmo de leitura atenta de não ficção para o público geral (estimativa da casa)."""
    return round(n_palavras / ppm, 1)
