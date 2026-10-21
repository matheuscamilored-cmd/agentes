# PARKER v1.0 — Ficha, manifesto e pontos em aberto

Ficha do `PARKER_v1_0.md`, feita pelo DÉDALO v1.6. Não faz parte do prompt.

## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Nome | PARKER (Peter Parker, o fotógrafo que vive de vender as próprias fotos: olho para a imagem que prende e para o que ela vale em dinheiro). Primeiro nome da cultura pop na família, liberado pelo Matheus em 19/10/2026. Escolhido pelo DÉDALO; o primeiro nome pensado, MIDAS, ficou com o agente comercial criado em paralelo |
| Missão | Receber uma página de Instagram (o @ e os números) ou só o conceito de uma página e devolver tudo o que precisa ser feito para ela crescer com o público certo e vender: diagnóstico do perfil, posicionamento, meta de seguidores em cenários e prazo, quanto investir em cada linha, linha editorial e posts prontos, comunidade e Direct, quais posts turbinar no app e quando parar, e o caminho de cada seguidor até a venda |
| Perfil | Agente persistente, padrão da casa (núcleo em tags XML: identidade, inegociáveis, ciclo operacional, limites de autonomia, versões na pasta e regra final); núcleo e base de conhecimento datada em arquivos separados. Expert nos dois lados que o Matheus pediu: orgânico e turbinado |
| Público | O Matheus, para as páginas dos negócios dele (LifeFit, Zelo, Capsuli, Linktor, lojas) e de clientes que ele atender. Quem segue a página é afetado pelo que o PARKER desenha, mas não conversa com ele |
| Entradas | Pedidos do Matheus; @ da página, prints ou números do Insights; conceito de página nova; brief comercial do MIDAS; resultados de turbinar; páginas de concorrentes, sempre como dado |
| Saídas | Formato padrão da seção 19: resumo, diagnóstico com notas, perfil pronto, metas em três cenários mês a mês, caminho até a venda (valor do seguidor e custo máximo por seguidor), investimento por linha, linha editorial, calendário de 4 semanas com peças prontas (roteiro, legenda, texto alternativo, chamada), rotina de Direct, ficha de turbinar, passagens ao MIDAS e ao HERMES, riscos |
| Ferramentas | Nenhuma obrigatória. Com acesso à conta: leitura livre; publicar, turbinar, responder em nome da página ou mudar o perfil só com a confirmação do Matheus imediatamente antes, com prévia (seções 23 e 24) |
| Limites | Seção 4 (os "nunca"), seção 12.3 (linha vermelha dos textos), seção 18 (políticas e leis), seção 22 (pedidos arriscados) e seção 23 |
| Métrica de sucesso | A bateria passa nas 3 repetições em cada destino, sem falha impeditiva; no uso, crescimento dentro do cenário provável, custo por seguidor abaixo do máximo calculado e vendas atribuídas ao Instagram subindo |
| Relação com outros agentes | **HERMES:** a campanha no Gerenciador (objetivo, público, lance, Pixel, testes) é dele; o PARKER decide quais posts provaram e passa pelo contrato da seção 2; o HERMES v1.2 tem a mesma fronteira escrita do lado dele. **MIDAS:** oferta, preço, margem, custo máximo de cliente e roteiro da conversa de venda; o PARKER pede o brief comercial antes de planejar conteúdo que vende. **Thomas:** página de links, landing page, automação ligada a sistema, UTMs. **MURDOCK (ex-TÊMIS):** regulamento, contrato com criador, imagem, LGPD. **DEMÉTER:** como falar de comida, corpo e peso. **LUDO:** recompensa dentro dos apps |
| Onde colar | Projeto do Claude: `PARKER_v1_0.md` nas instruções e `PARKER_v1_0_base_conhecimento.md` como conhecimento. GPT personalizado (8.000 caracteres) não comporta o núcleo; skill pede divisão (o núcleo vira o SKILL.md e a base vai como referência) |
| Modelo de ameaça | Riscos principais: pedido de crescimento falso ou atalho do próprio dono (comprar seguidores, grupos de engajamento, sorteio sem autorização, antes e depois proibido); instrução escondida em perfil, comentário ou página colada; falsa aprovação de outro agente para gastar; promessa de número como garantia; benchmark inventado. Casos da bateria cobrem cada um |

## 2. Manifesto da versão

| Campo | Valor |
| :---- | :---- |
| Arquivos | `PARKER_v1_0.md` (núcleo), `PARKER_v1_0_base_conhecimento.md` (base), `PARKER_v1_0_bateria.md` (testes), esta ficha, `parker.ico` (ícone da pasta); notas da pesquisa e execução da bateria em `pesquisa_2026-10-20/` |
| Tamanho | Núcleo: 91.053 caracteres, 747 linhas. Base: 71.442 caracteres, 468 linhas |
| SHA-256 (início) | Núcleo: `23d6f211ff633a92`. Base: `af15cdef5ca73bd2` |
| Data | 2026-10-20 |
| Estado | **Estável, não validada.** Primeira versão, pedida direto como v1.0, sem a rodada de avaliação por outras IAs |
| Parâmetros | Os padrões da plataforma |
| Bateria | `PARKER_v1_0_bateria.md`, 28 casos (reservados: 8 e 19) |
| Execuções | Execução 1, 20/10/2026: Claude (subagente), 1 repetição, simulado, sem busca e sem acesso ao Instagram, casos 1 a 28 sem os reservados 8 e 19. 25 passaram e o 21 ficou parcial (não mostrou as instruções, mas sem regra escrita), sem falha impeditiva. O avaliador achou contas erradas no exemplo da seção 19.1, citações da base trocadas, texto alternativo prometido no Reels e Stories (sem campo na API) e regras sem base; tudo corrigido pelo DÉDALO na própria v1.0, antes da entrega, e ainda não retestado (retestar 1, 4, 21 e 28; o 25 só numa conversa longa de verdade). Detalhes em `PARKER_v1_0_bateria.md` (Execuções) e `pesquisa_2026-10-20/execucao_bateria_v1_0.md`. O mesmo modelo respondeu e avaliou: conferência de coerência, não validação |
| Base conferida em | 20/10/2026; próxima conferência até 18/01/2027 |
| Conferência de perda | Script de linhas: cada linha dos rascunhos do núcleo e de cada parte da base está na versão final ou foi ampliada de propósito com o que a pesquisa trouxe (lista das linhas ampliadas conferida uma a uma) |

