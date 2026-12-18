#!/usr/bin/env python3
"""HERGÉ · conferir.py — confere roteiro, ritmo, som, legenda, paleta e laço de um vídeo flat.

  python3 HERGE/kit/conferir.py roteiro roteiro.txt [--falas falas.json] [--formato explicador|historia|anuncio|serie]
      Gancho (1ª fala), "você" nos 3 primeiros segundos, aberturas proibidas, fala por segundo,
      frase comprida, conectores "mas/então" contra "e depois", laço de texto e duração.
      Episódio de série (# serie: no roteiro) também passa pelo cartão de seguir (HERGÉ 8.15):
      pedido de seguir + motivo (a consequência) + prazo (dia e hora do próximo) nas últimas falas;
      com "# votacao: sim", o cartão amarra o seguir ao resultado do voto; com "# voto_anterior: ...",
      a abertura recompensa quem votou ("vocês escolheram..."). Na parte 1 do Instagram (HERGÉ 8.17,
      seguir.py --serie), "na parte dois, eu te mostro ..." conta como motivo; o prazo só com data confirmada.
      Episódio de série de terror (formato serie, ou "# formato: serie" no roteiro; HERGÉ 8.18, Fórmula 3H, desde a 1.4):
      1ª fala sem resumo ("na véspera", "no episódio anterior", "parte dois") nem endereço; a recompensa do voto entra
      como ação + selo na tela ("# selo_voto: VOCÊS ESCOLHERAM: ESCADA") ou na 2ª/3ª fala, nunca como 1ª fala; a virada
      marcada com "# virada: ..." logo antes da fala cai entre 35% e 60% do tempo; duração de 61 a 130 s (1.6: o Matheus liberou "uns 2 min" em 17/12/2026).
      Desde a 1.5 (Estrutura de Vídeos v1.0): pedidos em lista no fim ("curte, comenta, compartilha e segue")
      viram aviso (um pedido falado, uma promessa escrita); em todo formato, promessa vazia na abertura
      ("você não vai acreditar", "fica até o final") é falha.
      Desde a 1.7 (HERGÉ 8.22, regra do Matheus de 17/12/2026): todo gancho tem contexto. O roteiro declara
      "# contexto: sociedade: ..." (o normal que todo mundo já entende), "# contexto: criado: ..." (o mundo novo, dito
      numa fala curta antes da quebra) ou "# contexto: tela: ..." (o normal mostrado na imagem ou num texto na tela), e
      "# quebra: ..." na linha logo antes da fala em que o padrão se quebra (no topo = na 1ª fala). Sem as duas linhas,
      aviso; contexto criado sem fala antes da quebra, aviso; quebra depois de 6 s, aviso (o contexto ficou comprido).
      Desde a 1.8 (HERGÉ 8.22, regra do Matheus de 18/12/2026): a dobradiça entre o normal e a quebra é o "mas" ("o mas é a
      quebra de paradigma"). Na fala marcada com "# quebra:", "mas" passa; "entretanto" e "só que" passam lembrando o "mas";
      "porém", "todavia", "contudo" e "no entanto" são aviso (formal demais para a fala); a quebra ligada por "e" ("...e
      estivesse na garagem", "E hoje, ela piscou") é aviso; sem conectivo depois de uma fala de contexto, aviso. Em toda a
      narração, conectivo formal e "mais" escrito no lugar de "mas" (vírgula + "mais" + pronome) são aviso.
      Desde a 1.9 (HERGÉ 8.24, regra do Matheus de 18/12/2026): palavra que derruba o alcance na fala é FALHA: morreu,
      morte, morto(a), matou, matar, assassino, cadáver, suicídio ("se matou"). Troque por "foi levado", "sumiu", "não
      voltou", "ninguém viu mais". "Morro" (o lugar), "mata" (a floresta) e "matar a saudade/a sede" passam.
  python3 HERGE/kit/conferir.py ritmo video.mp4
      Primeiro movimento, batidas visuais (algo muda na tela) e trechos parados, medidos nos quadros.
  python3 HERGE/kit/conferir.py som mix.wav [--eventos eventos.json]
      LUFS integrado, pico verdadeiro e efeitos por segundo.
  python3 HERGE/kit/conferir.py legenda episodio.json
      Área segura do 9:16, palavras por vez, tamanho da letra e contraste do contorno.
  python3 HERGE/kit/conferir.py paleta imagem.png biblia.json
      Quanto da imagem cai nas cores da bíblia (rota com IA) e se há degradê.
  python3 HERGE/kit/conferir.py laco video.mp4
      Quanto o último quadro parece com o primeiro (vídeo que recomeça sem emenda).
  python3 HERGE/kit/conferir.py luz video.mp4
      Quadro 0 aceso (o 1º segundo é a capa) e quanto do vídeo fica quase preto no celular (desde a 1.4);
      o 1º quadro literal também não pode ser preto, nem um quadro só (desde a 1.5, Estrutura de Vídeos v1.0:
      os EP. 1 e EP. 2 do Regras das 3h começam com 1 quadro preto, que a média do 1º segundo não pegava).
  python3 HERGE/kit/conferir.py tudo pasta_do_episodio [--formato ...]
      Roda o que achar na pasta (roteiro.txt, falas.json, episodio.json, video.mp4, mix.wav) e grava
      conferencia.json e conferencia.md.
  python3 HERGE/kit/conferir.py --testar

Cada item sai como ok, aviso (olhar) ou falha (corrigir antes de publicar). Os limites estão em LIMITES,
com a fonte na base do HERGÉ; mudou a regra, muda aqui e na base, com data.
"""
import json, math, os, re, subprocess, sys, tempfile

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from voz import ler_roteiro, silabas  # noqa: E402

VERSAO = "HERGÉ conferir.py 1.9 (18/12/2026)"

LIMITES = {
    "gancho_palavras": 12,          # 1ª fala curta: cabe em ~1,5 s de leitura
    "voce_ate_s": 3.0,              # "você" nos 3 primeiros segundos (9 de 13 explicadores virais)
    "fala_por_s": (2.4, 3.8),       # palavras por segundo, só no tempo de fala (com as pausas: ~150 a 200 por minuto)
    "frase_max": 14,                # palavras por frase (aviso acima; falha acima de 20)
    "frase_falha": 20,
    "silabas_por_s": 6.0,           # estimativa sem falas.json
    "duracao": {"explicador": (20, 60), "historia": (15, 60), "anuncio": (6, 15), "serie": (61, 130)},  # serie: TikTok paga a partir de 1 min; Reels até 3 min (Fórmula 3H); 1.6: até 130 s, "o video pode ter uns 2 min (...) o que n pode é ele ficar arrastado ou atropelado" (Matheus, 17/12/2026)
    "primeiro_mov_s": 0.5,          # movimento já no 1º segundo (43 de 46 vídeos)
    "batida_max_s": 2.5,            # mais que isso sem nada novo na tela = queda
    "batida_min_s": 0.6,            # mediana abaixo disso = pisca-pisca (rodada 1: 0,83 s num explicador que lê bem)
    "parado_max_s": 1.0,            # tela parada de verdade
    "lufs": (-15.0, -13.0),
    "pico_dbtp": -1.0,
    "efeitos_por_s": (0.2, 1.6),
    "legenda_y": (0.14, 0.65),      # centro da legenda: fora do topo e da faixa de botões e texto da plataforma
    "legenda_palavras": 3,
    "legenda_px": 64,               # em 1080 de largura
    "contraste": 4.5,
    "paleta_ok": 0.85,              # fração dos pixels lisos dentro da paleta
    "laco_ok": 0.92,
    "borda_s": 1.0,                 # pedaço cortado parado na borda de baixo por mais que isso = saída que não saiu (rodada 5)
    "rabo_s": 3.0,                  # depois da última batida: mais que isso parado no fim = cartão morto (EP. 1 e 2 do Regras das 3h: 4,5 e 4,2 s)
    "virada_pct": (0.35, 0.60),     # a virada da série cai no ponto de fuga (EP. 1: média de 61 s em 123 s, logo depois do clímax)
    "luz_quadro0": 60,              # 1º segundo: 5% da tela com brilho >= 60 (percentil 95, cinza 0 a 255); EP. 1 deu 80 (rosto aceso), EP. 2 deu 19 (preto com título)
    "escuro_luma": 22,              # segundo "quase preto" no celular: brilho médio < 22 em 0 a 255 (= 35 na escala de vídeo 16 a 235)
    "escuro_max": 0.15,             # fração de segundos quase pretos (EP. 1: 0 de 124; EP. 2: 29 de 155 = 19%)
    "quadro0_literal": 40,          # 1º quadro sozinho, percentil 95 (1.5): EP. 1 e EP. 2 deram 2 (quadro preto antes da cena)
    "pedidos_max": 2,               # verbos de pedido diferentes nas últimas falas (1.5): 3 ou mais = lista de pedidos
    "quebra_ate_s": 6.0,            # a quebra do padrão chega até 6 s (1.7): contexto criado "rapidamente", numa fala curta (Matheus, 17/12/2026)
}

PROIBIDAS = [r"^ol[áa]\b", r"^oi\b", r"^oi,? gente", r"^fala,? galera", r"^e a[ií],? (galera|pessoal)", r"neste v[ií]deo",
             r"^hoje (eu )?(vamos|vou)", r"^bem[- ]vindos?", r"^no v[ií]deo de hoje", r"^antes de come[çc]ar"]
BATIDAS = [r"^voc[êe] sabia\b", r"^(e )?se eu te dissesse"]
# promessa vazia e pedido para ficar (Estrutura de Vídeos v1.0, 8.2; 1.5): a abertura mostra, não promete
VAZIAS = [r"n[ãa]o vai acreditar", r"\b(fica|fique|assiste|assista|veja|vê) at[ée] o (fim|final)\b", r"\bespera at[ée] o (fim|final)\b"]
CONECTOR_BOM = r"\b(mas|só que|porém|entretanto|então|por isso|aí que|daí|até que|de repente)\b"
# a dobradiça da quebra (1.8, HERGÉ 8.22): "mas" é a virada da nossa fala; "entretanto" faz o mesmo sem soar formal;
# "porém", "todavia", "contudo" e "no entanto" soam de livro na narração (Matheus, 18/12/2026)
DOBRA_VALE = r"\b(entretanto|só que)\b"
DOBRA_FORMAL = r"\b(porém|todavia|contudo|no entanto|não obstante)\b"
# 1.9 (HERGÉ 8.24): palavras que derrubam o alcance (Matheus, 18/12/2026: "morreu, se suicidou (...) diminui no
# algoritmo"). Suicídio e autolesão são proibidos no Instagram até em desenho; violência mostrada sai das recomendações;
# "morreu" sozinho não tem regra escrita: fica de fora por precaução.
ALCANCE = (r"\b(morr(?:eu|eram|er|endo|i|eria|essem?|e)|mort[eoa]s?|mat(?:ou|aram|ar|ei|amos|ando|aria|asse)|"
           r"assassin\w*|suic[ií]d\w*|cad[áa]ver(?:es)?)\b")
