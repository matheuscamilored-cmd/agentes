# MACGYVER — BASE VIVA DE 26/11/2026

> **Esta base (26/11/2026)** é a de 22/11/2026 copiada inteira, mais a parte I (MCP e conectores), pedida pelo Matheus no MACGYVER v1.5. Na parte B, a linha "MCP" continua valendo e a parte I a detalha. Preços sem mudança: a tabela continua `dados/precos_2026_11_22.json`.

> Base de conhecimento datada do MACGYVER v1.0 (seção 10.1 do DÉDALO). O prompt guarda o método; os números que mudam ficam aqui. Cada atualização é um arquivo **novo** (`MACGYVER_base_AAAA_MM_DD.md`), partindo desta inteira; esta nunca é sobrescrita. Item vencido sai `[VELHO]`; item contradito vira "SUBSTITUÍDO em [data] por [item]".
>
> Etiquetas de força: `[OFICIAL]` (página do fabricante aberta e lida), `[OFICIAL-RESUMO]` (página oficial aberta por um subagente de leitura, que devolveu as frases; vale como oficial para o trecho citado, a conferir de novo na próxima rodada), `[SECUNDÁRIA]` (imprensa, blog de terceiros), `[CASA]` (medido ou vivido na família, com a data), `[SUPOSIÇÃO]`.
>
> Tabela de preços em JSON para o script: `MACGYVER/dados/precos_2026_11_22.json` (mesmos números da parte A1).

---

## A. Como o token é cobrado na API do Claude

**A1. Preço por milhão de tokens (USD)** `[OFICIAL]` — fonte: https://platform.claude.com/docs/en/about-claude/pricing, aberta em 22/11/2026. Reconferir até 20/02/2027 ou no lançamento de modelo novo.

| Modelo | Entrada | Escrita de cache 5 min | Escrita de cache 1 h | Leitura de cache | Saída |
| :---- | :---- | :---- | :---- | :---- | :---- |
| Fable 5.2 | 8 | 10 | 16 | 0,20 (0,025x) | 40 |
| Opus 5.5 | 4 | 5 | 8 | 0,20 (0,05x) | 20 |
| Opus 5 / 4.8 / 4.7 / 4.6 / 4.5 | 5 | 6,25 | 10 | 0,50 | 25 |
| Sonnet 5.5 | 2 | 2,50 | 4 | 0,10 (0,05x) | 10 |
| Sonnet 5 | 2 | 2,50 | 4 | 0,20 | 10 |
| Sonnet 4.6 | 3 | 3,75 | 6 | 0,30 | 15 |
| Haiku 5.5 (prompt até 100 mil tokens) | 0,10 | 0,125 | 0,20 | 0,01 | 0,50 |
| Haiku 5.5 (prompt acima de 100 mil) | 0,50 | 0,625 | 1 | 0,05 | 2,50 |
| Haiku 4.5 | 1 | 1,25 | 2 | 0,10 | 5 |

- A saída custa 5 vezes a entrada em todos os modelos da tabela. O raciocínio (thinking) é cobrado como saída `[OFICIAL]` (Claude Code, "Manage costs effectively").
- **Lote (Batch API):** 50% de desconto na entrada e na saída; a maioria termina em 1 hora, o limite é 24 horas, e o lote expira se não terminar em 24 h `[OFICIAL]` (pricing e batch-processing, 22/11/2026). O desconto soma com o do cache.
- **Contexto longo:** do Claude 4.6 em diante (menos o Haiku 5.5), a janela de 1 milhão de tokens tem o mesmo preço por token; um pedido de 900 mil custa por token o mesmo que um de 9 mil `[OFICIAL]`. O Haiku 5.5 muda de preço acima de 100 mil tokens de prompt (cache conta) `[OFICIAL]`.
- **Residência de dados nos EUA** (`inference_geo: "us"`): multiplica tudo por 1,1 `[OFICIAL]`.
- **Modo rápido (fast mode):** Opus 5.5 a 8 / 40; não funciona com lote `[OFICIAL]`.

**A2. Cache de prompt** `[OFICIAL]` — https://platform.claude.com/docs/en/build-with-claude/prompt-caching, aberta em 22/11/2026.

