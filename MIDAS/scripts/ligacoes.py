#!/usr/bin/env python3
"""MIDAS · ligações: lê a exportação do registro de chamadas (CSV) e responde uma de duas perguntas.
Sem IA, sem internet, só a biblioteca do Python.

  resumo   Quantas chamadas que chegam ficam sem resposta, quando, e quanto tempo leva para alguém
           ligar ou mandar mensagem de volta? (MIDAS, seção 13.6: velocidade de resposta medida)
  pausa    O telefone tocou menos enquanto a campanha estava pausada? (o teste da pausa)

Adaptado do call_log.py da Boring Marketing (boring-marketing-skills, skills/speed-to-lead/scripts/
call_log.py, licença MIT, cópia em LICENCA-boring-marketing-mit.txt). Mudanças da casa: em português;
colunas, palavras e datas das exportações do Brasil (dd/mm/aaaa, "Recebida", "Perdida", "Caixa postal",
"Data" e "Hora" em colunas separadas); fuso de São Paulo por padrão (-3); número com DDD (o +55 sai);
horário escrito "Seg-Sex 08:00-18:00,Sáb 08:00-12:00"; a estimativa do dinheiro na mesa (--ticket e
--fechamento, sempre marcada como estimativa); nenhum número de telefone na saída padrão; --testar.

A lista de quem nunca foi alcançado só sai com --saida e tem telefone de cliente (dado pessoal, LGPD):
fica no computador de quem vai ligar de volta, nunca em relatório compartilhado, repositório ou commit.

uso:
  python3 ligacoes.py resumo chamadas.csv --horario "Seg-Sex 08:00-18:00,Sáb 08:00-12:00"
  python3 ligacoes.py resumo chamadas.csv --mensagens mensagens.csv --ticket 450 --fechamento 0.3 --saida retornar.csv
  python3 ligacoes.py pausa chamadas.csv --antes 2026-11-01:2026-11-28 --durante 2026-11-29:2026-12-26
  python3 ligacoes.py --testar
"""
import argparse, csv, os, re, statistics, sys, tempfile, unicodedata
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone

GUESS = {
    "tempo": ["datahora", "data/hora", "dataehora", "datahoradachamada", "inicio", "iniciodachamada",
              "datadachamada", "createdat", "startedat", "starttime", "start", "datetime", "date/time",
              "datetimeutc", "calldate", "callstarttime", "timestamp", "data", "date", "time"],
    "hora": ["hora", "horario", "horadachamada", "horainicio"],
    "direcao": ["direcao", "sentido", "tipodechamada", "tipodeligacao", "tipo", "direction", "calldirection",
                "calltype", "type"],
    "status": ["status", "situacao", "resultado", "estado", "callstatus", "result", "outcome", "disposition",
               "answered", "atendida"],
    "duracao": ["duracao", "duracaosegundos", "duracaoemsegundos", "duracaos", "tempodeconversa",
                "tempofalado", "duration", "durationseconds", "durationsec", "durationinseconds",
                "callduration", "talktime", "length"],
    "de": ["de", "origem", "numerodeorigem", "chamador", "quemligou", "from", "fromnumber", "caller",
           "callernumber", "callerid", "customerphonenumber"],
    "para": ["para", "destino", "numerodedestino", "numerodiscado", "to", "tonumber", "dialednumber",
             "receivingnumber"],
    "contato": ["numero", "telefone", "contato", "numerodocontato", "telefonedocliente", "cliente",
                "participant", "participants", "contactnumber", "externalnumber", "phonenumber",
                "customernumber", "contact", "number"],
    "linha": ["linha", "ramal", "numerodaempresa", "nossonumero", "line", "phonenumberid",
              "phonenumbername", "inbox", "trackingnumber", "businessnumber", "ournumber", "source"],
}
FORMATOS_BR = ["%d/%m/%Y %H:%M:%S", "%d/%m/%Y %H:%M", "%d/%m/%y %H:%M:%S", "%d/%m/%y %H:%M",
               "%d-%m-%Y %H:%M:%S", "%d-%m-%Y %H:%M", "%d/%m/%Y", "%d/%m/%y"]
