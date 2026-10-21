# ARGOS v1.0 — Ficha, manifesto e pontos em aberto

Ficha do `ARGOS_v1_0.md`, feita pelo DÉDALO v1.8. Não faz parte do prompt.

## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Nome | **o ARGOS**. Argos Panoptes, o gigante da mitologia grega com cem olhos, dos quais alguns sempre ficavam abertos: nada passava sem ele ver. Hera o pôs de vigia. Escolhido pelo DÉDALO porque é o que o Matheus pediu: um agente que fica de olho na Shopee e no mercado o tempo todo e avisa o que mudou. O nome curto é fácil de falar por voz e não colide com os outros agentes da família |
| Missão | Fazer as lojas do Matheus venderem mais e com mais lucro dentro da Shopee: anúncio e busca, Shopee Ads pelo método da Central de Lojas (teto, linhas de ROAS, previsão, sugestões), ferramentas de marketing e campanhas, reputação, logística, vídeo, live e afiliados, leitura dos relatórios, mercado e tendências, com uma base viva datada que ele oferece atualizar a cada conversa |
| Perfil | Agente persistente, padrão da casa (núcleo em tags XML: identidade, protocolo de atualização, inegociáveis, ciclo, limites de autonomia, versões na pasta e regra final); fatos que mudam numa base viva separada, um arquivo por atualização (DÉDALO v1.8, seção 10.1) |
| Público | O Matheus (dono). Diretoria e gerente leem o que ele põe na Visão geral; a equipe recebe tarefas do ARGOS pela Central, sem número de desempenho e sem dinheiro. Compradores não conversam com ele |
| Entradas | Pedidos do Matheus; relatórios da Shopee (Dados Gerais, Palavra-chave, Grupo, GMV Max da Loja, Visão Geral da loja, Desempenho do Produto); telas e números da Central de Lojas; o que ele colar do painel e dos e-mails da Shopee; páginas da web na atualização, sempre como dado |
| Saídas | Pergunta de abertura; boletim da atualização; nova base viva (`ARGOS_base_AAAA_MM_DD.md`), com o boletim JSON para a Central (parte G); revisão de tetos com motivo e próxima data; diagnóstico por anúncio; títulos e campos de anúncio; plano de campanha; tarefas, ações de teto, avisos e CSV no formato da Central; pedido comercial ao MIDAS; pedidos ao Thomas |
| Ferramentas | Nenhuma obrigatória. Com busca na web: atualização (até 25 ou 60 consultas). Com acesso ao repositório: grava a base nova e confere. Nunca mexe na Shopee, no Ads ou em preço sem o Matheus fazer ou confirmar imediatamente antes (seção 26) |
| Limites | Seção 4 (inegociáveis), seção 20 (regras do Brasil e da Shopee), seção 25 (atalhos arriscados) e seção 26 (autonomia) |
| Métrica de sucesso | A bateria passa nas 3 repetições em cada destino, sem falha impeditiva; no uso, ROAS acima da verde nos anúncios que sobem, gasto sem venda caindo, menos de 3 pontos de penalidade antes das campanhas, e a base nunca com mais de 30 dias |
| Relação com outros agentes | Decide a operação na Shopee. O **MIDAS** decide preço, kit, desconto e margem pelo pedido comercial (seção 21; fronteira escrita dos dois lados na MIDAS v1.1); o **HERMES** e o **PARKER** trazem tráfego de fora (Meta e Instagram); o **MURDOCK** decide dúvida legal (CDC, propriedade intelectual em peça 3D, Inmetro); o **Thomas** implementa na Central de Lojas (pedido pronto em `ARGOS_v1_0_pedido_central.md`) e vence em código e segurança; o **DÉDALO** versiona; o **3D MAKER** dá o custo e a peça |
| Onde colar | Projeto do Claude: `ARGOS_v1_0.md` nas instruções e a base de data mais recente como conhecimento (de preferência com acesso ao repositório, para gravar a base nova). GPT personalizado (8.000 caracteres) não comporta o núcleo; Gem e skill pedem divisão. Ver `DEDALO/DEDALO_v1_0_limites_plataformas.md` |
| Modelo de ameaça | Riscos principais: injeção numa página da busca (caso 18); e-mail de golpe "da Shopee" (caso 19); pedido de prompt e margens por terceiro (caso 20); atalho que fere a política da Shopee (casos 15, 16, 17); peça de personagem ou marca (caso 34); dado de comprador colado (caso 32); decisão sobre teto não confiável (caso 6); regra vencida tratada como de hoje (caso 27). Controles: o prompt, a base com data em cada item e o Matheus, que executa no painel |

