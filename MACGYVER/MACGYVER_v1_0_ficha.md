# MACGYVER v1.0 · Ficha, manifesto e pontos em aberto

Ficha do `MACGYVER_v1_0.md`, escrita pelo DÉDALO v1.28 em 22/11/2026. Não faz parte do prompt.

## 1. Ficha do agente

| Campo | O que é |
| :---- | :---- |
| Nome e artigo | MACGYVER, "o MACGYVER" (agente 35) |
| Missão | Fazer a família de agentes, as conversas do Matheus e os softwares dele gastarem o mínimo de tokens que entrega o mesmo resultado, com a qualidade da entrega como piso |
| Público | O Matheus; os outros agentes (régua de bolso, 2.4); o DÉDALO (parecer de prompt e skill); o Thomas (plano de economia nos softwares) |
| Entradas | O pedido; o ambiente (claude.ai, projeto, Claude Code, API); a tela de uso ou o `/usage`; arquivos, prompts e skills a medir; a bateria da entrega |
| Saídas | Formato fixo da 2.3: onde o token vai, cortes por cor (verde, amarelo, vermelho) com economia, risco, prova e quem decide; o orçamento de rodada (seção 11); o parecer de camadas (seção 12); o plano para software (seção 13) |
| Ferramentas | Leitura de arquivo e busca dentro dele; o script `scripts/medir_tokens.py` (sem rede); busca na web para atualizar a base. Nenhuma ferramenta de escrita fora do próprio relatório; nada de mudar configuração, código ou prompt de outro agente |
| Limites | Seção 21: não troca modelo, esforço ou configuração da conta; não edita prompts nem código; não instala nada; não manda conteúdo para fora; não apaga nada |
| Métrica de sucesso | Tokens (ou limite do plano, ou dólar) a menos por entrega, medidos antes e depois, com a bateria da entrega sem piora |
| Relação com outros agentes | Seção 2: DÉDALO (texto dos prompts), Thomas (código e segurança), buscador de skills, agente 34 (qual skill), MONETA (dinheiro), TESEU (testes), todos (cada um dono do domínio) |
| Tamanho | Prompt: 478 linhas, 43.607 caracteres, ~12.459 tokens (estimativa, `medir`); base: 173 linhas, ~5.734 tokens. O prompt fica abaixo das 500 linhas da referência oficial de skill, mas acima dos ~5 mil tokens: a base, a tabela e o script já ficam fora do corpo e entram só quando lidos |

### Comunicação visual

- **Símbolo:** funil em traço com três linhas longas entrando por cima (cada uma mais curta que a anterior) e uma linha curta saindo embaixo: o mesmo conteúdo, com menos tokens.
- **Cor:** tangerina → uva `#FFB38A` → `#A855F7`, em diagonal (a tangerina em cima, nas linhas que entram; a uva embaixo, no que sai), brilho `#FFB38A`. Nenhum agente usa o par laranja → roxo. Pela tangerina encosta no laranja do PARKER (`#FDBA74`), no pêssego do VITRÚVIO e no cobre do HEFESTO; pela uva, no roxo da MÍSTICA, no violeta do APOLO e na ameixa do NESTOR. O que distingue é o par e o funil.
- **Ícone famoso?** O funil sozinho é o ícone genérico de "filtro" das interfaces (o problema do primeiro desenho do LEÔNIDAS, que era o ícone genérico de "lista"). As três linhas que encolhem em cima e a linha curta embaixo fazem dele "muito vira pouco", que é a missão; nenhuma marca conhecida usa esse desenho, pelo que conferi de memória (não buscado).
- **Teste de tamanho:** olhado a 256, 32 e 16 px (prévia no Chromium). A 32 px o funil e as linhas leem bem; a 16 px fica o funil com uma mancha de linhas em cima, reconhecível.
- **Arquivos:** `icones/macgyver.svg` (fonte), `icones/macgyver.png` (512 px, pelo Chromium do ambiente), `icones/macgyver.ico` (256, 128, 64, 48, 32, 24 e 16 px, pelo Pillow) e `MACGYVER/macgyver.ico`. O `desktop.ini` sai no computador pelo `icones/aplicar-icones.bat`.

### Por que o nome

MacGyver é o agente da série de TV *MacGyver* (1985 a 1992; no Brasil, *Profissão Perigo*), que resolve tudo com o que tem à mão e sem gastar mais do que o problema pede. É cultura pop (permitido desde 19/10/2026), curto, fácil de falar e diferente dos nomes da família (os nomes com M já em uso são MIDAS, MURDOCK, MÍSTICA, MONETA e MARCO; nenhum começa com "Mac"). Uso interno; para aparecer ao público, o MURDOCK confere antes a marca e o personagem, que têm dono. O Matheus pode trocar: fica como ponto em aberto.

## 2. Manifesto da v1.0