- Escrita: 1,25x a entrada (dura 5 minutos) ou 2x (dura 1 hora). Leitura: 0,1x na maioria; 0,05x no Opus 5.5 e no Sonnet 5.5; 0,025x no Fable 5.1 e 5.2. A escrita de 5 min se paga depois de uma leitura; a de 1 h, depois de duas.
- Tamanho mínimo para entrar no cache: 512 tokens (Fable, Opus 5.5, Opus 5, Sonnet 5.5, Haiku 5.5); 1.024 (Opus 4.8, Sonnet 5, Sonnet 4.6); 2.048 (Opus 4.7); 4.096 (Opus 4.6, 4.5, Haiku 4.5). Abaixo disso não há cache e **nenhum erro aparece**: confira `cache_creation_input_tokens` e `cache_read_input_tokens` na resposta.
- O cache segue a ordem `tools` → `system` → `messages`; mudar uma camada derruba ela e as seguintes. Derrubam o cache: mudar a definição de ferramentas (tudo), ligar ou desligar busca na web ou citações (system e mensagens), modo rápido, `tool_choice`, imagens, parâmetros de raciocínio e o esforço (depende do modelo).
- Pedidos em paralelo: o cache só existe depois que a primeira resposta começa; para acertar o cache em paralelo, espere a primeira.
- Boa prática oficial: o que é estável no começo (instruções, documentos, ferramentas) e o que muda no fim (data, pedido, dados da sessão); a marca de cache no último bloco que se repete igual.
- Instrução nova no meio da conversa sem perder o cache: mensagem `{"role": "system"}` dentro de `messages` (Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable, Opus 5, Opus 4.8), em vez de editar o `system` do topo.

**A3. Esforço (effort)** `[OFICIAL]` — https://platform.claude.com/docs/en/build-with-claude/effort, aberta em 22/11/2026.

- Níveis: `low`, `medium`, `high`, `xhigh`, `max`. Padrão: `medium` no Opus 5.5 e no Haiku 5.5; `high` nos outros. Pôr o padrão explícito é igual a omitir.
- `low`: "o mais eficiente; economia grande com alguma perda de capacidade", para tarefas simples e subagentes. `xhigh`: trabalho longo (mais de 30 minutos) com orçamento de milhões de tokens; "uso de tokens bem maior que `high`". `max`: sem limite de gasto, "muitas vezes por um ganho pequeno".
- O esforço é um sinal de comportamento, não um teto: no esforço baixo o modelo ainda pensa nos problemas difíceis, só que menos.
- Com ferramentas, esforço baixo junta operações, faz menos chamadas, vai direto à ação e confirma em poucas palavras; esforço alto explica o plano e resume mais.
- No Opus 5.5 o raciocínio adaptativo não desliga: o esforço é o controle principal de custo.
- Trocar o esforço do topo no meio da conversa pode derrubar o cache; no Opus 5.5 e no Fable 5.2 a troca por mensagem (`output_config` por mensagem) preserva o cache.
- Recomendação oficial: definir o esforço explicitamente, testar no próprio caso e variar por tipo de trabalho, não no meio de uma conversa que depende do cache.

**A4. Imagens** `[OFICIAL]` — https://platform.claude.com/docs/en/build-with-claude/vision, aberta em 22/11/2026. Imagem de 1000 × 1000 px ≈ 1.296 tokens; 1920 × 1080 é reduzida para 1456 × 819 (≈ 1.560 tokens) na faixa padrão ou fica com ≈ 2.691 na faixa alta. Acima do limite do modelo, a imagem é reduzida antes: mandar maior não melhora, só pesa no envio.

**A5. Contagem de tokens** `[OFICIAL]` — https://platform.claude.com/docs/en/build-with-claude/token-counting. Gratuita (com limite de pedidos por minuto), é uma estimativa e não usa o cache. Desde o Opus 4.7 o tokenizador mudou: contar com o modelo que vai usar. Manda o texto ao provedor: dado pessoal ou segredo não vai.

