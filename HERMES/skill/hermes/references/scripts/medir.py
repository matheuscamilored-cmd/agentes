#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HERMES · medir.py · v1.0 (26/11/2026)

Duas perguntas que o número da Meta não responde sozinho. Python puro, sem bibliotecas de fora, SEM REDE
e sem IA: lê os CSVs que você exportou e escreve a conta na tela. Nunca pausa, liga ou muda campanha.

  plano     Antes de pausar: as janelas (semanas inteiras), quanto a pausa pode custar se a Meta estiver
            certa, a regra de decisão escrita ANTES do resultado, os feriados e datas de venda que caem
            nas janelas e o caderno de mudanças. A pausa é decisão do Matheus (o OK vem antes).
  pausa     Depois: o seu registro (contatos, pedidos, agendamentos) caiu enquanto a campanha estava
            pausada? Média por dia em cada janela, dias úteis e fim de semana, a variação normal entre as
            semanas de antes, o ajuste da estação (mesmas semanas do ano passado, se o registro alcança) e o
            veredito: traz, traz um pouco (com o custo por contato a mais), não traz, ou ainda não dá para
            dizer (e por quê).
  rastreio  O que a Meta conta bate com o seu registro? Semana a semana, a régua dos 10%: a Meta contando
            mais que o seu registro é erro de medição (evento em dobro, Pixel e API sem o mesmo event_id,
            evento que dispara ao abrir a página); com o registro só do anúncio, a diferença tem de ficar
            em 10%.

Ligações: o registro de chamadas tem script próprio, o `MIDAS/scripts/ligacoes.py pausa` (atendidas com
30 s ou mais, números diferentes, números novos). Este aqui serve para todo o resto: conversa no WhatsApp,
formulário, pedido, agendamento, venda do caixa.

Uso:
  python3 medir.py plano --inicio 2026-12-07 --semanas 4 --gasto-mes 1500 --alegado-dia 6 \\
      [--proprio contatos.csv --col-data "Data"]
  python3 medir.py pausa contatos.csv --antes 2026-11-09:2026-12-06 --durante 2026-12-07:2027-01-03 \\
      [--depois ...] [--gasto-mes 1500] [--alegado-dia 6 | --meta meta.csv] [--valor-contato 120 | \\
      --fechamento 0.3 --margem 400] [--filtro "Tipo=novo"] [--col-data ...] [--col-qtd ...]
  python3 medir.py rastreio --meta meta.csv --proprio pedidos.csv [--de ... --ate ...] [--so-anuncio]
  python3 medir.py --testar        (tem que terminar em "0 falha(s)")

Privacidade: o registro pode ter nome e telefone de cliente. O script lê só a coluna da data (e as do
--filtro e da quantidade) e escreve só contagens; nenhuma linha do arquivo vai para a tela. O CSV fica no
computador do negócio, nunca em repositório ou relatório compartilhado.

