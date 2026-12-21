#!/usr/bin/env python3
"""ARISTÓTELES · ler_retencao.py — lê a curva de retenção de um vídeo e diz UM conserto.

  python3 ARISTOTELES/scripts/ler_retencao.py retencao.csv [--duracao 123] [--falas falas.json | --legenda video.srt]
                                              [--pulo 41] [--ctr 3.1] [--comparar outro.csv ...] [--json]
  python3 ARISTOTELES/scripts/ler_retencao.py --pontos "0:100,3:64,10:52,30:41,60:33,90:28,120:22" --duracao 123 ...
  python3 ARISTOTELES/scripts/ler_retencao.py --testar

De onde vem a curva:
  YouTube Studio: Análises > o vídeo > Engajamento > gráfico de retenção > ícone de baixar ("Retenção de público").
    Duas colunas: a posição (em % ou em segundos) e a % que ainda assiste. Lê vírgula ou ponto e vírgula, e
    decimal com vírgula ("45,3").
  Instagram e TikTok não exportam a curva: leia os pontos no gráfico do app e passe em --pontos "segundo:%,...".
    A "taxa de pulo" do Reels (quem passou nos 3 primeiros segundos) entra em --pulo.

O que sai, porque são problemas diferentes com consertos diferentes:
  GANCHO     quanto se perdeu na abertura (3 s em vídeo de até 3 min; 30 s no longo)
  QUEDAS     as descidas bruscas: o momento exato em que saíram, com a fala daquele ponto (--falas do HERGÉ ou --legenda)
  SANGRIA    a perda lenta no meio: é ritmo, não conteúdo (corte o meio, não reescreva)
  DEPOIS     a decisão por linha de conteúdo: dobrar, manter, ajustar ou abandonar
e no fim UM conserto, o maior. Com --ctr baixo e retenção boa, o problema é a capa e o título, não o vídeo.
As faixas de "saudável" são referência de partida, não meta: a régua que vale é a do próprio canal (--comparar).

Ideias de origem, reescritas: Jakeschincariol/youtube-agent-skill (MIT, retention.py: gancho, quedas e sangria) e
VincFreitas/projeto-canais (PolyForm Shield 1.0.0, só a ideia: diagnóstico na ordem demanda, clique, ideia, entrega,
contexto e a decisão dobrar, manter, ajustar, abandonar). Biblioteca padrão; nada de rede.
"""
import csv
import io
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _roteiro as R  # noqa: E402

CURTO_ATE_S = 180
GANCHO_LONGO_S = 30.0
GANCHO_CURTO_S = 3.0
REF_GANCHO_LONGO = (25.0, 40.0)   # perda até 30 s: abaixo de 25 vai bem, acima de 40 é grave (referência do youtube-agent-skill)
REF_GANCHO_CURTO = (35.0, 50.0)   # perda até 3 s no curto: referência de partida da casa, a confirmar com os números do canal
REF_PULO = (40.0, 55.0)           # taxa de pulo do Reels: idem
CTR_BAIXO_LONGO = 4.0             # abaixo de 4% no longo, o clique é o problema (projeto-canais)
QUEDA_MIN = 3.0                   # pontos percentuais perdidos de uma vez para contar como queda
QUEDA_RITMO = {True: 0.4, False: 0.1}  # e perdidos depressa: pontos por segundo (curto, longo); devagar é sangria


def _num(c):
    c = (c or "").strip().replace("%", "").replace("\u00a0", "")
    if re.fullmatch(r"-?\d{1,3}(\.\d{3})+(,\d+)?", c):
        c = c.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"-?\d+,\d+", c):
        c = c.replace(",", ".")
    m = re.fullmatch(r"(\d+):(\d{2})(?::(\d{2}))?", c)
    if m:
        h, mi, s = (0, int(m.group(1)), int(m.group(2))) if m.group(3) is None else (int(m.group(1)), int(m.group(2)), int(m.group(3)))
        return float(h * 3600 + mi * 60 + s)
    try:
        return float(c)
    except ValueError:
        return None