**A6. Edição de contexto na API** `[OFICIAL]` — https://platform.claude.com/docs/en/build-with-claude/context-editing (beta `context-management-2025-06-27`). Limpa resultados antigos de ferramenta (`clear_tool_uses_20250919`) e blocos de raciocínio (`clear_thinking_20251015`) no servidor. A limpeza derruba o cache do trecho: use `clear_at_least` para que valha a pena.

---

## B. Claude Code

Fontes `[OFICIAL]`, abertas em 22/11/2026: https://code.claude.com/docs/en/costs.md ("Manage costs effectively"), https://code.claude.com/docs/en/prompt-caching.md, https://code.claude.com/docs/en/skills.md e o artigo "Maximizing the value of your Claude Code sessions" (Lydia Hallie, Anthropic, 14/08/2026, https://claude.com/blog/maximizing-the-value-of-your-claude-code-sessions). Reconferir até 20/02/2027.

- **Cada turno reenvia a conversa inteira.** Tudo o que entra (arquivo lido, saída de comando) volta em todo turno seguinte até o fim da sessão, lido do cache. "Uma sessão longa custa mais que o mesmo trabalho em sessões curtas, porque o turno 40 relê os 39 anteriores."
- **Validade do cache:** na assinatura, dentro do limite do plano, a conversa principal pede cache de **1 hora**; subagentes, workflows, compactação e títulos ficam com **5 minutos**. Com chave de API, 5 minutos (`promptCacheTtl` = `1h` muda). Ao passar a usar créditos extras, a conversa principal cai para 5 minutos.
- **Derrubam o cache:** `/model` (cada modelo tem o seu cache), modo rápido, `/compact` (a conversa vira outra), ligar ou tirar servidor MCP sem a busca de ferramentas, imagens velhas removidas em lote, voltar depois de mais de 1 hora. **Mantêm:** editar arquivos, editar o CLAUDE.md no meio, mudar o modo de permissão, chamar skill, `/rewind`.
- **Esforço no Claude Code:** com assinatura ou chave de API, trocar o esforço mantém o cache no Fable 5.1 em diante, Opus 5.5, Sonnet 5.5 e Haiku 5.5; nos outros, a troca no meio relê tudo. (O artigo de 14/08/2026 diz que `/effort` sempre derruba o cache; a página de cache, mais específica, diz o contrário para esses modelos: vale a página.)
- **`/clear` não custa nada; `/compact` custa** (lê a conversa para resumir): barato com o cache quente, caro depois de uma pausa. `/rewind` volta a um ponto já em cache e não custa. Compactar antes de sair para uma pausa longa.
- **`/usage`** mostra o que pesou (skills, subagentes, plugins, servidores MCP em porcentagem), recomendações com a parte do uso a que cada uma se aplica, as tarefas agendadas mais caras e a estatística do cache. **`/context`** mostra o que está carregado antes do primeiro pedido.
- **Lista de skills:** todo nome entra em todo turno; a descrição mais `when_to_use` é cortada em 1.536 caracteres; o orçamento da lista é 1% da janela de contexto, e quando estoura as descrições das skills menos usadas somem. `/skill-doctor` mostra o custo de cada skill e as nunca usadas.
- **Skill depois da compactação:** volta só com os primeiros 5.000 tokens de cada uma, 25.000 no total, das mais recentes para as mais antigas.
- **CLAUDE.md:** carregado em toda sessão; meta oficial de menos de 200 linhas; instrução de um fluxo específico vai para skill.
- **MCP:** definições adiadas por padrão (só o nome entra até o uso). Ferramenta de linha de comando (`gh`, `gcloud`) continua mais barata que MCP. Desligar no `/mcp` o servidor que não vai usar.
- **Saída de comando:** acima de 30.000 caracteres vira arquivo com prévia; o problema é o que fica abaixo (400 linhas de teste passando entram em todos os turnos). Bandeiras de silêncio (`--quiet`, `--reporter=dot`, `| tail -n 100`) ou um gancho (hook) que filtra antes.
- **@arquivo** anexa o arquivo na mensagem e poupa a chamada de leitura; mencionar de novo anexa outra cópia.
- **Subagente:** contexto próprio, devolve só a resposta; paga os próprios turnos e às vezes relê o que a conversa principal já tinha. Compensa quando o trabalho gera muita saída descartável (log, busca ampla); para tarefa pequena é custo a mais. Subagente de tarefa simples com `model: haiku`. A engenharia de contexto da Anthropic fala em resumos de 1.000 a 2.000 tokens devolvidos.
- **Times de agentes:** cerca de 7 vezes mais tokens que uma sessão normal (com os colegas em modo de plano); cada colega gasta até sair.
- **Gasto em segundo plano:** tarefas agendadas e `/loop` mandam o contexto inteiro a cada disparo (e erram o cache depois de 1 hora); mensagens entre sessões e verificações de objetivo também abrem turno com o contexto inteiro; sugestão de próximo pedido e resumo de sessão gastam pouco.
- **Pedido específico custa menos:** "melhore o código" faz varrer o repositório; "valide a entrada da função de login em auth.ts" lê pouco. Modo de plano em tarefa complexa evita retrabalho; parar cedo (Esc) quando vai pelo caminho errado.
- **Média de mercado** (empresas): uns US$ 13 por desenvolvedor por dia ativo, abaixo de US$ 30 para 90% `[OFICIAL]`.

