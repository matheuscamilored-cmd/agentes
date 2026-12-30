"""ATENA · _atena.py — leitura comum dos scripts da pasta (curso e e-book).

Só biblioteca padrão; nada de rede. Usado por conferir_curso.py, conferir_ebook.py, montar_ebook.py e revisar.py.

- Legibilidade em português: índice de Flesch adaptado por Martins et al. (1996),
  248,835 - 1,015 x (palavras por frase) - 84,6 x (sílabas por palavra), com as faixas
  75-100 muito fácil, 50-75 fácil, 25-50 difícil, 0-25 muito difícil.
  A conta de sílabas é heurística (grupos de vogais com quebra nos hiatos comuns), recriada a partir da ideia
  do readability-pt (Larissa Pellini, MIT, Ruby), sem copiar código.
- Verbos de objetivo pela taxonomia de Bloom revisada (Anderson e Krathwohl, 2001), em português, e a lista de
  verbos que não se medem ("entender", "saber", "conhecer"...).
- (v1.1) Mitos de aprendizagem que a pesquisa derrubou (estilos de aprendizagem, Pashler e colegas 2008; pirâmide
  da aprendizagem sem estudo por trás; "atenção de 8 segundos" e "10 minutos", Bradbury 2016; cérebro esquerdo e
  direito; "usamos 10% do cérebro"): `achar_mitos`.
- (v1.1) Linguagem simples (Lei 15.263/2025, art. 5; ISO 24495-1:2023): voz passiva (`frases_passivas`) e sigla sem
  o nome por extenso na primeira vez (`siglas_sem_explicacao`).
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


# ---------------------------------------------------------------- v1.1: mitos e linguagem simples
MITOS = (
    (r"estilos? de aprendiza(gem|do)|aprendiz(es)? (visua(l|is)|auditivos?|cinestesicos?)|"
     r"alunos? (visua(l|is)|auditivos?|cinestesicos?)\b|\bvak\b|visual,? auditivo,? (e |ou )?cinestesico",
     "estilos de aprendizagem (visual, auditivo, cinestésico): sem prova de que ensinar no 'estilo' de cada um "
     "ajude (Pashler e colegas 2008); ensine pelo que o conteúdo pede"),
    (r"piramide (da|de) aprendizagem|cone (da|de) (aprendizagem|experiencia)|"
     r"(lembra|retem|aprende)\w* (so |apenas )?10 ?% do que (le|leu|ouve)",
     "pirâmide da aprendizagem (10% do que lê, 90% do que ensina): os números não têm estudo por trás"),
    (r"atencao (media )?de (apenas |so )?8 segundos|peixe(s|inho)? dourado|"
     r"atencao (dura|cai|so dura)\w* (so |apenas |no maximo |depois de |apos )?(10|15) minutos",
     "'atenção de 8 segundos' ou 'de 10 minutos': sem base nos estudos primários (Bradbury 2016); o que a casa "
     "usa é o tempo assistido de vídeo (Guo 2014), que é outra coisa"),
    (r"(lado|hemisferio) (esquerdo|direito) do cerebro|pessoas? (de )?cerebro (esquerdo|direito)|"
     r"usamos (so |apenas )?10 ?% do (nosso )?cerebro",
     "cérebro esquerdo e direito, ou 'usamos 10% do cérebro': mito de neurociência"),
)
_MITOS_RE = [(re.compile(rx), msg) for rx, msg in MITOS]


def achar_mitos(texto):
    """Lista (trecho, explicação) dos mitos de aprendizagem que aparecem no texto (sem acento, minúsculo).
    Frase que desmente o mito ('não existe estilo de aprendizagem', 'é mito') não conta."""
    t = sem_acento(texto)
    achados = []
    for rx, msg in _MITOS_RE:
        for m in rx.finditer(t):
            janela = t[max(0, m.start() - 60): m.end() + 60]
            if re.search(r"\bmito\b|nao (existe|tem (base|prova))|sem (base|prova)|derrubad|falso", janela):
                continue
            achados.append((m.group(0), msg))
            break
    return achados


PASSIVA = re.compile(r"\b(e|sao|foi|foram|sera|serao|era|eram|seja|sejam|fosse|fossem|sido|ser|esta sendo|estao sendo)"
                     r"\s+(\w+(?:ado|ada|ados|adas|ido|ida|idos|idas|ito|ita|eito|eita|osto|osta)|pagos?|pagas?|"
                     r"ganhos?|aceitos?|entregues?|impressos?|abertos?|abertas?|feitos?|feitas?)\b")
NAO_PARTICIPIO = {"cuidado", "cuidada", "obrigado", "obrigada", "lado", "estado", "dado", "mercado", "resultado",
                  "passado", "chamado", "pedido", "sentido", "conteudo", "partido", "vida", "ida", "saida",
                  "comida", "bebida", "medida", "dito", "jeito", "direito", "efeito", "proprio", "muito", "grato",
                  "agrado", "gasto", "posto", "rosto", "gosto", "proposta", "resposta", "aposta", "bonita", "bonito"}


def frases_passivas(texto):
    """Frases com voz passiva analítica (ser + particípio). Heurística: avisa, não reprova."""
    out = []
    for f in frases(texto):
        for m in PASSIVA.finditer(sem_acento(f)):
            if m.group(2) not in NAO_PARTICIPIO:
                out.append(f)
                break
    return out


SIGLA = re.compile(r"\b([A-ZÀ-Ý]{2,6}s?)\b")
SIGLAS_COMUNS = {"PDF", "EPUB", "HTML", "CPF", "CNPJ", "RG", "OK", "TV", "PIX", "SMS", "URL", "WWW", "CEP", "PC",
                 "USB", "DVD", "CD", "GPS", "QR", "ID", "BR", "SP", "RJ", "MG", "EUA", "ONU", "IA", "FAQ"}


def siglas_sem_explicacao(texto, conhecidas=()):
    """Siglas cuja primeira aparição não tem o nome por extenso ao lado: 'MEI (microempreendedor individual)' ou
    'microempreendedor individual (MEI)'. Lei 15.263/2025, art. 5, VIII: o nome antes da sigla."""
    ok = SIGLAS_COMUNS | {c.upper() for c in conhecidas}
    vistas, faltam = set(), []
    for m in SIGLA.finditer(texto or ""):
        sg = m.group(1).rstrip("s") if m.group(1).endswith("s") and m.group(1)[:-1].isupper() else m.group(1)
        if sg in vistas or sg in ok or not sg.isupper() or len(sg) < 2:
            continue
        vistas.add(sg)
        depois = texto[m.end(): m.end() + 4]
        antes = texto[max(0, m.start() - 2): m.start()]
        if depois.lstrip().startswith("(") or antes.endswith("("):
            continue
        faltam.append(sg)
    return faltam