FORMATOS_US = ["%m/%d/%Y %H:%M:%S", "%m/%d/%Y %H:%M", "%m/%d/%Y %I:%M:%S %p", "%m/%d/%Y %I:%M %p",
               "%m/%d/%y %H:%M", "%m/%d/%y %I:%M %p", "%b %d, %Y %I:%M %p", "%b %d, %Y %H:%M",
               "%m/%d/%Y"]
FORMATOS_ISO = ["%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%d"]
DIAS = ["seg", "ter", "qua", "qui", "sex", "sab", "dom"]
DIAS_EN = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
DIAS_NOME = ["Seg", "Ter", "Qua", "Qui", "Sex", "Sáb", "Dom"]


def sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def norm(s):
    return re.sub(r"[\s_\-().]", "", sem_acento((s or "").strip().lower()))


def escolher(cabecalho, papel, forcado):
    if forcado:
        if forcado not in cabecalho:
            sys.exit(f"--col-{papel} '{forcado}' não é coluna. Colunas: {', '.join(cabecalho)}")
        return forcado
    por_norm = {norm(h): h for h in cabecalho}
    for cand in GUESS[papel]:
        if norm(cand) in por_norm:
            return por_norm[norm(cand)]
    return None


def ler_tempo(bruto, fuso, datas="br", hora_sep=""):
    bruto = (bruto or "").strip()
    if not bruto:
        return None
    if hora_sep and len(bruto) <= 10:
        bruto = f"{bruto} {hora_sep.strip()}"
    dt = None
    try:
        dt = datetime.fromisoformat(bruto.replace("Z", "+00:00"))
    except ValueError:
        ordem = FORMATOS_ISO + (FORMATOS_BR + FORMATOS_US if datas == "br" else FORMATOS_US + FORMATOS_BR)
        for fmt in ordem:
            try:
                dt = datetime.strptime(bruto, fmt)
                break
            except ValueError:
                continue
    if dt is None:
        return None
    if dt.tzinfo is not None:  # hora com fuso: passa para o relógio do negócio
        dt = dt.astimezone(timezone(timedelta(hours=fuso))).replace(tzinfo=None)
    return dt


def ler_segundos(bruto):
    bruto = sem_acento((bruto or "").strip().lower())
    if not bruto:
        return 0
    if re.fullmatch(r"\d+([.,]\d+)?", bruto):
        return int(float(bruto.replace(",", ".")))
    if ":" in bruto:
        total = 0
        for p in [int(p) for p in bruto.split(":") if p.isdigit()]:
            total = total * 60 + p
        return total
    m = re.findall(r"(\d+)\s*(h|min|m|s)", bruto)
    return sum(int(n) * {"h": 3600, "min": 60, "m": 60, "s": 1}[u] for n, u in m)


def digitos(bruto):
    d = re.sub(r"\D", "", bruto or "")
    if len(d) >= 12 and d.startswith("55"):
        d = d[2:]
    return d[-11:]


def classificar(bruto, segundos):
    v = norm(bruto)
    if not v:
        return "atendida" if segundos > 0 else "perdida"
    if any(k in v for k in ["caixapostal", "correiodevoz", "recado", "voicemail"]) or v == "vm":
        return "caixa"
    if any(k in v for k in ["perdid", "naoatend", "semresposta", "ocupad", "recusad", "rejeitad", "falh",
                            "cancelad", "abandon", "missed", "noanswer", "unanswered", "busy",
                            "notanswered", "declined", "rejected", "failed", "canceled", "cancelled"]) \
            or v in ("nao", "n", "no", "false"):
        return "perdida"
    if any(k in v for k in ["atendid", "complet", "conectad", "sim", "answer", "connect", "yes", "true",
                            "success"]):
        return "atendida"
    return "atendida" if segundos > 0 else "perdida"


