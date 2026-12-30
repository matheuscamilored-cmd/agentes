#!/usr/bin/env python3
"""ATENA · revisar.py — cartões de revisão e calendário espaçado a partir do curso.json.

Uso:
  python3 ATENA/scripts/revisar.py curso.json --saida pasta/ [--inicio 2027-01-04] [--reter 90] [--ritmo 2]
  python3 ATENA/scripts/revisar.py --testar

Gera:
  cartoes.tsv      frente, verso (resposta + por quê) e etiquetas; o Anki importa direto (Arquivo > Importar),
                   e qualquer planilha abre. As perguntas vêm de "questoes" das avaliações e de "cartoes" das aulas.
  calendario.csv   em que dia cada módulo é liberado (um a cada --ritmo dias) e em que dias cada um volta para
                   revisão curta, até o dia em que a pessoa precisa lembrar (--reter dias depois do fim do módulo).
  lembretes.txt    o texto de cada lembrete (e-mail, WhatsApp da comunidade, aviso da plataforma), uma pergunta
                   para responder sem olhar, nunca "reveja a aula".

A régua do espaçamento (Cepeda et al., 2008, Psychological Science): o melhor intervalo cresce com o tempo que se
quer lembrar, mas cai como fração dele: ~20% a 40% para lembrar daqui a 1 semana, ~5% a 10% para 1 ano. A casa usa
o 1º intervalo = 25% (até 7 dias), 15% (até 30), 10% (até 180) ou 7% (mais), no mínimo 1 dia, e depois dobra até
chegar ao dia de lembrar. Ideia dos cartões no formato do Anki (genanki, MIT, e FSRS, MIT), recriada sem código
de fora: TSV puro, sem banco do Anki.
"""
import csv
import datetime
import json
import os
import sys


def primeiro_intervalo(reter):
    frac = 0.25 if reter <= 7 else 0.15 if reter <= 30 else 0.10 if reter <= 180 else 0.07
    return max(1, round(reter * frac))


def dias_de_revisao(reter):
    """Dias (contados do fim do módulo) em que o conteúdo volta, crescendo até o dia de lembrar."""
    dias, g = [], primeiro_intervalo(reter)
    d = g
    while d < reter:
        dias.append(d)
        g *= 2
        d += g
    dias.append(reter)
    return dias


def cartoes(curso):
    saida = []
    for m in curso.get("modulos", []):
        for a in m.get("aulas", []):
            for c in a.get("cartoes", []):
                saida.append((c["frente"], c["verso"], f"{m.get('id')} {a.get('id')}"))
        for q in (m.get("avaliacao") or {}).get("questoes", []):
            verso = q.get("resposta", "")
            if q.get("explicacao"):
                verso += " — por quê: " + q["explicacao"]
            saida.append((q["pergunta"], verso, f"{m.get('id')} {q.get('objetivo', '')}".strip()))
    return saida


def calendario(curso, inicio, reter, ritmo):
    linhas = []
    for i, m in enumerate(curso.get("modulos", [])):
        libera = inicio + datetime.timedelta(days=i * ritmo)
        fim = libera + datetime.timedelta(days=ritmo - 1 if ritmo > 1 else 0)
        linhas.append((libera.isoformat(), m.get("id"), "liberar", m.get("titulo", "")))
        for d in dias_de_revisao(reter):
            linhas.append(((fim + datetime.timedelta(days=d)).isoformat(), m.get("id"), f"revisar (+{d} d)",
                           m.get("titulo", "")))
    return sorted(linhas)


def lembretes(curso, cal):
    por_mod = {}
    for f, v, tags in cartoes(curso):
        por_mod.setdefault(tags.split()[0], []).append(f)
    texto, uso = [], {}
    for data, mid, acao, titulo in cal:
        if not acao.startswith("revisar"):
            continue
        qs = por_mod.get(mid) or [f"Sem olhar: qual é a ideia principal de '{titulo}'?"]
        k = uso.get(mid, 0)
        uso[mid] = k + 1
        texto.append(f"{data} · {mid} · Responda sem olhar (30 segundos): {qs[k % len(qs)]}")
    return texto