ALCANCE_LIVRE = r"\bmat(?:ar|ou|ando) (?:a |essa |minha |sua )?(?:saudade|sede|fome|tempo|aula)"
# a quebra ligada por "e": depois de pontuação ("..., e", "... e") ou "e" + verbo no subjuntivo do "E se" ("e estivesse")
DOBRA_E = r"([,.…;:]\s*e\b)|(\be\s+([\wà-ÿ]+\s+)?[\wà-ÿ]+(sse|ssem)\b)"
# "mais" (quantidade) escrito no lugar de "mas" (virada): vírgula + "mais" + pronome ou tempo; "quanto mais" fica de fora
MAIS_NO_LUGAR = r",\s*mais\s+(te|me|lhe|nos|ele|ela|eles|elas|você|vocês|eu|hoje|agora|aí|de repente|não|quando|ninguém)\b"
CONECTOR_RUIM = r"\b(e depois|e então|e aí depois|e em seguida|aí depois)\b"
PALAVRAS_VAZIAS = set("a o as os um uma uns umas de do da dos das em no na nos nas e é que se por para pra com sem ao à "
                      "eu tu ele ela nós vós eles elas você vocês seu sua seus suas meu minha isso isto esse essa este esta "
                      "não sim mais muito já só tem ter foi ser vai vou".split())


def palavras(t):
    return re.findall(r"[\wÀ-ÿ'-]+", re.sub(r"\[[^\]]*\]", " ", t.lower()))


def item(nome, estado, valor=None, dica=None):
    d = {"item": nome, "estado": estado}
    if valor is not None:
        d["valor"] = valor
    if dica:
        d["dica"] = dica
    return d


# ---------------- roteiro ----------------
def final_declarado(arq):
    """Comentário "# final: laço | gancho | cta | seguir" no roteiro diz como o vídeo termina (escolha consciente)."""
    for ln in open(arq, encoding="utf-8"):
        m = re.match(r"^#\s*final\s*:\s*(\w+)", ln.strip().lower())
        if m:
            return {"laco": "laço", "laço": "laço", "gancho": "gancho", "cta": "cta", "seguir": "seguir"}.get(m.group(1), m.group(1))
    return None


def formato_do(arq, formato=None):
    """Formato pedido na linha de comando; sem ele, o "# formato: ..." do roteiro; sem os dois, explicador (1.4)."""
    if formato:
        return formato
    return declaracoes(arq).get("formato", "explicador").split()[0].lower().replace("série", "serie")


def conferir_roteiro(arq, falas_json=None, formato=None):
    formato = formato_do(arq, formato)
    falas = [f for f in ler_roteiro(arq) if "texto" in f]
    if not falas:
        return [item("roteiro com falas", "falha", dica="nenhuma fala no arquivo")]
    textos = [re.sub(r"\[[^\]]*\]", "", f["texto"]).strip() for f in falas]
    out = []
    g = textos[0]
    gp = palavras(g)
    out.append(item("gancho curto (1ª fala até %d palavras)" % LIMITES["gancho_palavras"],
                    "ok" if len(gp) <= LIMITES["gancho_palavras"] else ("aviso" if len(gp) <= 16 else "falha"), len(gp),
                    None if len(gp) <= LIMITES["gancho_palavras"] else "corte a 1ª fala: o resto vai para a 2ª"))
    gl = g.lower()
    if any(re.search(p, gl) for p in PROIBIDAS):
        out.append(item("abertura sem cumprimento nem \"neste vídeo\"", "falha", g[:60], "comece pela pergunta ou pela cena"))
    elif any(re.search(p, gl) for p in BATIDAS):
        out.append(item("abertura sem fórmula batida", "aviso", g[:60], "\"Você sabia\" é a abertura mais gasta: troque por \"Se você...\" ou pela cena"))
    else:
        out.append(item("abertura sem cumprimento nem \"neste vídeo\"", "ok"))
    vz = next((m for m in (re.search(p, " ".join(textos[:3]).lower()) for p in VAZIAS) if m), None)
    out.append(item("abertura sem promessa vazia (\"não vai acreditar\", \"fica até o final\")", "falha" if vz else "ok", vz.group(0) if vz else None,
                    None if not vz else "mostre a coisa acontecendo em vez de prometer (Estrutura de Vídeos v1.0, 8.2)"))
    numero = bool(re.search(r"\d", g)) or bool(re.search(r"\b(dois|duas|três|quatro|cinco|seis|sete|oito|nove|dez|vinte|cem|mil|milhões?)\b", gl))
    conflito = bool(re.search(r"\b(mas|só que|sobrou|último|última|contra|nunca|ninguém|todo mundo|proibid|errad|perig)", gl))
    curiosidade = bool(re.search(r"\b(se|quando|por que|porque|como)\b", gl)) or "?" in g or numero or conflito
    out.append(item("gancho abre uma pergunta ou um conflito (se/quando, ?, número, disputa)", "ok" if curiosidade else "aviso", g[:60],
                    None if curiosidade else "o gancho precisa deixar uma pergunta (ou uma briga) na cabeça de quem vê"))
    out += conferir_contexto(arq, falas_json)  # 1.7: gancho com contexto (HERGÉ 8.22)
    # tempo: das falas.json (voz) ou estimado pelas sílabas
    tempos = None
    if falas_json and os.path.exists(falas_json):
        fj = json.load(open(falas_json, encoding="utf-8"))
        tempos = fj
    if tempos:
        pal_t = [(p["texto"].lower(), p["t"]) for f in tempos["falas"] for p in f.get("palavras", [])]
        t_voce = next((t for p, t in pal_t if re.sub(r"[^\wà-ÿ]", "", p) in ("você", "vocês", "voce", "te", "seu", "sua")), None)
        dur_fala = sum(f["fim"] - f["t"] for f in tempos["falas"])
        duracao = tempos.get("duracao") or tempos["falas"][-1]["fim"]
    else:
        t = 0.0; t_voce = None
        for tx in textos:
            for p in palavras(tx):
                if t_voce is None and p in ("você", "vocês", "voce", "te", "seu", "sua"):
                    t_voce = t
                t += silabas(p) / LIMITES["silabas_por_s"]
            t += 0.25
        dur_fala = t; duracao = t
    out.append(item("\"você\" (ou te/seu) nos %d primeiros segundos" % LIMITES["voce_ate_s"],
                    "ok" if t_voce is not None and t_voce <= LIMITES["voce_ate_s"] else "aviso",
                    None if t_voce is None else round(t_voce, 2), None if t_voce is not None and t_voce <= LIMITES["voce_ate_s"] else "traga quem vê para dentro: \"você\" logo no começo"))
    n_pal = sum(len(palavras(t)) for t in textos)
    pps = n_pal / max(0.1, dur_fala)
    lo, hi = LIMITES["fala_por_s"]
    out.append(item("fala por segundo (%.1f a %.1f palavras)" % (lo, hi), "ok" if lo <= pps <= hi else "aviso", round(pps, 2),
                    None if lo <= pps <= hi else ("devagar: corte palavras ou acelere a voz" if pps < lo else "rápido demais: ninguém acompanha")))
    frases = [f for f in re.split(r"(?<=[.!?…])\s+", " ".join(textos)) if f.strip()]
    longas = [(len(palavras(f)), f) for f in frases if len(palavras(f)) > LIMITES["frase_max"]]
    pior = max([n for n, _ in longas], default=0)
    out.append(item("frases até %d palavras" % LIMITES["frase_max"], "ok" if not longas else ("falha" if pior > LIMITES["frase_falha"] else "aviso"),
                    pior or None, None if not longas else "quebre: \"" + longas[0][1][:50] + "...\""))
    tudo = " ".join(textos).lower()
    bons = len(re.findall(CONECTOR_BOM, tudo)); ruins = len(re.findall(CONECTOR_RUIM, tudo))
    out.append(item("causa e virada (\"mas/então\" mais que \"e depois\")", "ok" if bons >= max(1, ruins) else "aviso", {"mas_entao": bons, "e_depois": ruins},
                    None if bons >= max(1, ruins) else "troque \"e depois\" por \"mas\" ou \"então\": cada fala tem que causar a seguinte"))
    # 1.8 (HERGÉ 8.22): a virada na língua da fala, "mas" escrito certo e nada de conectivo de livro
    formal = sorted(set(m.group(1) for m in re.finditer(DOBRA_FORMAL, tudo)))
    mais = [m.group(0) for tx in textos for m in re.finditer(MAIS_NO_LUGAR, tx.lower()) if "quanto mais" not in tx.lower()]
    out.append(item("virada na língua da fala (\"mas\", não \"mais\" nem \"porém/todavia\")", "aviso" if formal or mais else "ok",
                    ", ".join(formal + mais) or None,
                    None if not (formal or mais) else ("\"mas\" é a virada, \"mais\" é quantidade: corrija a escrita (a legenda mostra)" if mais else
                    "formal demais para a narração: troque por \"mas\" (ou \"entretanto\") (Matheus, 18/12/2026)")))
    # 1.9 (HERGÉ 8.24): nada de morreu/matou/morto/suicídio na fala (a legenda mostra a mesma palavra)
    ruins = sorted(set(m.group(1) for tx in textos for m in re.finditer(ALCANCE, re.sub(ALCANCE_LIVRE, "", tx.lower()))))
    out.append(item("sem palavra que derruba o alcance (morreu, morte, matou, morto, suicídio)", "falha" if ruins else "ok",
                    ", ".join(ruins) or None,
                    None if not ruins else "troque por \"foi levado\", \"sumiu\", \"não voltou\" (Matheus, 18/12/2026); suicídio nunca, nem em desenho"))
    c1 = set(palavras(textos[0])) - PALAVRAS_VAZIAS; cn = set(palavras(textos[-1])) - PALAVRAS_VAZIAS
    laco = bool(c1 & cn) or textos[-1].rstrip().endswith(("...", "…", ",", ":")) or bool(re.search(r"\b(começo|de novo|outra vez|volta)\b", textos[-1].lower()))
    fd = final_declarado(arq)
    out.append(item("final declarado no roteiro (# final: laço, gancho, cta ou seguir)", "ok" if fd else "aviso", fd,
                    None if fd else "escolha como termina: laço (recomeça sem emenda), gancho (parte 2), cta ou seguir (cartão de seguir da série)"))
    out.append(item("laço: a última fala puxa a primeira", "ok" if laco or fd in ("gancho", "cta", "seguir") else "aviso", sorted(c1 & cn)[:4] or None,
                    None if laco or fd in ("gancho", "cta", "seguir") else "feche voltando ao gancho (mesma palavra ou frase que emenda na primeira)"))
    lo, hi = LIMITES["duracao"].get(formato, (15, 60))
    out.append(item("duração do formato %s (%d a %d s)" % (formato, lo, hi), "ok" if lo <= duracao <= hi else ("falha" if formato == "anuncio" and duracao > hi else "aviso"),
                    round(duracao, 1)))
    cta = re.search(r"\b(se inscrev|inscreva|curta|deixa (o|seu) like|ative o sininho|link na bio)", tudo)
    out.append(item("sem pedido de inscrição no meio", "ok" if not cta or re.search(r"\b(se inscrev|inscreva|curta|like|sininho|link na bio)", textos[-1].lower()) else "aviso",
                    None, None if not cta else "pedido só no fim e curto, ou nenhum"))
    return out