def ler_csv(texto):
    amostra = texto[:2000]
    sep = ";" if amostra.count(";") > amostra.count(",") / 2 and amostra.count(";") else ","
    linhas = []
    cab = None
    for r in csv.reader(io.StringIO(texto), delimiter=sep):
        nums = [_num(c) for c in r]
        vals = [n for n in nums if n is not None]
        if len(vals) >= 2:
            linhas.append((vals[0], vals[1]))
        elif cab is None and r:
            cab = " ".join(r).lower()
    eixo_pct = bool(cab and ("%" in cab.split()[0] if cab.split() else False)) or ("posi" in (cab or "") and "%" in (cab or ""))
    return linhas, eixo_pct


def ler_pontos(s):
    pts = []
    for par in s.split(","):
        if ":" in par:
            a, b = par.split(":", 1)
            pts.append((float(a.replace(" ", "")), float(b.replace(" ", ""))))
    return pts


def falas_com_tempo(caminho):
    if caminho.endswith(".json"):
        with open(caminho, encoding="utf-8") as f:
            d = json.load(f)
        lista = d.get("falas", d) if isinstance(d, dict) else d
        return [(float(x.get("t", x.get("ini", 0))), float(x.get("fim", 0)), x.get("texto", "")) for x in lista]
    d = R.ler_arquivo(caminho)
    return [(l["ini"], l["fim"], l["texto"]) for l in d["linhas"] if l["ini"] is not None]


def ler(pontos, duracao=None, eixo_pct=None, falas=None, pulo=None, ctr=None):
    pontos = sorted(pontos)
    if len(pontos) < 4:
        raise ValueError("preciso de pelo menos 4 pontos da curva")
    xs = [p[0] for p in pontos]
    if eixo_pct is None:
        eixo_pct = max(xs) <= 100.5 and duracao is not None and duracao > 101
    if eixo_pct and not duracao:
        raise ValueError("o eixo está em %: passe --duracao em segundos")
    seg = [(x / 100.0 * duracao if eixo_pct else x, y) for x, y in pontos]
    dur = duracao or seg[-1][0]
    curto = dur <= CURTO_ATE_S
    janela = GANCHO_CURTO_S if curto else GANCHO_LONGO_S
    inicio = seg[0][1] or 100.0
    def em(t):
        for (x0, y0), (x1, y1) in zip(seg, seg[1:]):
            if x0 <= t <= x1:
                return y0 + (y1 - y0) * ((t - x0) / (x1 - x0) if x1 > x0 else 0)
        return seg[-1][1]
    perda_gancho = round(inicio - em(janela), 1)
    ref = REF_GANCHO_CURTO if curto else REF_GANCHO_LONGO
    gancho = "vai bem" if perda_gancho < ref[0] else ("vazando" if perda_gancho < ref[1] else "grave")
    quedas = []
    for (x0, y0), (x1, y1) in zip(seg, seg[1:]):
        if x0 < janela:
            continue
        d = y0 - y1
        if d >= QUEDA_MIN and d / max(x1 - x0, 0.5) >= QUEDA_RITMO[curto]:
            fala = ""
            if falas:
                perto = [t for a, b, t in falas if a <= x1 and b >= x0]
                fala = " / ".join(perto[-2:])[:160]
            quedas.append({"de_s": round(x0, 1), "ate_s": round(x1, 1), "perdeu": round(d, 1),
                           "por_s": round(d / max(x1 - x0, 0.5), 2), "fala": fala})
    quedas.sort(key=lambda q: -q["por_s"])
    meio = [(x, y) for x, y in seg if dur * 0.3 <= x <= dur * 0.8]
    sangria = round((meio[0][1] - meio[-1][1]) / max(meio[-1][0] - meio[0][0], 1) * (60 if not curto else 10), 2) if len(meio) >= 2 else None
    fim = seg[-1][1]
    res = {"pontos": len(seg), "duracao_s": round(dur, 1), "curto": curto, "inicio": inicio, "fim": fim,
           "gancho": {"janela_s": janela, "perdeu": perda_gancho, "leitura": gancho, "referencia": ref},
           "quedas": quedas[:5], "sangria": {"valor": sangria, "unidade": "pontos por 10 s" if curto else "pontos por minuto"}}
    if pulo is not None:
        res["pulo"] = {"taxa": pulo, "leitura": "vai bem" if pulo < REF_PULO[0] else ("vazando" if pulo < REF_PULO[1] else "grave")}
    if ctr is not None:
        res["ctr"] = ctr
    res["conserto"] = um_conserto(res)
    return res


