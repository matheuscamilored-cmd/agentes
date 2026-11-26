# Guia de 1 página · MCP e conectores enxutos · v1.0

*MACGYVER v1.5, 26/11/2026. Para o Matheus fazer no PC dele, em 10 minutos. Nada aqui é feito sozinho por um agente.*

## 1. Medir antes (2 minutos)

No Claude Code, numa conversa nova: `/context` (o que já está carregado antes do primeiro pedido) e `/usage` (o que mais pesou: skills, plugins, servidores MCP).

No terminal, na pasta do repositório dos agentes:

```
python -I MACGYVER\scripts\medir_tokens.py mcp --top 0
```

O script só lê a configuração. Mostra os plugins do mais pesado para o mais leve (skills, servidores, ganchos), os servidores MCP fora dos plugins e os ajustes que gastam mais. Nunca mostra endereço, cabeçalho nem chave.

## 2. Faxina (5 minutos)

Para cada plugin da lista, marque uma de três:

| Marca | Quando | Como |
| :---- | :---- | :---- |
| **Fica** | Usado toda semana (ex.: os agentes da casa, GitHub, Drive, Canva) | Nada |
| **Desliga neste projeto** | Usado só em outro projeto | `/mcp` nesta pasta, ou `disabledMcpServers` no `.claude/settings.json` do projeto |
| **Desinstala** | Não usado há um mês (ex.: consultoria financeira americana, CRMs que a casa não tem, bancos de dados que nenhum projeto usa) | `/plugin` no Claude Code; os plugins que vêm da conta, nas configurações de plugins do claude.ai |

Em 26/11/2026 a conta trazia 85 plugins, 732 skills, 238 servidores MCP de plugin e 8 plugins com ganchos (que escrevem texto no começo de toda sessão). Faça a faxina **no começo** de uma conversa, não no meio.

## 3. Não mexer (deixar no padrão)

- **Busca de ferramentas ligada:** não pôr `ENABLE_TOOL_SEARCH=false` nem `auto`, e não negar `ToolSearch`.
- **`alwaysLoad`:** só num servidor de poucas ferramentas usadas em todo turno. Na dúvida, não usar.
- **`MAX_MCP_OUTPUT_TOKENS`:** deixar o padrão (25 mil). Subir é gastar mais.

## 4. No dia a dia (o que os agentes já fazem por você)

- Carregam numa busca só as ferramentas que vão usar.
- Pedem ao conector só os campos e a página que precisam.
- Passam dado grande por script e só o resumo entra na conversa.
- Usam linha de comando (`gh`, `curl`, `agent-desktop`) quando ela dá o mesmo poder do conector.

## 5. O que não instalar

Proxy, compressor ou "MCP mais barato" de terceiros (ex.: *mcp-compressor*) fica no meio de todos os conectores e vê seus e-mails, arquivos e repositórios. Só entra com a leitura do Thomas e o seu OK. As ideias úteis dele já estão no MACGYVER v1.5.

## 6. Medir depois

Rode o script e o `/context` de novo e compare com o passo 1. O placar vai para a ficha do MACGYVER.