# ---------------- vídeo: ritmo e laço ----------------
def quadros(video, w=96, h=170, fps=30):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-vf", f"fps={fps},scale={w}:{h}:flags=area,format=gray", "-f", "rawvideo", "-"], capture_output=True)
    if r.returncode != 0:
        raise SystemExit("não consegui ler o vídeo: " + r.stderr.decode()[:300])
    return np.frombuffer(r.stdout, np.uint8).reshape(-1, h, w)


def medir_ritmo(q, fps=30, faixa_legenda=(0.52, 0.70)):
    """Mudança = fração dos pixels que mudaram mais de 16 níveis contra 0,2 s antes."""
    n = len(q); lag = max(1, int(0.2 * fps))
    d = np.zeros(n); d1 = np.zeros(n)
    qi = q.astype(np.int16)
    if faixa_legenda:  # a legenda muda a cada bloco de palavras: não conta como batida visual
        h = q.shape[1]; a, b = int(h * faixa_legenda[0]), int(h * faixa_legenda[1])
        qi = np.concatenate([qi[:, :a], qi[:, b:]], axis=1)
    for i in range(1, n):
        d1[i] = np.mean(np.abs(qi[i] - qi[i - 1]) > 6)
        if i >= lag:
            d[i] = np.mean(np.abs(qi[i] - qi[i - lag]) > 16)
    primeiro = next((i / fps for i in range(1, n) if d1[i] > 0.002), None)
    # batidas: picos de mudança acima de 3% dos pixels, com 0,4 s entre elas
    batidas = []
    sep = int(0.4 * fps)
    for i in range(1, n - 1):
        if d[i] >= 0.03 and d[i] >= d[i - 1] and d[i] >= d[i + 1]:
            if batidas and i - batidas[-1] < sep:
                if d[i] > d[batidas[-1]]:
                    batidas[-1] = i
                continue
            batidas.append(i)
    tb = [b / fps for b in batidas]
    pontos = [0.0] + tb + [n / fps]
    vaos = [round(b - a, 2) for a, b in zip(pontos, pontos[1:])]
    parado = 0; maior_parado = 0
    for i in range(1, n):
        parado = parado + 1 if d1[i] <= 0.0005 else 0
        maior_parado = max(maior_parado, parado)
    return {"quadros": n, "duracao": round(n / fps, 2), "primeiro_mov": primeiro, "batidas": [round(t, 2) for t in tb], "vaos": vaos,
            "maior_vao": max(vaos) if vaos else None, "vao_mediano": float(np.median(vaos)) if vaos else None,
            "maior_parado": round(maior_parado / fps, 2), "mudanca_media": round(float(np.mean(d)), 4)}


def medir_borda(q, fps=30):
    """Pedaço de objeto parado e cortado na borda de baixo (o punho que "saiu" mas ficou no quadro, rodada 5).
    Marca o quadro quando o conteúdo que encosta na última linha ocupa 3% a 40% da largura e não sobe mais que
    12% da altura (um chão inteiro ou um busto não contam); vale o trecho de pelo menos borda_s quase sem mexer."""
    n, h, w = q.shape
    a = int(h * 0.75)
    marca = []
    for i in range(n):
        faixa = q[i, a:].astype(np.int16)
        moda = np.bincount(faixa.ravel().astype(np.uint8)).argmax()
        nb = np.abs(faixa - moda) > 30
        ult = nb[-1]
        larg = float(ult.mean())
        alt = 0.0
        cols = np.where(ult)[0]
        if len(cols):
            alt = max((int(np.argmin(nb[::-1, c])) if not nb[::-1, c].all() else nb.shape[0]) for c in cols) / h
        marca.append(0.03 <= larg <= 0.4 and alt < 0.12)
    trechos, ini = [], None
    for i, m in enumerate(marca + [False]):
        if m and ini is None:
            ini = i
        if not m and ini is not None:
            if i - ini >= int(LIMITES["borda_s"] * fps):
                blk = q[ini:i, a:].astype(np.int16)
                mexe = float(np.mean(np.abs(blk[1:] - blk[:-1]) > 6))
                if mexe < 0.025:  # o tubo do intestino passando (0,039) é cena; o punho estacionado (0,013) é erro
                    trechos.append((round(ini / fps, 1), round((i - ini) / fps, 1)))
            ini = None
    return trechos


def conferir_ritmo(video, q=None):
    q = quadros(video) if q is None else q
    r = medir_ritmo(q)
    r["borda"] = medir_borda(q)
    out = []
    pm = r["primeiro_mov"]
    out.append(item("movimento antes de %.1f s" % LIMITES["primeiro_mov_s"], "ok" if pm is not None and pm <= LIMITES["primeiro_mov_s"] else "falha",
                    None if pm is None else round(pm, 2), None if pm is not None and pm <= LIMITES["primeiro_mov_s"] else "o 1º quadro já precisa mexer"))
    mv = r["maior_vao"]
    longos = [(round(sum(r["vaos"][:i]), 1), v) for i, v in enumerate(r["vaos"]) if v > LIMITES["batida_max_s"]]
    out.append(item("algo novo na tela a cada %.1f s no máximo" % LIMITES["batida_max_s"], "ok" if not longos else ("aviso" if len(longos) <= 1 and mv <= 3.5 else "falha"),
                    mv, None if not longos else "trechos sem batida em " + ", ".join(f"{a}s ({v}s)" for a, v in longos[:4])))
    vm = r["vao_mediano"]
    out.append(item("batidas não frenéticas (mediana >= %.1f s)" % LIMITES["batida_min_s"], "ok" if vm is None or vm >= LIMITES["batida_min_s"] else "aviso", vm,
                    None if vm is None or vm >= LIMITES["batida_min_s"] else "mudança demais: o olho cansa e a história some"))
    out.append(item("tela nunca parada mais de %.1f s" % LIMITES["parado_max_s"], "ok" if r["maior_parado"] <= LIMITES["parado_max_s"] else "falha", r["maior_parado"],
                    None if r["maior_parado"] <= LIMITES["parado_max_s"] else "ponha respiração da câmera, piscar ou um objeto flutuando"))
    b = r["borda"]
    out.append(item("nada cortado e parado na borda de baixo", "ok" if not b else "aviso", None if not b else b,
                    None if not b else "saída que não saiu em " + ", ".join(f"{t}s ({d}s)" for t, d in b[:4]) + ": leve a peça inteira para fora do quadro"))
    rabo = round(r["duracao"] - (r["batidas"][-1] if r["batidas"] else 0.0), 2)
    r["rabo"] = rabo
    out.append(item("fim sem rabo parado (até %.0f s depois da última batida)" % LIMITES["rabo_s"], "ok" if rabo <= LIMITES["rabo_s"] else "aviso", rabo,
                    None if rabo <= LIMITES["rabo_s"] else "cartão final parado: algo vivo (luz piscando, o relógio andando) e corte o silêncio do fim (1.4)"))
    return out, r


def conferir_luz(video, q=None, fps=30):
    """Quadro 0 aceso e quanto do vídeo fica quase preto (1.4). Cinza de 0 a 255 dos quadros reduzidos, por segundo:
    o 1º segundo precisa de uma área acesa (percentil 95, título pequeno em fundo preto não conta); quase preto = média."""
    q = quadros(video) if q is None else q
    seg = [float(q[i:i + fps].mean()) for i in range(0, len(q), fps)]
    if not seg:
        return []
    q0 = float(np.percentile(q[:fps], 95))
    lit = [float(np.percentile(f, 95)) for f in q[:fps]]
    pretos = next((i for i, v in enumerate(lit) if v >= LIMITES["quadro0_literal"]), len(lit))
    escuros = [i for i, v in enumerate(seg) if v < LIMITES["escuro_luma"]]
    frac = len(escuros) / len(seg)
    out = [item("quadro 0 aceso (1º segundo com 5%% da tela em brilho >= %d)" % LIMITES["luz_quadro0"], "ok" if q0 >= LIMITES["luz_quadro0"] else "falha", round(q0, 1),
                None if q0 >= LIMITES["luz_quadro0"] else "o 1º segundo é a capa: o perigo aceso, nunca tela preta (EP. 2: capa preta, 10 views em 41 min)"),
           item("1º quadro sem preto (nem um quadro; brilho >= %d no percentil 95)" % LIMITES["quadro0_literal"], "ok" if pretos == 0 else "falha",
                round(lit[0], 1) if lit else None, None if pretos == 0 else
                "%d quadro(s) preto(s) antes da cena (%.2f s): corte o começo (ffmpeg -ss %.3f) ou comece já na cena acesa; o feed e a miniatura pegam o quadro 0 (Estrutura v1.0, 6.1)" % (pretos, pretos / fps, pretos / fps)),
           item("pouco escuro no celular (até %d%% dos segundos quase pretos)" % (LIMITES["escuro_max"] * 100), "ok" if frac <= LIMITES["escuro_max"] else "aviso",
                f"{len(escuros)} de {len(seg)} s", None if frac <= LIMITES["escuro_max"] else
                "terror precisa de contraste, não de escuro: deixe um ponto aceso (tela, fresta, luz de emergência); quase pretos em " + ", ".join(f"{s}s" for s in escuros[:8]))]
    return out