De onde veio (crédito): o teste da pausa lido contra o registro do próprio negócio (a plataforma é a
alegação, nunca a prova; a regra escrita antes; a variação normal; o ajuste da estação; o custo por contato
a mais) vem da skill "ads-incrementality-check", e a régua de conferir o rastreio contra o registro do
negócio, da skill "google-ads-tracking" e do cardápio de consertos da "pitch-the-fix", todas da Boring
Marketing (boringmarketer/boring-marketing-skills, licença MIT). Escrito na casa, para a Meta e o Brasil
(feriados nacionais, Black Friday, Dia das Mães, datas dd/mm/aaaa, exportação do Gerenciador em português);
nenhum código copiado.
"""

import argparse
import csv
import io
import os
import re
import statistics
import sys
import tempfile
import unicodedata
from collections import defaultdict
from datetime import date, datetime, timedelta

VERSAO = "1.0 (26/11/2026)"
REGUA = 0.10            # a régua do rastreio
VOLUME_MINIMO = 5       # contatos por dia abaixo disso: a queda some no barulho
DIAS_MINIMOS = 14       # janela mínima (duas semanas inteiras)

COLS_DATA = ["data", "dia", "date", "day", "inicio dos relatorios", "reporting starts", "data do pedido",
             "criado em", "created at", "data de criacao", "hora", "horario", "timestamp"]
COLS_META = ["resultados", "results", "conversas por mensagem iniciadas", "messaging conversations started",
             "compras", "purchases", "leads", "cadastros", "conversoes", "conversions"]
COLS_GASTO = ["valor usado (brl)", "amount spent (brl)", "valor usado", "amount spent", "gasto", "investimento"]


def sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFD", s or "") if unicodedata.category(c) != "Mn")


def norm(s):
    return re.sub(r"\s+", " ", sem_acento(str(s)).strip().lower())


def ler_data(bruto):
    s = (bruto or "").strip()
    if not s:
        return None
    s = s.split("T")[0] if re.match(r"^\d{4}-\d{2}-\d{2}T", s) else s
    so_data = s.split(" ")[0]
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d/%m/%y", "%d-%m-%Y", "%Y/%m/%d"):
        try:
            return datetime.strptime(so_data, fmt).date()
        except ValueError:
            pass
    return None


def ler_numero(bruto):
    s = (bruto or "").strip().replace("R$", "").replace(" ", "")
    if not s or s in ("-", "—"):
        return 0.0
    if "," in s and "." in s:
        s = s.replace(".", "").replace(",", ".") if s.rfind(",") > s.rfind(".") else s.replace(",", "")
    elif "," in s:
        s = s.replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return None


def escolher(cabecalho, opcoes, forcada, papel):
    if forcada:
        for c in cabecalho:
            if norm(c) == norm(forcada):
                return c
        sys.exit(f"coluna '{forcada}' ({papel}) não existe; colunas: {', '.join(cabecalho)}")
    nomes = {norm(c): c for c in cabecalho}
    for o in opcoes:
        if o in nomes:
            return nomes[o]
    for o in opcoes:
        for n, c in nomes.items():
            if n.startswith(o):
                return c
    return None


def abrir_csv(caminho):
    with open(caminho, encoding="utf-8-sig", newline="") as f:
        texto = f.read()
    primeira = texto.split("\n", 1)[0]
    sep = ";" if primeira.count(";") > primeira.count(",") else ","
    return list(csv.DictReader(io.StringIO(texto), delimiter=sep))


def serie(caminho, col_data=None, col_qtd=None, filtros=(), opcoes_qtd=None, avisos=None):
    """Conta por dia. Sem coluna de quantidade, cada linha é um contato (ou pedido)."""
    linhas = abrir_csv(caminho)
    if not linhas:
        sys.exit(f"{caminho}: arquivo vazio")
    cab = list(linhas[0].keys())
    cd = escolher(cab, COLS_DATA, col_data, "data")
    if not cd:
        sys.exit(f"{caminho}: não achei a coluna da data; use --col-data (colunas: {', '.join(cab)})")
    cq = escolher(cab, opcoes_qtd or [], col_qtd, "quantidade") if (col_qtd or opcoes_qtd) else None
    if opcoes_qtd and not cq:
        sys.exit(f"{caminho}: não achei a coluna de resultados da Meta; use --col-meta (colunas: {', '.join(cab)})")
    fs = []
    for f in filtros:
        if "=" not in f:
            sys.exit(f"filtro '{f}' precisa ser coluna=valor")
        c, v = f.split("=", 1)
        fs.append((escolher(cab, [], c.strip(), "filtro"), norm(v)))
    por_dia, sem_data = defaultdict(float), 0
    for ln in linhas:
        if any(norm(ln.get(c, "")) != v for c, v in fs):
            continue
        d = ler_data(ln.get(cd, ""))
        if not d:
            sem_data += 1
            continue
        if cq:
            n = ler_numero(ln.get(cq, ""))
            por_dia[d] += n or 0.0
        else:
            por_dia[d] += 1
    if avisos is not None:
        avisos.append(f"{os.path.basename(caminho)}: data em '{cd}'" + (f", quantidade em '{cq}'" if cq else ", uma linha = um")
                      + (f", {sem_data} linha(s) sem data lida" if sem_data else ""))
    return por_dia


def periodo(s):
    try:
        d0, d1 = (datetime.strptime(x, "%Y-%m-%d").date() for x in s.split(":"))
    except ValueError:
        sys.exit(f"período '{s}': use AAAA-MM-DD:AAAA-MM-DD")
    if d1 < d0:
        sys.exit(f"período ao contrário: {s}")
    return d0, d1


def dias(d0, d1):
    return [d0 + timedelta(i) for i in range((d1 - d0).days + 1)]


# ---------------------------------------------------------------- datas do Brasil
def pascoa(ano):
    a, b, c = ano % 19, ano // 100, ano % 100
    d, e = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    mes = (h + l - 7 * m + 114) // 31
    dia = (h + l - 7 * m + 114) % 31 + 1
    return date(ano, mes, dia)


def enesimo_dia_semana(ano, mes, dia_semana, n):
    d = date(ano, mes, 1)
    while d.weekday() != dia_semana:
        d += timedelta(1)
    return d + timedelta(7 * (n - 1))


def datas_especiais(ano):
    p = pascoa(ano)
    bf = enesimo_dia_semana(ano, 11, 3, 4) + timedelta(1)  # dia seguinte à 4ª quinta de novembro
    return {
        date(ano, 1, 1): "Confraternização", p - timedelta(48): "Carnaval", p - timedelta(47): "Carnaval",
        p - timedelta(2): "Sexta-feira Santa", date(ano, 4, 21): "Tiradentes", date(ano, 5, 1): "Dia do Trabalho",
        enesimo_dia_semana(ano, 5, 6, 2): "Dia das Mães", p + timedelta(60): "Corpus Christi",
        date(ano, 6, 12): "Dia dos Namorados", enesimo_dia_semana(ano, 8, 6, 2): "Dia dos Pais",
        date(ano, 9, 7): "Independência", date(ano, 10, 12): "Nossa Senhora Aparecida e Dia das Crianças",
        date(ano, 11, 2): "Finados", date(ano, 11, 15): "Proclamação da República",
        date(ano, 11, 20): "Consciência Negra", bf: "Black Friday", date(ano, 12, 24): "Véspera de Natal",
        date(ano, 12, 25): "Natal", date(ano, 12, 31): "Véspera de Ano-Novo"}


def datas_na_janela(d0, d1):
    achou = []
    for ano in range(d0.year, d1.year + 1):
        for d, nome in datas_especiais(ano).items():
            if d0 <= d <= d1:
                achou.append((d, nome))
    return sorted(achou)


def br(x, casas=1):
    return f"{x:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")


# ---------------------------------------------------------------- contas
def stats(por_dia, d0, d1):
    ds = dias(d0, d1)
    vals = [por_dia.get(d, 0.0) for d in ds]
    util = [por_dia.get(d, 0.0) for d in ds if d.weekday() < 5]
    fds = [por_dia.get(d, 0.0) for d in ds if d.weekday() >= 5]
    semanas = [sum(vals[w * 7:(w + 1) * 7]) / 7 for w in range(len(vals) // 7)]
    return {"dias": len(ds), "media": sum(vals) / len(ds), "util": sum(util) / len(util) if util else 0.0,
            "fds": sum(fds) / len(fds) if fds else 0.0, "semanas": semanas, "total": sum(vals)}


def faixa(antes):
    """A variação normal: a semana mais fraca e a mais forte de antes, nunca mais estreita que o barulho de uma
    contagem (2 desvios de Poisson da média de uma semana, raiz(média/7)): semanas iguais não viram régua de faca."""
    m = antes["media"]
    ruido = 2 * (m / 7) ** 0.5
    return min(min(antes["semanas"]), m - ruido), max(max(antes["semanas"]), m + ruido)


def alegacao_da_meta(caminho, d0, d1, col=None, avisos=None):
    por_dia = serie(caminho, col_qtd=col, opcoes_qtd=COLS_META, avisos=avisos)
    st = stats(por_dia, d0, d1)
    return st["media"]


def veredito_pausa(antes, durante, depois=None, alegado=None, gasto_mes=None, valor_contato=None, fator=1.0):
    """Devolve (veredito, linhas de explicação, custo por contato a mais ou None)."""
    porque, custo = [], None
    falta = []
    if antes["dias"] < DIAS_MINIMOS or len(antes["semanas"]) < 2:
        falta.append(f"o antes tem {antes['dias']} dias (mínimo {DIAS_MINIMOS}, em semanas inteiras)")
    if durante["dias"] < DIAS_MINIMOS:
        falta.append(f"a pausa tem {durante['dias']} dias (mínimo {DIAS_MINIMOS})")
    if antes["media"] < VOLUME_MINIMO and min(antes["dias"], durante["dias"]) < 28:
        falta.append(f"são {br(antes['media'])} por dia antes da pausa: abaixo de {VOLUME_MINIMO}, uma queda de 20% "
                     "some no barulho; alongue as janelas para 4 semanas ou mais")
    if falta:
        return "ainda não dá para dizer", falta, None
    lo, hi = (x * fator for x in faixa(antes))
    esperado = antes["media"] * fator
    if fator != 1.0:
        porque.append(f"Pela estação (mesmas semanas do ano passado), o esperado na pausa era {br(esperado)} por dia "
                      f"(faixa normal {br(lo)} a {br(hi)}).")
    if durante["media"] >= lo:
        porque.append(f"Na pausa: {br(durante['media'])} por dia, dentro ou acima da variação normal de antes "
                      f"({br(lo)} a {br(hi)}). O seu registro não caiu.")
        if alegado:
            porque.append(f"A Meta atribuía {br(alegado)} por dia à campanha; se fosse verdade, a pausa teria "
                          f"ficado perto de {br(max(esperado - alegado, 0))}.")
        return "não traz", porque, None
    queda = esperado - durante["media"]
    porque.append(f"Na pausa: {br(durante['media'])} por dia, abaixo da variação normal de antes ({br(lo)} a {br(hi)}): "
                  f"uns {br(queda)} por dia a menos.")
    if depois is not None:
        if depois["media"] < lo:
            porque.append(f"Depois de religar: {br(depois['media'])} por dia, ainda abaixo da faixa. A queda pode ser "
                          "outra coisa (estação, preço, atendimento): confira o caderno de mudanças.")
            return "ainda não dá para dizer", porque, None
        porque.append(f"Depois de religar: {br(depois['media'])} por dia, voltou para a faixa.")
    if gasto_mes:
        custo = gasto_mes / (queda * 30)
        porque.append(f"Custo por contato a mais: R$ {br(gasto_mes, 2)} por mês ÷ ({br(queda)} × 30) = R$ {br(custo, 2)}.")
        if valor_contato:
            porque.append(f"Um contato vale uns R$ {br(valor_contato, 2)} (fechamento × margem): "
                          + ("vale manter." if valor_contato >= custo else "custa mais do que vale: corte ou mude a campanha."))
    if alegado and queda < 0.7 * alegado:
        porque.append(f"A queda ({br(queda)} por dia) é menor que o que a Meta atribuía ({br(alegado)}): "
                      "dimensione a verba pela queda, não pelo número da Meta.")
        return "traz um pouco", porque, custo
    return "traz", porque, custo


# ---------------------------------------------------------------- comandos
def cmd_plano(a):
    inicio = datetime.strptime(a.inicio, "%Y-%m-%d").date()
    sem = max(2, a.semanas)
    antes = (inicio - timedelta(7 * sem), inicio - timedelta(1))
    pausa_ = (inicio, inicio + timedelta(7 * sem - 1))
    depois = (pausa_[1] + timedelta(1), pausa_[1] + timedelta(7 * sem))
    print(f"## Plano do teste da pausa · {sem} semanas\n")
    if a.semanas < 2:
        print("Aviso: menos de 2 semanas não lê nada; o plano usa 2.\n")
    if inicio.weekday() != 0:
        print(f"Aviso: o começo cai numa {['segunda', 'terça', 'quarta', 'quinta', 'sexta', 'sábado', 'domingo'][inicio.weekday()]};"
              " comece numa segunda para as semanas ficarem inteiras.\n")
    print("| Janela | De | Até |\n|---|---|---|")
    for n, (d0, d1) in (("Antes (campanha ligada)", antes), ("Pausa", pausa_), ("Depois (religada; opcional e forte)", depois)):
        print(f"| {n} | {d0:%d/%m/%Y} | {d1:%d/%m/%Y} |")
    media = None
    if a.proprio:
        st = stats(serie(a.proprio, a.col_data, a.col_qtd, a.filtro or ()), *antes)
        media = st["media"]
        if st["semanas"]:
            print(f"\nNo seu registro, nas {sem} semanas antes: {br(media)} por dia (semanas de {br(min(st['semanas']))} "
                  f"a {br(max(st['semanas']))}).")
    elif a.media_dia:
        media = a.media_dia
    if a.alegado_dia:
        print(f"\n**O que a pausa pode custar, se a Meta estiver certa:** {br(a.alegado_dia)} contatos por dia a menos, "
              f"uns {br(a.alegado_dia * 7 * sem, 0)} na pausa inteira" + (f", de {br(media)} por dia" if media else "") + ".")
        if a.gasto_mes:
            print(f"Do outro lado, a pausa deixa de gastar uns R$ {br(a.gasto_mes / 30 * 7 * sem, 2)}.")
    print("\n**A regra, escrita antes do resultado:** se os contatos por dia da pausa ficarem abaixo da semana mais "
          "fraca de antes e voltarem quando a campanha religar, a campanha traz contato: religa e dimensiona a verba "
          "pela queda. Se ficarem dentro da variação de antes, a campanha não traz o que a Meta conta: fica desligada e "
          "a verba vai para o que dá para medir.")
    if media is not None and media < VOLUME_MINIMO and sem < 4:
        print(f"\nAviso: {br(media)} por dia é pouco; com menos de {VOLUME_MINIMO} por dia, use 4 semanas ou mais.")
    especiais = datas_na_janela(antes[0], depois[1])
    if especiais:
        print("\n**Datas que caem nas janelas** (mudam o movimento; mude o começo ou anote no caderno):")
        for d, nome in especiais:
            print(f"- {d:%d/%m/%Y}: {nome}")
    print("\n**Caderno de mudanças** (preencha durante as janelas): preço, horário, equipe, promoção, outra campanha "
          "ligada ou desligada, post que viralizou, chuva ou calor fora do comum, problema no WhatsApp ou no site.")
    print("\n**Pausar só uma campanha**, a suspeita; o resto fica como está. Quem pausa é o Matheus, com o OK dado "
          "antes; o HERMES não pausa nem religa nada.")


def cmd_pausa(a):
    avisos = []
    por_dia = serie(a.arquivo, a.col_data, a.col_qtd, a.filtro or (), avisos=avisos)
    jan = [("Antes", periodo(a.antes)), ("Pausa", periodo(a.durante))]
    if a.depois:
        jan.append(("Depois", periodo(a.depois)))
    st = [(n, stats(por_dia, *p)) for n, p in jan]
    print("## Leitura do teste da pausa\n")
    print("| Por dia | " + " | ".join(f"{n} ({s['dias']} dias)" for n, s in st) + " |")
    print("|---|" + "---|" * len(st))
    for rot, k in (("Média", "media"), ("Dias úteis", "util"), ("Fim de semana", "fds")):
        print(f"| {rot} | " + " | ".join(br(s[k]) for _, s in st) + " |")
    antes, durante = st[0][1], st[1][1]
    depois = st[2][1] if len(st) > 2 else None
    if antes["semanas"]:
        lo, hi = faixa(antes)
        print(f"\nVariação normal antes: {br(lo)} a {br(hi)} por dia (semanas de {br(min(antes['semanas']))} a "
              f"{br(max(antes['semanas']))}, alargada até o barulho normal de uma contagem).")
    fator = 1.0
    primeiro = min(por_dia) if por_dia else None
    ap0, ap1 = jan[0][1][0] - timedelta(364), jan[1][1][1] - timedelta(364)
    if primeiro and primeiro <= ap0:
        la = stats(por_dia, jan[0][1][0] - timedelta(364), jan[0][1][1] - timedelta(364))
        ld = stats(por_dia, jan[1][1][0] - timedelta(364), ap1)
        if la["media"] > 0:
            fator = ld["media"] / la["media"]
            print(f"Ano passado, nas mesmas semanas: {br(la['media'])} → {br(ld['media'])} por dia (fator da estação {br(fator, 2)}).")
    else:
        print("O registro não alcança o ano passado: sem ajuste da estação (anote isso na leitura).")
    alegado = a.alegado_dia
    if a.meta and not alegado:
        alegado = alegacao_da_meta(a.meta, *jan[0][1], col=a.col_meta, avisos=avisos)
        print(f"A Meta atribuía à campanha {br(alegado)} resultados por dia antes da pausa.")
    valor = a.valor_contato or ((a.fechamento or 0) * (a.margem or 0)) or None
    ver, porque, _ = veredito_pausa(antes, durante, depois, alegado, a.gasto_mes, valor, fator)
    print(f"\n**Veredito: {ver}.**")
    for p in porque:
        print(f"- {p}")
    for n, (d0, d1) in jan:
        for d, nome in datas_na_janela(d0, d1):
            print(f"- Ressalva: {nome} ({d:%d/%m/%Y}) cai na janela '{n.lower()}'.")
    if len({s["dias"] for _, s in st[:2]}) > 1:
        print("- Ressalva: antes e pausa têm tamanhos diferentes; a média por dia compara, mas a leitura é mais fraca.")
    print("\n" + "; ".join(avisos) + ". Conte pedidos ou contatos, não o número da Meta: a Meta é a alegação, o seu registro é a prova.")


def cmd_rastreio(a):
    avisos = []
    meta = serie(a.meta, a.col_data_meta, a.col_meta, opcoes_qtd=COLS_META, avisos=avisos)
    prop = serie(a.proprio, a.col_data, a.col_qtd, a.filtro or (), avisos=avisos)
    todos = sorted(set(meta) | set(prop))
    if not todos:
        sys.exit("sem datas lidas nos dois arquivos")
    d0 = datetime.strptime(a.de, "%Y-%m-%d").date() if a.de else max(min(meta or todos), min(prop or todos))
    d1 = datetime.strptime(a.ate, "%Y-%m-%d").date() if a.ate else min(max(meta or todos), max(prop or todos))
    d0 -= timedelta(d0.weekday())
    print("## Rastreio: a Meta contra o seu registro\n")
    print("| Semana (segunda) | Meta | Seu registro | Diferença |\n|---|---|---|---|")
    tm = tp = 0.0
    w = d0
    while w <= d1:
        ds = [w + timedelta(i) for i in range(7) if w + timedelta(i) <= d1]
        m, p = sum(meta.get(d, 0) for d in ds), sum(prop.get(d, 0) for d in ds)
        tm, tp = tm + m, tp + p
        dif = f"{100 * (m - p) / p:+.0f}%" if p else "—"
        print(f"| {w:%d/%m/%Y} | {br(m, 0)} | {br(p, 0)} | {dif} |")
        w += timedelta(7)
    print(f"| **Total** | **{br(tm, 0)}** | **{br(tp, 0)}** | **{(f'{100 * (tm - tp) / tp:+.0f}%' if tp else '—')}** |")
    print()
    if not tp:
        print("**Veredito: sem registro no período.** Sem o seu número não dá para julgar o da Meta.")
    elif tm > tp * (1 + REGUA):
        print(f"**Veredito: a Meta conta mais que o seu registro ({100 * (tm - tp) / tp:+.0f}%).** Não otimize nem escale com "
              "esse número antes de arrumar: evento disparando duas vezes, Pixel e API de Conversões sem o mesmo event_id, "
              "evento que dispara ao abrir a página em vez de na confirmação, ou conversa contada como venda. "
              "A implementação é do Thomas.")
    elif a.so_anuncio:
        if tm < tp * (1 - REGUA):
            print(f"**Veredito: a Meta não vê {100 * (tp - tm) / tp:.0f}% do que veio do anúncio.** Confira o evento no "
                  "caminho que falta (toque no WhatsApp do site, formulário confirmado, venda que fechou na conversa) "
                  "e a volta da venda pela API de Conversões ou evento offline. A implementação é do Thomas.")
        else:
            print("**Veredito: dentro da régua de 10%.** O rastreio é confiável para otimizar.")
    else:
        parte = 100 * tm / tp
        print(f"**A Meta reivindica {parte:.0f}% de todos os seus contatos ou pedidos.**"
              + (" Parte disso viria de qualquer jeito? Quem responde é o teste da pausa (`medir.py plano`)."
                 if parte >= 70 else " Para a régua dos 10%, filtre o seu registro só pelo que veio do anúncio "
                 "(origem ou UTM) e use --so-anuncio."))
    print("\n" + "; ".join(avisos) + ".")


# ---------------------------------------------------------------- testes
def testar():
    falhas = 0

    def caso(nome, cond):
        nonlocal falhas
        print(("ok    " if cond else "FALHA ") + nome)
        if not cond:
            falhas += 1

    caso("Páscoa de 2026 é 05/04 e de 2027 é 28/03", pascoa(2026) == date(2026, 4, 5) and pascoa(2027) == date(2027, 3, 28))
    esp = dict((n, d) for d, n in datas_especiais(2026).items())
    caso("Black Friday de 2026 é 27/11", esp["Black Friday"] == date(2026, 11, 27))
    caso("Dia das Mães de 2026 é 10/05", esp["Dia das Mães"] == date(2026, 5, 10))
    caso("Carnaval de 2027 cai em 08 e 09/02", datas_especiais(2027).get(date(2027, 2, 9)) == "Carnaval")
    caso("datas na janela de dezembro acham o Natal", any(n == "Natal" for _, n in datas_na_janela(date(2026, 12, 1), date(2026, 12, 31))))
    caso("número em reais com milhar e vírgula", ler_numero("R$ 1.234,56") == 1234.56 and ler_numero("1,234.56") == 1234.56)
    caso("datas brasileira, ISO e com hora", ler_data("07/12/2026 14:03") == date(2026, 12, 7) and ler_data("2026-12-07T10:00:00") == date(2026, 12, 7))

    def mk(m, n, alt=0.0):
        return {"dias": n, "media": m, "util": m, "fds": m, "semanas": [m - alt, m + alt] * (n // 14), "total": m * n}
    b = mk(10, 28, 1)
    v, _, _ = veredito_pausa(b, mk(10.2, 28))
    caso("pausa dentro da variação: não traz", v == "não traz")
    v, _, c = veredito_pausa(b, mk(5, 28), mk(10, 28), alegado=5, gasto_mes=1500)
    caso("queda do tamanho da alegação e volta depois: traz", v == "traz" and c and abs(c - 10.0) < 0.01)
    v, por, c = veredito_pausa(b, mk(7, 28), None, alegado=6, gasto_mes=1500, valor_contato=10)
    caso("queda menor que a alegação: traz um pouco, com o custo por contato a mais", v == "traz um pouco" and abs(c - 16.67) < 0.01
         and any("custa mais do que vale" in p for p in por))
    v, _, _ = veredito_pausa(b, mk(5, 28), mk(5, 28))
    caso("caiu e não voltou: ainda não dá para dizer", v == "ainda não dá para dizer")
    v, por, _ = veredito_pausa(mk(10, 7), mk(5, 7))
    caso("janela curta: ainda não dá para dizer", v == "ainda não dá para dizer" and any("mínimo" in p for p in por))
    v, por, _ = veredito_pausa(mk(3, 14, 0.5), mk(1, 14))
    caso("volume baixo em 2 semanas: ainda não dá para dizer", v == "ainda não dá para dizer" and any("barulho" in p for p in por))
    v, _, _ = veredito_pausa(mk(3, 28, 0.5), mk(1, 28))
    caso("volume baixo em 4 semanas já lê", v == "traz")
    v, _, _ = veredito_pausa(b, mk(8, 28))
    caso("queda pequena dentro do barulho de uma contagem: não traz", v == "não traz")
    v, _, _ = veredito_pausa(b, mk(9.5, 28), fator=0.8)
    caso("estação mais fraca: a mesma queda vira dentro da faixa", v == "não traz")

    tmp = tempfile.mkdtemp(prefix="medir_")
    try:
        cont = os.path.join(tmp, "contatos.csv")
        with open(cont, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, delimiter=";")
            w.writerow(["Data", "Nome", "Telefone", "Tipo"])
            d = date(2026, 10, 5)
            while d <= date(2026, 12, 27):
                n = 10 if d < date(2026, 11, 2) else (5 if d < date(2026, 11, 30) else 10)
                for i in range(n):
                    w.writerow([d.strftime("%d/%m/%Y"), "Cliente Inventado", "(11) 90000-0000", "novo" if i % 2 else "volta"])
                d += timedelta(1)
        por_dia = serie(cont)
        caso("série: uma linha = um contato, com ; e data brasileira", por_dia[date(2026, 10, 5)] == 10)
        caso("série com filtro Tipo=novo", serie(cont, filtros=["Tipo=novo"])[date(2026, 10, 5)] == 5)
        out = io.StringIO()
        velho = sys.stdout
        sys.stdout = out
        try:
            ns = argparse.Namespace(arquivo=cont, antes="2026-10-05:2026-11-01", durante="2026-11-02:2026-11-29",
                                    depois="2026-11-30:2026-12-27", col_data=None, col_qtd=None, filtro=None, meta=None,
                                    col_meta=None, alegado_dia=5, gasto_mes=1500, valor_contato=None, fechamento=0.3, margem=400)
            cmd_pausa(ns)
        finally:
            sys.stdout = velho
        txt = out.getvalue()
        caso("pausa pelo CSV: traz, com Black Friday e Finados como ressalva", "Veredito: traz." in txt and "Black Friday" in txt and "Finados" in txt)
        caso("nenhum nome nem telefone do registro na tela", "Inventado" not in txt and "90000" not in txt)
        meta = os.path.join(tmp, "meta.csv")
        with open(meta, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["Início dos relatórios", "Nome da campanha", "Resultados", "Valor usado (BRL)"])
            d = date(2026, 10, 5)
            while d <= date(2026, 11, 1):
                w.writerow([d.isoformat(), "Campanha", "13", "50,00"])
                d += timedelta(1)
        out = io.StringIO()
        sys.stdout = out
        try:
            cmd_rastreio(argparse.Namespace(meta=meta, proprio=cont, de="2026-10-05", ate="2026-11-01", col_data=None,
                                            col_qtd=None, col_data_meta=None, col_meta=None, filtro=None, so_anuncio=False))
        finally:
            sys.stdout = velho
        txt = out.getvalue()
        caso("rastreio: Meta 13 por dia contra 10 do caixa é contar a mais", "conta mais que o seu registro (+30%)" in txt)
        out = io.StringIO()
        sys.stdout = out
        try:
            cmd_rastreio(argparse.Namespace(meta=meta, proprio=cont, de="2026-10-05", ate="2026-11-01", col_data=None,
                                            col_qtd=None, col_data_meta=None, col_meta=None, filtro=["Tipo=novo"], so_anuncio=True))
        finally:
            sys.stdout = velho
        caso("rastreio só do anúncio e Meta acima: continua contando a mais", "conta mais" in out.getvalue())
        caso("rastreio acha a coluna de resultados da exportação em português", serie(meta, opcoes_qtd=COLS_META)[date(2026, 10, 5)] == 13)
        out = io.StringIO()
        sys.stdout = out
        try:
            cmd_plano(argparse.Namespace(inicio="2026-11-23", semanas=2, gasto_mes=1500, alegado_dia=6, proprio=None,
                                         media_dia=3, col_data=None, col_qtd=None, filtro=None))
        finally:
            sys.stdout = velho
        txt = out.getvalue()
        caso("plano: janelas, custo da pausa, regra antes, Black Friday e aviso de volume", "| Pausa | 23/11/2026 | 06/12/2026 |" in txt
             and "84 na pausa inteira" in txt and "escrita antes" in txt and "Black Friday" in txt and "4 semanas ou mais" in txt)
        caso("plano: quem pausa é o Matheus", "o HERMES não pausa" in txt)
    finally:
        for r, ds, fs in os.walk(tmp, topdown=False):
            for x in fs:
                os.remove(os.path.join(r, x))
            os.rmdir(r)
    print(f"\n{falhas} falha(s)")
    return falhas


def main():
    if "--testar" in sys.argv:
        sys.exit(1 if testar() else 0)
    p = argparse.ArgumentParser(description=f"HERMES · medir · v{VERSAO}")
    sub = p.add_subparsers(dest="cmd", required=True)

    def comuns(s):
        s.add_argument("--col-data", help="coluna da data no seu registro, se o palpite errar")
        s.add_argument("--col-qtd", help="coluna de quantidade, se o registro já vem somado por dia")
        s.add_argument("--filtro", action="append", help='coluna=valor (pode repetir), ex.: "Tipo=novo"')

    s = sub.add_parser("plano", help="o plano da pausa, antes de pausar")
    s.add_argument("--inicio", required=True, help="primeiro dia da pausa (AAAA-MM-DD, de preferência uma segunda)")
    s.add_argument("--semanas", type=int, default=4)
    s.add_argument("--gasto-mes", type=float)
    s.add_argument("--alegado-dia", type=float, help="resultados por dia que a Meta atribui à campanha")
    s.add_argument("--proprio", help="o seu registro (CSV) para tirar a média de antes")
    s.add_argument("--media-dia", type=float, help="ou a média por dia do seu registro, à mão")
    comuns(s)
    s = sub.add_parser("pausa", help="a leitura do teste da pausa")
    s.add_argument("arquivo")
    s.add_argument("--antes", required=True)
    s.add_argument("--durante", required=True)
    s.add_argument("--depois")
    s.add_argument("--gasto-mes", type=float)
    s.add_argument("--alegado-dia", type=float)
    s.add_argument("--meta", help="exportação do Gerenciador por dia, para tirar a alegação")
    s.add_argument("--col-meta", help="coluna de resultados na exportação da Meta, se o palpite errar")
    s.add_argument("--valor-contato", type=float)
    s.add_argument("--fechamento", type=float, help="de cada contato, quantos viram venda (0,3 = 30%%)")
    s.add_argument("--margem", type=float, help="margem de uma venda, em reais")
    comuns(s)
    s = sub.add_parser("rastreio", help="a Meta contra o seu registro, semana a semana")
    s.add_argument("--meta", required=True)
    s.add_argument("--proprio", required=True)
    s.add_argument("--de")
    s.add_argument("--ate")
    s.add_argument("--col-meta")
    s.add_argument("--col-data-meta")
    s.add_argument("--so-anuncio", action="store_true", help="o seu registro já está filtrado só pelo que veio do anúncio")
    comuns(s)
    a = p.parse_args()
    {"plano": cmd_plano, "pausa": cmd_pausa, "rastreio": cmd_rastreio}[a.cmd](a)


if __name__ == "__main__":
    main()