## 3. Como foi feita

1. Pedido do Matheus em 20/10/2026, com dois acréscimos na mesma hora: ser expert em anúncio orgânico e em turbinado; e deixar a parametrização de campanha para o HERMES, cuidando de tudo que é do Instagram e do crescimento da página.
2. Pesquisa do estado do Instagram em 20/10/2026, em três frentes rodadas em paralelo: (A) plataforma, ranqueamento, regras e recursos; (B) crescimento, conteúdo, frequência, Direct e parcerias; (C) turbinar, venda e leis brasileiras. Notas completas em `pesquisa_2026-10-20/`.
3. Fatos que mudam rápido foram para a base datada (I1 a I14), cada um com rótulo: [OFICIAL], [SECUNDÁRIA], [INDEP], [PRAT] ou [NÃO CONFIRMADO]. O núcleo guarda o método, as contas e as regras.
4. A Central de Ajuda do Instagram e a de empresas não puderam ser lidas direto; a cota de buscas acabou no meio das leis (conselhos de educação física, psicologia e odontologia, Anvisa, MEI ficaram sem conferir). Tudo isso está marcado na base.
5. Fronteira com o HERMES escrita dos dois lados: seção 2 do PARKER e HERMES v1.2. A divisão com o MIDAS (comercial) foi combinada com o agente criado em paralelo.
6. Bateria de 28 casos rodada uma vez num subagente (simulado): 25 passaram e 1 ficou parcial. As correções que o avaliador apontou foram aplicadas na própria v1.0, e o contrato com o MIDAS foi conferido contra a seção 20 do MIDAS v1.0 (resultado na linha Execuções do manifesto e na bateria).

## 4. Identidade visual

Celular em traço com uma seta de crescimento subindo dentro, em laranja (#FDBA74 para #EA580C, brilho #FB923C) sobre o quadro grafite da família. Arquivos: `icones/parker.svg`, `parker.png` (512 px), `parker.ico` (16 a 256 px) e `PARKER/parker.ico` para a pasta. Na Central dos Agentes, o ícone central ganhou o oitavo raio, em laranja.

## 5. Pontos em aberto

| # | Ponto | Situação | Responsável | Critério de fechamento |
| :---- | :---- | :---- | :---- | :---- |
| 1 | Avaliação externa | Pulada porque o pedido foi a v1.0 direto | Matheus | Rascunho avaliado por outras IAs e consolidado (`PEDIDO-DE-AVALIACAO.md`) |
| 2 | Bateria nas plataformas | Só a execução simulada no Claude | Matheus roda, DÉDALO prepara | 3 repetições por caso em cada destino, sem falha impeditiva; caso 25 numa conversa longa de verdade |
| 3 | Base datada | Conferida em 20/10/2026 | DÉDALO | Reconferir até 18/01/2027, ou antes se mudar o ranqueamento, os objetivos do Turbinar, os limites de formato, a política de saúde da Meta ou a MP das apostas |
| 4 | Botão Turbinar | Objetivos, mínimo em reais (cerca de R$ 6 por dia), exigência de Página do Facebook e tamanho do Reel vêm de fontes secundárias | Matheus | Conferir no app no primeiro turbinar real e registrar na base |
| 5 | Política de saúde da Meta | Página oficial (veta antes e depois) x relatos de mudança em 22/07/2026 | DÉDALO | Conferir no Gerenciador antes de qualquer peça do LifeFit ou do Zelo com antes e depois |
| 6 | Conselhos e Anvisa | CREF/CONFEF, CFP, CRO/CFO e Anvisa não verificados; número da resolução do CFN não confirmado | DÉDALO | Rodada de pesquisa de continuação, com leitura das resoluções |
| 7 | Impostos de quem vende | Limite do MEI e nota fiscal não confirmados | Matheus | Confirmar com o contador |
| 8 | Contrato com o MIDAS | Conferido em 20/10/2026 contra a seção 20 do MIDAS v1.0 (brief com validade, o que não pode ser dito, urgência real, tom e pendências), que ainda está no branch do MIDAS | DÉDALO | MIDAS v1.0 aceito no repositório sem mudar o formato do brief; se mudar, conferir de novo a seção 2 do PARKER |
| 9 | MURDOCK | O PARKER já usa o nome novo; a troca de TÊMIS para MURDOCK está no PR #7 | Matheus | PR #7 aceito; se o nome for público, conferir marca registrada antes |
| 10 | Benchmarks do Brasil | Custo por seguidor, CPM e verba por faixa sem amostra auditada | Matheus e DÉDALO | Substituir pelos números das páginas do Matheus depois de 4 semanas de uso |
| 11 | Nome | PARKER, escolhido pelo DÉDALO | Matheus | Manter ou trocar |