def conferir_laco(video, final=None):
    q = quadros(video)
    a = q[0].astype(np.int16); b = q[-1].astype(np.int16)
    sim = 1 - float(np.mean(np.abs(a - b))) / 255 * 4  # 25% de diferença média = 0
    sim = max(0.0, round(sim, 3))
    if final in ("gancho", "cta", "seguir"):
        return [item("laço visual (final declarado: %s, não precisa emendar)" % final, "ok", sim)]
    return [item("laço visual (último quadro parecido com o 1º)", "ok" if sim >= LIMITES["laco_ok"] else "aviso", sim,
                 None if sim >= LIMITES["laco_ok"] else "feche o vídeo no mesmo enquadramento do começo para recomeçar sem emenda")]


# ---------------- som ----------------
def conferir_som(mix, eventos=None, duracao=None):
    from som import medir
    m = medir(mix)
    out = []
    lo, hi = LIMITES["lufs"]
    out.append(item("volume em -14 LUFS", "ok" if m["lufs"] is not None and lo <= m["lufs"] <= hi else "falha", m["lufs"]))
    out.append(item("pico verdadeiro até -1 dBTP", "ok" if m["pico_dbtp"] is not None and m["pico_dbtp"] <= LIMITES["pico_dbtp"] + 0.1 else "falha", m["pico_dbtp"]))
    if eventos and os.path.exists(eventos):
        ev = json.load(open(eventos, encoding="utf-8"))
        ev = ev.get("eventos", ev) if isinstance(ev, dict) else ev
        if duracao is None:
            r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mix], capture_output=True, text=True)
            duracao = float(r.stdout.strip() or 0) or 1
        eps = len(ev) / duracao
        lo, hi = LIMITES["efeitos_por_s"]
        out.append(item("efeitos por segundo (%.1f a %.1f)" % (lo, hi), "ok" if lo <= eps <= hi else "aviso", round(eps, 2),
                        None if lo <= eps <= hi else ("seco: cada entrada e cada corte pedem um som" if eps < lo else "som demais: deixe só os que contam a história")))
    return out


# ---------------- legenda ----------------
def lum(hexa):
    h = hexa.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contraste(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


def cor_da_biblia(biblia, nome):
    if not nome:
        return None
    if nome.startswith("#"):
        return nome
    return (biblia.get("paleta") or {}).get(nome)


def conferir_legenda(episodio):
    ep = json.load(open(episodio, encoding="utf-8"))
    base = os.path.dirname(os.path.abspath(episodio))
    bib = ep.get("biblia")
    biblia = json.load(open(os.path.join(base, bib), encoding="utf-8")) if isinstance(bib, str) else (bib or {})
    lg = biblia.get("legenda") or {}
    largura = ep.get("largura") or 1080
    out = []
    y = lg.get("y", 0.62)
    lo, hi = LIMITES["legenda_y"]
    out.append(item("legenda na área segura do 9:16 (centro entre %.0f%% e %.0f%% da altura)" % (lo * 100, hi * 100), "ok" if lo <= y <= hi else "falha", y,
                    None if lo <= y <= hi else "embaixo a plataforma põe nome, texto e botões"))
    ppv = lg.get("palavrasPorVez", 3)
    out.append(item("até %d palavras por vez" % LIMITES["legenda_palavras"], "ok" if ppv <= LIMITES["legenda_palavras"] else ("aviso" if ppv <= 5 else "falha"), ppv))
    px = lg.get("tamanho", 96) * 1080 / largura
    out.append(item("letra de pelo menos %d px (em 1080)" % LIMITES["legenda_px"], "ok" if px >= LIMITES["legenda_px"] else "falha", round(px)))
    texto = cor_da_biblia(biblia, lg.get("cor", "papel")) or "#FFFFFF"
    cont = cor_da_biblia(biblia, lg.get("contorno", "tinta")) or "#000000"
    dest = cor_da_biblia(biblia, lg.get("destaque"))
    c1 = contraste(texto, cont)
    out.append(item("contraste letra x contorno >= %.1f" % LIMITES["contraste"], "ok" if c1 >= LIMITES["contraste"] else "falha", round(c1, 2)))
    if dest:
        c2 = contraste(dest, cont)
        out.append(item("contraste destaque x contorno >= %.1f" % LIMITES["contraste"], "ok" if c2 >= LIMITES["contraste"] else "aviso", round(c2, 2)))
    if (lg.get("largContorno") or lg.get("contornoLargura") or 18) < 10:
        out.append(item("contorno da legenda grosso (>= 10 px)", "aviso", lg.get("largContorno") or lg.get("contornoLargura")))
    return out


# ---------------- paleta (rota com IA) ----------------
def hex_rgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float64)


def rgb_lab(rgb):
    c = rgb / 255.0
    c = np.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)
    M = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = c @ M.T / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def cores_da_paleta(biblia):
    pal = [hex_rgb(v) for v in (biblia.get("paleta") or {}).values()]
    tinta = hex_rgb((biblia.get("paleta") or {}).get("tinta", "#000000"))
    mist = ((biblia.get("sombra") or {}).get("mistura", 0.22))
    extra = []
    for c in pal:
        extra.append(c * (1 - mist) + tinta * mist)   # sombra chapada (como o motor faz)
        extra.append(c * 0.65 + 255 * 0.35)            # luz
    return np.array(pal + extra)


def conferir_paleta(imagem, biblia_arq):
    from PIL import Image
    biblia = json.load(open(biblia_arq, encoding="utf-8"))
    im = Image.open(imagem).convert("RGB")
    im.thumbnail((270, 480))
    a = np.asarray(im).astype(np.float64)
    g = a.mean(-1)
    borda = np.zeros_like(g, bool)
    gy = np.abs(np.diff(a, axis=0)).max(-1); gx = np.abs(np.diff(a, axis=1)).max(-1)
    borda[:-1] |= gy > 10; borda[1:] |= gy > 10; borda[:, :-1] |= gx > 10; borda[:, 1:] |= gx > 10
    lisos = a[~borda]
    if len(lisos) == 0:
        return [item("imagem com áreas lisas", "falha", dica="a imagem é só borda ou textura")]
    lab = rgb_lab(lisos)
    pl = rgb_lab(cores_da_paleta(biblia))
    de = np.sqrt(((lab[:, None, :] - pl[None, :, :]) ** 2).sum(-1)).min(1)
    dentro = float(np.mean(de < 12))
    # degradê: pixel liso que, 8 px adiante (também liso), difere de 2 a 30 níveis; cor chapada difere 0
    k = 8
    lis = ~borda
    par_y = lis[:-k] & lis[k:]; par_x = lis[:, :-k] & lis[:, k:]
    dy = np.abs(a[:-k] - a[k:]).max(-1); dx = np.abs(a[:, :-k] - a[:, k:]).max(-1)
    suave = (par_y & (dy >= 2) & (dy <= 30)).sum() + (par_x & (dx >= 2) & (dx <= 30)).sum()
    rampa = float(suave) / max(1, int(par_y.sum() + par_x.sum()))
    out = [item("cores dentro da paleta da bíblia (>= %d%% dos pixels lisos)" % int(LIMITES["paleta_ok"] * 100),
                "ok" if dentro >= LIMITES["paleta_ok"] else ("aviso" if dentro >= 0.6 else "falha"), round(dentro, 3),
                None if dentro >= LIMITES["paleta_ok"] else "repinte com a paleta (ou peça cores chapadas no prompt e corrija na edição)"),
           item("sem degradê nem textura (rampa <= 8%)", "ok" if rampa <= 0.08 else "aviso", round(rampa, 3),
                None if rampa <= 0.08 else "a imagem tem degradê ou textura: flat é cor chapada")]
    return out


# ---------------- seguidor (série) ----------------
SEGUIR_PEDIDO = (r"(\bsiga\b|\bseguir\b|\bsegue (a |o )?(página|pagina|perfil|conta|canal|série|serie|gente)\b|\bsegue (aí|ai|pra|para|nós)\b|"
                 r"\bme segue\b|@\w)")
SEGUIR_MOTIVO = (r"\b(pra|para) (ver|saber|descobrir|não perder|nao perder|acompanhar)\b|\bconsequ[êe]ncia|\bo que (acontece|aconteceu|vem)\b|\bresultado\b|\bcontinua\b|"
                 r"\bna parte (dois|três|tres|quatro|\d+),? (eu )?(te |vou te )?(mostro|conto|passo|ensino|explico|mostrar|contar|passar|ensinar|explicar)\b")  # parte 1 do Instagram (8.17)
SEGUIR_PRAZO = (r"\b(amanhã|amanha|hoje|segunda|terça|terca|quarta|quinta|sexta|sábado|sabado|domingo)\b|\bàs \w+|\bas \d|\b\d{1,2} ?h\b|"
                r"\b\d{1,2}:\d{2}\b|\bda (tarde|noite|manhã)\b|\bpróximo epis|\bproximo epis|\bepisódio (dois|três|tres|quatro|cinco|seis|sete|oito|nove|dez|\d+)\b")
SEGUIR_VOTO = r"\b(resultado|vota[çc][ãa]o|voto|sua escolha|sua decis[ãa]o|voc[êe]s? (escolheu|escolheram|decidiu|decidiram|mandou|mandaram|votou|votaram))\b"
VOTO_RECOMPENSA = r"\bvoc[êe]s? (escolheu|escolheram|decidiu|decidiram|mandou|mandaram|votou|votaram|pediu|pediram)\b|\bvoc[êe]s? (que )?(manda|decide)"


def declaracoes(arq):
    """Comentários do roteiro: "# serie: nome · ep 2", "# votacao: sim", "# voto_anterior: fica na cozinha", "# proximo: amanhã 18h",
    "# formato: serie" e "# selo_voto: VOCÊS ESCOLHERAM: ESCADA" (1.4); "# contexto: ..." e "# quebra: ..." (1.7)."""
    d = {}
    for ln in open(arq, encoding="utf-8"):
        m = re.match(r"^#\s*(serie|série|votacao|votação|voto_anterior|proximo|próximo|formato|selo_voto|contexto|quebra)\s*:\s*(.+)$", ln.strip(), re.I)
        if m:
            k = m.group(1).lower().replace("é", "e").replace("ç", "c").replace("ã", "a").replace("ó", "o")
            d[k] = m.group(2).strip()
    return d