def entrando(d):
    if "perdid" in d or "missed" in d:
        return True, True
    ent = (d.startswith("in") or d.startswith("entr") or d.startswith("receb") or "entrada" in d
           or "recebid" in d or "incoming" in d or "inbound" in d)
    return ent, False


def carregar(caminho, a, tipo="chamada"):
    with open(caminho, newline="", encoding="utf-8-sig") as f:
        amostra = f.read(4096)
        f.seek(0)
        sep = ";" if amostra.count(";") > amostra.count(",") else ","
        linhas = list(csv.DictReader(f, delimiter=sep))
    if not linhas:
        sys.exit(f"{caminho}: nenhuma linha")
    cab = list(linhas[0].keys())
    cols = {p: escolher(cab, p, getattr(a, f"col_{p}", None)) for p in GUESS}
    if cols["hora"] == cols["tempo"]:
        cols["hora"] = None
    if not cols["tempo"]:
        sys.exit(f"{caminho}: nenhuma coluna de data e hora. Colunas: {', '.join(cab)}. Use --col-tempo.")
    print(f"<!-- colunas usadas ({tipo}): " + ", ".join(f"{k}={v}" for k, v in cols.items() if v) + " -->")
    excluir = set()
    if a.excluir:
        with open(a.excluir, encoding="utf-8") as f:
            excluir = {digitos(l) for l in f if digitos(l)}
    saida, puladas = [], 0
    for r in linhas:
        t = ler_tempo(r.get(cols["tempo"]), a.fuso, a.datas, r.get(cols["hora"], "") if cols["hora"] else "")
        if t is None:
            puladas += 1
            continue
        d = norm(r.get(cols["direcao"], "")) if cols["direcao"] else "entrada"
        ent, perdida_dir = entrando(d)
        if a.linha and cols["linha"] and a.linha.lower() not in (r.get(cols["linha"]) or "").lower():
            continue
        seg = ler_segundos(r.get(cols["duracao"])) if cols["duracao"] else 0
        if cols["contato"]:
            num = digitos(r.get(cols["contato"]))
        elif ent:
            num = digitos(r.get(cols["de"])) if cols["de"] else ""
        else:
            num = digitos(r.get(cols["para"])) if cols["para"] else ""
        if num in excluir:
            continue
        st = "perdida" if perdida_dir else classificar(r.get(cols["status"]) if cols["status"] else "", seg)
        saida.append({"t": t, "entrada": ent, "seg": seg, "num": num, "st": st})
    if puladas:
        print(f"<!-- {puladas} linhas com data ilegível ficaram de fora -->")
    saida.sort(key=lambda c: c["t"])
    return saida


def ler_horario(spec):
    horas = {}
    for pedaco in spec.split(","):
        dias, faixa = pedaco.strip().split(" ")
        ini, fim = [datetime.strptime(x, "%H:%M").time() for x in faixa.split("-")]
        def idx(x):
            x = sem_acento(x.lower())[:3]
            return DIAS.index(x) if x in DIAS else DIAS_EN.index(x)
        if "-" in dias:
            d0, d1 = (idx(x) for x in dias.split("-"))
            for d in range(d0, d1 + 1):
                horas[d] = (ini, fim)
        else:
            horas[idx(dias)] = (ini, fim)
    return horas


def no_horario(t, horas):
    faixa = horas.get(t.weekday())
    return bool(faixa) and faixa[0] <= t.time() < faixa[1]


def pct(n, d):
    return f"{100 * n / d:.0f}%" if d else "sem dado"