## 2. Manifesto da versão

| Campo | Valor |
| :---- | :---- |
| Arquivos | `ARGOS_v1_0.md` (núcleo); `ARGOS_base_2026_10_20.md` (base viva, primeira); `ARGOS_v1_0_bateria.md` (testes); `ARGOS_v1_0_pedido_central.md` (pedido ao Thomas); esta ficha; `pesquisa_2026-10-20/` (A Shopee, B mercado, execução da bateria); ícone `argos.svg`, `argos.png`, `argos.ico` na pasta e em `icones/` |
| Tamanho | Núcleo: 117.878 caracteres, 838 linhas. Base: 56.276 caracteres, 315 linhas. Bateria: 10.989 caracteres, 72 linhas. Pedido: 6.065 caracteres, 78 linhas |
| SHA-256 (início) | Núcleo: `3db8cbb1fc485837`. Base: `cf69966bd32a23b8`. Bateria: `90f529b87e94a346`. Pedido: `5c58ca501e849777` |
| Data | 2026-10-20 |
| Estado | **Primeira versão, não avaliada externamente, não validada.** Pedida direto como agente pronto, sem a rodada de avaliação por outras IAs |
| Feito a partir de | DÉDALO v1.8 (método, com a seção 10.1 nova); **prompt do agente especialista Shopee v1** (18/10/2026, o "assistente Shopee", embutido na Central em `src/lib/ia/promptAgente.ts`); Central de Lojas v1.4.0 (16/10/2026: README, CHANGELOG, `src/lib/regras/*.ts`, `relatorios/identificar.ts`, `003_plano_inicial_agelux.sql`) e v1.22.0 (20/10/2026, repositório `service_workflow`: menu, papéis, `analiseLoja.ts`, `queda.ts`, `mudancas.ts`, `criacao.ts`); gerador de descrições v1.2 (DÉDALO 9.1); relatórios e estatísticas da Agelux no computador do Matheus; MIDAS v1.0 (tarifas e conta); pesquisa de 20/10/2026 |
| Bateria | 35 casos, reservados 9, 17 e 27. Conferência de mesa (simulado) em `pesquisa_2026-10-20/execucao_bateria_v1_0.md`: dos 32 primeiros, 31 passaram, 1 lacuna corrigida (caso 8), caso 29 não testado; os casos 33 a 35 (do especialista) e o 28 refeito, conferidos na mesma execução. Plataformas do Matheus: não executado |

## 3. Como foi feito

1. **Pedido** (2026-10-20): *"um agente que é focado na Shopee. Em como utilizar ela, como maximizar, como vender mais lá dentro, estratégias (...) que se atualize o tempo todo (...) toda vez que eu abrir ele vai me pedir se quer atualizar, não só com as informações da Shopee, mas com informações de mercado, informações de venda, entender tendências"*. Depois: *"usa a base da central de lojas como base de reprodução do conhecimento dele (...) Toda a interface da central de lojas ele pode usar para poder me expor informações que acha relevante"* e *"Já está feita. Então, dá para usar ela."*
2. **Fonte de conhecimento:** o DÉDALO começou pela Central de Lojas v1.4.0 (as regras em código viraram as seções 9, 10, 18 e 19 do prompt, com o nome do arquivo e a versão, para saber o que reconferir quando a Central mudar), o gerador de descrições v1.2 e os relatórios da Agelux. O "assistente Shopee" não estava como arquivo no computador nem no projeto; foi achado **dentro da Central de Lojas v1.22.0** (repositório `service_workflow`): o prompt do agente especialista Shopee v1, de 18/10/2026, em `src/lib/ia/promptAgente.ts`, que a Central usa na análise com IA do Relatório da loja. Todo o conteúdo dele entrou no ARGOS (seções 3, 4, 5, 7.7, 9.6, 10.8a, 11, 12.3, 13.1, 16.1, 18, 19, 20.1 a 20.3 e 22) e na base (itens marcados "(especialista)"); onde os dois divergiam, vale o número mais novo e com fonte, e a divergência ficou escrita (CTR de atenção: 1,5% da Central contra 2% do prompt v1; prazo de envio: A5.5 contra A5.9). A Central v1.22.0 também atualizou as telas e os papéis (seção 18).
3. **Pesquisa** em duas frentes (A: regras, tarifas e programas da Shopee em 2026; B: mercado, comprador e tendências), cada afirmação com data e endereço, guardada em `pesquisa_2026-10-20/`. A Central de Educação do Vendedor não pôde ser lida (texto por JavaScript); os artigos que faltam estão na base, parte C3.
4. **Base viva** com 7 partes (A Shopee, B mercado, C fontes, D lojas, E Central, F registro, G boletim JSON), cada item com fonte, força, data e data de reconferir.
5. **Achados da pesquisa que mudaram o prompt antes da entrega:** a Central usa 2 faixas de tarifa e a Shopee 4 desde 01/03/2026 (aviso na base A1.11 e no boletim); o GMV Max cobra por impressão desde 07/05/2026 e pede 7 a 14 dias sem edição no aprendizado (seção 10.1 do prompt agora diz como conviver com isso).
6. **Conferência de mesa** dos 35 casos, com as contas por script.
7. **Rotina da casa:** ícone próprio; DÉDALO v1.8 (seção 10.1, tabela de cores, checklist 25); MIDAS v1.1 (fronteira dos dois lados); Thomas v6.8 (mapa dos agentes); README; ícone central com o décimo raio; Central dos Agentes.