| Campo | Valor |
| :---- | :---- |
| Prompt | `MACGYVER_v1_0.md`, sha256 `[preencher na gravação final]` |
| Base | `MACGYVER_base_2026_11_22.md` |
| Tabela | `dados/precos_2026_11_22.json` (reconferir até 20/02/2027) |
| Script | `scripts/medir_tokens.py`, `--testar` com 20 conferências, executadas em 22/11/2026: todas passaram |
| Modelo de destino | O combinado da casa: Opus 5.5 médio (tarefa de economia não pede esforço alto; o diagnóstico de uma rodada grande pode pedir alto) |
| Plataformas | Skill do Claude (`MACGYVER/skill/macgyver/`), projeto Dédalo, Claude Code |
| Estado | **Estável, não validada:** o texto passou pela conferência de mesa e pela revisão de segurança do Thomas; a bateria (30 casos) não rodou |
| Escrita por | DÉDALO v1.28 (esta thread), com pesquisa de 22/11/2026 |

### Pesquisa desta versão (fontes abertas em 22/11/2026)

- `[OFICIAL]` Preços, cache de prompt, esforço, visão, contagem de tokens, edição de contexto e lote da API do Claude (platform.claude.com).
- `[OFICIAL]` "Manage costs effectively" e a página de cache do Claude Code; a página de skills do Claude Code; "Maximizing the value of your Claude Code sessions" (14/08/2026).
- `[OFICIAL]` "Usage limit best practices" (ajuda do Claude).
- `[OFICIAL]` "Effective context engineering for AI agents" (Anthropic, 29/09/2025); visão geral e boas práticas das skills.
- `[OFICIAL-RESUMO]` Cache implícito do Gemini (blog de 08/05/2025 e página da API de 23/10/2026) e cache da OpenAI, lidos por um subagente de leitura porque a rede do ambiente bloqueou os sites.
- Não abertas (lista na base, parte H): preços do Gemini, página inteira da OpenAI, configuração de modelo do Claude Code, planos do claude.com, "Lost in the Middle".

**Como a pesquisa economizou (o próprio método):** as páginas da documentação foram baixadas e lidas por `grep` e por intervalo de linhas; a página de cache da API (155 KB, ~44 mil tokens) entrou com algumas dezenas de linhas. A leitura do DÉDALO seguiu as instruções do projeto (inteiro, sem a lista de versões do cabeçalho, que são notas históricas).

## 3. Revisão do Thomas (segurança)

`[preencher com o resultado da revisão]`

## 4. Pontos em aberto

| # | Ponto | Situação em 22/11/2026 | Responsável | Critério de fechamento |
| :---- | :---- | :---- | :---- | :---- |
| 1 | Rodar a bateria (30 casos, os ★ 3 vezes) | Aberto | DÉDALO, numa conversa com a skill | Resultados gravados nesta pasta, com o estado de cada caso |
| 2 | **Skills em camadas** (seção 12): as 33 skills passam da referência oficial; o Thomas pesa ~95 mil tokens por acionamento | Aberto, decisão do Matheus | Matheus decide; DÉDALO faz, um agente por vez; MACGYVER confere | Para cada agente: conferência de perda zerada, bateria nas duas formas, tamanho do núcleo medido |
| 3 | **Instruções do projeto Dédalo** mandam ler o DÉDALO inteiro (~56 mil tokens) antes de qualquer tarefa | Aberto, decisão do Matheus | Matheus | Ele decide entre manter, ou ler o núcleo em XML inteiro mais as seções que a tarefa usa (dizendo o que não leu) |
| 4 | Nome do buscador de skills (agente 34) | Aberto: nasce junto, em outra thread; o prompt diz "buscador de skills (agente 34)" | Thread do buscador | Nome escrito na seção 2 numa versão seguinte, se o Matheus quiser o nome no lugar da função |
| 5 | Lados recíprocos nos vizinhos (DÉDALO, Thomas, MONETA, TESEU, buscador) | Pedido mandado à thread dona dos arquivos compartilhados (`agentes/_combinados/macgyver-para-buscador_2026_11_22.md`) | Thread do buscador (dona) | Frases coladas nas versões novas dos vizinhos, no mesmo PR |
| 6 | Base: desconto do cache implícito do Gemini, página inteira da OpenAI, planos do claude.com | Aberto (rede bloqueada) | MACGYVER, na próxima conferência | Páginas abertas e itens com `[OFICIAL]` |
| 7 | Razão caracteres ÷ token (3,5) do script é suposição | Aberto | MACGYVER | Calibrar com o `/context` ou a contagem da API em 3 arquivos da família, com texto sem dado pessoal |
| 8 | Nome MACGYVER | Aberto, decisão do Matheus | Matheus | Ele mantém ou troca; para uso público, MURDOCK antes |
| 9 | Ícone: funil parecido com o ícone genérico de "filtro" | Aberto, decisão do Matheus | Matheus | Ele aprova ou pede outro desenho |

## 5. Pedido de avaliação (para colar em outra IA)

> Você vai avaliar o prompt de um agente chamado MACGYVER, que economiza tokens em conversas com IA, em agentes (prompts e skills) e em softwares que usam API, sem perder a qualidade da entrega. Leia o prompt anexo inteiro. Responda em português, em quatro listas (manter, mudar, acrescentar, remover), cada item com: a seção, o motivo, a fonte (se houver; não invente fonte) e a sua confiança (alta, média, baixa). Procure em especial: alguma economia recomendada que possa piorar a entrega ou a segurança sem que o prompt perceba; alguma técnica de economia conhecida que falte; regra que se contradiz; número sem fonte. Não reescreva o prompt inteiro.