def br(x, casas=1):
    """Número no jeito do Brasil: 1.234,5."""
    return f"{x:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def resumo(a):
    chamadas = carregar(a.arquivo, a)
    msgs = carregar(a.mensagens, a, "mensagem") if a.mensagens else []
    horas = ler_horario(a.horario)
    ent = [c for c in chamadas if c["entrada"]]
    if not ent:
        sys.exit("Nenhuma chamada recebida. Confira --col-direcao.")
    d0, d1 = ent[0]["t"].date(), ent[-1]["t"].date()
    ndias = (d1 - d0).days + 1
    st = Counter(c["st"] for c in ent)
    dentro = [c for c in ent if no_horario(c["t"], horas)]
    fora = [c for c in ent if not no_horario(c["t"], horas)]
    conversa = sum(1 for c in ent if c["st"] == "atendida" and c["seg"] >= a.min_segundos)
    print(f"## Resumo das chamadas, {d0:%d/%m/%Y} a {d1:%d/%m/%Y} ({ndias} dias)\n")
    print("| Medida | Valor |\n|---|---|")
    print(f"| Chamadas recebidas | {len(ent)} ({br(len(ent) / ndias)} por dia) |")
    print(f"| Quem ligou (números diferentes) | {len({c['num'] for c in ent if c['num']})} |")
    print(f"| Atendidas | {st['atendida']} ({pct(st['atendida'], len(ent))}) |")
    print(f"| Atendidas com {a.min_segundos} s ou mais | {conversa} ({pct(conversa, len(ent))}) |")
    print(f"| Perdidas, sem recado | {st['perdida']} ({pct(st['perdida'], len(ent))}) |")
    print(f"| Caixa postal | {st['caixa']} ({pct(st['caixa'], len(ent))}) |")
    for rotulo, grupo in (("no horário", dentro), ("fora do horário", fora)):
        atend = sum(1 for c in grupo if c["st"] == "atendida")
        print(f"| Recebidas {rotulo} | {len(grupo)} ({pct(len(grupo), len(ent))} das recebidas), "
              f"atendidas {pct(atend, len(grupo))} |")
    perd = [c for c in ent if c["st"] != "atendida"]
    por_dia = Counter(c["t"].weekday() for c in perd)
    por_hora = Counter(c["t"].hour for c in perd)
    print("\n**Perdidas e caixa postal por dia da semana:** " + ", ".join(f"{DIAS_NOME[i]} {por_dia[i]}" for i in range(7)))
    print("\n**Por hora do dia:** " + ", ".join(f"{h:02d}h {n}" for h, n in sorted(por_hora.items())))
    piores = por_hora.most_common(3)
    if piores:
        print("\n**As 3 horas que mais perdem:** " + ", ".join(f"{h:02d}h ({n})" for h, n in piores))
    # Retorno de cada perdida: a próxima ligação ou mensagem que saiu para o mesmo número, ou uma
    # chamada atendida depois, dentro da janela.
    janela = timedelta(minutes=a.janela)
    saidas = defaultdict(list)
    for c in chamadas:
        if not c["entrada"]:
            saidas[c["num"]].append(c["t"])
    for m in msgs:
        if not m["entrada"]:
            saidas[m["num"]].append(m["t"])
    atendidas = defaultdict(list)
    for c in chamadas:
        if c["st"] == "atendida":
            atendidas[c["num"]].append(c["t"])
    esperas, nunca = {"no horário": [], "fora do horário": []}, {}
    for c in perd:
        if not c["num"]:
            continue
        prox = [t for t in saidas[c["num"]] if c["t"] < t <= c["t"] + janela]
        alc = [t for t in atendidas[c["num"]] if c["t"] < t <= c["t"] + janela]
        balde = "no horário" if no_horario(c["t"], horas) else "fora do horário"
        if prox:
            esperas[balde].append((min(prox) - c["t"]).total_seconds() / 60)
        elif not alc:
            nunca[c["num"]] = c["t"]
    canal = " ou mensagem" if msgs else ""
    print(f"\n**Retorno das perdidas** (ligação{canal} para o mesmo número em até {a.janela} min):\n")
    print("| Perdida quando | Retornadas | Espera do meio | Em até 5 min | Em até 1 hora |\n|---|---|---|---|---|")
    for balde, w in esperas.items():
        total = sum(1 for c in perd if c["num"] and (no_horario(c["t"], horas) == (balde == "no horário")))
        if total:
            med = f"{statistics.median(w):.0f} min" if w else "sem dado"
            print(f"| {balde} | {len(w)} de {total} | {med} | {sum(1 for x in w if x <= 5)} | "
                  f"{sum(1 for x in w if x <= 60)} |")
    semanas = max(ndias / 7, 1)
    por_semana = len(nunca) / semanas
    print(f"\n**Nunca alcançados:** {len(nunca)} números ({br(por_semana)} por semana) perderam a chamada e "
          f"não tiveram ligação{canal} de volta nem chamada atendida depois, dentro da janela.")
    if not msgs:
        print("Sem o registro de mensagens (--mensagens), um retorno pelo WhatsApp conta como nenhum retorno. "
              "Junte a exportação antes de confiar neste número.")
    if a.ticket and a.fechamento:
        valor = por_semana * a.fechamento * a.ticket
        print(f"\n**Dinheiro na mesa (estimativa):** cerca de R$ {br(valor, 0)} por semana "
              f"({br(por_semana)} contatos × {a.fechamento:.0%} de fechamento × R$ {br(a.ticket, 0)} de ticket).")
        print("Estimativa: supõe que cada número nunca alcançado era um pedido novo. Cliente antigo, engano e "
              "vendedor diminuem o número; o fechamento e o ticket são do próprio negócio, não de mercado.")
    repetidos = Counter(c["num"] for c in ent if c["num"])
    muitos = sum(1 for n, k in repetidos.items() if k >= 4)
    print(f"\n**Ligaram 4 vezes ou mais:** {muitos} números. Confira se são clientes cobrando um serviço já "
          "marcado (hora de chegada, boleto, peça): o aviso de andamento libera a linha.")
    if a.saida:
        with open(a.saida, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["numero", "perdida_em"])
            for n, t in sorted(nunca.items(), key=lambda x: x[1]):
                w.writerow([n, t.strftime("%d/%m/%Y %H:%M")])
        print(f"\n{len(nunca)} números gravados em {os.path.basename(a.saida)}. Tem telefone de cliente: "
              "fica no computador de quem liga de volta, nunca em relatório compartilhado nem em commit.")


