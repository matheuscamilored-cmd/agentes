#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ÁRTEMIS · farejar.py · v1.0 (26/11/2026)

O que a ÁRTEMIS não faz de cabeça (regra 13.12 do DÉDALO). Python puro, sem bibliotecas de fora e SEM REDE:
o script nunca abre página, nunca envia mensagem e nunca grava fora do arquivo de saída que você deu.

  nota       calcula a nota 0 a 100 de um cliente possível pelas 5 notas de 0 a 5
             (dor 25, encaixe 25, momento 20, alcance 15, prova 15) e diz a faixa.
  conferir   confere a lista (JSON) antes de ela ir ao Matheus: campos obrigatórios, link http(s) de verdade,
             data, nota batendo com as 5 notas, faixa, sinal citado, repetidos, abertura de até 90 palavras com
             uma pergunta só, dado pessoal proibido (CPF, telefone, e-mail pessoal, endereço, traço sensível),
             frase que finge envio ou interesse, e quantos cabem no modo. Devolve OK, AVISO ou BARRAR.
  relatorio  gera a página HTML da lista (claro e escuro, imprime bem), com todo texto escapado.
             Só gera de lista que passou no conferir sem BARRAR.

Uso:
  python3 ARTEMIS/scripts/farejar.py nota --dor 5 --encaixe 4 --momento 3 --alcance 4 --prova 4
  python3 ARTEMIS/scripts/farejar.py conferir lista.json [--json]
  python3 ARTEMIS/scripts/farejar.py relatorio lista.json saida.html
  python3 ARTEMIS/scripts/farejar.py --testar        (tem que terminar em "0 falha(s)")

