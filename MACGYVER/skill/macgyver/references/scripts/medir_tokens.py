#!/usr/bin/env python3
"""MACGYVER v1.0 - medir antes de cortar.

Conta o tamanho de arquivos em tokens (estimativa), mede a família de agentes
(prompt e SKILL.md de cada um) e faz a conta de uma sessão com e sem cache,
com e sem /clear entre tarefas. Não usa rede e não manda nada para fora.

Uso:
  python3 medir_tokens.py medir ARQUIVO [ARQUIVO ...] [--razao 3.5]
  python3 medir_tokens.py familia PASTA_DO_REPO [--razao 3.5] [--top 10]
  python3 medir_tokens.py sessao --modelo opus-5-5 --base 30000 --turnos 20 \
      --novos 3000 --saida 800 [--tarefas 3 --clear] [--ttl 1h|5m] [--pausas 1]
  python3 medir_tokens.py --testar

A contagem de tokens é ESTIMATIVA (caracteres / razão). A razão padrão 3,5 é
uma suposição para texto em português; para o número exato use a contagem de
tokens da API (gratuita, mas manda o texto ao provedor) ou o /context do
Claude Code. Diga sempre "estimativa" ao usar o número deste script.
"""
import argparse
import glob
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA_DADOS = os.path.join(os.path.dirname(AQUI), "dados")
RAZAO_PADRAO = 3.5
LIMITE_LINHAS_SKILL = 500      # boa prática oficial para o corpo do SKILL.md
LIMITE_TOKENS_SKILL = 5000     # "under 5k tokens" na visão geral das skills

RE_PROMPT = re.compile(r"^(?P<nome>.+?)_v(?P<a>\d+)_(?P<b>\d+)(?P<unif>_unificado)?\.md$")


def estimar_tokens(texto, razao=RAZAO_PADRAO):
    if razao <= 0:
        raise ValueError("razão precisa ser maior que zero")
    return int(round(len(texto) / razao))


def ler(caminho):
    with open(caminho, encoding="utf-8", errors="replace") as f:
        return f.read()


def medir_arquivo(caminho, razao=RAZAO_PADRAO):
    texto = ler(caminho)
    return {
        "arquivo": caminho,
        "bytes": len(texto.encode("utf-8")),
        "caracteres": len(texto),
        "linhas": texto.count("\n") + (0 if texto.endswith("\n") or not texto else 1),
        "tokens_estimados": estimar_tokens(texto, razao),
    }


def maior_prompt(pasta):
    """Acha o prompt de maior versão numa pasta de agente (v1.10 > v1.9).
    Prefere o _unificado quando existir na mesma versão (caso do Thomas)."""
    melhores = []
    for nome in os.listdir(pasta):
        m = RE_PROMPT.match(nome)
        if not m:
            continue
        chave = (int(m.group("a")), int(m.group("b")), 1 if m.group("unif") else 0)
        melhores.append((chave, nome))
    if not melhores:
        return None
    melhores.sort()
    return os.path.join(pasta, melhores[-1][1])


def medir_familia(repo, razao=RAZAO_PADRAO):
    linhas = []
    for pasta in sorted(glob.glob(os.path.join(repo, "*"))):
        if not os.path.isdir(pasta) or os.path.basename(pasta).startswith((".", "_")):
            continue
        prompt = maior_prompt(pasta)
        skills = sorted(glob.glob(os.path.join(pasta, "skill", "*", "SKILL.md")))
        if not skills:
            continue  # só pasta de agente (com skill); TREINAMENTO, avaliacoes etc. ficam de fora
        item = {"agente": os.path.basename(pasta)}
        if prompt:
            mp = medir_arquivo(prompt, razao)
            item["prompt"] = os.path.basename(prompt)
            item["prompt_tokens"] = mp["tokens_estimados"]
        if skills:
            ms = medir_arquivo(skills[0], razao)
            item["skill_linhas"] = ms["linhas"]
            item["skill_tokens"] = ms["tokens_estimados"]
            alertas = []
            if ms["linhas"] > LIMITE_LINHAS_SKILL:
                alertas.append(f"SKILL.md com {ms['linhas']} linhas (boa prática: até {LIMITE_LINHAS_SKILL})")
            if ms["tokens_estimados"] > LIMITE_TOKENS_SKILL:
                alertas.append(f"SKILL.md com ~{ms['tokens_estimados']} tokens carregados a cada acionamento (referência: até {LIMITE_TOKENS_SKILL})")
            item["alertas"] = alertas
        linhas.append(item)
    return linhas


def carregar_precos(pasta=PASTA_DADOS):
    arquivos = sorted(glob.glob(os.path.join(pasta, "precos_*.json")))
    if not arquivos:
        raise FileNotFoundError("nenhum dados/precos_AAAA_MM_DD.json encontrado")
    with open(arquivos[-1], encoding="utf-8") as f:
        dados = json.load(f)
    dados["_arquivo"] = os.path.basename(arquivos[-1])
    return dados


