# Avaliação do pacote grátis "Roblox AI Skills" (SyphoDev) · v1.0

29/12/2026 · DÉDALO (triagem DIÓGENES, veredito de segurança Thomas, economia MACGYVER)
Fonte: https://github.com/SyphoDev-yt/roblox-ai-skills, commit `cf6891a` de 10/12/2026 (o repositório tem um commit só, então não há histórico para conferir). Lido como dado: nada instalado, nada executado.

## Veredito

**Seguro para ler e copiar ideias. Não instalar inteiro.** Não achei nada malicioso. Os riscos que existem são de uso (custo, chave, conta), não de código escondido. A licença não é aberta: dá para usar e mudar para uso próprio, mas não vender nem pôr em pacote pago, e quem compartilha de graça precisa citar o canal SyphoDev no YouTube. Como o nosso repo `agentes` está público, o caminho é **reescrever as ideias no nosso jeito**, com crédito onde adaptar.

## O que tem dentro

18 skills, 7 subagentes, 2 instaladores, 9,3 MB, cerca de 300 scripts (Python, Luau, JS). Cobre o caminho todo de um jogo Roblox: ideia, viabilidade, pesquisa de mercado, código, interface, mapa, modelo 3D, textura, efeitos, som, animação, cena, lançamento medido, saúde do jogo e memória entre sessões.

## Segurança (o que conferi)

| Ponto | Resultado |
|---|---|
| Instaladores (`install.sh`, `install.ps1`) | Só copiam pastas para `~/.claude/skills` e `~/.claude/agents`, com backup. Nada baixado, nada executado. |
| Código escondido | Nenhum `eval`/`exec` de texto de fora, nenhuma ofuscação, nenhum caractere invisível nos .md. Os `base64` são só imagens que voltam de APIs. |
| Para onde manda dados | APIs do Roblox (Open Cloud, jogos, catálogo), Cloudflare Workers AI e Hugging Face (geração de imagem, com a chave da pessoa), pollinations.ai (manda o texto do pedido de imagem, sem chave), Steam, Know Your Meme e Google Trends (só leitura). Nada vai para servidor do autor. |
| Chaves | Só por variável de ambiente (`ROBLOX_API_KEY`, `HF_TOKEN`, `CF_API_TOKEN`...). Nenhuma é gravada em arquivo. |
| Servidores locais | Todos presos em `127.0.0.1` (não abrem para a rede). |
| Binários | Logo PNG e 3 fontes Fredoka (TrueType de verdade, licença OFL). |
| Apagar arquivos | Só pastas temporárias que os próprios scripts criaram. |

**Riscos de uso (não são vírus, mas pedem cuidado):**
1. **Código rodado no Studio por `loadstring`** a partir do servidor local. É o jeito do autor de mandar o mapa e os efeitos para o Studio. Seguro enquanto só ele mesmo serve os arquivos; nunca apontar para outro endereço.
2. **Cookie `ROBLOSECURITY`** aparece como opção para subir arquivo. Nunca usar o cookie (é a sessão inteira da conta); usar só a chave Open Cloud com o mínimo de permissão.
3. **7 subagentes, 6 no Opus, rodando em paralelo** no orquestrador. Isso come o limite semanal (já aconteceu em 20/10 com 10 subagentes).
4. **Constrói as 6 etapas sem parar para aprovação** por padrão. Publicar continua sendo um clique da pessoa, mas o resto corre sozinho.
5. **`obsidian-brain` pede para mexer no CLAUDE.md global**, o que muda TODAS as sessões. Não fazer: já temos a memória do projeto.
6. **`npx skills add ... -y`** instala sempre a última versão sem mostrar o que mudou. Se um dia instalar, usar a cópia deste commit.

## Alerta que vale para você (Kaggle)

O autor conta que **teve a conta do Kaggle banida por "abuso de recursos"** ao rodar a geração de modelos 3D nas GPUs grátis. Ele cita os termos do Kaggle: uso "interno, pessoal, não comercial" e proibição de "atividade não ligada a ciência de dados e ML". O nosso Estúdio Dublê e a garota-propaganda das lojas rodam no Kaggle e são uso comercial. Vale ler [kaggle.com/terms](https://kaggle.com/terms) e [kaggle.com/aup](https://kaggle.com/aup) antes de seguir por lá; o caminho seguro para uso comercial é a Vast.ai ou o Modal.

## O que é útil e vem para dentro

Método Enxuto: trazer primeiro o que serve ao LUMIverse Overdrive agora; o resto fica anotado para quando o jogo for construído.

| Skill deles | O que vem para dentro | Para qual agente | Quando |
|---|---|---|---|
| `roblox-liveops` (regras de monetização) | Regras oficiais do Roblox para sorteio pago: mostrar as chances somando 100% antes de pagar, impulso de sorte conta como sorteio pago, `PolicyService` (`ArePaidRandomItemsRestricted`) para quem não pode, nada de "últimas unidades" falso. Bate com o que o MURDOCK já disse do baú. | MURDOCK e LUDO | Agora (baú do LUMIverse) |
| `game-feasibility` | Nota de 0 a 100 em 10 pesos (procura 10, espaço 12, primeiros 2 minutos 15, motivo para voltar no dia 2 de 12, funciona com 1 a 5 pessoas 10, profundidade 10, escopo 8, ser achado 8, monetização 7, risco 8), com teto quando há falha fatal e faixas (85+ forte, menos de 40 não fazer). | PALAMEDES e MARCO | Agora |
| `roblox-market-research` e `roblox-game-ideas` | Pesquisa pelas APIs públicas do Roblox (jogadores ao vivo, visitas, % de curtidas, idade, última atualização) e a "taxa de acerto das cópias" de um sucesso. | SELDON (ou PALAMEDES) | Agora |
| `roblox-code` | Servidor manda em tudo, toda configuração num lugar, regras puras com teste sem abrir o Studio (rojo build, lune, selene), registro de compra para não cobrar duas vezes. | Thomas | Quando começar o código |
| `roblox-game-health` | Números de referência de retenção, tempo de sessão e pagantes. | HEIMDALL | Depois do lançamento |
| `roblox-3d-model`, `roblox-animation` | Modelo e animação no Blender sem tela, dentro do limite do Roblox; lista de licenças das IAs de 3D. | 3D MAKER (e o Blender MCP) | Quando fizer os carros |
| `roblox-ui`, `roblox-map`, `roblox-vfx`, `roblox-sfx`, `roblox-cutscene`, `roblox-texture-gen` | Receitas e checagens de tela, mapa, efeitos e som. São grandes (o de efeitos tem 1.632 linhas): ler em partes só quando precisar. | Thomas, MARCO, APELES | Quando construir |
| `create-roblox-game` (orçamento de tokens) | Imagem custa de novo a cada chamada seguinte; cortar a imagem e preferir um número a uma foto da tela. | MACGYVER | Agora |
| `roblox-build-orchestrator` | Só uma frente mexe no Studio por vez; o resto trabalha em arquivo. | DÉDALO | Quando construir |
| `obsidian-brain` | Nada novo: a memória do projeto já faz isso. A única ideia é manter o "estado atual" curto. | (nenhum) | Não trazer |
| `roblox-skills-setup` | Nada: é o instalador deles. | (nenhum) | Não trazer |

## Próximo passo sugerido

Trazer as 4 linhas marcadas "Agora" como versões novas de MURDOCK, LUDO, PALAMEDES e MACGYVER, por PR no repo `agentes`, com crédito "ideia adaptada de SyphoDev (youtube.com/@SyphoDev)". Só com o seu OK.