def conferir_seguir(arq, formato="explicador"):
    """Episódio de série pede seguidor dentro do vídeo (pedido + motivo + prazo), não só na legenda."""
    dec = declaracoes(arq)
    if "serie" not in dec or formato == "anuncio":
        return []
    textos = [re.sub(r"\[[^\]]*\]", "", f["texto"]).strip() for f in ler_roteiro(arq) if "texto" in f]
    if not textos:
        return []
    fim = " ".join(textos[-3:]).lower()          # o cartão final: até as 3 últimas falas
    meio = " ".join(textos[:-3]).lower()
    out = []
    pedido = re.search(SEGUIR_PEDIDO, fim)
    out.append(item("cartão de seguir: pedido de seguir na narração do fim", "ok" if pedido else "falha", None,
                    None if pedido else "série pede seguidor dentro do vídeo: \"Segue a página pra ver...\" nas últimas falas (texto na tela junto)"))
    motivo = re.search(SEGUIR_MOTIVO, fim)
    out.append(item("cartão de seguir: motivo (o que a pessoa ganha seguindo)", "ok" if motivo else "aviso", None,
                    None if motivo else "dê o motivo: \"pra ver a consequência\", \"pra saber o que acontece\""))
    prazo = re.search(SEGUIR_PRAZO, fim)
    out.append(item("cartão de seguir: prazo (dia e hora do próximo episódio)", "ok" if prazo else "aviso", dec.get("proximo"),
                    None if prazo else "diga quando: \"episódio três amanhã, às seis da tarde\" (só com a data que o Matheus confirmou)"))
    if dec.get("votacao", "").lower() in ("sim", "s", "1", "true"):
        voto = re.search(SEGUIR_VOTO, fim)
        out.append(item("cartão de seguir amarra o seguir ao resultado do voto", "ok" if voto else "aviso", None,
                        None if voto else "\"o resultado dessa votação abre o próximo episódio\": quem votou é o seguidor mais quente"))
    if dec.get("voto_anterior"):
        # 1.4 (Fórmula 3H): o voto se paga MOSTRANDO a escolha acontecendo. "Vocês escolheram..." como 1ª fala é resumo
        # (EP. 2 do Regras das 3h: skip de 23% para 46%); vale o selo na tela (# selo_voto:) ou a frase na 2ª ou 3ª fala.
        primeira = re.search(VOTO_RECOMPENSA, textos[0].lower())
        depois = re.search(VOTO_RECOMPENSA, " ".join(textos[1:3]).lower())
        if dec.get("selo_voto") and not primeira:
            out.append(item("abertura recompensa quem votou (ação + selo na tela)", "ok", dec["selo_voto"][:40]))
        elif primeira:
            out.append(item("abertura recompensa quem votou sem resumo na 1ª fala", "aviso", dec["voto_anterior"][:40],
                            "a 1ª fala é a escolha acontecendo (\"A luz lá de baixo acendeu...\"); \"Vocês escolheram\" vai num selo na tela (# selo_voto:) ou na 2ª fala"))
        else:
            out.append(item("abertura recompensa quem votou no episódio anterior", "ok" if depois else "aviso", dec["voto_anterior"][:40],
                            None if depois else "mostre a escolha acontecendo e ponha o selo \"VOCÊS ESCOLHERAM: ...\" na tela (# selo_voto:), ou diga na 2ª fala"))
    if re.search(SEGUIR_PEDIDO, meio):
        out.append(item("pedido de seguir só no cartão final", "aviso", None, "pedido no meio corta a história: deixe só no fim"))
    return out


# ---------------- episódio de série de terror (Fórmula 3H, desde a 1.4) ----------------
RESUMO = (r"\b(na v[ée]spera|no (epis[óo]dio|ep\.?) (anterior|passado)|no [úu]ltimo epis[óo]dio|da [úu]ltima vez|at[ée] agora|"
          r"parte (dois|tr[êe]s|quatro|\d+)|relembrando|recapitulando|resumindo|antes,? (uma|a) coisa|previously)\b")
PEDIDOS = {"curtir": r"\bcurt(e|a|am|ir)\b", "comentar": r"\bcoment(a|e|em|ar)\b", "compartilhar": r"\bcompartilh(a|e|em|ar)\b",
           "salvar": r"\bsalv(a|e|em|ar)\b(?! (ele|ela|o|a|os|as|seu|sua|vocês?)\b)", "seguir": r"\b(me )?segue (a|o|essa|esse|nossa|nosso|a gente)?\s*(p[áa]gina|perfil|canal)\b|\bsegue pra\b|\bme segue\b",
           "inscrever": r"\binscrev(e|a|er)\b", "mandar": r"\bmand(a|e) (pra|para) (algu[ée]m|quem|um amigo|uma amiga)"}
ENDERECO = r"\b(condom[ií]nio|bloco [a-z0-9]\b|apartamento \d|apto\.? ?\d|rua [a-zà-ÿ]+ \d|n[úu]mero \d{2,})"


def tempos_das_falas(arq, falas_json=None, marca="virada"):
    """Início estimado de cada linha do roteiro (falas, pausas e marcas "# virada", ou "# quebra" com marca="quebra").
    Com falas.json, o tempo da voz."""
    linhas = []
    for ln in open(arq, encoding="utf-8"):
        ln = ln.strip()
        if re.match(r"^#\s*" + marca + r"\b", ln, re.I):
            linhas.append(("virada", None))
        elif ln and not ln.startswith("#"):
            linhas.append(("linha", ln))
    falas = ler_roteiro(arq)
    reais = None
    if falas_json and os.path.exists(falas_json):
        fj = json.load(open(falas_json, encoding="utf-8"))
        reais = [f["t"] for f in fj.get("falas", [])]
        total = fj.get("duracao") or (fj["falas"][-1]["fim"] if fj.get("falas") else 0)
    t, k, nf, marcas, inicios = 0.0, 0, 0, [], []
    for tipo, _ in linhas:
        if tipo == "virada":
            marcas.append(len(inicios))
            continue
        f = falas[k]; k += 1
        if "pausa" in f:
            inicios.append(("pausa", t)); t += f["pausa"]
            continue
        ini = reais[nf] if reais and nf < len(reais) else t
        inicios.append(("fala", ini)); nf += 1
        txt = re.sub(r"\[[^\]]*\]", "", f["texto"])
        t = ini + sum(silabas(p) for p in palavras(txt)) / LIMITES["silabas_por_s"] + 0.25
    if not reais:
        total = t
    return inicios, marcas, total


def fala_da_quebra(arq):
    """Texto da fala marcada com "# quebra:" (a 1ª fala depois da marca) e o da fala de antes (None se a quebra é a 1ª)."""
    pos, n = None, 0
    for ln in open(arq, encoding="utf-8"):
        ln = ln.strip()
        if pos is None and re.match(r"^#\s*quebra\b", ln, re.I):
            pos = n
        elif ln and not ln.startswith("#"):
            n += 1
    if pos is None:
        return None, None
    falas = ler_roteiro(arq)
    limpa = lambda f: re.sub(r"\[[^\]]*\]", "", f["texto"]).strip()
    depois = next((limpa(f) for f in falas[pos:] if "texto" in f), None)
    antes = next((limpa(f) for f in reversed(falas[:pos]) if "texto" in f), None)
    return depois, antes


def dobradica(fala, antes=None):
    """A palavra que liga o normal à quebra (HERGÉ 8.22, 1.8): "mas", "entretanto"/"só que", formal, "e" ou nenhuma."""
    t = fala.lower().strip()
    corpo = re.sub(r"^e se\b", "", t)           # a moldura "E se..." não é a dobradiça
    if re.search(r"\bmas\b", corpo):
        return "mas", "mas"
    m = re.search(DOBRA_VALE, corpo)
    if m:
        return "vale", m.group(1)
    m = re.search(DOBRA_FORMAL, corpo)
    if m:
        return "formal", m.group(1)
    if (antes and not t.startswith("e se") and re.match(r"^e\b", t)) or re.search(DOBRA_E, corpo):
        return "e", "e"
    return None, None


def conferir_contexto(arq, falas_json=None):
    """Gancho com contexto (HERGÉ 8.22, 1.7). Regra do Matheus de 17/12/2026: "Todo gancho precisa de um contexto que
    faça sentido (...) que já está implementado na sociedade (...) ou você cria rapidamente o contexto antes de puxar o
    gancho (...) se você colocar do nada aí, ninguém vai entender." O normal que quem vê reconhece + o que foge dele."""
    dec = declaracoes(arq)
    ctx, qb = dec.get("contexto"), dec.get("quebra")
    nome = "gancho com contexto (# contexto: o normal que quem vê entende · # quebra: o que foge dele)"
    if not (ctx and qb):
        falta = " e ".join(k for k, v in (("# contexto:", ctx), ("# quebra:", qb)) if not v)
        return [item(nome, "aviso", "falta " + falta,
                     "escreva no topo \"# contexto: sociedade: ...\" (o que todo mundo já entende), \"criado: ...\" (o mundo novo, numa fala curta "
                     "antes do gancho) ou \"tela: ...\" (o normal na imagem), e \"# quebra: ...\" na linha antes da fala em que o padrão se quebra; "
                     "gancho do nada, ninguém entende (Matheus, 17/12/2026)")]
    tipo = ctx.split(":")[0].strip().lower()
    tipo = {"sociedade": "sociedade", "criado": "criado", "criada": "criado", "tela": "tela"}.get(tipo, "sociedade")
    out = [item(nome, "ok", f"{tipo}: {ctx.split(':', 1)[-1].strip()[:30]} → {qb[:30]}")]
    inicios, marcas, total = tempos_das_falas(arq, falas_json, marca="quebra")
    falas_antes = sum(1 for k, (t, _) in enumerate(inicios) if marcas and k < marcas[0] and t == "fala")
    tq = 0.0 if not marcas else (inicios[marcas[0]][1] if marcas[0] < len(inicios) else total)
    lim = LIMITES["quebra_ate_s"]
    out.append(item("quebra do padrão até %d s (contexto rápido)" % lim, "ok" if tq <= lim else "aviso", round(tq, 1),
                    None if tq <= lim else "o contexto ficou comprido: diga o mundo em uma fala curta (ou mostre na tela) e quebre o padrão logo depois"))
    if tipo == "criado":
        out.append(item("contexto criado vem antes da quebra (uma fala curta)", "ok" if falas_antes >= 1 else "aviso", falas_antes,
                        None if falas_antes >= 1 else "contexto que ninguém conhece precisa ser dito antes da quebra: uma fala curta "
                        "(\"Faz seis anos que a Bia sumiu.\"), ou mostre na tela e declare \"# contexto: tela: ...\""))
    # 1.8: a dobradiça entre o normal e a quebra é o "mas" (Matheus, 18/12/2026: "o mas é a quebra de paradigma")
    fq, fa = fala_da_quebra(arq)
    if fq:
        tipo_d, palavra = dobradica(fq, fa)
        nome = "a quebra vira com \"mas\" (o normal, MAS o que ele não deixa)"
        if tipo_d == "mas":
            out.append(item(nome, "ok", "mas"))
        elif tipo_d == "vale":
            out.append(item(nome, "ok", palavra, "vale; o \"mas\" é o da nossa fala, use quando couber"))
        elif tipo_d == "formal":
            out.append(item(nome, "aviso", palavra, "formal demais para a narração: troque por \"mas\" (ou \"entretanto\")"))
        elif tipo_d == "e":
            out.append(item(nome, "aviso", "e", "o \"e\" soma, não vira: diga o normal e ligue a quebra com \"mas\" "
                            "(\"E se sua mãe estivesse no avião, a dez mil quilômetros, mas te ligasse da garagem?\"; \"Mas hoje, ela piscou pra você.\")"))
        elif fa and tipo != "tela":
            out.append(item(nome, "aviso", "sem conectivo", "o contexto foi dito numa fala antes: abra a quebra com \"Mas\" (\"Mas hoje, ela piscou pra você.\")"))
        else:
            out.append(item(nome, "ok", "contexto implícito" if tipo != "tela" else "contexto na tela"))
    return out