def conta_sessao(precos, modelo, base, turnos, novos, saida, tarefas=1, clear=False,
                 ttl="1h", pausas=0, cache=True):
    """Custo de uma sessão em que cada turno reenvia a conversa inteira.

    base   = tokens fixos no começo (instruções, CLAUDE.md, ferramentas, skill)
    novos  = tokens novos por turno (pedido + resultado de ferramenta)
    saida  = tokens de saída por turno (texto + raciocínio)
    tarefas/clear = várias tarefas em sequência; com clear o histórico zera
    pausas = quantas vezes o cache expirou no meio (o turno seguinte relê tudo)
    """
    if modelo not in precos["modelos"]:
        raise KeyError(f"modelo desconhecido: {modelo} (conhecidos: {', '.join(precos['modelos'])})")
    p = precos["modelos"][modelo]
    escrita = precos["multiplicadores_cache"]["escrita_1h" if ttl == "1h" else "escrita_5m"] * p["entrada"]
    total_usd = 0.0
    tokens_entrada = 0
    pausas_restantes = pausas
    for _t in range(tarefas):
        historico = 0 if (clear or _t == 0) else historico
        for turno in range(turnos):
            prefixo = base + historico
            novo = novos
            tokens_entrada += prefixo + novo
            if not cache:
                total_usd += (prefixo + novo) * p["entrada"]
            else:
                # o começo fixo (ferramentas, instruções) continua em cache depois do /clear:
                # só o primeiro turno da sessão escreve tudo
                primeiro = (turno == 0 and _t == 0)
                expirou = pausas_restantes > 0 and turno == turnos // 2
                if primeiro or expirou:
                    if expirou:
                        pausas_restantes -= 1
                    total_usd += (prefixo + novo) * escrita
                else:
                    total_usd += prefixo * p["leitura_cache"] + novo * escrita
            total_usd += saida * p["saida"]
            historico += novo + saida
    return {
        "modelo": modelo,
        "precos": precos["_arquivo"],
        "tokens_de_entrada_enviados": tokens_entrada,
        "custo_usd": round(total_usd / 1_000_000, 4),
    }


def _imprimir_familia(itens, top):
    itens = sorted(itens, key=lambda x: -(x.get("skill_tokens") or x.get("prompt_tokens") or 0))
    soma_skill = sum(i.get("skill_tokens", 0) for i in itens)
    print(f"{'agente':<12} {'prompt':<34} {'prompt~tok':>10} {'skill linhas':>12} {'skill~tok':>10}")
    for i in itens[:top] if top else itens:
        print(f"{i['agente']:<12} {i.get('prompt','-'):<34} {i.get('prompt_tokens',0):>10} "
              f"{i.get('skill_linhas',0):>12} {i.get('skill_tokens',0):>10}")
    acima = [i for i in itens if i.get("alertas")]
    print(f"\n{len(itens)} agentes medidos; soma dos SKILL.md ~{soma_skill} tokens (estimativa).")
    print(f"{len(acima)} SKILL.md acima da referência oficial (500 linhas ou ~5 mil tokens).")


