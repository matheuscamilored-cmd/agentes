#!/usr/bin/env python3
"""Mercado de um jogo Roblox pelos números públicos do próprio Roblox (SELDON v1.4, seção 10.3).

Antes de o painel de personas ensaiar a reação a um jogo, o SELDON lê o mercado de verdade:
quem já faz isso, quanta gente está jogando agora, e a TAXA DE ACERTO DAS CÓPIAS
(dos jogos criados depois do sucesso que a ideia imita, quantos passaram de 100 e de 1.000 pessoas online).
Um sucesso com 40 mil pessoas prova que o público existe; não prova que um jogo novo pega parte dele.

Ideia adaptada da skill "roblox-market-research" do pacote grátis Roblox AI Skills, de SyphoDev
(youtube.com/@SyphoDev), lido em 29/12/2026 (commit cf6891a). Código reescrito pela casa.

Endereços públicos usados (sem chave, só leitura; lidos no pacote em 29/12/2026, [CONFERIR] na 1ª rodada):
  busca:   https://apis.roblox.com/search-api/omni-search?searchQuery=<termo>&sessionId=<uuid>&pageType=all
  jogos:   https://games.roblox.com/v1/games?universeIds=<até 50 ids>
  votos:   https://games.roblox.com/v1/games/votes?universeIds=<até 50 ids>
O Roblox limita pedidos (HTTP 429): o script espera e tenta de novo. Roda no PC do Matheus;
a nuvem do Claude não alcança esses endereços.

Uso, da raiz do repositório agentes (Python 3, sem instalar nada):
  python3 SELDON/scripts/roblox_mercado.py --busca "car tycoon" --busca "racing collect" \
      --nome "car|race|racing" --lider 1234567 --saida pesquisas/lumiverse_mercado
  python3 SELDON/scripts/roblox_mercado.py --jogos 111,222,333
  python3 SELDON/scripts/roblox_mercado.py --testar
  --lider  id do universo do sucesso imitado: a coorte é todo jogo achado criado DEPOIS dele
  --dias   sem --lider, a coorte é quem nasceu nos últimos N dias (padrão 120)
  --nome   expressão regular: só ficam os jogos cujo nome bate (o líder sempre fica)
  --tirar  id que a busca trouxe mas não é do grupo (repetível); os números são refeitos sem ele
Saída: tabela em texto (ou <saida>.md e <saida>.json), com a hora da leitura em UTC.
"""
import argparse
import json
import re
import statistics
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from datetime import date, datetime, timezone

AGENTE = {"User-Agent": "agentes-seldon/1.4"}


def pegar(url, tentativas=5):
    pedido = urllib.request.Request(url, headers=AGENTE)
    for n in range(tentativas):
        try:
            with urllib.request.urlopen(pedido, timeout=25) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code != 429 or n == tentativas - 1:
                raise
            time.sleep(4 * 2 ** n)


def buscar(termo, paginas=2):
    sessao, achados, ficha = uuid.uuid4(), {}, ""
    for _ in range(paginas):
        url = ("https://apis.roblox.com/search-api/omni-search?searchQuery="
               f"{urllib.parse.quote(termo)}&sessionId={sessao}&pageType=all")
        if ficha:
            url += "&pageToken=" + urllib.parse.quote(ficha)
        d = pegar(url)
        for grupo in d.get("searchResults", []):
            for c in grupo.get("contents", []):
                if c.get("contentType") == "Game" and c.get("universeId"):
                    achados[int(c["universeId"])] = c.get("rootPlaceId")
        ficha = d.get("nextPageToken") or ""
        if not ficha:
            break
    return achados


def ler_jogos(ids):
    jogos, votos = {}, {}
    ids = list(ids)
    for i in range(0, len(ids), 50):
        parte = ",".join(map(str, ids[i:i + 50]))
        jogos.update({d["id"]: d for d in pegar(f"https://games.roblox.com/v1/games?universeIds={parte}")["data"]})
        votos.update({d["id"]: d for d in pegar(f"https://games.roblox.com/v1/games/votes?universeIds={parte}")["data"]})
    return jogos, votos


def dia(texto):
    return datetime.fromisoformat(texto[:10]).date()