def um_conserto(r):
    """O maior problema, um só, na ordem: clique, gancho, queda, sangria."""
    g, ctr = r["gancho"], r.get("ctr")
    gancho_ruim = g["leitura"] != "vai bem" or (r.get("pulo") and r["pulo"]["leitura"] != "vai bem")
    if ctr is not None and not r["curto"] and ctr < CTR_BAIXO_LONGO and not gancho_ruim:
        return ("CAPA E TÍTULO: quem clica fica (gancho %s), mas só %.1f%% clicam. O vídeo está bom; refaça a capa e o título "
                "(APOLO e HERGÉ), não o roteiro." % (g["leitura"], ctr))
    if gancho_ruim:
        return ("GANCHO: %.1f pontos perdidos nos primeiros %.0f s (%s). Troque só a 1ª fala e o 1º quadro "
                "(nota_gancho.py com 3 opções novas); o resto do vídeo não se mexe." % (g["perdeu"], g["janela_s"], g["leitura"]))
    if r["quedas"]:
        q = r["quedas"][0]
        return ("QUEDA aos %.0f s (%.1f pontos de uma vez)%s. Veja o que acontece ali: promessa que demorou, explicação "
                "antes da hora, tela parada ou a resposta entregue cedo. Conserte esse ponto e nada mais." % (
                    q["de_s"], q["perdeu"], (": \"%s\"" % q["fala"]) if q["fala"] else ""))
    if r["sangria"]["valor"] and r["sangria"]["valor"] > (3.0 if r["curto"] else 2.5):
        return "SANGRIA no meio (%.2f %s): é ritmo. Corte 15%% a 25%% do meio, não reescreva." % (r["sangria"]["valor"], r["sangria"]["unidade"])
    return "Nada grita: a curva não tem um ponto fraco claro. Compare com os outros vídeos do canal (--comparar) antes de mudar algo."