def conferir_serie(arq, falas_json=None):
    """Abertura sem resumo nem endereço e a virada no ponto de fuga (HERGÉ 8.18)."""
    textos = [re.sub(r"\[[^\]]*\]", "", f["texto"]).strip() for f in ler_roteiro(arq) if "texto" in f]
    if not textos:
        return []
    out = []
    r1 = re.search(RESUMO, textos[0].lower())
    r2 = re.search(RESUMO, " ".join(textos[1:3]).lower())
    out.append(item("abertura sem resumo (1ª fala é ação, não \"na véspera\", \"parte dois\", \"no episódio anterior\")",
                    "falha" if r1 else ("aviso" if r2 else "ok"), (r1 or r2).group(0) if (r1 or r2) else None,
                    None if not (r1 or r2) else "99,8% de quem vê nunca viu a série: abra com o perigo acontecendo; o resumo vira a REGRA Nº em cartão"))
    n0 = max(3, int(len(textos) * 0.2))
    end = re.search(ENDERECO, " ".join(textos[:n0]).lower())
    out.append(item("sem endereço ou nome de prédio na abertura", "aviso" if end else "ok", end.group(0) if end else None,
                    None if not end else "endereço não é pergunta: no EP. 2 a média saiu exatamente nele (18 s)"))
    inicios, marcas, total = tempos_das_falas(arq, falas_json)
    if not marcas:
        out.append(item("virada marcada (# virada: ... na linha antes da fala)", "aviso", None,
                        "marque onde a 1ª pergunta se responde e abre uma maior; ela tem que cair entre 35% e 60%"))
    else:
        i = marcas[0]
        tv = inicios[i][1] if i < len(inicios) else total
        pct = tv / max(0.1, total)
        lo, hi = LIMITES["virada_pct"]
        out.append(item("virada no ponto de fuga (%d%% a %d%% do tempo)" % (lo * 100, hi * 100), "ok" if lo <= pct <= hi else "aviso",
                        f"{round(tv, 1)} s de {round(total, 1)} s ({round(pct * 100)}%)",
                        None if lo <= pct <= hi else ("cedo demais: falta escada de tensão antes" if pct < lo else "tarde demais: quem ia sair já saiu (EP. 2: porteiro a 62-80%)")))
    fim = " ".join(textos[-4:]).lower()
    ped = sorted({k for k, p in PEDIDOS.items() if re.search(p, fim)})
    out.append(item("um pedido falado no fim, não uma lista (até %d tipos)" % LIMITES["pedidos_max"], "ok" if len(ped) <= LIMITES["pedidos_max"] else "aviso",
                    ", ".join(ped) or None, None if len(ped) <= LIMITES["pedidos_max"] else
                    "\"curte, comenta, compartilha e segue\" não dá motivo para nenhum: uma pergunta falada na cena e o seguir com motivo e data na tela (Estrutura v1.0, 14.1)"))
    return out


# ---------------- tudo ----------------
def resumo(itens):
    f = sum(1 for i in itens if i["estado"] == "falha"); a = sum(1 for i in itens if i["estado"] == "aviso")
    return {"falhas": f, "avisos": a, "ok": sum(1 for i in itens if i["estado"] == "ok")}