---

## C. Claude.ai (assinatura, chat e projetos)

Fonte `[OFICIAL]`: "Usage limit best practices", https://support.claude.com/en/articles/9797557, aberta em 22/11/2026 ("atualizado há mais de 3 semanas"). Reconferir até 20/02/2027.

- O que pesa no limite: tamanho da mensagem, tamanho do anexo, tamanho da conversa atual, ferramentas (pesquisa, busca na web), modelo, **nível de esforço**, artefatos, tarefas de várias etapas (rodar código, criar arquivo, navegar).
- **Conteúdo de projeto fica em cache e conta menos** quando reaproveitado; o cache expira depois de um tempo sem uso, e a primeira mensagem depois de uma pausa longa conta o conteúdo inteiro de novo.
- Juntar perguntas parecidas numa mensagem; revisar a mensagem antes de mandar; dar o contexto de uma vez; buscar conversas antigas e memória em vez de colar de novo.
- Limite de **5 horas** e **semanal** (no Ultra verificado não há o de 5 horas); acompanhar em Configurações > Uso.

---

## D. Outros provedores (para os softwares do Matheus)

- **Gemini, cache implícito.** Blog do Google de 08/05/2025 `[OFICIAL-RESUMO]`: desconto de 75% nos tokens em cache, automático, mínimo de 1.024 (2.5 Flash) e 2.048 (2.5 Pro); começo do pedido igual e o que muda no fim. Página da API, "atualizada em 23/10/2026" `[OFICIAL-RESUMO]`: cache implícito ligado por padrão do 2.5 em diante; mínimo de 2.048 tokens (2.5 Flash e Pro) e 4.096 (Gemini 4 Argon, 3.8 Flash, 3.6 Flash, 3.1 Pro Preview); a página não diz a porcentagem do desconto `[CONFERIR]` na página de preços (https://ai.google.dev/gemini-api/docs/pricing, não aberta: a rede bloqueou). Reconferir até 20/02/2027. **Consequência para o LifeFit:** prompt de sistema curto não chega ao mínimo e não ganha cache; com o plano grátis (cerca de 20 pedidos por dia, CLAUDE.md do LifeFit) o que manda é o número de pedidos, não o tamanho: a regra sem IA continua sendo a maior economia.
- **OpenAI, cache automático** `[OFICIAL-RESUMO]` (https://developers.openai.com/api/docs/guides/prompt-caching, lida em parte; o resto veio de resumo): ligado por padrão; mínimo de 1.024 tokens no GPT-5.6 em diante; leitura a 0,1x (alguns modelos a 0,05x); validade de 5 a 10 minutos sem uso nos modelos antigos e mínimo de 30 minutos no GPT-5.6 em diante; "instruções estáveis e material de referência primeiro". `[CONFERIR]` na próxima rodada, com a página inteira.

---

## E. Contexto e qualidade (por que menos pode ser melhor)

- **"Context rot"** `[OFICIAL]` (Anthropic, "Effective context engineering for AI agents", 29/09/2025): quanto mais tokens no contexto, pior o modelo lembra o que está nele; acontece em todos os modelos. Contexto é recurso finito com retorno decrescente; a meta é "o menor conjunto de tokens de alto sinal que maximiza o resultado". Técnicas: compactação, notas estruturadas fora do contexto (NOTES.md, memória), subagentes que exploram e devolvem 1.000 a 2.000 tokens, e carregar "na hora" (guardar o caminho, ler quando precisar).
- **"Lost in the Middle"** (Liu et al., 2023, https://arxiv.org/abs/2307.03172; não reaberta nesta rodada, vale pela conferência do DÉDALO de 2026-10-18): o que fica no meio de contextos longos foi usado pior nos modelos estudados.
- **Skills, carga em camadas** `[OFICIAL]` (https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview e best-practices, 22/11/2026): nível 1, nome e descrição, ~100 tokens por skill, sempre; nível 2, o corpo do SKILL.md, "menos de 5 mil tokens", quando aciona; nível 3, arquivos e scripts, só quando lidos (o código do script não entra, só a saída). Boa prática: corpo do SKILL.md com **menos de 500 linhas**; arquivos de referência a um nível do SKILL.md; "este parágrafo justifica o custo em tokens?".

---

## F. Medições da família (22/11/2026) `[CASA]`

Comando: `python3 -I MACGYVER/scripts/medir_tokens.py familia <repo>` no ramo do PR #63 (GEPETO; ramo `claude/project-thread-7hdxcm`, com DÉDALO v1.28 e Thomas v6.39 ainda fora da main em 22/11/2026). Tokens **estimados** (caracteres ÷ 3,5); o número exato sai do `/context` ou da contagem da API.

| Agente | Prompt de maior versão | Prompt (~tokens) | SKILL.md (linhas) | SKILL.md (~tokens) |
| :---- | :---- | ----: | ----: | ----: |
| THOMAS | THOMAS_v6_39_unificado.md | 94.234 | 1.367 | 94.556 |
| ARGOS | ARGOS_v1_14.md | 64.300 | 1.179 | 64.609 |
| DEDALO | DEDALO_v1_28.md | 56.349 | 891 | 56.641 |
| 3D_MAKER | 3D_MAKER_v1_22.md | 51.264 | 1.118 | 51.491 |
| DEMETER | DEMETER_v1_8.md | 48.701 | 1.197 | 49.049 |
| MIDAS | MIDAS_v1_15.md | 42.989 | 935 | 43.274 |
| EDNA | EDNA_v1_10.md | 41.975 | 979 | 42.259 |
| TALES | TALES_v1_4.md | 41.330 | 1.036 | 41.769 |
| MURDOCK | MURDOCK_v1_18.md | 40.380 | 687 | 40.680 |
| PARKER | PARKER_v1_9.md | 40.050 | 864 | 40.340 |
| HERMES | HERMES_v1_14.md | 38.756 | 859 | 39.061 |
| MONETA | MONETA_v1_2.md | 34.704 | 1.214 | 35.284 |
| LUDO | LUDO_v1_11.md | 34.837 | 824 | 35.176 |
| ORFEU | ORFEU_v1_3.md | 34.345 | 1.036 | 34.795 |
| NESTOR | NESTOR_v1_1.md | 33.592 | 1.139 | 34.075 |
| VITRUVIO | VITRUVIO_v1_0.md | 30.599 | 1.031 | 31.035 |
| IRIS | IRIS_v1_6.md | 29.870 | 763 | 30.153 |
| FLASH | FLASH_v1_11.md | 28.973 | 822 | 29.291 |
| PALAMEDES | PALAMEDES_v1_1.md | 28.280 | 949 | 28.767 |
| QUIRON | QUIRON_v1_8.md | 27.268 | 750 | 27.594 |
| HESTIA | HESTIA_v1_6.md | 26.025 | 756 | 26.431 |
| TESEU | TESEU_v1_10.md | 25.907 | 594 | 26.200 |
| APOLO | APOLO_v1_1.md | 25.241 | 775 | 25.738 |
| SHERAZADE | SHERAZADE_v1_5.md | 24.466 | 765 | 24.765 |
| MISTICA | MISTICA_v1_3.md | 24.157 | 755 | 24.450 |
| GEPETO | GEPETO_v1_0.md | 23.021 | 779 | 23.635 |
| ATLAS | ATLAS_v1_1.md | 21.660 | 745 | 22.116 |
| MARCO | MARCO_v1_0.md | 21.319 | 749 | 21.833 |
| PROMETEU | PROMETEU_v1_5.md | 21.367 | 691 | 21.765 |
| LEONIDAS | LEONIDAS_v1_5.md | 20.256 | 616 | 20.609 |
| HEFESTO | HEFESTO_v1_0.md | 14.658 | 578 | 15.017 |
| ARACNE | ARACNE_v1_5.md | 13.877 | 437 | 14.231 |
| APELES | APELES_v1_3.md | 13.333 | 517 | 13.702 |

- 33 skills somam ~1,13 milhão de tokens; a mediana é ~30 mil. **As 33 passam da referência oficial** (500 linhas ou ~5 mil tokens no corpo do SKILL.md): cada acionamento põe de 14 mil a 95 mil tokens no contexto, e eles voltam em todo turno seguinte da conversa (do cache, a 0,05x no Opus 5.5, mas ocupando a atenção do modelo).
- **O próprio MACGYVER** (medido depois, no mesmo dia, com a revisão do Thomas aplicada): prompt ~13,8 mil tokens, 482 linhas; também passa dos ~5 mil tokens da referência. É o candidato natural a piloto da carga em camadas, se o Matheus aprovar (ficha, ponto 2).
- O motivo é uma decisão da casa (`_skills/LEIA-ME.md`, 23/10/2026): "o prompt inteiro, cópia palavra por palavra; nada é cortado", e a regra do Matheus de nunca enxugar com perda. A saída que respeita as duas é **reorganizar sem perder** (seção 12 do prompt), nunca cortar.
- **As instruções do projeto Dédalo** mandam ler a versão oficial do DÉDALO inteira antes de qualquer tarefa: ~56 mil tokens por thread, antes do primeiro passo. Ponto em aberto para o Matheus (ficha).
- **Conta de sessão** (Opus 5.5, base de 60 mil tokens, 3 tarefas de 15 turnos, 3 mil tokens novos e 1.500 de saída por turno; `sessao`): sem cache US$ 30,51; com cache US$ 4,33; com cache e `/clear` entre as tarefas US$ 3,72 e 42% menos tokens de entrada enviados (4,25 milhões contra 7,29 milhões). O cache é a maior alavanca em dólar; o `/clear` pesa mais no volume (e no limite do plano, que conta tamanho de conversa) do que no dólar, porque a leitura de cache do Opus 5.5 é barata.

---

## G. Lições da casa `[CASA]`

- **20/10/2026:** dez subagentes em esforço máximo, cada um lendo prompt, base, bateria e pesquisa, estouraram o limite **semanal** da conta às 22h59 UTC; tudo parou até 21/10 20h UTC. Paralelismo não divide o custo, só o tempo. Desde então: gravar e subir o que já existe antes de seguir, limitar a pesquisa por subagente (25 a 40 buscas para dez agentes foi demais), avisar quando pedirem esforço máximo em lote (memória do projeto, "limite-semanal-subagentes").
- **Modelos e esforço combinados com o Matheus (21 e 23/10/2026):** tudo no Opus 5.5 médio; 3D MAKER no Opus 5.5 alto; EDNA no Opus 5.5 extra; chats de gerenciamento dos agentes no Opus 5.5 baixo; nada no Fable. O MACGYVER recomenda dentro disso e propõe mudança com número, nunca troca sozinho.
- **24/10/2026:** a cota de leitura de páginas era de cerca de 100 por hora, dividida entre os subagentes (DÉDALO 15.2).
- **LifeFit:** Gemini no plano grátis, ~20 pedidos por dia, só para interpretação de verdade; o resto por regras, sem IA. Exemplo de economia que **melhora** o produto (o app funciona igual sem a chave).
- **22/11/2026, nesta pesquisa:** páginas grandes de documentação lidas por `grep` e por seção (o arquivo de cache da API tem 155 KB) em vez de inteiras; páginas bloqueadas pela rede lidas por um subagente de leitura com pedido de no máximo 250 palavras.
- **22/11/2026, piloto de camadas no MACGYVER:** 0 linhas perdidas, referência certa em 10 de 10 casos, qualidade empatada na bateria (1,83 e 1,84); mas o núcleo era ~80% do prompt, o modelo leu de 1 a 5 referências por caso (as pequenas quase sempre) e cada leitura custou uma chamada: ~10% a menos no que a skill carrega e +6% de tokens no total da bateria. Lição: camadas pagam quando o núcleo é pequeno perto do todo (Thomas); referência pequena que quase toda tarefa lê vai para o núcleo; o "leia quando" é estreito; mede-se o total da sessão, não só o corpo da skill (`execucoes/2026_11_22_camadas/`).

---

## H. Para abrir na próxima conferência

- https://ai.google.dev/gemini-api/docs/pricing (desconto do cache implícito; rede bloqueou em 22/11/2026).
- https://developers.openai.com/api/docs/guides/prompt-caching (página inteira).
- https://code.claude.com/docs/en/model-config.md (escolha de modelo e esforço no Claude Code; não aberta).
- https://claude.com/pricing (planos da assinatura; não aberta).
- https://arxiv.org/abs/2307.03172 (Lost in the Middle; bloqueada em 22/11/2026).

---

## I. MCP e conectores (26/11/2026)

Fontes abertas e lidas em 26/11/2026 `[OFICIAL]`, salvo onde diz outra coisa:
- Anthropic, "Code execution with MCP: building more efficient agents" (04/11/2025): https://www.anthropic.com/engineering/code-execution-with-mcp
- Anthropic, "Introducing advanced tool use on the Claude Developer Platform" (24/11/2025): https://www.anthropic.com/engineering/advanced-tool-use
- Anthropic, "Writing effective tools for agents": https://www.anthropic.com/engineering/writing-tools-for-agents
- Claude Code, MCP: https://code.claude.com/docs/en/mcp (lida por `grep`, 178 KB); Agent SDK, tool search: https://code.claude.com/docs/en/agent-sdk/tool-search
- Cloudflare, "Code Mode: give agents an entire API in 1,000 tokens": https://blog.cloudflare.com/code-mode-mcp/ `[SECUNDÁRIA]` (a rede bloqueou a página; vale o título e o resumo da busca)
- Atlassian Labs, *mcp-compressor* (anúncio no blog da Atlassian e PyPI 0.40.2, lido em 26/11/2026) `[SECUNDÁRIA]`; o repositório no GitHub não abriu daqui e a licença não foi conferida.

**I1. Os dois ralos.** Definições de ferramenta no contexto e resultado intermediário passando pelo modelo. Exemplo da Anthropic: uma transcrição de reunião de 2 horas passando do Drive para o Salesforce custa uns 50 mil tokens a mais; com o código chamando as ferramentas, um caso caiu de 150 mil para 2 mil tokens (98,7%).

**I2. Busca de ferramentas (tool search).** Na API: `defer_loading: true` por ferramenta ou por servidor inteiro (`mcp_toolset` com `default_config`), com exceções carregadas sempre; busca por regex ou BM25. Números do artigo: ~85% menos tokens nas definições; ~8,7 mil tokens com a busca contra ~77 mil sem ela, com mais de 50 ferramentas MCP (só 5 servidores comuns, 58 ferramentas, já somam ~55 mil; a Anthropic viu 134 mil antes de otimizar); acerto de 49% para 74% (Opus 4) e de 79,5% para 88,1% (Opus 4.5) nas avaliações de MCP. Não quebra o cache: o que é adiado fica fora do começo do pedido.

**I3. Busca de ferramentas no Claude Code.** Ligada por padrão (sem `ENABLE_TOOL_SEARCH`). `auto` e `auto:N` deixam as definições entrarem inteiras até passarem de 10% (ou N%) da janela; `false` desliga. Negar `ToolSearch` em `permissions.deny` também faz as ferramentas MCP entrarem inteiras. `alwaysLoad: true` no servidor (ou `_meta["anthropic/alwaysLoad"]` na ferramenta) carrega sempre: "para um número pequeno de ferramentas que o Claude precisa em todo turno". Com a busca, o servidor que termina de conectar no meio do trabalho aparece na mesma rodada, e a falha de conexão de um servidor é contada ao modelo.

**I4. Tamanho do que entra.** Descrição de ferramenta carregada sempre e instruções do servidor: cortadas em 4.096 caracteres; descrição achada pela busca: 16.384 (`CLAUDE_CODE_MAX_MCP_DESCRIPTION_LENGTH` muda os dois). A busca lê o começo da descrição: as palavras de busca vão no início. Resultado: aviso acima de 10 mil tokens; teto `MAX_MCP_OUTPUT_TOKENS` padrão 25 mil (acima disso vira arquivo na pasta `tool-results` com o caminho na conversa); texto acima de 50 mil caracteres também vira arquivo; erro acima de ~11 mil caracteres fica com os 5 mil primeiros e os 5 mil últimos; resposta acima de 16 MiB falha. Servidor pode subir o teto de uma ferramenta com `_meta["anthropic/maxResultSizeChars"]`.

**I5. Desligar sem apagar.** `/mcp` liga e desliga; `disabledMcpServers` (lista de servidores do usuário, de plugin e conectores do claude.ai desligados por projeto) e `enabledMcpServers` (para os que nascem desligados); `disabledMcpjsonServers` recusa servidor do `.mcp.json` do projeto.

**I6. Chamada de ferramenta por programa (Programmatic Tool Calling).** Na API: a ferramenta marcada com `allowed_callers` é chamada de dentro da ferramenta de execução de código; o resultado vai para o script, não para o modelo. Artigo: 37% menos tokens em pesquisa complexa e melhora de acerto em avaliações de busca. Vale mais com dado grande, muitas chamadas em cadeia e chamadas em paralelo; documentar o formato do retorno.

**I7. Exemplos de uso (`input_examples`).** Acerto de 72% para 90% em parâmetros complexos; somam tokens na definição, então só onde há erro de parâmetro.

**I8. Resposta da ferramenta.** Parâmetro `response_format` com "concise" e "detailed": no exemplo do Slack, 72 contra 206 tokens (~1/3). Paginação, recorte, filtro e truncamento com padrões razoáveis; quando truncar, dizer ao modelo como pedir o resto. O Claude Code limita a 25 mil tokens por padrão.

**I9. Code Mode (Cloudflare).** Duas ferramentas (`search` e `execute`) dão ao modelo a API inteira da Cloudflare em ~1.000 tokens, escrevendo código contra uma interface tipada `[SECUNDÁRIA]`.

**I10. mcp-compressor (Atlassian Labs).** Proxy entre o cliente e os servidores: níveis de compressão da lista de ferramentas, formato TOON no resultado, modos que expõem o servidor como linha de comando e geração de cliente em shell, Python e TypeScript; o anúncio fala em "até 97%" `[SECUNDÁRIA]`. **Não instalado** (seção 15, item 12 do MACGYVER v1.5): fica no meio de todos os conectores. Ideias trazidas, reescritas: níveis de detalhe na lista, resultado compacto, servidor virando linha de comando.

**I11. Medição da casa (26/11/2026)** `[CASA]`. `python3 -I MACGYVER/scripts/medir_tokens.py mcp` no ambiente da nuvem do Claude Code desta conversa (os plugins vêm sincronizados da conta do Matheus): 85 plugins, 732 skills, 238 servidores MCP de plugin, 8 plugins com ganchos. Lista de skills: ~3,6 mil tokens só nos nomes (entram sempre) e ~102 mil se todas as descrições entrassem (teto; o Claude Code corta as descrições quando a lista passa de 1% da janela, parte B). A maioria dos plugins é de áreas que a casa não usa (consultoria financeira, CRMs americanos, bancos de dados, Unity). No mesmo ambiente, a lista de ferramentas adiadas trazia 242 só do ElevenLabs e mais de 130 servidores de plugin que falharam ao conectar a cada sessão. O número exato da conversa sai do `/context` e do `/usage` no PC dele.

**I12. Lição da casa (26/11/2026)** `[CASA]`. Nesta pesquisa, as páginas oficiais (até 270 KB) foram baixadas com `curl` e lidas por `grep` e um extrator de 10 linhas: só os trechos com números entraram na conversa. É o Code Mode sem montar nada.

