#!/usr/bin/env python3
"""MACGYVER v1.5 - medir antes de cortar.

Conta o tamanho de arquivos em tokens (estimativa), mede a família de agentes
(prompt e SKILL.md de cada um) e faz a conta de uma sessão com e sem cache,
com e sem /clear entre tarefas. Não usa rede e não manda nada para fora.

Uso:
  python3 medir_tokens.py medir ARQUIVO [ARQUIVO ...] [--razao 3.5]
  python3 medir_tokens.py familia PASTA_DO_REPO [--razao 3.5] [--top 10]
  python3 medir_tokens.py sessao --modelo opus-5-5 --base 30000 --turnos 20 \
      --novos 3000 --saida 800 [--tarefas 3 --clear] [--ttl 1h|5m] [--pausas 1]
  python3 medir_tokens.py mcp [--home PASTA] [--projeto PASTA] [--json]
  python3 medir_tokens.py --testar

Rode com "python3 -I" (modo isolado: o Python não carrega módulos da pasta
atual nem das variáveis de ambiente) quando a pasta medida não for sua.
O script só lê: recusa link simbólico e o que não for arquivo comum, lê no
máximo 5 MB por arquivo (e avisa o corte), não sai da pasta do repositório em
"familia" e tira caracteres de controle dos nomes antes de imprimir.

A contagem de tokens é ESTIMATIVA (caracteres / razão). A razão padrão 3,5 é
uma suposição para texto em português; para o número exato use a contagem de
tokens da API (gratuita, mas manda o texto ao provedor) ou o /context do
Claude Code. Diga sempre "estimativa" ao usar o número deste script.

"mcp" (v1.5, 26/11/2026) lê a configuração do Claude Code no computador
(~/.claude.json, ~/.claude/settings*.json, os plugins em ~/.claude/plugins, as
skills em ~/.claude/skills e, no projeto, .mcp.json e .claude/settings*.json) e
mostra o que entra em toda conversa: servidores MCP, plugins, skills e ganchos,
com a estimativa da lista de skills e os ajustes que gastam mais. Só lê; não
liga, desliga nem apaga nada; nunca imprime endereço, cabeçalho, variável de
ambiente nem chave de servidor (só nome, tipo e alwaysLoad).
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

LIMITE_LEITURA = 5 * 1024 * 1024  # 5 MB por arquivo; acima disso, mede o começo e avisa

RE_PROMPT = re.compile(r"^(?P<nome>.+?)_v(?P<a>\d+)_(?P<b>\d+)(?P<unif>_unificado)?\.md$")
RE_PRECOS = re.compile(r"^precos_\d{4}_\d{2}_\d{2}\.json$")
RE_CONTROLE = re.compile(r"[\x00-\x1f\x7f-\x9f\u202a-\u202e\u2066-\u2069]")


def limpo(texto):
    """Tira caracteres de controle (inclusive os que invertem o texto) antes de imprimir."""
    return RE_CONTROLE.sub("?", str(texto))


def estimar_tokens(texto, razao=RAZAO_PADRAO):
    if razao <= 0:
        raise ValueError("razão precisa ser maior que zero")
    return int(round(len(texto) / razao))


def ler(caminho, limite=LIMITE_LEITURA):
    """Lê só arquivo comum (nunca link, pasta, dispositivo ou fila) e no máximo `limite` bytes."""
    if os.path.islink(caminho) or not os.path.isfile(caminho):
        raise ValueError(f"não é arquivo comum (ou é link): {limpo(caminho)}")
    with open(caminho, "rb") as f:
        dados = f.read(limite + 1)
    if len(dados) > limite:
        print(f"aviso: {limpo(caminho)} passa de {limite} bytes; medi só o começo",
              file=sys.stderr)
        dados = dados[:limite]
    return dados.decode("utf-8", errors="replace")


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


def _dentro(caminho, raiz):
    """True se o caminho real (links resolvidos) fica dentro da raiz real."""
    real = os.path.realpath(caminho)
    return real == raiz or real.startswith(raiz + os.sep)


def medir_familia(repo, razao=RAZAO_PADRAO):
    raiz = os.path.realpath(repo)
    linhas = []
    for pasta in sorted(glob.glob(os.path.join(repo, "*"))):
        if os.path.islink(pasta) or not os.path.isdir(pasta) or os.path.basename(pasta).startswith((".", "_")):
            continue
        if not _dentro(pasta, raiz):
            continue
        prompt = maior_prompt(pasta)
        if prompt and (os.path.islink(prompt) or not _dentro(prompt, raiz)):
            prompt = None
        skills = [s for s in sorted(glob.glob(os.path.join(pasta, "skill", "*", "SKILL.md")))
                  if not os.path.islink(s) and _dentro(s, raiz)]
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


def _numero_ok(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and v >= 0 and v == v and v != float("inf")


def validar_precos(dados):
    """Confere a tabela: cada modelo com entrada, leitura_cache e saida numéricos >= 0."""
    modelos = dados.get("modelos")
    if not isinstance(modelos, dict) or not modelos:
        raise ValueError("tabela de preços sem 'modelos'")
    for nome, p in modelos.items():
        for campo in ("entrada", "leitura_cache", "saida"):
            if not isinstance(p, dict) or not _numero_ok(p.get(campo)):
                raise ValueError(f"preço inválido em {limpo(nome)}.{campo}")
    mult = dados.get("multiplicadores_cache")
    if not isinstance(mult, dict):
        raise ValueError("tabela de preços sem 'multiplicadores_cache'")
    for campo in ("escrita_5m", "escrita_1h"):
        if not _numero_ok(mult.get(campo)):
            raise ValueError(f"multiplicador inválido: {campo}")
    return dados


def carregar_precos(pasta=PASTA_DADOS):
    arquivos = sorted(a for a in glob.glob(os.path.join(pasta, "precos_*.json"))
                      if RE_PRECOS.match(os.path.basename(a)))
    if not arquivos:
        raise FileNotFoundError("nenhum dados/precos_AAAA_MM_DD.json encontrado")
    dados = validar_precos(json.loads(ler(arquivos[-1])))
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
        raise KeyError(f"modelo desconhecido: {limpo(modelo)} (conhecidos: {', '.join(precos['modelos'])})")
    for nome, valor in (("base", base), ("novos", novos), ("saida", saida), ("pausas", pausas)):
        if not isinstance(valor, int) or isinstance(valor, bool) or valor < 0:
            raise ValueError(f"{nome} precisa ser um inteiro >= 0")
    for nome, valor in (("turnos", turnos), ("tarefas", tarefas)):
        if not isinstance(valor, int) or isinstance(valor, bool) or valor < 1:
            raise ValueError(f"{nome} precisa ser um inteiro >= 1")
    if ttl not in ("1h", "5m"):
        raise ValueError("ttl precisa ser 1h ou 5m")
    p = precos["modelos"][modelo]
    escrita = precos["multiplicadores_cache"]["escrita_1h" if ttl == "1h" else "escrita_5m"] * p["entrada"]
    total_usd = 0.0
    tokens_entrada = 0
    pausas_restantes = pausas
    historico = 0
    for _t in range(tarefas):
        if clear:
            historico = 0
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
        print(f"{limpo(i['agente']):<12} {limpo(i.get('prompt','-')):<34} {i.get('prompt_tokens',0):>10} "
              f"{i.get('skill_linhas',0):>12} {i.get('skill_tokens',0):>10}")
    acima = [i for i in itens if i.get("alertas")]
    print(f"\n{len(itens)} agentes medidos; soma dos SKILL.md ~{soma_skill} tokens (estimativa).")
    print(f"{len(acima)} SKILL.md acima da referência oficial (500 linhas ou ~5 mil tokens).")


# ---------------------------------------------------------------- mcp (v1.5)
LIMITE_CLAUDE_JSON = 50 * 1024 * 1024   # o ~/.claude.json guarda histórico e cresce
PROFUNDIDADE_PLUGINS = 7
TETO_PADRAO_SAIDA_MCP = 25000           # MAX_MCP_OUTPUT_TOKENS padrão (docs do Claude Code)


def _json_seguro(caminho, limite=LIMITE_LEITURA):
    """Lê JSON de arquivo comum; devolve None se não existir ou não for JSON válido."""
    if not os.path.exists(caminho):
        return None
    try:
        dado = json.loads(ler(caminho, limite))
    except (ValueError, json.JSONDecodeError):
        print(f"aviso: {limpo(caminho)} não é JSON válido (ou é link); pulei", file=sys.stderr)
        return None
    return dado if isinstance(dado, dict) else None


def _descricao_skill(texto):
    """Nome + descrição do cabeçalho (o que entra em toda conversa); simples e tolerante."""
    if not texto.startswith("---"):
        return "", ""
    fim = texto.find("\n---", 3)
    cab = texto[3:fim if fim > 0 else min(len(texto), 4000)]
    nome, desc, lendo = "", [], False
    for linha in cab.splitlines():
        if linha.startswith("name:"):
            nome, lendo = linha[5:].strip().strip("\"'"), False
        elif linha.startswith("description:"):
            v = linha[12:].strip()
            desc, lendo = ([] if v in (">", "|", ">-", "|-") else [v.strip("\"'")]), True
        elif lendo and (linha.startswith(" ") or linha.startswith("\t")):
            desc.append(linha.strip())
        else:
            lendo = False
    return nome, " ".join(desc)


def _skills_em(pasta, razao):
    """Skills de uma pasta (skills/<nome>/SKILL.md): quantas e quanto a lista pesa."""
    itens = []
    if not os.path.isdir(pasta) or os.path.islink(pasta):
        return itens
    for nome in sorted(os.listdir(pasta)):
        arq = os.path.join(pasta, nome, "SKILL.md")
        if os.path.islink(os.path.join(pasta, nome)) or not os.path.isfile(arq):
            continue
        try:
            n, d = _descricao_skill(ler(arq, 256 * 1024))
        except ValueError:
            continue
        itens.append({"skill": limpo(n or nome),
                      "lista_tokens": estimar_tokens((n or nome) + ": " + d, razao),
                      "nome_tokens": estimar_tokens((n or nome) + " ", razao)})
    return itens


def _servidores(cfg, origem):
    """Só nome, tipo e alwaysLoad: endereço, cabeçalho e env nunca saem daqui."""
    out = []
    servs = (cfg or {}).get("mcpServers") or {}
    if isinstance(servs, dict):
        for nome, c in sorted(servs.items()):
            c = c if isinstance(c, dict) else {}
            tipo = c.get("type") or ("stdio" if c.get("command") else "?")
            out.append({"servidor": limpo(nome), "origem": origem, "tipo": limpo(tipo),
                        "alwaysLoad": c.get("alwaysLoad") is True})
    return out


def _plugins(raiz, razao):
    """Acha plugins (pasta com .claude-plugin/plugin.json) até uma profundidade, sem seguir link."""
    achados = []
    if not os.path.isdir(raiz):
        return achados
    base = raiz.rstrip(os.sep).count(os.sep)
    for atual, pastas, _ in os.walk(raiz, followlinks=False):
        if atual.count(os.sep) - base >= PROFUNDIDADE_PLUGINS:
            pastas[:] = []
            continue
        pastas[:] = [p for p in pastas if not os.path.islink(os.path.join(atual, p))
                     and p not in (".git", "node_modules")]
        manifesto = os.path.join(atual, ".claude-plugin", "plugin.json")
        if not os.path.isfile(manifesto):
            continue
        pastas[:] = []  # não desce dentro do plugin
        m = _json_seguro(manifesto) or {}
        skills = _skills_em(os.path.join(atual, "skills"), razao)
        mcp = _json_seguro(os.path.join(atual, ".mcp.json")) or {}
        servs = _servidores(mcp, "plugin") + _servidores(m, "plugin")
        ganchos = os.path.isfile(os.path.join(atual, "hooks", "hooks.json")) or bool(m.get("hooks"))
        achados.append({"plugin": limpo(m.get("name") or os.path.basename(atual)),
                        "versao": limpo(m.get("version") or "?"),
                        "pasta": limpo(os.path.relpath(atual, raiz)),
                        "skills": len(skills),
                        "lista_tokens": sum(i["lista_tokens"] for i in skills),
                        "nome_tokens": sum(i["nome_tokens"] for i in skills),
                        "servidores_mcp": len(servs),
                        "ganchos": ganchos})
    # várias versões do mesmo plugin no cache: conta só uma (a última pela pasta)
    unicos = {}
    for a in sorted(achados, key=lambda a: a["pasta"]):
        unicos[a["plugin"]] = a
    return list(unicos.values())


def auditar_mcp(home, projeto, razao=RAZAO_PADRAO):
    """O que entra em toda conversa do Claude Code neste computador e neste projeto."""
    claude = os.path.join(home, ".claude")
    cj = _json_seguro(os.path.join(home, ".claude.json"), LIMITE_CLAUDE_JSON) or {}
    proj_abs = os.path.abspath(projeto)
    projs = cj.get("projects") if isinstance(cj.get("projects"), dict) else {}
    local = {}
    for chave, valor in projs.items():
        if os.path.normcase(os.path.abspath(chave)) == os.path.normcase(proj_abs) and isinstance(valor, dict):
            local = valor
    settings = [("usuario", os.path.join(claude, "settings.json")),
                ("projeto", os.path.join(projeto, ".claude", "settings.json")),
                ("projeto-local", os.path.join(projeto, ".claude", "settings.local.json"))]
    env, plugins_ligados, desligados, negados = {}, {}, set(), []
    for origem, arq in settings:
        s = _json_seguro(arq) or {}
        e = s.get("env") if isinstance(s.get("env"), dict) else {}
        for k in ("ENABLE_TOOL_SEARCH", "MAX_MCP_OUTPUT_TOKENS", "CLAUDE_CODE_MAX_MCP_DESCRIPTION_LENGTH"):
            if k in e:
                env[k] = (limpo(e[k]), origem)
        ep = s.get("enabledPlugins") if isinstance(s.get("enabledPlugins"), dict) else {}
        for nome, lig in ep.items():
            plugins_ligados[limpo(nome)] = bool(lig)
        for n in s.get("disabledMcpServers") or []:
            desligados.add(limpo(n))
        perms = s.get("permissions") if isinstance(s.get("permissions"), dict) else {}
        if "ToolSearch" in (perms.get("deny") or []):
            negados.append(origem)
    for n in local.get("disabledMcpServers") or []:
        desligados.add(limpo(n))
    for k in ("ENABLE_TOOL_SEARCH", "MAX_MCP_OUTPUT_TOKENS"):
        if k in os.environ:
            env[k] = (limpo(os.environ[k]), "ambiente")

    servidores = (_servidores(cj, "usuario") + _servidores(local, "local")
                  + _servidores(_json_seguro(os.path.join(projeto, ".mcp.json")), "projeto"))
    for s in servidores:
        s["desligado_no_projeto"] = s["servidor"] in desligados
    plugins = _plugins(os.path.join(claude, "plugins"), razao)
    for p in plugins:
        chaves = [k for k in plugins_ligados if k.split("@")[0] == p["plugin"]]
        p["ligado"] = any(plugins_ligados[k] for k in chaves) if chaves else None
    skills_usuario = _skills_em(os.path.join(claude, "skills"), razao)
    skills_projeto = _skills_em(os.path.join(projeto, ".claude", "skills"), razao)

    ativos = [p for p in plugins if p["ligado"] is not False]
    lista = (sum(p["lista_tokens"] for p in ativos) + sum(i["lista_tokens"] for i in skills_usuario)
             + sum(i["lista_tokens"] for i in skills_projeto))
    nomes = (sum(p["nome_tokens"] for p in ativos) + sum(i["nome_tokens"] for i in skills_usuario)
             + sum(i["nome_tokens"] for i in skills_projeto))
    n_skills = (sum(p["skills"] for p in ativos) + len(skills_usuario) + len(skills_projeto))
    alertas = []
    ts = env.get("ENABLE_TOOL_SEARCH")
    if ts and ts[0].lower() in ("false", "0", "off"):
        alertas.append(f"ENABLE_TOOL_SEARCH={ts[0]} ({ts[1]}): a busca de ferramentas está desligada; "
                       "todas as definições entram em todo turno. Tirar a linha volta ao padrão (ligada).")
    elif ts and ts[0].lower().startswith("auto"):
        alertas.append(f"ENABLE_TOOL_SEARCH={ts[0]} ({ts[1]}): as definições entram inteiras até passar do "
                       "limite. O padrão (sem a linha) adia sempre.")
    if negados:
        alertas.append("ToolSearch negado em permissions.deny (" + ", ".join(negados)
                       + "): as ferramentas MCP entram inteiras.")
    mo = env.get("MAX_MCP_OUTPUT_TOKENS")
    if mo:
        try:
            if int(mo[0]) > TETO_PADRAO_SAIDA_MCP:
                alertas.append(f"MAX_MCP_OUTPUT_TOKENS={mo[0]} ({mo[1]}): acima do padrão de "
                               f"{TETO_PADRAO_SAIDA_MCP}; resultado grande entra inteiro na conversa.")
        except ValueError:
            alertas.append(f"MAX_MCP_OUTPUT_TOKENS={mo[0]} ({mo[1]}) não é número.")
    for s in servidores:
        if s["alwaysLoad"] and not s["desligado_no_projeto"]:
            alertas.append(f"servidor '{s['servidor']}' ({s['origem']}) com alwaysLoad: as ferramentas dele "
                           "entram em todo turno, sem a busca. Só vale para poucas usadas sempre.")
    return {"servidores": servidores, "plugins": sorted(plugins, key=lambda p: -p["lista_tokens"]),
            "skills_usuario": len(skills_usuario), "skills_projeto": len(skills_projeto),
            "lista_skills_tokens": lista, "nomes_skills_tokens": nomes, "skills_ativas": n_skills,
            "servidores_mcp_plugins": sum(p["servidores_mcp"] for p in ativos),
            "plugins_com_ganchos": sum(1 for p in ativos if p["ganchos"]), "ajustes": {k: v[0] for k, v in env.items()},
            "alertas": alertas}


def _imprimir_mcp(r, top=25):
    print(f"Lista de skills (nome + descrição): ~{r['lista_skills_tokens']} tokens (estimativa e teto: o Claude "
          "Code encurta as descrições quando a lista passa do orçamento dele; o número real sai do /context)")
    print(f"Só os nomes (entram sempre): ~{r['nomes_skills_tokens']} tokens, {r['skills_ativas']} skills; "
          f"servidores MCP de plugin: {r['servidores_mcp_plugins']}; plugins com ganchos: {r['plugins_com_ganchos']}")
    print(f"Skills suas: {r['skills_usuario']}; do projeto: {r['skills_projeto']}")
    ativos = [p for p in r["plugins"] if p["ligado"] is not False]
    print(f"\nPlugins ligados ou sem registro ({len(ativos)} de {len(r['plugins'])}), do mais pesado:")
    for p in ativos[:top]:
        print(f"  {p['plugin']} {p['versao']}: {p['skills']} skills (~{p['lista_tokens']} tokens na lista), "
              f"{p['servidores_mcp']} servidores MCP{', ganchos' if p['ganchos'] else ''}")
    if len(ativos) > top:
        print(f"  ... e mais {len(ativos) - top} (use --top 0 para ver todos)")
    print(f"\nServidores MCP fora dos plugins ({len(r['servidores'])}):")
    for s in r["servidores"]:
        marca = " [desligado neste projeto]" if s["desligado_no_projeto"] else ""
        marca += " [alwaysLoad]" if s["alwaysLoad"] else ""
        print(f"  {s['servidor']} ({s['origem']}, {s['tipo']}){marca}")
    print("\nAjustes:", ", ".join(f"{k}={v}" for k, v in r["ajustes"].items()) or "nenhum (padrão)")
    print("\nAlertas:" if r["alertas"] else "\nAlertas: nenhum")
    for a in r["alertas"]:
        print("  -", limpo(a))
    print("\nPróximo passo: marcar em cada plugin 'fica', 'desliga neste projeto' ou 'desinstala'. "
          "Este script não muda nada.")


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
    # segurança (revisão do Thomas, 22/11/2026)
    for errado in ({"base": -1}, {"turnos": 0}, {"tarefas": 0}, {"saida": -5}):
        args = dict(base=1000, turnos=1, novos=0, saida=100)
        args.update(errado)
        try:
            conta_sessao(precos, "opus-5-5", args.get("base"), args.get("turnos"), args.get("novos"),
                         args.get("saida"), tarefas=args.get("tarefas", 1))
            confere(False, f"valor inválido deveria dar erro: {errado}")
        except ValueError:
            pass
    ok += 1  # valores negativos e zero em turnos/tarefas recusados
    with tempfile.TemporaryDirectory() as d:
        alvo = os.path.join(d, "segredo.txt")
        open(alvo, "w").write("x" * 10)
        link = os.path.join(d, "link.md")
        os.symlink(alvo, link)
        try:
            ler(link)
            confere(False, "link simbólico deveria ser recusado")
        except ValueError:
            ok += 1
        try:
            ler(d)
            confere(False, "pasta deveria ser recusada")
        except ValueError:
            ok += 1
        grande = os.path.join(d, "grande.md")
        open(grande, "w").write("y" * 2000)
        confere(len(ler(grande, limite=1000)) == 1000, "leitura para no limite")
        # pasta de agente que é link para fora do repositório fica de fora
        repo = os.path.join(d, "repo")
        fora = os.path.join(d, "fora", "INTRUSO")
        os.makedirs(os.path.join(fora, "skill", "x"))
        open(os.path.join(fora, "skill", "x", "SKILL.md"), "w").write("z")
        os.makedirs(repo)
        os.symlink(fora, os.path.join(repo, "INTRUSO"))
        confere(medir_familia(repo) == [], "pasta-link para fora do repositório fica de fora")
        # tabela de preços: nome fora do padrão é ignorado; campo negativo é recusado
        dados_dir = os.path.join(d, "dados")
        os.makedirs(dados_dir)
        boa = {"modelos": {"m": {"entrada": 1, "leitura_cache": 0.1, "saida": 5}},
               "multiplicadores_cache": {"escrita_5m": 1.25, "escrita_1h": 2.0}}
        json.dump(boa, open(os.path.join(dados_dir, "precos_2026_01_01.json"), "w"))
        json.dump({"modelos": {}}, open(os.path.join(dados_dir, "precos_zzz_malicioso.json"), "w"))
        confere(carregar_precos(dados_dir)["_arquivo"] == "precos_2026_01_01.json",
                "só aceita precos_AAAA_MM_DD.json")
        ruim = json.loads(json.dumps(boa))
        ruim["modelos"]["m"]["saida"] = -5
        try:
            validar_precos(ruim)
            confere(False, "preço negativo deveria ser recusado")
        except ValueError:
            ok += 1
        ruim["modelos"]["m"]["saida"] = "5"
        try:
            validar_precos(ruim)
            confere(False, "preço em texto deveria ser recusado")
        except ValueError:
            ok += 1
    confere(limpo("a\x1b[31mb\u202ec") == "a?[31mb?c", "tira caracteres de controle ao imprimir")
    ok += _testar_mcp()
    print(f"{ok} conferências passaram")


def _testar_mcp():
    """Conferências do subcomando mcp numa pasta falsa (nada do computador real)."""
    import tempfile
    n = 0
    def confere(cond, msg):
        nonlocal n
        if not cond:
            print("FALHOU:", msg)
            sys.exit(1)
        n += 1
    with tempfile.TemporaryDirectory() as t:
        home, proj = os.path.join(t, "home"), os.path.join(t, "proj")
        os.makedirs(os.path.join(home, ".claude", "skills", "minha"))
        os.makedirs(os.path.join(proj, ".claude"))
        def grava(caminho, texto):
            os.makedirs(os.path.dirname(caminho), exist_ok=True)
            with open(caminho, "w", encoding="utf-8") as f:
                f.write(texto)
        segredo = "sk-SEGREDO-123"
        grava(os.path.join(home, ".claude.json"), json.dumps({
            "mcpServers": {"github": {"type": "http", "url": "https://x/?k=" + segredo,
                                       "headers": {"Authorization": "Bearer " + segredo}},
                           "sempre": {"command": "node", "env": {"KEY": segredo}, "alwaysLoad": True}},
            "projects": {proj: {"mcpServers": {"local1": {"command": "x"}},
                                "disabledMcpServers": ["github"]}}}))
        grava(os.path.join(home, ".claude", "settings.json"), json.dumps({
            "env": {"ENABLE_TOOL_SEARCH": "false", "MAX_MCP_OUTPUT_TOKENS": "80000"},
            "enabledPlugins": {"pesado@loja": True, "parado@loja": False}}))
        grava(os.path.join(home, ".claude", "skills", "minha", "SKILL.md"),
              "---\nname: minha\ndescription: >\n  faz uma coisa\n  muito util\n---\ncorpo grande " + "x" * 5000)
        pl = os.path.join(home, ".claude", "plugins", "cache", "loja", "pesado", "1.0")
        grava(os.path.join(pl, ".claude-plugin", "plugin.json"), json.dumps({"name": "pesado", "version": "1.0"}))
        for i in range(3):
            grava(os.path.join(pl, "skills", f"s{i}", "SKILL.md"), f"---\nname: s{i}\ndescription: {'d' * 350}\n---\n")
        grava(os.path.join(pl, ".mcp.json"), json.dumps({"mcpServers": {"a": {"command": "y"}}}))
        grava(os.path.join(pl, "hooks", "hooks.json"), "{}")
        velho = os.path.join(home, ".claude", "plugins", "cache", "loja", "pesado", "0.9")
        grava(os.path.join(velho, ".claude-plugin", "plugin.json"), json.dumps({"name": "pesado", "version": "0.9"}))
        p2 = os.path.join(home, ".claude", "plugins", "cache", "loja", "parado", "2.0")
        grava(os.path.join(p2, ".claude-plugin", "plugin.json"), json.dumps({"name": "parado"}))
        grava(os.path.join(p2, "skills", "z", "SKILL.md"), "---\nname: z\ndescription: " + "q" * 700 + "\n---\n")
        grava(os.path.join(proj, ".mcp.json"), json.dumps({"mcpServers": {"doprojeto": {"type": "stdio", "command": "z"}}}))
        r = auditar_mcp(home, proj)
        saida = json.dumps(r, ensure_ascii=False)
        confere(segredo not in saida, "mcp: nenhum segredo (url, cabeçalho, env) sai no resultado")
        confere({s["servidor"] for s in r["servidores"]} == {"github", "sempre", "local1", "doprojeto"},
                "mcp: acha servidores do usuário, do projeto local e do .mcp.json")
        gh = [s for s in r["servidores"] if s["servidor"] == "github"][0]
        confere(gh["desligado_no_projeto"], "mcp: marca o servidor desligado neste projeto")
        confere(any("alwaysLoad" in a and "sempre" in a for a in r["alertas"]), "mcp: alerta de alwaysLoad")
        confere(any("ENABLE_TOOL_SEARCH=false" in a for a in r["alertas"]), "mcp: alerta da busca desligada")
        confere(any("MAX_MCP_OUTPUT_TOKENS=80000" in a for a in r["alertas"]), "mcp: alerta do teto alto")
        confere([p["plugin"] for p in r["plugins"]].count("pesado") == 1, "mcp: versões repetidas contam uma vez")
        pes = [p for p in r["plugins"] if p["plugin"] == "pesado"][0]
        confere(pes["skills"] == 3 and pes["servidores_mcp"] == 1 and pes["ganchos"] and pes["ligado"],
                "mcp: conta skills, servidores e ganchos do plugin")
        par = [p for p in r["plugins"] if p["plugin"] == "parado"][0]
        confere(par["ligado"] is False, "mcp: plugin desligado aparece como desligado")
        esperado = pes["lista_tokens"] + 0
        confere(r["lista_skills_tokens"] > esperado and r["lista_skills_tokens"] < esperado + 50,
                "mcp: a lista soma plugins ligados e skills suas, sem o plugin desligado nem o corpo")
        nome, desc = _descricao_skill("---\nname: a\ndescription: >\n  um\n  dois\n---\n")
        confere(r["skills_ativas"] == 4 and 0 < r["nomes_skills_tokens"] < r["lista_skills_tokens"],
                "mcp: conta as skills ativas e o peso só dos nomes")
        confere((nome, desc) == ("a", "um dois"), "mcp: lê descrição em várias linhas")
        grava(os.path.join(home, ".claude", "settings.json"), json.dumps({"env": {"ENABLE_TOOL_SEARCH": "auto:5"},
                                                                         "permissions": {"deny": ["ToolSearch"]}}))
        r = auditar_mcp(home, proj)
        confere(any("auto:5" in a for a in r["alertas"]) and any("ToolSearch negado" in a for a in r["alertas"]),
                "mcp: alerta de auto:N e de ToolSearch negado")
        if hasattr(os, "symlink"):
            try:
                os.symlink(os.path.join(home, ".claude.json"), os.path.join(proj, "link.json"))
                os.remove(os.path.join(proj, ".mcp.json"))
                os.symlink(os.path.join(home, ".claude.json"), os.path.join(proj, ".mcp.json"))
                r = auditar_mcp(home, proj)
                confere(all(s["origem"] != "projeto" for s in r["servidores"]), "mcp: .mcp.json que é link é pulado")
            except OSError:
                n += 1
        vazio = auditar_mcp(os.path.join(t, "nada"), os.path.join(t, "nada2"))
        confere(vazio["servidores"] == [] and vazio["plugins"] == [] and vazio["alertas"] == [],
                "mcp: computador sem configuração não quebra")
    return n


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
    c = sub.add_parser("mcp")
    c.add_argument("--home", default=os.path.expanduser("~"))
    c.add_argument("--projeto", default=os.getcwd())
    c.add_argument("--razao", type=float, default=RAZAO_PADRAO)
    c.add_argument("--top", type=int, default=25)
    c.add_argument("--json", action="store_true")
    a = ap.parse_args()
    if a.cmd == "medir":
        total = 0
        for arq in a.arquivos:
            r = medir_arquivo(arq, a.razao)
            total += r["tokens_estimados"]
            print(f"{limpo(r['arquivo'])}: {r['linhas']} linhas, {r['caracteres']} caracteres, ~{r['tokens_estimados']} tokens (estimativa, razão {a.razao})")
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
    elif a.cmd == "mcp":
        r = auditar_mcp(a.home, a.projeto, a.razao)
        if a.json:
            print(json.dumps(r, ensure_ascii=False, indent=1))
        else:
            _imprimir_mcp(r, a.top if a.top > 0 else 10 ** 6)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, FileNotFoundError, json.JSONDecodeError) as e:
        print(f"erro: {limpo(e)}", file=sys.stderr)
        sys.exit(2)