def montar(jogos, votos, hoje, nome=None, lider=None, dias=120):
    """Linhas por jogo e o resumo do mercado. Puro (sem rede), para o --testar."""
    padrao = re.compile(nome, re.I) if nome else None
    linhas = []
    for u, d in jogos.items():
        if padrao and not padrao.search(d.get("name", "")) and u != lider:
            continue
        v = votos.get(u, {})
        sim, nao = v.get("upVotes", 0), v.get("downVotes", 0)
        idade = max(1, (hoje - dia(d["created"])).days)
        linhas.append({
            "universo": u, "nome": d.get("name", "").strip(), "online": d.get("playing", 0),
            "visitas": d.get("visits", 0), "visitas_por_dia": round(d.get("visits", 0) / idade),
            "curtidas_pct": round(100 * sim / max(1, sim + nao), 1), "votos": sim + nao,
            "criado": d["created"][:10], "atualizado": d["updated"][:10], "idade_dias": idade,
        })
    linhas.sort(key=lambda r: r["online"], reverse=True)
    if not linhas:
        return [], None
    total = sum(r["online"] for r in linhas) or 1
    chefe = next((r for r in linhas if r["universo"] == lider), None)
    if chefe:
        coorte = [r for r in linhas if r["universo"] != lider and dia(r["criado"]) > dia(chefe["criado"])]
        rotulo = f"criados depois de {chefe['nome']} ({chefe['criado']})"
    else:
        coorte = [r for r in linhas if r["idade_dias"] <= dias]
        rotulo = f"criados nos últimos {dias} dias"
    resumo = {
        "jogos": len(linhas), "online_total": sum(r["online"] for r in linhas),
        "maior": linhas[0]["nome"], "fatia_do_maior_pct": round(100 * linhas[0]["online"] / total, 1),
        "mediana_online": statistics.median(r["online"] for r in linhas),
        "com_100_ou_mais": sum(r["online"] >= 100 for r in linhas),
        "com_1000_ou_mais": sum(r["online"] >= 1000 for r in linhas),
        "coorte": rotulo, "coorte_n": len(coorte),
        "coorte_100_ou_mais": sum(r["online"] >= 100 for r in coorte),
        "coorte_1000_ou_mais": sum(r["online"] >= 1000 for r in coorte),
        "coorte_melhor": max(coorte, key=lambda r: r["online"])["nome"] if coorte else None,
    }
    n = resumo["coorte_n"]
    resumo["taxa_de_acerto"] = (f"{resumo['coorte_1000_ou_mais']} de {n} passaram de 1.000 online; "
                                f"{resumo['coorte_100_ou_mais']} de {n} passaram de 100") if n else "sem coorte"
    return linhas, resumo


def texto(linhas, resumo, lido_em, falhas=(), topo=25):
    s = [f"# Mercado no Roblox (lido em {lido_em}, números do próprio Roblox)", ""]
    for f in falhas:
        s.append(f"- FALHOU: {f}")
    s += [f"- {resumo['jogos']} jogos, {resumo['online_total']} pessoas online agora; mediana {resumo['mediana_online']:g}.",
          f"- O maior ({resumo['maior']}) tem {resumo['fatia_do_maior_pct']}% de quem está jogando.",
          f"- Com 100+ online: {resumo['com_100_ou_mais']}; com 1.000+: {resumo['com_1000_ou_mais']}.",
          f"- Taxa de acerto das cópias ({resumo['coorte']}): {resumo['taxa_de_acerto']}.",
          "- Atenção: só aparecem os que ainda estão na busca; a taxa real de fracasso é pior.", "",
          "| Jogo | Online | Visitas/dia | Curtidas | Criado | Atualizado |", "|---|---:|---:|---:|---|---|"]
    for r in linhas[:topo]:
        s.append(f"| {r['nome'][:40]} | {r['online']} | {r['visitas_por_dia']} | {r['curtidas_pct']}% "
                 f"| {r['criado']} | {r['atualizado']} |")
    return "\n".join(s)