def tudo(pasta, formato=None):
    P = lambda n: os.path.join(pasta, n)
    rel = {"versao": VERSAO, "pasta": os.path.abspath(pasta), "partes": {}}
    if os.path.exists(P("roteiro.txt")):
        formato = formato_do(P("roteiro.txt"), formato)
        rel["partes"]["roteiro"] = conferir_roteiro(P("roteiro.txt"), P("falas.json"), formato)
        sg = conferir_seguir(P("roteiro.txt"), formato)
        if sg:
            rel["partes"]["seguir"] = sg
        if formato == "serie":
            rel["partes"]["serie"] = conferir_serie(P("roteiro.txt"), P("falas.json"))
    ep = next((P(n) for n in ("episodio.json", "ep.json") if os.path.exists(P(n))), None)
    if ep:
        rel["partes"]["legenda"] = conferir_legenda(ep)
    video = next((P(n) for n in sorted(os.listdir(pasta)) if n.endswith(".mp4")), None)
    if video:
        q = quadros(video)
        itens, medidas = conferir_ritmo(video, q)
        rel["partes"]["ritmo"] = itens; rel["ritmo"] = medidas
        rel["partes"]["luz"] = conferir_luz(video, q)
        fd = final_declarado(P("roteiro.txt")) if os.path.exists(P("roteiro.txt")) else None
        rel["partes"]["laco"] = conferir_laco(video, fd)
    if os.path.exists(P("mix.wav")):
        rel["partes"]["som"] = conferir_som(P("mix.wav"), P("eventos.json") if os.path.exists(P("eventos.json")) else None)
    todos = [i for v in rel["partes"].values() for i in v]
    rel["resumo"] = resumo(todos)
    json.dump(rel, open(P("conferencia.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    md = [f"# Conferência · {os.path.basename(os.path.abspath(pasta))}", "", f"{VERSAO}. Falhas: {rel['resumo']['falhas']} · avisos: {rel['resumo']['avisos']} · ok: {rel['resumo']['ok']}.", ""]
    for parte, itens in rel["partes"].items():
        md.append(f"## {parte}")
        for i in itens:
            v = "" if i.get("valor") is None else f" ({i['valor']})"
            d = f" · {i['dica']}" if i.get("dica") else ""
            md.append(f"- **{i['estado']}** {i['item']}{v}{d}")
        md.append("")
    open(P("conferencia.md"), "w", encoding="utf-8").write("\n".join(md))
    return rel


def imprimir(itens):
    for i in itens:
        v = "" if i.get("valor") is None else f"  [{i['valor']}]"
        d = f"\n       → {i['dica']}" if i.get("dica") else ""
        print(f"{i['estado']:<6} {i['item']}{v}{d}")
    r = resumo(itens)
    print(f"{r['falhas']} falha(s), {r['avisos']} aviso(s)")


# ---------------- teste ----------------
def testar():
    falhas = 0

    def ok(nome, cond):
        nonlocal falhas
        print(("ok   " if cond else "FALHA ") + nome)
        falhas += 0 if cond else 1

    with tempfile.TemporaryDirectory() as d:
        bom = os.path.join(d, "bom.txt")
        open(bom, "w", encoding="utf-8").write("Se você engolir um chiclete, ele fica sete anos aí dentro?\nTodo mundo já ouviu isso.\nMas o seu estômago não desiste fácil.\n"
                                               "Ele aperta, mistura e empurra.\nO chiclete não vira comida, então segue a viagem.\nEm dois dias, ele sai.\nAgora pensa de novo no chiclete.\n")
        ruim = os.path.join(d, "ruim.txt")
        open(ruim, "w", encoding="utf-8").write("Olá pessoal, neste vídeo nós vamos falar sobre um assunto muito interessante que é o chiclete e o que acontece com ele.\n"
                                                "E depois ele vai para o estômago e depois ele vai para o intestino e depois sai e então pronto e essa é a história completa do chiclete no corpo humano.\n")
        rb = {i["item"]: i["estado"] for i in conferir_roteiro(bom)}
        rr = {i["item"]: i["estado"] for i in conferir_roteiro(ruim)}
        ok("roteiro bom: nenhuma falha", "falha" not in rb.values())
        ok("roteiro bom: gancho, você e laço ok", rb.get("gancho curto (1ª fala até 12 palavras)") == "ok" and rb.get("laço: a última fala puxa a primeira") == "ok"
           and any(k.startswith("\"você\"") and v == "ok" for k, v in rb.items()))
        ok("roteiro ruim: cumprimento reprovado", rr.get("abertura sem cumprimento nem \"neste vídeo\"") == "falha")
        ok("roteiro ruim: frase comprida reprovada", rr.get("frases até 14 palavras") == "falha")
        ok("roteiro ruim: \"e depois\" avisado", rr.get("causa e virada (\"mas/então\" mais que \"e depois\")") == "aviso")
        ok("anúncio acima de 15 s reprovado", any(i["estado"] == "falha" for i in conferir_roteiro(ruim, formato="anuncio") if i["item"].startswith("duração")))
        # seguidor (série)
        ok("roteiro solto (sem # serie) não passa pelo cartão de seguir", conferir_seguir(bom) == [])
        ser_bom = os.path.join(d, "serie_bom.txt")
        open(ser_bom, "w", encoding="utf-8").write("# serie: regras da madrugada · ep 2\n# votacao: sim\n# voto_anterior: fica na cozinha\n# proximo: amanhã 18h\n"
                                                   "A luz da cozinha apagou de uma vez.\nVocês escolheram a opção dois. Ficar na cozinha.\nEle te chamou pelo nome.\n"
                                                   "Um: elevador. Dois: escada. Comenta.\nO resultado dessa votação abre o próximo episódio.\n"
                                                   "Segue a página pra ver a consequência. Episódio três, amanhã, às seis da tarde.\n")
        ser_ruim = os.path.join(d, "serie_ruim.txt")
        open(ser_ruim, "w", encoding="utf-8").write("# serie: regras da madrugada · ep 2\n# votacao: sim\n# voto_anterior: fica na cozinha\n"
                                                    "A cozinha estava escura.\nA luz apagou.\nEle te chamou pelo nome.\nUm: elevador. Dois: escada. Comenta aí.\n")
        sb = {i["item"]: i["estado"] for i in conferir_seguir(ser_bom)}
        sr = {i["item"]: i["estado"] for i in conferir_seguir(ser_ruim)}
        ok("série com cartão completo: tudo ok", sb and all(v == "ok" for v in sb.values()))
        ok("série sem pedido de seguir: falha", sr.get("cartão de seguir: pedido de seguir na narração do fim") == "falha")
        ok("série sem motivo, prazo, voto e recompensa: avisos", [sr.get(k) for k in ("cartão de seguir: motivo (o que a pessoa ganha seguindo)", "cartão de seguir: prazo (dia e hora do próximo episódio)",
           "cartão de seguir amarra o seguir ao resultado do voto", "abertura recompensa quem votou no episódio anterior")] == ["aviso"] * 4)
        ok("\"segue a viagem\" no meio não conta como pedido de seguir", not re.search(SEGUIR_PEDIDO, "o chiclete segue a viagem"))
        ok("parte 1 do Instagram: \"me segue: na parte dois, eu te mostro\" é pedido com motivo",
           bool(re.search(SEGUIR_PEDIDO, "me segue: na parte dois, eu te mostro qual comprar")) and bool(re.search(SEGUIR_MOTIVO, "me segue: na parte dois, eu te mostro qual comprar")))
        # episódio de série de terror (Fórmula 3H, 1.4)
        def rot(nome, txt):
            arq = os.path.join(d, nome); open(arq, "w", encoding="utf-8").write(txt); return arq
        cab = "# serie: regras das 3h · ep 3\n# formato: serie\n# votacao: sim\n# voto_anterior: escada\n"
        recap1 = rot("recap1.txt", cab + "Vocês escolheram a escada.\nA luz apagou.\nEle te chamou.\n")
        ok("\"Vocês escolheram\" como 1ª fala é aviso (o voto se paga com ação)",
           any(i["estado"] == "aviso" and "sem resumo na 1ª fala" in i["item"] for i in conferir_seguir(recap1)))
        selo = rot("selo.txt", cab + "# selo_voto: VOCÊS ESCOLHERAM: ESCADA\nA luz lá de baixo acendeu. Mas você nem pisou na escada.\nA luz apagou.\n")
        ok("ação na 1ª fala + selo na tela recompensa quem votou",
           any(i["estado"] == "ok" and "ação + selo" in i["item"] for i in conferir_seguir(selo)))
        ep2 = rot("ep2.txt", cab + "Na véspera de Natal, uma coisa copiou o seu irmão.\nAgora ela te chama no escuro.\n"
                  "Condomínio Villaggio, Bloco B, nono andar, apartamento 904.\nA luz apaga.\nEle te chama.\n")
        se = conferir_serie(ep2)
        est = lambda comeco: next((i["estado"] for i in se if i["item"].startswith(comeco)), None)
        ok("abertura com resumo (\"na véspera\") é falha", est("abertura sem resumo") == "falha")
        ok("endereço na abertura é aviso", est("sem endereço") == "aviso")
        ok("série sem # virada é aviso", est("virada marcada") == "aviso")
        deg = "Você desce mais um degrau no escuro.\n"
        meio = rot("meio.txt", cab + deg * 4 + "# virada: o celular toca\n" + deg * 6)
        tarde = rot("tarde.txt", cab + deg * 9 + "# virada: tarde demais\n" + deg)
        vm = [i for i in conferir_serie(meio) if i["item"].startswith("virada no ponto")]
        vt = [i for i in conferir_serie(tarde) if i["item"].startswith("virada no ponto")]
        ok("virada a 40% passa", vm and vm[0]["estado"] == "ok")
        ok("virada a 90% é aviso (quem ia sair já saiu)", vt and vt[0]["estado"] == "aviso")
        # promessa vazia e lista de pedidos (1.5)
        vaz = rot("vazia.txt", "Você não vai acreditar no que tem na escada.\nA luz acende.\nMas ninguém subiu.\n")
        ok("promessa vazia na abertura é falha", any(i["estado"] == "falha" and i["item"].startswith("abertura sem promessa vazia") for i in conferir_roteiro(vaz)))
        ok("abertura que mostra: sem promessa vazia", any(i["estado"] == "ok" and i["item"].startswith("abertura sem promessa vazia") for i in conferir_roteiro(bom)))
        lista = rot("lista.txt", cab + deg * 4 + "# virada: o celular toca\n" + deg * 5 + "Curte, comenta, compartilha e segue a página pra ver o episódio quatro.\n")
        umped = rot("umped.txt", cab + deg * 4 + "# virada: o celular toca\n" + deg * 5 + "Você decide por ele: um ou dois.\nSegue a página pra ver o que o Dedé faz.\n")
        pl = [i for i in conferir_serie(lista) if i["item"].startswith("um pedido falado")]
        pu = [i for i in conferir_serie(umped) if i["item"].startswith("um pedido falado")]
        ok("\"curte, comenta, compartilha e segue\" no fim é aviso", pl and pl[0]["estado"] == "aviso")
        ok("pergunta na cena + seguir com motivo: um pedido só", pu and pu[0]["estado"] == "ok")
        ok("\"salva ele\" na história não conta como pedido de salvar", not re.search(PEDIDOS["salvar"], "você salva ele ou a mãe?"))
        ok("\"# formato: serie\" no roteiro vale sem --formato", formato_do(meio) == "serie" and formato_do(bom) == "explicador"
           and any(i["item"].startswith("duração do formato serie") for i in conferir_roteiro(meio)))
        # gancho com contexto (1.7, HERGÉ 8.22)
        cx = lambda arq, comeco: next((i["estado"] for i in conferir_contexto(arq) if i["item"].startswith(comeco)), None)
        ok("roteiro sem # contexto e # quebra: aviso", cx(bom, "gancho com contexto") == "aviso")
        soc = rot("soc.txt", "# contexto: sociedade: a luz do corredor só acende quando alguém passa\n# quebra: acendeu sem ninguém passar\n"
                  "A luz lá de baixo acendeu. Mas você nem pisou na escada.\nA luz apagou.\n")
        ok("contexto da sociedade com a quebra na 1ª fala: ok", cx(soc, "gancho com contexto") == "ok" and cx(soc, "quebra do padrão") == "ok")
        cr0 = rot("cr0.txt", "# contexto: criado: a Bia sumiu na noite da foto\n# quebra: a Bia pisca na foto\nEla piscou.\nNa foto.\n")
        ok("contexto criado sem fala antes da quebra: aviso", cx(cr0, "contexto criado vem antes") == "aviso")
        cr1 = rot("cr1.txt", "# contexto: criado: a Bia sumiu na noite da foto\nFaz seis anos que a Bia sumiu. Essa é a última foto dela.\n"
                  "# quebra: a Bia pisca na foto\nE hoje, ela piscou pra você.\n")
        ok("contexto criado numa fala curta antes da quebra: ok", cx(cr1, "contexto criado vem antes") == "ok" and cx(cr1, "quebra do padrão") == "ok")
        crl = rot("crl.txt", "# contexto: criado: a Bia sumiu na noite da foto\n" + "Faz seis anos que a Bia sumiu naquela noite de inverno.\n" * 4
                  + "# quebra: a Bia pisca na foto\nE hoje, ela piscou pra você.\n")
        ok("contexto comprido (quebra depois de 6 s): aviso", cx(crl, "quebra do padrão") == "aviso")
        # a quebra vira com "mas" (1.8, HERGÉ 8.22, regra do Matheus de 18/12/2026)
        dq = lambda arq: next((i for i in conferir_contexto(arq) if i["item"].startswith("a quebra vira")), {})
        def gancho(nome, falas, tipo="sociedade: a mãe viajou de avião"):
            return rot(nome, "# contexto: " + tipo + "\n" + falas)
        e4 = gancho("e4.txt", "# quebra: a ligação vem da garagem\nE se sua mãe ligasse de um avião... e estivesse na garagem?\nVocê tá na escada.\n")
        ok("gancho do EP. 4 (\"...e estivesse na garagem\"): aviso do \"e\"", dq(e4).get("estado") == "aviso" and dq(e4).get("valor") == "e")
        m4 = gancho("m4.txt", "# quebra: a ligação vem da garagem\nE se sua mãe estivesse no avião, a dez mil quilômetros, mas te ligasse da garagem?\nVocê tá na escada.\n")
        ok("gancho corrigido pelo Matheus (\"...mas te ligasse da garagem\"): ok", dq(m4).get("estado") == "ok" and dq(m4).get("valor") == "mas")
        base = "# contexto: criado: a Bia sumiu na noite da foto\nFaz seis anos que a Bia sumiu. Essa é a última foto dela.\n# quebra: a Bia pisca\n"
        ok("contexto numa fala + \"E hoje, ela piscou\": aviso do \"e\"", dq(cr1).get("valor") == "e" and dq(cr1).get("estado") == "aviso")
        ok("contexto numa fala + \"Mas hoje, ela piscou\": ok", dq(rot("mh.txt", base + "Mas hoje, ela piscou pra você.\n")).get("estado") == "ok")
        en = dq(rot("en.txt", base + "Entretanto, hoje ela piscou pra você.\n"))
        ok("\"entretanto\" passa lembrando o \"mas\"", en.get("estado") == "ok" and en.get("valor") == "entretanto" and "mas" in en.get("dica", ""))
        ok("\"porém\" e \"todavia\" na quebra: aviso (formal)", all(dq(rot("f%d.txt" % k, base + w + " hoje, ela piscou pra você.\n")).get("estado") == "aviso"
                                                                for k, w in enumerate(("Porém", "Todavia"))))
        ok("contexto numa fala + quebra sem conectivo: aviso", dq(rot("sc.txt", base + "Hoje, ela piscou pra você.\n")).get("valor") == "sem conectivo")
        es = gancho("es.txt", "# quebra: a foto pisca\nE se a foto da sua irmã, sumida há seis anos, piscasse pra você?\nÉ a foto da Bia.\n", "criado: a Bia sumiu")
        ok("\"E se a foto da sua irmã, sumida há seis anos, piscasse pra você?\" (molde dele): ok", dq(es).get("estado") == "ok")
        ok("contexto na tela sem conectivo: ok", dq(gancho("tl.txt", "Repara nos óculos da vó.\n# quebra: três cabeças\nQuantas cabeças você conta?\n", "tela: a chamada com a vó")).get("estado") == "ok")
        lg = lambda arq: next((i for i in conferir_roteiro(arq) if i["item"].startswith("virada na língua")), {})
        ok("\"mais\" no lugar de \"mas\" (\", mais te ligou\"): aviso", lg(rot("ms.txt", "Ela tava no avião, mais te ligou da garagem.\n")).get("estado") == "aviso")
        ok("\"quanto mais você corre, mais você cansa\" não é erro", lg(rot("qm.txt", "Quanto mais você corre, mais você cansa.\n")).get("estado") == "ok")
        ok("\"porém\" no meio da narração: aviso", lg(rot("pm.txt", "A porta tava trancada. Porém, alguém entrou.\n")).get("estado") == "aviso")
        # palavras que derrubam o alcance (1.9, HERGÉ 8.24, regra do Matheus de 18/12/2026)
        al = lambda arq: next((i for i in conferir_roteiro(arq) if i["item"].startswith("sem palavra que derruba")), {})
        ok("\"alguém morreu essa noite\": falha", al(rot("al1.txt", "Alguém morreu essa noite... e outra coisa voltou no lugar.\n")).get("estado") == "falha")
        ok("\"alguém foi levado essa noite\": ok", al(rot("al2.txt", "Alguém foi levado essa noite... e outra coisa voltou no lugar.\n")).get("estado") == "ok")
        ok("\"ele se matou\" e \"suicídio\": falha", all(al(rot("al%d.txt" % k, f)).get("estado") == "falha"
                                                        for k, f in ((3, "Dizem que ele se matou ali.\n"), (4, "Foi suicídio, disse o jornal.\n"))))
        ok("\"o corpo tava morto\" e \"a morte\": falha", al(rot("al5.txt", "A morte chegou cedo. Ele tava morto.\n")).get("valor") == "morte, morto")
        ok("\"morro\", \"mata\" e \"matar a saudade\" passam", al(rot("al6.txt", "Subiu o morro, entrou na mata pra matar a saudade.\n")).get("estado") == "ok")
        # vídeos sintéticos: um parado e um com batidas a cada 1,5 s
        def video(nome, fn, dur=6):
            arq = os.path.join(d, nome)
            p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", "96x170", "-r", "30", "-i", "-", "-pix_fmt", "yuv420p", "-c:v", "libx264", "-crf", "10", arq], stdin=subprocess.PIPE)
            for i in range(int(dur * 30)):
                p.stdin.write(fn(i).tobytes())
            p.stdin.close(); p.wait()
            return arq

        def parado(i):
            return np.full((170, 96), 200, np.uint8)

        def vivo(i):
            f = np.full((170, 96), 200, np.uint8)
            k = (i // 45) % 4
            f[20 + k * 30: 50 + k * 30, 20:76] = 40           # bloco que troca de lugar a cada 1,5 s
            f[150:160, (i * 2) % 86:(i * 2) % 86 + 10] = 90    # coisa andando (nunca parado)
            return f
        vp, vv = video("parado.mp4", parado), video("vivo.mp4", vivo)
        ip = {i["item"]: i["estado"] for i in conferir_ritmo(vp)[0]}
        iv, mv = conferir_ritmo(vv)
        iv = {i["item"]: i["estado"] for i in iv}
        ok("vídeo parado: sem movimento no começo é falha", ip.get("movimento antes de 0.5 s") == "falha")
        ok("vídeo parado: tela parada é falha", ip.get("tela nunca parada mais de 1.0 s") == "falha")
        ok("vídeo vivo: batidas achadas a cada ~1,5 s", 3 <= len(mv["batidas"]) <= 4 and abs(mv["vao_mediano"] - 1.5) < 0.2)
        ok("vídeo vivo: ritmo sem falha", "falha" not in iv.values())
        ok("laço: vídeo parado volta igual", conferir_laco(vp)[0]["estado"] == "ok")
        # luz e rabo parado (1.4)
        vesc = video("escuro.mp4", lambda i: np.full((170, 96), 10, np.uint8))
        le = {i["item"][:12]: i["estado"] for i in conferir_luz(vesc)}
        lv = {i["item"][:12]: i["estado"] for i in conferir_luz(vv)}
        ok("vídeo preto: quadro 0 escuro é falha e escuro demais é aviso", le.get("quadro 0 ace") == "falha" and le.get("pouco escuro") == "aviso")
        ok("vídeo aceso: luz ok", lv.get("quadro 0 ace") == "ok" and lv.get("pouco escuro") == "ok")
        # 1º quadro literal (1.5): 2 quadros pretos e depois a cena acesa (o 1º segundo passa, o quadro 0 não)
        vpq = video("preto_no_comeco.mp4", lambda i: np.zeros((170, 96), np.uint8) if i < 2 else vivo(i))
        lp = {i["item"][:12]: i["estado"] for i in conferir_luz(vpq)}
        ok("2 quadros pretos no começo: 1º segundo passa, 1º quadro é falha", lp.get("quadro 0 ace") == "ok" and any(i["item"].startswith("1º quadro sem preto") and i["estado"] == "falha" for i in conferir_luz(vpq)))
        ok("vídeo aceso desde o 1º quadro: 1º quadro ok", any(i["item"].startswith("1º quadro sem preto") and i["estado"] == "ok" for i in conferir_luz(vv)))
        vr = video("rabo.mp4", lambda i: vivo(i) if i < 120 else vivo(119), dur=8)
        ok("4 s parados no fim é aviso (cartão morto)", any(i["item"].startswith("fim sem rabo") and i["estado"] == "aviso" for i in conferir_ritmo(vr)[0]))
        ok("vídeo vivo até o fim: sem rabo", any(i["item"].startswith("fim sem rabo") and i["estado"] == "ok" for i in conferir_ritmo(vv)[0]))

        def toco(i):  # punho que desce e estaciona cortado na borda de baixo
            f = vivo(i)
            f[150:160] = 200
            y = min(165, 120 + i)
            f[y:min(170, y + 20), 40:56] = 60
            return f
        vt = video("toco.mp4", toco)
        it = {i["item"]: i["estado"] for i in conferir_ritmo(vt)[0]}
        ok("peça parada cortada na borda de baixo avisada", it.get("nada cortado e parado na borda de baixo") == "aviso")
        ok("vídeo vivo: borda limpa", iv.get("nada cortado e parado na borda de baixo") == "ok")
        # legenda
        bib = {"paleta": {"tinta": "#23233A", "papel": "#FFFFFF", "apoio1": "#FFC43D", "fundo": "#FFE9C9"}, "legenda": {"y": 0.6, "palavrasPorVez": 3, "tamanho": 96, "cor": "papel", "contorno": "tinta", "destaque": "apoio1"}}
        json.dump(bib, open(os.path.join(d, "b.json"), "w"))
        json.dump({"biblia": "b.json"}, open(os.path.join(d, "ep.json"), "w"))
        ok("legenda da bíblia de teste passa", all(i["estado"] == "ok" for i in conferir_legenda(os.path.join(d, "ep.json"))))
        bib["legenda"]["y"] = 0.85; json.dump(bib, open(os.path.join(d, "b.json"), "w"))
        ok("legenda embaixo (85%) reprovada", any(i["estado"] == "falha" for i in conferir_legenda(os.path.join(d, "ep.json"))))
        # paleta
        from PIL import Image
        a = np.zeros((480, 270, 3), np.uint8); a[:] = (255, 233, 201); a[100:300, 60:200] = (35, 35, 58)
        Image.fromarray(a).save(os.path.join(d, "flat.png"))
        y = np.linspace(0, 255, 480)[:, None, None]
        Image.fromarray(np.broadcast_to(np.concatenate([y, y * 0.5 + 60, 255 - y], -1), (480, 270, 3)).astype(np.uint8)).save(os.path.join(d, "degrade.png"))
        pf = {i["item"][:5]: i["estado"] for i in conferir_paleta(os.path.join(d, "flat.png"), os.path.join(d, "b.json"))}
        pd = {i["item"][:5]: i["estado"] for i in conferir_paleta(os.path.join(d, "degrade.png"), os.path.join(d, "b.json"))}
        ok("imagem chapada na paleta passa", pf.get("cores") == "ok" and pf.get("sem d") == "ok")
        ok("degradê fora da paleta reprovado", pd.get("cores") == "falha" and pd.get("sem d") == "aviso")
    print(f"{VERSAO}: {falhas} falha(s)")
    return falhas


def main():
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--ajuda"):
        print(__doc__); return
    if a[0] == "--testar":
        sys.exit(1 if testar() else 0)
    opc = {}; pos = []
    i = 0
    while i < len(a):
        if a[i].startswith("--"):
            opc[a[i][2:]] = a[i + 1] if i + 1 < len(a) else ""; i += 2
        else:
            pos.append(a[i]); i += 1
    cmd = pos[0]
    if cmd == "roteiro":
        fmt = formato_do(pos[1], opc.get("formato"))
        imprimir(conferir_roteiro(pos[1], opc.get("falas"), fmt) + conferir_seguir(pos[1], fmt)
                 + (conferir_serie(pos[1], opc.get("falas")) if fmt == "serie" else []))
    elif cmd == "ritmo":
        itens, m = conferir_ritmo(pos[1]); imprimir(itens); print(json.dumps(m, ensure_ascii=False))
    elif cmd == "som":
        imprimir(conferir_som(pos[1], opc.get("eventos")))
    elif cmd == "legenda":
        imprimir(conferir_legenda(pos[1]))
    elif cmd == "paleta":
        imprimir(conferir_paleta(pos[1], pos[2]))
    elif cmd == "laco":
        imprimir(conferir_laco(pos[1]))
    elif cmd == "luz":
        imprimir(conferir_luz(pos[1]))
    elif cmd == "tudo":
        r = tudo(pos[1], opc.get("formato"))
        print(open(os.path.join(pos[1], "conferencia.md"), encoding="utf-8").read())
        sys.exit(1 if r["resumo"]["falhas"] else 0)
    else:
        print(__doc__); sys.exit(2)


if __name__ == "__main__":
    main()