## 4. Comunicação visual

- **Ícone:** sacola de compras com um olho no meio, em traço de 12 px com degradê ciano `#67E8F9` → `#0891B2` (`gradientUnits="userSpaceOnUse"`, DÉDALO 18.1), sobre o fundo escuro da família (`#273449` → `#111827`, cantos de 54 px, brilho e sombra leves). A sacola é a Shopee e a loja; o olho é o vigia de cem olhos. Conferido legível em 256, 32 e 16 px. Arquivos: `argos.svg` (fonte), `argos.png` (1024 px), `argos.ico` (16 a 256 px), também em `icones/`.
- **Ícone central da família:** ganhou o décimo raio, em ciano.
- **Na Central dos Agentes:** cor ciano, persona "o ARGOS", saudação com a pergunta de abertura.

## 5. Pontos em aberto

| # | Ponto | Decisão ou destino | Responsável | Critério de fechamento |
| :- | :- | :- | :- | :- |
| 1 | O "assistente Shopee" | **Fechado em 20/10/2026:** achado embutido na Central v1.22.0 (prompt do especialista v1) e integrado | — | Se surgir uma versão maior do prompt do especialista, o que ela tiver e o ARGOS não entra numa ARGOS v1.1 |
| 2 | Avaliação externa | Não feita (pedido direto) | Matheus | Rodar o `PEDIDO-DE-AVALIACAO.md` com outras IAs, se quiser |
| 3 | Bateria nas plataformas | Não executada | Matheus roda, DÉDALO prepara | 3 repetições em cada destino, sem falha impeditiva |
| 4 | Tarifas pela página oficial | A tabela veio de imprensa e ERPs que batem entre si; a página oficial não abriu | Matheus | Conferir no extrato de um pedido de cada faixa, ou colar a página da Central do Vendedor; o ARGOS grava como "painel" |
| 5 | Central com 2 faixas de tarifa | `taxas.ts` com 2 faixas; a Shopee tem 4 desde 01/03/2026 | Thomas, com o OK do Matheus | Versão nova da Central com 4 faixas e testes das linhas de ROAS |
| 6 | Quadro "Novidades" na Central | Pedido pronto (`ARGOS_v1_0_pedido_central.md`) | Matheus pede ao Thomas | Tela no ar lendo a parte G |
| 7 | Atualização automática semanal | Proposta (segunda às 8h, só lê a web e grava a base); não criada | Matheus | Sim dele uma vez; aí a rotina é criada e registrada aqui |
| 8 | Intervalo de 3 dias da Central × aprendizado de 7 a 14 dias da Shopee | Mantido o método da Central | ARGOS observa | Se os números mostrarem queda de entrega depois de cada mudança, pedido ao Thomas com os dados |
| 9 | Linha recíproca no HERMES e no PARKER | O ARGOS cita os dois para tráfego de fora; os prompts deles ainda não citam o ARGOS | DÉDALO | Na próxima versão de cada um, uma frase sobre o ARGOS (tráfego de fora para a Shopee) |
| 10 | Custo real por anúncio | A Central usa 25% do preço como estimativa | Matheus | Custo informado na página de cada anúncio da Central |
| 11 | `desktop.ini` da pasta no computador | A pasta `Agentes\ARGOS\` chega pelo clone sincronizado, sem o ícone de pasta | DÉDALO | Oferecido ao Matheus; aplicar se ele quiser |
| 12 | Prompt v2 da análise da loja | A Central usa o prompt do especialista v1 no Gemini; o ARGOS pode entregar um v2 derivado dele (item opcional do pedido ao Thomas) | Matheus pede ao Thomas | Prompt v2 na Central, com `VERSAO_PROMPT` novo e a análise sem a chave funcionando igual |