def decisao(r, outros):
    """Dobrar, manter, ajustar ou abandonar, pela régua do próprio canal."""
    if not outros:
        return None
    fins = sorted(o["fim"] for o in outros)
    mediana = fins[len(fins) // 2]
    if r["fim"] >= mediana * 1.25:
        return "DOBRAR: segurou %.0f%% acima da mediana do canal; faça 3 variações do mesmo mecanismo" % ((r["fim"] / mediana - 1) * 100)
    if r["fim"] >= mediana * 0.9:
        return "MANTER: na régua do canal"
    if r["fim"] >= mediana * 0.6:
        return "AJUSTAR: abaixo da régua; aplique o conserto acima e repita o formato uma vez"
    return "ABANDONAR esta linha se a próxima também cair: %.0f%% abaixo da mediana do canal" % ((1 - r["fim"] / mediana) * 100)


def imprimir(r, dec=None):
    print("ARISTÓTELES · ler_retencao · %d pontos, %.0f s, de %.0f%% a %.0f%%" % (r["pontos"], r["duracao_s"], r["inicio"], r["fim"]))
    g = r["gancho"]
    print("  GANCHO   perdeu %.1f pontos nos primeiros %.0f s: %s (referência de partida: abaixo de %.0f vai bem)" % (
        g["perdeu"], g["janela_s"], g["leitura"], g["referencia"][0]))
    if "pulo" in r:
        print("  PULO     taxa de pulo %.0f%%: %s" % (r["pulo"]["taxa"], r["pulo"]["leitura"]))
    print("  QUEDAS")
    for q in r["quedas"]:
        print("    -%.1f de %.0f s a %.0f s%s" % (q["perdeu"], q["de_s"], q["ate_s"], ("  \"%s\"" % q["fala"]) if q["fala"] else ""))
    if not r["quedas"]:
        print("    nenhuma queda brusca: a perda é toda sangria")
    if r["sangria"]["valor"] is not None:
        print("  SANGRIA  %.2f %s no meio do vídeo" % (r["sangria"]["valor"], r["sangria"]["unidade"]))
    if dec:
        print("  DEPOIS   %s" % dec)
    print("  UM CONSERTO: %s" % r["conserto"])


def _args(a):
    o = {"arq": None, "pontos": None, "duracao": None, "falas": None, "pulo": None, "ctr": None, "comparar": [], "json": False}
    i = 0
    while i < len(a):
        x = a[i]
        if x in ("--duracao", "--pulo", "--ctr"):
            o[x[2:]] = float(a[i + 1].replace(",", ".")); i += 2
        elif x in ("--falas", "--legenda"):
            o["falas"] = a[i + 1]; i += 2
        elif x == "--pontos":
            o["pontos"] = a[i + 1]; i += 2
        elif x == "--comparar":
            i += 1
            while i < len(a) and not a[i].startswith("--"):
                o["comparar"].append(a[i]); i += 1
        elif x == "--json":
            o["json"] = True; i += 1
        else:
            o["arq"] = x; i += 1
    return o


def carregar(arq, duracao):
    with open(arq, encoding="utf-8-sig", errors="replace") as f:
        pts, pct = ler_csv(f.read())
    return pts, (pct or (max(p[0] for p in pts) <= 100.5 and bool(duracao) and duracao > 101)) if pts else False


def testar():
    ok, total = 0, 0
    def conf(c, nome):
        nonlocal ok, total
        total += 1
        if c:
            ok += 1
        else:
            print("FALHOU: %s" % nome)
    csv_pt = "Posição do vídeo (%);Retenção de público absoluta (%)\n0;100\n10;62,5\n20;55\n30;51\n40;49\n50;47\n60;45\n70;31\n80;29\n90;27\n100;25\n"
    pts, pct = ler_csv(csv_pt)
    conf(len(pts) == 11 and pct and pts[1] == (10.0, 62.5), "lê CSV em português (ponto e vírgula, decimal com vírgula)")
    r = ler(pts, duracao=600, eixo_pct=True)
    conf(r["gancho"]["janela_s"] == 30.0 and not r["curto"], "longo usa janela de 30 s")
    conf(any(abs(q["de_s"] - 360) < 1 for q in r["quedas"]), "acha a queda de 60% para 70% (aos 360 s)")
    r = ler([(0, 100), (3, 45), (10, 40), (30, 36), (60, 33), (90, 30), (120, 28)], duracao=123)
    conf(r["curto"] and r["gancho"]["leitura"] == "grave" and r["conserto"].startswith("GANCHO"), "curto com gancho ruim: o conserto é o gancho")
    r = ler([(0, 100), (30, 85), (60, 80), (120, 75), (300, 70), (600, 66)], duracao=600, eixo_pct=False, ctr=2.1)
    conf(r["conserto"].startswith("CAPA"), "retenção boa e CTR baixo: o problema é a capa")
    falas = [(0.0, 3.7, "Repara nos óculos da vó."), (60.0, 66.0, "Só que a vó parou de sorrir.")]
    r = ler([(0, 100), (3, 80), (30, 70), (58, 66), (64, 52), (90, 49), (120, 47)], duracao=123, falas=falas)
    conf(r["quedas"] and "parou de sorrir" in r["quedas"][0]["fala"], "queda vem com a fala daquele ponto")
    conf(ler_pontos("0:100, 3:64,10:52") == [(0.0, 100.0), (3.0, 64.0), (10.0, 52.0)], "lê --pontos do Instagram")
    base = [ler([(0, 100), (3, 70), (60, 40), (120, 30)], duracao=123), ler([(0, 100), (3, 72), (60, 42), (120, 31)], duracao=123)]
    bom = ler([(0, 100), (3, 80), (60, 55), (120, 45)], duracao=123)
    conf(decisao(bom, base).startswith("DOBRAR"), "régua do canal: dobrar")
    print("ler_retencao --testar: %d de %d" % (ok, total))
    return ok == total


def main(a):
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if a[0] == "--testar":
        return 0 if testar() else 1
    o = _args(a)
    if o["pontos"]:
        pts, pct = ler_pontos(o["pontos"]), False
    else:
        pts, pct = carregar(o["arq"], o["duracao"])
    falas = falas_com_tempo(o["falas"]) if o["falas"] else None
    r = ler(pts, o["duracao"], pct, falas, o["pulo"], o["ctr"])
    outros = []
    for c in o["comparar"]:
        p2, pc2 = carregar(c, o["duracao"])
        outros.append(ler(p2, o["duracao"], pc2))
    dec = decisao(r, outros)
    if o["json"]:
        r["decisao"] = dec
        print(json.dumps(r, ensure_ascii=False, indent=1))
    else:
        imprimir(r, dec)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