def gerar(curso, saida, inicio, reter=90, ritmo=2):
    os.makedirs(saida, exist_ok=True)
    cs = cartoes(curso)
    with open(os.path.join(saida, "cartoes.tsv"), "w", encoding="utf-8", newline="") as fh:
        fh.write("#separator:tab\n#html:false\n#tags column:3\n")
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        for f, v, t in cs:
            w.writerow([f, v, t.replace(" ", " ")])
    cal = calendario(curso, inicio, reter, ritmo)
    with open(os.path.join(saida, "calendario.csv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["data", "modulo", "acao", "titulo"])
        w.writerows(cal)
    lem = lembretes(curso, cal)
    with open(os.path.join(saida, "lembretes.txt"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lem) + "\n")
    return {"cartoes": len(cs), "eventos": len(cal), "lembretes": len(lem),
            "revisoes_por_modulo": dias_de_revisao(reter)}


def testar():
    import tempfile
    ok, total = 0, 0

    def t(nome, cond):
        nonlocal ok, total
        total += 1
        ok += bool(cond)
        print(("ok   " if cond else "FALHOU"), nome)

    t("lembrar em 7 dias: 1º intervalo 2 dias", primeiro_intervalo(7) == 2)
    t("lembrar em 1 ano: 1º intervalo 26 dias (7%)", primeiro_intervalo(365) == 26)
    t("intervalos crescem e terminam no dia de lembrar", dias_de_revisao(90) == [9, 27, 63, 90])
    t("nunca menos de 1 dia", primeiro_intervalo(2) == 1)
    curso = {"modulos": [
        {"id": "M1", "titulo": "Nota", "aulas": [{"id": "A1", "cartoes": [{"frente": "Tomador é?", "verso": "Quem compra"}]}],
         "avaliacao": {"questoes": [{"pergunta": "Vence quando?", "resposta": "Dia 20", "explicacao": "regra do DAS",
                                     "objetivo": "O2"}]}},
        {"id": "M2", "titulo": "DAS", "aulas": []}]}
    with tempfile.TemporaryDirectory() as d:
        r = gerar(curso, d, datetime.date(2027, 1, 4), 30, 2)
        tsv = open(os.path.join(d, "cartoes.tsv"), encoding="utf-8").read()
        t("2 cartões, com o porquê no verso", r["cartoes"] == 2 and "por quê: regra do DAS" in tsv)
        t("cabeçalho que o Anki entende", tsv.startswith("#separator:tab"))
        cal = open(os.path.join(d, "calendario.csv"), encoding="utf-8").read()
        t("M2 liberado 2 dias depois do M1", "2027-01-06,M2,liberar" in cal)
        lem = open(os.path.join(d, "lembretes.txt"), encoding="utf-8").read()
        t("lembrete é pergunta, não 'reveja a aula'", "Responda sem olhar" in lem and "reveja" not in lem.lower())
        t("módulo sem pergunta ganha pergunta genérica", "ideia principal de 'DAS'" in lem)
    print(f"{ok}/{total} testes passaram")
    return ok == total


def main(argv):
    if "--testar" in argv:
        return 0 if testar() else 1

    def opc(nome, padrao):
        return argv[argv.index(nome) + 1] if nome in argv else padrao
    saida = opc("--saida", "revisao")
    inicio = datetime.date.fromisoformat(opc("--inicio", datetime.date.today().isoformat()))
    reter, ritmo = int(opc("--reter", 90)), int(opc("--ritmo", 2))
    vals = {saida, str(inicio), str(reter), str(ritmo), opc("--inicio", "")}
    args = [a for a in argv if not a.startswith("--") and a not in vals]
    if not args:
        print(__doc__)
        return 2
    with open(args[0], encoding="utf-8") as fh:
        curso = json.load(fh)
    r = gerar(curso, saida, inicio, reter, ritmo)
    print(f"{r['cartoes']} cartões, {r['eventos']} datas no calendário, {r['lembretes']} lembretes em {saida}/; "
          f"cada módulo volta {len(r['revisoes_por_modulo'])} vezes: +{', +'.join(map(str, r['revisoes_por_modulo']))} dias")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