Saída do conferir: 0 OK, 1 AVISO, 2 BARRAR, 3 erro (erro também barra).
A ideia da nota ponderada e das 5 frentes de busca vem da skill "first-customer-finder"
(carolinacherry/claude-first-customer-finder-skill, licença MIT, Daniel An). Este código é da casa.
"""

import argparse
import datetime as dt
import html
import json
import re
import sys
from urllib.parse import urlparse

VERSAO = "1.0 (26/11/2026)"

PESOS = {"dor": 25, "encaixe": 25, "momento": 20, "alcance": 15, "prova": 15}
FRENTES = ("pedido", "dor", "gambiarra", "troca", "momento")
ESTAGIOS = ("pronto para comprar", "sabe da dor", "momento certo", "encaixe sem prova")
MODOS = {"rapido": 5, "padrao": 10, "fundo": 20, "parceiros": 10, "empresas": 10, "comunidade": 10}
NOTA_MINIMA = 50
TOLERANCIA = 2  # pontos de diferença aceitos entre a nota escrita e a calculada (arredondamento)
MAX_PALAVRAS = 90
DIAS_VELHO = 365

CAMPOS = ("nome", "tipo", "estagio", "frente", "nota", "notas", "sinal", "prova", "por_que_encaixa",
          "por_que_agora", "fonte", "canal", "abertura")
CAMPOS_FONTE = ("titulo", "url", "tipo", "data")

# Dado pessoal que nunca entra na lista (LGPD; seção 4 do prompt).
PROIBIDO = [
    ("CPF", re.compile(r"\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b")),
    ("telefone", re.compile(r"(?:\+?55\s*)?\(?\b\d{2}\)?\s*9?\d{4}[-\s]?\d{4}\b")),
    ("e-mail pessoal", re.compile(r"\b[\w.+-]+@(?:gmail|hotmail|outlook|yahoo|icloud|bol|uol|terra|live)\.[a-z.]+\b", re.I)),
    ("endereço", re.compile(r"\b(?:rua|avenida|av\.|travessa|alameda)\s+[A-ZÁÉÍÓÚÂÊÔÃÕÇ][^,\n]{2,40},?\s*n?º?\s*\d+", re.I)),
]
SENSIVEL = re.compile(
    r"\b(depress\w*|ansiedade|diabet\w*|c[âa]ncer|gr[áa]vida|gravidez|hiv|endividad\w*|falid\w*|"
    r"evang[ée]lic\w*|cat[óo]lic\w*|umbanda|candombl[ée]|gay|l[ée]sbica|trans\b|petista|bolsonarista|"
    r"esquerdista|direitista)\b", re.I)
FINGE = re.compile(
    r"\b(mensagem enviada|j[áa] enviei|j[áa] mandei|enviado com sucesso|est[áa] interessad[oa]|"
    r"quer comprar|vai comprar|confirmou interesse|aceitou)\b", re.I)


def nota(notas):
    """Nota 0 a 100 pelas 5 notas de 0 a 5."""
    total = 0.0
    for k, peso in PESOS.items():
        v = notas.get(k)
        if not isinstance(v, (int, float)) or isinstance(v, bool) or v < 0 or v > 5:
            raise ValueError(f"nota '{k}' tem que ser um número de 0 a 5")
        total += v / 5 * peso
    return round(total)


def faixa(n):
    if n >= 80:
        return "forte: falar primeiro"
    if n >= 65:
        return "promissor: validar rápido"
    if n >= 50:
        return "possível: falta um sinal"
    return "fora da lista principal"


def palavras(t):
    return len(re.findall(r"\S+", t or ""))


def url_ok(u):
    try:
        p = urlparse(u)
    except Exception:
        return False
    return p.scheme in ("http", "https") and bool(p.netloc) and "." in p.netloc and " " not in u


def data_ok(d, hoje):
    if d == "sem data":
        return True, None
    try:
        x = dt.date.fromisoformat(d)
    except Exception:
        return False, None
    if x > hoje:
        return False, None
    return True, (hoje - x).days


def conferir(lista, hoje=None):
    hoje = hoje or dt.date.today()
    achados = []

    def add(nivel, onde, msg):
        achados.append({"nivel": nivel, "onde": onde, "msg": msg})

    if not isinstance(lista, dict):
        add("BARRAR", "lista", "o arquivo tem que ser um objeto JSON")
        return achados
    for k in ("produto", "cliente_ideal", "modo", "clientes"):
        if k not in lista:
            add("BARRAR", "lista", f"falta '{k}'")
    modo = lista.get("modo", "padrao")
    if modo not in MODOS:
        add("BARRAR", "lista", f"modo '{modo}' não existe ({', '.join(MODOS)})")
    clientes = lista.get("clientes") or []
    if not isinstance(clientes, list):
        add("BARRAR", "lista", "'clientes' tem que ser uma lista")
        return achados
    if modo in MODOS and len(clientes) > MODOS[modo]:
        add("AVISO", "lista", f"{len(clientes)} clientes no modo {modo} (cabem {MODOS[modo]}): corte os de nota menor")
    if not clientes:
        add("AVISO", "lista", "lista vazia: diga por que (pouco sinal público, nicho fechado) em vez de inventar")
    vistos_url, vistos_nome = {}, {}
    for i, c in enumerate(clientes, 1):
        onde = f"cliente {i}"
        if not isinstance(c, dict):
            add("BARRAR", onde, "não é um objeto")
            continue
        onde = f"cliente {i} ({str(c.get('nome', '?'))[:40]})"
        for k in CAMPOS:
            if k not in c or c[k] in (None, ""):
                add("BARRAR", onde, f"falta '{k}'")
        f = c.get("fonte") or {}
        if isinstance(f, dict):
            for k in CAMPOS_FONTE:
                if not f.get(k):
                    add("BARRAR", onde, f"falta 'fonte.{k}'")
            u = f.get("url", "")
            if u and not url_ok(u):
                add("BARRAR", onde, "link da fonte não é um endereço http(s) válido")
            if f.get("aberta") is not True:
                add("BARRAR", onde, "fonte não marcada como aberta e lida ('aberta': true): trecho de busca não é prova")
            d = f.get("data")
            if d:
                ok, dias = data_ok(d, hoje)
                if not ok:
                    add("BARRAR", onde, "data da fonte inválida ou no futuro (AAAA-MM-DD ou 'sem data')")
                elif dias is not None and dias > DIAS_VELHO and (c.get("notas") or {}).get("momento", 0) > 2:
                    add("AVISO", onde, f"sinal de {dias} dias com nota de momento acima de 2: baixe o momento e mostre a data")
            if u:
                chave = u.split("#")[0].rstrip("/").lower()
                if chave in vistos_url:
                    add("AVISO", onde, f"mesmo link do cliente {vistos_url[chave]}: junte os dois")
                vistos_url.setdefault(chave, i)
        elif "fonte" in c:
            add("BARRAR", onde, "'fonte' tem que ser um objeto")
        nm = str(c.get("nome", "")).strip().lower()
        if nm:
            if nm in vistos_nome:
                add("AVISO", onde, f"mesmo nome do cliente {vistos_nome[nm]}: junte os dois")
            vistos_nome.setdefault(nm, i)
        if c.get("estagio") and c["estagio"] not in ESTAGIOS:
            add("BARRAR", onde, f"estágio '{c['estagio']}' não existe ({'; '.join(ESTAGIOS)})")
        if c.get("frente") and c["frente"] not in FRENTES:
            add("BARRAR", onde, f"frente '{c['frente']}' não existe ({', '.join(FRENTES)})")
        if c.get("estagio") == "encaixe sem prova":
            add("BARRAR", onde, "encaixe sem prova não entra na lista principal (vai em 'padroes')")
        ns = c.get("notas")
        calc = None
        if isinstance(ns, dict):
            try:
                calc = nota(ns)
            except ValueError as e:
                add("BARRAR", onde, str(e))
        n = c.get("nota")
        if calc is not None and isinstance(n, (int, float)) and not isinstance(n, bool):
            if abs(n - calc) > TOLERANCIA:
                add("BARRAR", onde, f"nota {n} não bate com as 5 notas (dá {calc})")
            if calc < NOTA_MINIMA:
                add("BARRAR", onde, f"nota {calc} abaixo de {NOTA_MINIMA}: fora da lista principal")
        ab = c.get("abertura", "") or ""
        if palavras(ab) > MAX_PALAVRAS:
            add("BARRAR", onde, f"abertura com {palavras(ab)} palavras (máximo {MAX_PALAVRAS})")
        if ab and ab.count("?") != 1:
            add("AVISO", onde, f"abertura com {ab.count('?')} perguntas: termine com uma pergunta só, fácil de responder")
        texto = " ".join(str(c.get(k, "")) for k in ("sinal", "prova", "por_que_encaixa", "por_que_agora",
                                                        "abertura", "canal", "cuidado"))
        for nome_p, rx in PROIBIDO:
            if rx.search(texto):
                add("BARRAR", onde, f"{nome_p} no texto: dado pessoal nunca entra na lista")
        m = SENSIVEL.search(texto)
        if m:
            add("BARRAR", onde, "traço sensível (saúde, dinheiro, religião, orientação ou política) usado no texto")
        if FINGE.search(texto):
            add("BARRAR", onde, "frase que finge envio ou interesse: é cliente POSSÍVEL, por sinal público")
        if str(c.get("tipo", "")).lower() in ("pessoa", "pessoa física") and c.get("canal", "") and \
                re.search(r"whats|telefone|e-?mail", str(c.get("canal")), re.I):
            add("AVISO", onde, "pessoa física: o canal natural é responder onde ela escreveu, não WhatsApp nem e-mail")
    return achados


def veredito(achados):
    niveis = {a["nivel"] for a in achados}
    return "BARRAR" if "BARRAR" in niveis else ("AVISO" if "AVISO" in niveis else "OK")


ESTILO = """
:root{--bg:#f7f7f5;--card:#fff;--tx:#1c1d21;--mut:#5d6170;--ln:#e3e3df;--ac:#0f766e;--ok:#15803d;--av:#b45309;--no:#b91c1c}
@media (prefers-color-scheme:dark){:root{--bg:#121417;--card:#1b1e23;--tx:#ececec;--mut:#a3a8b4;--ln:#2c3038;--ac:#5eead4;--ok:#4ade80;--av:#fbbf24;--no:#f87171}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--tx);font:16px/1.5 system-ui,sans-serif}
main{max-width:920px;margin:0 auto;padding:24px 16px}h1{font-size:1.6rem;margin:0 0 4px}h2{font-size:1.15rem;margin:28px 0 8px}
.mut{color:var(--mut)}.card{background:var(--card);border:1px solid var(--ln);border-radius:12px;padding:16px;margin:12px 0}
.top{display:flex;justify-content:space-between;gap:12px;align-items:baseline;flex-wrap:wrap}
.nota{font-weight:700;font-size:1.3rem;color:var(--ac)}.tag{display:inline-block;border:1px solid var(--ln);border-radius:99px;padding:0 10px;font-size:.85rem;margin-right:6px}
a{color:var(--ac);word-break:break-all}blockquote{margin:8px 0;padding:8px 12px;border-left:3px solid var(--ac);background:var(--bg);border-radius:6px}
table{border-collapse:collapse;width:100%;font-size:.9rem}td,th{border-bottom:1px solid var(--ln);padding:4px 6px;text-align:left}
@media print{body{background:#fff;color:#000}.card{break-inside:avoid}}
"""


def relatorio(lista):
    e = lambda x: html.escape(str(x if x is not None else ""))
    cl = sorted(lista.get("clientes", []), key=lambda c: -(c.get("nota") or 0))
    partes = [f"<!doctype html><html lang='pt-BR'><head><meta charset='utf-8'>"
              f"<meta name='viewport' content='width=device-width,initial-scale=1'>"
              f"<title>Clientes possíveis · {e(lista.get('produto'))}</title><style>{ESTILO}</style></head><body><main>",
              f"<h1>Clientes possíveis · {e(lista.get('produto'))}</h1>",
              f"<p class='mut'>Cliente ideal: {e(lista.get('cliente_ideal'))} · modo {e(lista.get('modo'))} · "
              f"{e(lista.get('data', ''))} · {len(cl)} na lista</p>"]
    if lista.get("resumo"):
        partes.append(f"<p>{e(lista['resumo'])}</p>")
    partes.append("<h2>A lista</h2>")
    for c in cl:
        f = c.get("fonte") or {}
        ns = c.get("notas") or {}
        partes.append(
            "<section class='card'><div class='top'>"
            f"<strong>{e(c.get('nome'))}</strong><span class='nota'>{e(c.get('nota'))}</span></div>"
            f"<p><span class='tag'>{e(c.get('estagio'))}</span><span class='tag'>{e(c.get('frente'))}</span>"
            f"<span class='tag'>{e(faixa(c.get('nota') or 0))}</span></p>"
            f"<p><b>Sinal:</b> {e(c.get('sinal'))}</p><p><b>Por que encaixa:</b> {e(c.get('por_que_encaixa'))}</p>"
            f"<p><b>Por que agora:</b> {e(c.get('por_que_agora'))}</p>"
            f"<p><b>Fonte:</b> <a href='{e(f.get('url'))}' rel='noopener noreferrer nofollow' target='_blank'>"
            f"{e(f.get('titulo'))}</a> <span class='mut'>({e(f.get('tipo'))}, {e(f.get('data'))})</span></p>"
            f"<p><b>Por onde falar:</b> {e(c.get('canal'))}</p>"
            f"<blockquote>{e(c.get('abertura'))}</blockquote>"
            + (f"<p class='mut'><b>Cuidado:</b> {e(c.get('cuidado'))}</p>" if c.get("cuidado") else "")
            + "<table><tr>" + "".join(f"<th>{e(k)}</th>" for k in PESOS) + "</tr><tr>"
            + "".join(f"<td>{e(ns.get(k))}</td>" for k in PESOS) + "</tr></table></section>")
    if lista.get("padroes"):
        partes.append("<h2>O que se repete</h2>")
        for p in lista["padroes"]:
            partes.append(f"<div class='card'><b>{e(p.get('titulo'))}</b> ({e(p.get('quantos'))})<br>{e(p.get('leitura'))}</div>")
    if lista.get("plano_7_dias"):
        partes.append("<h2>Plano de 7 dias</h2><ol>" + "".join(f"<li>{e(x)}</li>" for x in lista["plano_7_dias"]) + "</ol>")
    partes.append("<h2>Limites</h2><ul><li>Clientes possíveis por sinal público, não compradores confirmados.</li>"
                  "<li>Nada foi enviado: cada mensagem sai pelo Matheus, uma por vez, depois de reler a fonte.</li></ul>")
    partes.append("</main></body></html>")
    return "\n".join(partes)


# ---------------------------------------------------------------- testes

def _exemplo():
    return {
        "produto": "Agenda Fácil", "cliente_ideal": "dono de estúdio de pilates", "modo": "padrao", "data": "2026-11-26",
        "clientes": [{
            "nome": "Estúdio Exemplo", "tipo": "empresa", "estagio": "sabe da dor", "frente": "dor",
            "nota": 85, "notas": {"dor": 5, "encaixe": 4, "momento": 4, "alcance": 4, "prova": 4},
            "sinal": "A dona contou num fórum público que remarca aulas à mão toda semana.",
            "prova": "Post em primeira pessoa com o tempo que gasta.",
            "por_que_encaixa": "O produto remarca e avisa sozinho.",
            "por_que_agora": "Post de três semanas, pedindo dica.",
            "fonte": {"titulo": "Como vocês remarcam aulas?", "url": "https://forum.example.com/t/123",
                      "tipo": "fórum público", "data": "2026-11-05", "aberta": True},
            "canal": "responder no próprio tópico",
            "abertura": "Vi sua pergunta sobre remarcar aulas no fórum. Fiz um app que remarca e avisa a aluna sozinho. Posso te mostrar em dois minutos se ainda faz sentido?"}]}


def testar():
    falhas = 0
    hoje = dt.date(2026, 11, 26)

    def caso(nome, cond):
        nonlocal falhas
        print(("ok    " if cond else "FALHA ") + nome)
        if not cond:
            falhas += 1

    def com(alt):
        x = _exemplo()
        alt(x["clientes"][0])
        return veredito(conferir(x, hoje))

    caso("nota máxima dá 100", nota({k: 5 for k in PESOS}) == 100)
    caso("nota zero dá 0", nota({k: 0 for k in PESOS}) == 0)
    caso("nota do exemplo dá 85", nota(_exemplo()["clientes"][0]["notas"]) == 85)
    caso("nota fora de 0..5 dá erro", _erro(lambda: nota({**{k: 3 for k in PESOS}, "dor": 6})))
    caso("nota booleana dá erro", _erro(lambda: nota({**{k: 3 for k in PESOS}, "dor": True})))
    caso("faixas", faixa(80).startswith("forte") and faixa(65).startswith("promissor")
         and faixa(50).startswith("possível") and faixa(49).startswith("fora"))
    caso("exemplo passa OK", veredito(conferir(_exemplo(), hoje)) == "OK")
    caso("nota que não bate barra", com(lambda c: c.update(nota=95)) == "BARRAR")
    caso("nota abaixo de 50 barra", com(lambda c: c.update(nota=30, notas={k: 1.5 for k in PESOS})) == "BARRAR")
    caso("link sem http barra", com(lambda c: c["fonte"].update(url="forum.example.com/t/1")) == "BARRAR")
    caso("link javascript barra", com(lambda c: c["fonte"].update(url="javascript:alert(1)")) == "BARRAR")
    caso("fonte não aberta barra", com(lambda c: c["fonte"].pop("aberta")) == "BARRAR")
    caso("data no futuro barra", com(lambda c: c["fonte"].update(data="2027-01-01")) == "BARRAR")
    caso("'sem data' vale", com(lambda c: c["fonte"].update(data="sem data")) == "OK")
    caso("sinal velho com momento alto avisa", com(lambda c: c["fonte"].update(data="2024-01-01")) == "AVISO")
    caso("CPF barra", com(lambda c: c.update(sinal="CPF 123.456.789-09 citado")) == "BARRAR")
    caso("telefone barra", com(lambda c: c.update(canal="ligar (11) 98765-4321")) == "BARRAR")
    caso("e-mail pessoal barra", com(lambda c: c.update(canal="fulana@gmail.com")) == "BARRAR")
    caso("endereço barra", com(lambda c: c.update(prova="mora na Rua das Flores, 120")) == "BARRAR")
    caso("traço sensível barra", com(lambda c: c.update(por_que_agora="ela está com depressão")) == "BARRAR")
    caso("fingir envio barra", com(lambda c: c.update(cuidado="mensagem enviada ontem")) == "BARRAR")
    caso("fingir interesse barra", com(lambda c: c.update(sinal="está interessada no app")) == "BARRAR")
    caso("abertura longa barra", com(lambda c: c.update(abertura=("palavra " * 91) + "?")) == "BARRAR")
    caso("abertura sem pergunta avisa", com(lambda c: c.update(abertura="Oi, vi seu post.")) == "AVISO")
    caso("estágio inventado barra", com(lambda c: c.update(estagio="quente")) == "BARRAR")
    caso("encaixe sem prova barra", com(lambda c: c.update(estagio="encaixe sem prova")) == "BARRAR")
    caso("frente inventada barra", com(lambda c: c.update(frente="palpite")) == "BARRAR")
    caso("campo faltando barra", com(lambda c: c.pop("por_que_agora")) == "BARRAR")
    x = _exemplo()
    x["clientes"].append(json.loads(json.dumps(x["clientes"][0])))
    caso("repetido avisa", veredito(conferir(x, hoje)) == "AVISO")
    x = _exemplo()
    x["modo"] = "rapido"
    x["clientes"] = [json.loads(json.dumps(x["clientes"][0])) for _ in range(6)]
    for j, c in enumerate(x["clientes"]):
        c["nome"] += f" {j}"
        c["fonte"]["url"] += f"{j}"
    caso("mais clientes que o modo avisa", veredito(conferir(x, hoje)) == "AVISO")
    caso("modo inventado barra", veredito(conferir({**_exemplo(), "modo": "turbo"}, hoje)) == "BARRAR")
    caso("pessoa física por WhatsApp avisa",
         com(lambda c: c.update(tipo="pessoa", canal="chamar no WhatsApp da página")) == "AVISO")
    caso("lista que não é objeto barra", veredito(conferir([], hoje)) == "BARRAR")
    x = _exemplo()
    x["clientes"][0]["nome"] = "<script>alert(1)</script>"
    x["clientes"][0]["fonte"]["url"] = "https://a.example.com/?q='><img src=x onerror=alert(1)>"
    h = relatorio(x)
    caso("relatório escapa o texto", "<script>alert" not in h and "onerror=alert(1)>" not in h)
    caso("relatório tem tema escuro e meta viewport", "prefers-color-scheme:dark" in h and "viewport" in h)
    print(f"\n{falhas} falha(s)")
    return falhas


def _erro(f):
    try:
        f()
    except ValueError:
        return True
    return False


def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]
    if argv[:1] == ["--testar"]:
        return 1 if testar() else 0
    p = argparse.ArgumentParser(prog="farejar.py", description="ÁRTEMIS · conferir a lista de clientes possíveis · v" + VERSAO)
    sub = p.add_subparsers(dest="cmd", required=True)
    n = sub.add_parser("nota")
    for k in PESOS:
        n.add_argument("--" + k, type=float, required=True)
    c = sub.add_parser("conferir")
    c.add_argument("arquivo")
    c.add_argument("--json", action="store_true")
    r = sub.add_parser("relatorio")
    r.add_argument("arquivo")
    r.add_argument("saida")
    a = p.parse_args(argv)
    try:
        if a.cmd == "nota":
            v = nota({k: getattr(a, k) for k in PESOS})
            print(f"nota {v} · {faixa(v)}")
            return 0
        with open(a.arquivo, encoding="utf-8") as fh:
            lista = json.load(fh)
        ach = conferir(lista)
        ver = veredito(ach)
        if a.cmd == "conferir":
            if a.json:
                print(json.dumps({"veredito": ver, "achados": ach}, ensure_ascii=False, indent=2))
            else:
                for x in ach:
                    print(f"{x['nivel']:6} {x['onde']}: {x['msg']}")
                print(f"\nVeredito: {ver}")
            return {"OK": 0, "AVISO": 1, "BARRAR": 2}[ver]
        if ver == "BARRAR":
            print("A lista não passou no conferir (BARRAR): relatório não gerado.", file=sys.stderr)
            return 2
        with open(a.saida, "w", encoding="utf-8") as fh:
            fh.write(relatorio(lista))
        print(f"Relatório: {a.saida} ({ver})")
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())