def periodo(s):
    d0, d1 = (datetime.strptime(x, "%Y-%m-%d").date() for x in s.split(":"))
    if d1 < d0:
        sys.exit(f"período ao contrário: {s}")
    return d0, d1


def janela_stats(chamadas, d0, d1, min_s, vistos_antes):
    dias = (d1 - d0).days + 1
    sel = [c for c in chamadas if c["entrada"] and d0 <= c["t"].date() <= d1]
    por_dia = defaultdict(lambda: {"ent": 0, "conv": 0, "uniq": set(), "novos": set()})
    for c in sel:
        p = por_dia[c["t"].date()]
        p["ent"] += 1
        if c["st"] == "atendida" and c["seg"] >= min_s:
            p["conv"] += 1
        if c["num"]:
            p["uniq"].add(c["num"])
            if c["num"] not in vistos_antes:
                p["novos"].add(c["num"])

    def media(chave, filtro=lambda d: True):
        ds = [d0 + timedelta(i) for i in range(dias)]
        ds = [d for d in ds if filtro(d)]
        vals = [(len(por_dia[d][chave]) if chave in ("uniq", "novos") else por_dia[d][chave]) for d in ds]
        return sum(vals) / len(ds) if ds else 0.0
    semanal = []
    for w in range(dias // 7):
        sem = [d0 + timedelta(w * 7 + i) for i in range(7)]
        semanal.append(sum(por_dia[d]["conv"] for d in sem) / 7)
    return {"dias": dias, "ent": media("ent"), "conv": media("conv"), "uniq": media("uniq"),
            "novos": media("novos"), "conv_util": media("conv", lambda d: d.weekday() < 5),
            "conv_fds": media("conv", lambda d: d.weekday() >= 5), "semanal": semanal}


def pausa(a):
    chamadas = carregar(a.arquivo, a)
    jan = [("Antes", periodo(a.antes)), ("Pausada", periodo(a.durante))]
    if a.depois:
        jan.append(("Depois", periodo(a.depois)))
    inicio = jan[0][1][0]
    primeira = {}
    for c in chamadas:
        if c["entrada"] and c["num"]:
            primeira.setdefault(c["num"], c["t"].date())
    comeco_log = chamadas[0]["t"].date() if chamadas else inicio
    stats = []
    for nome, (d0, d1) in jan:
        vistos = {n for n, d in primeira.items() if d < d0}
        stats.append((nome, janela_stats(chamadas, d0, d1, a.min_segundos, vistos)))
    print("## Leitura do teste da pausa\n")
    print("| Medida (por dia) | " + " | ".join(f"{n} ({s['dias']} dias)" for n, s in stats) + " |")
    print("|---|" + "---|" * len(stats))
    linhas = [("Chamadas recebidas", "ent"), (f"Atendidas com {a.min_segundos} s ou mais", "conv"),
              ("Quem ligou (números diferentes)", "uniq"), ("Números novos (nunca no registro antes)", "novos"),
              (f"Atendidas {a.min_segundos} s+, dias úteis", "conv_util"),
              (f"Atendidas {a.min_segundos} s+, fim de semana", "conv_fds")]
    for rotulo, chave in linhas:
        print(f"| {rotulo} | " + " | ".join(br(s[chave]) for _, s in stats) + " |")
    b, d = stats[0][1], stats[1][1]
    if b["conv"]:
        print(f"\nAtendidas com {a.min_segundos} s ou mais por dia: {100 * (d['conv'] - b['conv']) / b['conv']:+.0f}% "
              "de antes para durante a pausa.")
    if len(b["semanal"]) >= 2:
        lo, hi = min(b["semanal"]), max(b["semanal"])
        dentro = lo <= d["conv"] <= hi
        print(f"Variação normal de uma semana para outra antes da pausa: {br(lo)} a {br(hi)} por dia. A pausa "
              f"({br(d['conv'])}) ficou {'dentro' if dentro else 'fora'} dessa faixa"
              f"{': não dá para dizer que o anúncio fazia o telefone tocar' if dentro else ''}.")
    else:
        print("O período de antes tem menos de duas semanas inteiras: não há variação semanal para comparar. "
              "Aumente o período.")
    if (inicio - comeco_log).days < 60:
        print(f"Aviso: o registro começa em {comeco_log:%d/%m/%Y}, menos de 60 dias antes do teste; "
              "'números novos' conta cliente antigo como novo.")
    for nome, (d0, d1) in jan:
        if (d1 - d0).days + 1 < 14:
            print(f"Aviso: o período '{nome.lower()}' tem menos de 14 dias. Leia como pista, não como veredito.")


def _testar():
    ok = 0

    def conf(cond, nome):
        nonlocal ok
        if not cond:
            raise SystemExit(f"FALHOU: {nome}")
        ok += 1

    import contextlib, io
    with tempfile.TemporaryDirectory() as tmp:
        cam = os.path.join(tmp, "chamadas.csv")
        base = datetime(2026, 11, 2, 9, 0)  # segunda
        linhas = []
        for dia in range(14):
            t0 = base + timedelta(days=dia)
            for k in range(4):  # 4 chamadas por dia no horário
                t = t0 + timedelta(hours=k * 2)
                num = f"(43) 9{dia:02d}{k:02d}-00{k:02d}"
                st = "Perdida" if k == 3 else "Atendida"
                linhas.append([t.strftime("%d/%m/%Y"), t.strftime("%H:%M"), "Recebida", st,
                               "00:00:00" if st == "Perdida" else "00:01:20", num])
                if k == 3 and dia % 2 == 0:  # metade das perdidas tem retorno em 4 min
                    r = t + timedelta(minutes=4)
                    linhas.append([r.strftime("%d/%m/%Y"), r.strftime("%H:%M"), "Efetuada", "Atendida",
                                   "00:02:00", num])
            t = t0 + timedelta(hours=12)  # uma fora do horário (21h), sem recado
            linhas.append([t.strftime("%d/%m/%Y"), t.strftime("%H:%M"), "Recebida", "Caixa postal", "0",
                           f"+55 43 98888-{dia:04d}"])
        linhas.append(["31/02/2026", "10:00", "Recebida", "Atendida", "60", "(43) 90000-0000"])  # data ilegível
        with open(cam, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, delimiter=";")
            w.writerow(["Data", "Hora", "Direção", "Situação", "Duração", "Número"])
            w.writerows(linhas)
        exc = os.path.join(tmp, "equipe.txt")
        with open(exc, "w", encoding="utf-8") as f:
            f.write("43 98888-0000\n")
        p = argparse.Namespace(arquivo=cam, mensagens=None, horario="Seg-Dom 08:00-18:00", janela=1440,
                               min_segundos=30, fuso=-3, datas="br", linha=None, excluir=None,
                               ticket=500.0, fechamento=0.4, saida=None,
                               **{f"col_{k}": None for k in GUESS})
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            resumo(p)
        out = buf.getvalue()
        conf("tempo=Data" in out and "hora=Hora" in out and "status=Situação" in out, "lê ; e Data e Hora separadas")
        conf("1 linhas com data ilegível" in out, "data ilegível fica de fora e é contada")
        conf("| Chamadas recebidas | 70 (5,0 por dia) |" in out, "70 recebidas em 14 dias")
        conf("| Atendidas | 42 (60%) |" in out, "42 atendidas")
        conf("| Caixa postal | 14 (20%) |" in out, "caixa postal reconhecida")
        conf("Recebidas fora do horário | 14" in out, "21h é fora do horário")
        conf("| no horário | 7 de 14 | 4 min | 7 | 7 |" in out, "retorno em 4 min, metade")
        conf("**Nunca alcançados:** 21 números (10,5 por semana)" in out, "21 nunca alcançados")
        conf("R$ 2.100 por semana" in out, "dinheiro na mesa: 10,5 × 40% × 500")
        conf(not re.search(r"9\d{4}-?\d{4}", out), "nenhum telefone na saída padrão")
        p.excluir = exc
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            resumo(p)
        conf("| Chamadas recebidas | 69 " in buf.getvalue(), "--excluir tira o número da equipe (+55 sai)")
        p.excluir, p.saida = None, os.path.join(tmp, "retornar.csv")
        with contextlib.redirect_stdout(io.StringIO()):
            resumo(p)
        with open(p.saida, encoding="utf-8") as f:
            conf(len(f.read().strip().splitlines()) == 22, "--saida grava os 21 números (e o cabeçalho)")
        # exportação em inglês (OpenPhone e parecidas), hora com fuso
        cam2 = os.path.join(tmp, "en.csv")
        with open(cam2, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["createdAt", "direction", "status", "duration", "from", "to"])
            w.writerow(["2026-11-03T12:00:00Z", "incoming", "completed", "75", "+5543999990001", "+554330000000"])
            w.writerow(["2026-11-03T22:30:00Z", "incoming", "missed", "0", "+5543999990002", "+554330000000"])
            w.writerow(["2026-11-03T22:40:00Z", "outgoing", "completed", "40", "+554330000000", "+5543999990002"])
        p2 = argparse.Namespace(**{**vars(p), "arquivo": cam2, "saida": None, "ticket": None, "fechamento": None,
                                   "horario": "Seg-Sex 08:00-18:00"})
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            resumo(p2)
        out2 = buf.getvalue()
        conf("| Chamadas recebidas | 2 " in out2 and "Recebidas fora do horário | 1" in out2,
             "inglês e UTC: 22h30 UTC vira 19h30 em São Paulo, fora do horário")
        conf("| fora do horário | 1 de 1 | 10 min |" in out2, "retorno pela ligação que saiu (to)")
        conf("Dinheiro na mesa" not in out2, "sem ticket, sem estimativa de dinheiro")
        # pausa
        cam3 = os.path.join(tmp, "pausa.csv")
        with open(cam3, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["Data/Hora", "Tipo", "Status", "Duração", "Telefone"])
            for dia in range(42):
                t = datetime(2026, 9, 1, 10) + timedelta(days=dia)
                n = 6 if dia < 28 else 3
                for k in range(n):
                    w.writerow([(t + timedelta(minutes=k)).strftime("%d/%m/%Y %H:%M"), "Entrada", "Atendida", "45",
                                f"43 9{dia:03d}{k:04d}"])
        p3 = argparse.Namespace(**{**vars(p), "arquivo": cam3, "antes": "2026-09-01:2026-09-28",
                                   "durante": "2026-09-29:2026-10-12", "depois": None})
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            pausa(p3)
        out3 = buf.getvalue()
        conf("-50% de antes para durante" in out3, "pausa: caiu pela metade")
        conf("ficou fora dessa faixa" in out3, "pausa: fora da variação semanal")
        conf("menos de 60 dias antes" in out3, "aviso do registro curto")
        conf(ler_horario("Seg-Sex 08:00-18:00,Sáb 08:00-12:00")[5][1].hour == 12, "horário com Sáb")
        conf(classificar("Não atendida", 0) == "perdida" and classificar("Atendida", 30) == "atendida",
             "'não atendida' é perdida")
        conf(digitos("+55 (43) 99999-0001") == "43999990001", "o +55 sai e fica o DDD")
    print(f"ligacoes.py: {ok} conferências, todas passaram")


def main():
    if sys.argv[1:2] == ["--testar"]:
        _testar()
        return
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    for nome in ("resumo", "pausa"):
        s = sub.add_parser(nome)
        s.add_argument("arquivo", help="exportação do registro de chamadas (CSV, com , ou ;)")
        for papel in GUESS:
            s.add_argument(f"--col-{papel}", dest=f"col_{papel}", help=f"coluna de {papel}, se o palpite errar")
        s.add_argument("--linha", help="só as chamadas cuja coluna de linha tem este texto (o número principal)")
        s.add_argument("--excluir", help="arquivo com números para tirar (equipe, fornecedor, golpe), um por linha")
        s.add_argument("--min-segundos", type=int, default=30, help="atendida mais curta que isto não é conversa (padrão 30)")
        s.add_argument("--fuso", type=float, default=-3, help="horas do fuso do negócio para horários com fuso (padrão -3, São Paulo)")
        s.add_argument("--datas", choices=["br", "us"], default="br", help="dd/mm (br, padrão) ou mm/dd (us)")
        if nome == "resumo":
            s.add_argument("--horario", default="Seg-Sex 08:00-18:00", help='ex.: "Seg-Sex 08:00-18:00,Sáb 08:00-12:00"')
            s.add_argument("--mensagens", help="exportação das mensagens (CSV), para o retorno por mensagem contar")
            s.add_argument("--janela", type=int, default=1440, help="minutos depois da perdida em que o retorno ainda conta (padrão 1440)")
            s.add_argument("--ticket", type=float, help="valor médio de uma venda, em reais (para a estimativa)")
            s.add_argument("--fechamento", type=float, help="parte dos contatos que vira venda, de 0 a 1 (para a estimativa)")
            s.add_argument("--saida", help="grava os números nunca alcançados neste CSV (dado de cliente: fica no computador)")
        else:
            s.add_argument("--antes", required=True, help="AAAA-MM-DD:AAAA-MM-DD, anúncio rodando")
            s.add_argument("--durante", required=True, help="AAAA-MM-DD:AAAA-MM-DD, campanha pausada")
            s.add_argument("--depois", help="AAAA-MM-DD:AAAA-MM-DD, campanha de volta (opcional)")
    a = p.parse_args()
    if a.cmd == "resumo" and a.fechamento is not None and not 0 < a.fechamento <= 1:
        sys.exit("--fechamento entre 0 e 1 (0.3 = 30%)")
    resumo(a) if a.cmd == "resumo" else pausa(a)


if __name__ == "__main__":
    main()