def testar():
    hoje = date(2026, 12, 29)
    jogos = {
        1: {"id": 1, "name": "Car Spirit Racing", "playing": 40000, "visits": 50_000_000,
            "created": "2025-06-01T00:00:00Z", "updated": "2026-12-20T00:00:00Z"},
        2: {"id": 2, "name": "Car Spirit Racing 2", "playing": 1200, "visits": 900_000,
            "created": "2026-03-01T00:00:00Z", "updated": "2026-12-01T00:00:00Z"},
        3: {"id": 3, "name": "Neon Car Collect", "playing": 150, "visits": 80_000,
            "created": "2026-07-01T00:00:00Z", "updated": "2026-11-01T00:00:00Z"},
        4: {"id": 4, "name": "Racing Pets", "playing": 3, "visits": 900,
            "created": "2026-11-01T00:00:00Z", "updated": "2026-11-02T00:00:00Z"},
        5: {"id": 5, "name": "Obby Escape", "playing": 9000, "visits": 1_000_000,
            "created": "2026-10-01T00:00:00Z", "updated": "2026-12-01T00:00:00Z"},
        6: {"id": 6, "name": "Old Car Game", "playing": 50, "visits": 10_000,
            "created": "2024-01-01T00:00:00Z", "updated": "2024-02-01T00:00:00Z"},
    }
    votos = {1: {"upVotes": 900, "downVotes": 100}, 2: {"upVotes": 1, "downVotes": 3}}
    falhas = 0

    def checa(nome, cond):
        nonlocal falhas
        print(("ok    " if cond else "FALHA ") + nome)
        falhas += 0 if cond else 1

    linhas, r = montar(jogos, votos, hoje, nome="car|racing", lider=1)
    checa("o filtro de nome tira o jogo que não é do grupo", all(x["universo"] != 5 for x in linhas))
    checa("ordem por quem tem mais gente online", [x["universo"] for x in linhas] == [1, 2, 3, 6, 4])
    checa("coorte = só quem nasceu depois do líder", r["coorte_n"] == 3)
    checa("taxa de acerto das cópias", r["coorte_1000_ou_mais"] == 1 and r["coorte_100_ou_mais"] == 2)
    checa("fatia do maior", r["fatia_do_maior_pct"] == round(100 * 40000 / 41403, 1))
    checa("curtidas em %", linhas[0]["curtidas_pct"] == 90.0 and linhas[1]["curtidas_pct"] == 25.0)
    _, r2 = montar(jogos, votos, hoje, nome="car|racing", dias=120)
    checa("sem líder, coorte dos últimos 120 dias", r2["coorte_n"] == 1 and r2["coorte_melhor"] == "Racing Pets")
    vazio, nada = montar(jogos, votos, hoje, nome="zzz")
    checa("nada achado devolve vazio", vazio == [] and nada is None)
    checa("texto sai com a taxa e o aviso", "Taxa de acerto" in texto(linhas, r, "teste") and "pior" in texto(linhas, r, "teste"))
    print(f"\n{9 - falhas} de 9 testes passaram")
    return 1 if falhas else 0


def main():
    if "--testar" in sys.argv[1:]:
        return testar()
    ap = argparse.ArgumentParser(description="Mercado de um jogo Roblox pelos números públicos do Roblox.")
    ap.add_argument("--busca", action="append", default=[])
    ap.add_argument("--jogos", default="", help="ids de universo separados por vírgula")
    ap.add_argument("--nome", default="")
    ap.add_argument("--lider", type=int)
    ap.add_argument("--dias", type=int, default=120)
    ap.add_argument("--tirar", action="append", type=int, default=[])
    ap.add_argument("--paginas", type=int, default=2)
    ap.add_argument("--saida")
    a = ap.parse_args()
    ids = {int(x) for x in a.jogos.split(",") if x.strip()}
    if a.lider:
        ids.add(a.lider)
    falhas = []
    for termo in a.busca:
        try:
            ids.update(buscar(termo, a.paginas))
        except Exception as e:  # noqa: BLE001 - registra e segue com o resto
            falhas.append(f"busca {termo!r}: {e}")
        time.sleep(1)
    ids -= set(a.tirar)
    if not ids:
        print("Nenhum jogo para ler: passe --busca ou --jogos.", file=sys.stderr)
        return 2
    jogos, votos = ler_jogos(ids)
    lido = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    linhas, resumo = montar(jogos, votos, date.today(), a.nome or None, a.lider, a.dias)
    if not linhas:
        print("Nenhum jogo bateu: abra a --busca ou o --nome.", file=sys.stderr)
        return 1
    saida = texto(linhas, resumo, lido, falhas)
    if a.saida:
        with open(a.saida + ".md", "w", encoding="utf-8") as f:
            f.write(saida + "\n")
        with open(a.saida + ".json", "w", encoding="utf-8") as f:
            json.dump({"lido_em": lido, "falhas": falhas, "resumo": resumo, "jogos": linhas}, f,
                      ensure_ascii=False, indent=2)
    print(saida)
    return 0


if __name__ == "__main__":
    sys.exit(main())