def testar():
    ok = 0
    def confere(cond, msg):
        nonlocal ok
        if not cond:
            print("FALHOU:", msg)
            sys.exit(1)
        ok += 1
    confere(estimar_tokens("a" * 35) == 10, "35 caracteres / 3,5 = 10")
    confere(estimar_tokens("", 3.5) == 0, "texto vazio = 0")
    try:
        estimar_tokens("abc", 0)
        confere(False, "razão 0 deveria dar erro")
    except ValueError:
        ok += 1
    confere(RE_PROMPT.match("DEDALO_v1_28.md") is not None, "prompt simples casa")
    confere(RE_PROMPT.match("DEDALO_v1_28_ficha.md") is None, "ficha não é prompt")
    confere(RE_PROMPT.match("THOMAS_v6_39_unificado.md") is not None, "unificado casa")
    confere(RE_PROMPT.match("3D_MAKER_v1_22.md").group("nome") == "3D_MAKER", "nome com _ no meio")
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        ag = os.path.join(d, "TESTE")
        os.makedirs(os.path.join(ag, "skill", "teste"))
        for nome in ["TESTE_v1_9.md", "TESTE_v1_10.md", "TESTE_v1_10_ficha.md", "TESTE_v0_3_rascunho.md"]:
            open(os.path.join(ag, nome), "w").write("x" * 70)
        confere(os.path.basename(maior_prompt(ag)) == "TESTE_v1_10.md", "v1.10 vem depois de v1.9")
        open(os.path.join(ag, "skill", "teste", "SKILL.md"), "w").write("linha\n" * 600)
        fam = medir_familia(d)
        confere(len(fam) == 1 and fam[0]["skill_linhas"] == 600, "conta as linhas do SKILL.md")
        confere(any("500" in a for a in fam[0]["alertas"]), "alerta de mais de 500 linhas")
        os.makedirs(os.path.join(d, "_skills"))
        os.makedirs(os.path.join(d, "TREINAMENTO"))
        open(os.path.join(d, "TREINAMENTO", "TREINAMENTO_v1_2.md"), "w").write("x")
        confere(len(medir_familia(d)) == 1, "pasta com _ e pasta sem skill ficam de fora")
    precos = carregar_precos()
    confere("opus-5-5" in precos["modelos"], "tabela de preços tem o Opus 5.5")
    a = conta_sessao(precos, "opus-5-5", 20000, 10, 2000, 500, cache=True)
    b = conta_sessao(precos, "opus-5-5", 20000, 10, 2000, 500, cache=False)
    confere(a["custo_usd"] < b["custo_usd"], "com cache custa menos que sem cache")
    confere(a["tokens_de_entrada_enviados"] == b["tokens_de_entrada_enviados"], "cache não muda os tokens enviados")
    longa = conta_sessao(precos, "opus-5-5", 20000, 10, 2000, 500, tarefas=3, clear=False)
    curta = conta_sessao(precos, "opus-5-5", 20000, 10, 2000, 500, tarefas=3, clear=True)
    confere(curta["custo_usd"] < longa["custo_usd"], "/clear entre tarefas custa menos")
    confere(curta["tokens_de_entrada_enviados"] < longa["tokens_de_entrada_enviados"], "/clear envia menos tokens")
    pausa = conta_sessao(precos, "opus-5-5", 20000, 10, 2000, 500, pausas=1)
    confere(pausa["custo_usd"] > a["custo_usd"], "cache que expira no meio custa mais")
    h = conta_sessao(precos, "haiku-5-5", 20000, 10, 2000, 500)
    confere(h["custo_usd"] < a["custo_usd"], "Haiku custa menos que Opus na mesma sessão")
    try:
        conta_sessao(precos, "modelo-que-nao-existe", 1, 1, 1, 1)
        confere(False, "modelo desconhecido deveria dar erro")
    except KeyError:
        ok += 1
    # conta à mão: 1 turno, sem cache, Opus 5.5: (1000+0)*4 + 100*20 = 6000 por MTok
    um = conta_sessao(precos, "opus-5-5", 1000, 1, 0, 100, cache=False)
    confere(abs(um["custo_usd"] - 0.006) < 1e-9, "conta à mão de 1 turno sem cache")
    print(f"{ok} conferências passaram")


def main():
    if "--testar" in sys.argv:
        testar()
        return
    ap = argparse.ArgumentParser(description="MACGYVER: medir antes de cortar")
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("medir")
    m.add_argument("arquivos", nargs="+")
    m.add_argument("--razao", type=float, default=RAZAO_PADRAO)
    f = sub.add_parser("familia")
    f.add_argument("repo")
    f.add_argument("--razao", type=float, default=RAZAO_PADRAO)
    f.add_argument("--top", type=int, default=0)
    f.add_argument("--json", action="store_true")
    s = sub.add_parser("sessao")
    s.add_argument("--modelo", default="opus-5-5")
    s.add_argument("--base", type=int, required=True)
    s.add_argument("--turnos", type=int, required=True)
    s.add_argument("--novos", type=int, required=True)
    s.add_argument("--saida", type=int, required=True)
    s.add_argument("--tarefas", type=int, default=1)
    s.add_argument("--clear", action="store_true")
    s.add_argument("--ttl", choices=["1h", "5m"], default="1h")
    s.add_argument("--pausas", type=int, default=0)
    s.add_argument("--sem-cache", action="store_true")
    a = ap.parse_args()
    if a.cmd == "medir":
        total = 0
        for arq in a.arquivos:
            r = medir_arquivo(arq, a.razao)
            total += r["tokens_estimados"]
            print(f"{r['arquivo']}: {r['linhas']} linhas, {r['caracteres']} caracteres, ~{r['tokens_estimados']} tokens (estimativa, razão {a.razao})")
        if len(a.arquivos) > 1:
            print(f"total: ~{total} tokens (estimativa)")
    elif a.cmd == "familia":
        itens = medir_familia(a.repo, a.razao)
        if a.json:
            print(json.dumps(itens, ensure_ascii=False, indent=1))
        else:
            _imprimir_familia(itens, a.top)
    elif a.cmd == "sessao":
        precos = carregar_precos()
        r = conta_sessao(precos, a.modelo, a.base, a.turnos, a.novos, a.saida, a.tarefas,
                         a.clear, a.ttl, a.pausas, cache=not a.sem_cache)
        print(json.dumps(r, ensure_ascii=False))


if __name__ == "__main__":
    main()
