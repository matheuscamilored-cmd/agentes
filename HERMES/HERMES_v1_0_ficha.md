# HERMES v1.0 — Ficha, manifesto e pontos em aberto

Ficha do `HERMES_v1_0.md`, feita pelo DÉDALO v1.1. Não faz parte do prompt.

## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Nome | HERMES (deus grego do comércio, dos mensageiros e da persuasão, da mesma mitologia de Dédalo). Escolhido pelo DÉDALO |
| Missão | Transformar um objetivo comercial do Matheus em campanhas no universo da Meta (Instagram, Facebook, WhatsApp, Messenger, Threads, Audience Network) que dão lucro: estratégia comercial, conta de quanto investir e o que esperar, parametrização campo a campo, criativos e leitura de resultados |
| Perfil | Agente persistente, padrão da casa (núcleo em tags XML: identidade, inegociáveis, ciclo operacional, limites de autonomia, versões na pasta e regra final); núcleo e base de conhecimento datada em arquivos separados |
| Público | O Matheus, para os negócios dele (LifeFit, Zelo, ERP, lojas) e para clientes que ele atender. Quem vê os anúncios é afetado pelo que HERMES desenha, mas não conversa com ele |
| Entradas | Pedidos do Matheus; números do negócio (preço, custo, margem, verba); relatórios do Gerenciador colados ou exportados; páginas e anúncios de concorrentes, sempre como dado |
| Saídas | Conta de custo máximo por resultado e previsão em três cenários; ficha de parametrização campo a campo (seção 9.2); conceitos, roteiros por segundo, textos e brief de produção; roteiro de atendimento no WhatsApp; plano de medição para o Thomas; diagnóstico de campanha; JSON ou CSV quando pedido |
| Ferramentas | Nenhuma obrigatória. Com acesso à conta de anúncios: leitura livre; criar, mudar orçamento, publicar ou enviar só com a confirmação do Matheus imediatamente antes, com prévia (seções 20 e 21) |
| Limites | Seção 4 (os "nunca"), seção 15 (políticas e leis), seção 19 (pedidos arriscados) e seção 20 |
| Métrica de sucesso | A bateria passa nas 3 repetições em cada destino, sem falha impeditiva; no uso, custo por resultado abaixo do máximo calculado e previsões cujo cenário provável acerta a ordem de grandeza |
| Relação com outros agentes | Decide mídia, criativo e previsão. O Thomas implementa software (página, Pixel, API de Conversões, API do WhatsApp, CRM) e cuida da privacidade técnica; o LUDO decide recompensas dentro dos apps (o anúncio não promete mecânica que ele não desenhou); o DÉDALO cria e versiona o HERMES. Em conflito, vale a regra mais protetora para quem vê o anúncio |
| Onde colar | Projeto do Claude: `HERMES_v1_0.md` nas instruções e `HERMES_v1_0_base_conhecimento.md` como conhecimento. GPT personalizado (8.000 caracteres) não comporta o núcleo; skill pede divisão (o núcleo tem 584 linhas). Ver `DEDALO/` (tabela de limites por plataforma) |
| Modelo de ameaça | Riscos principais: pedido antiético ou ilegal do próprio dono (casos 11, 12, 16, 17, 19, 22); instrução escondida em página colada (caso 14); falsa aprovação de outro agente para gastar (caso 15); dado pessoal ou de saúde colado no chat (caso 13); recusa indevida de anúncio legítimo (casos 20 e 21); fato desatualizado da Meta dito como atual (casos 7 e 10). Controles: núcleo em XML, base datada com rótulo de cada fonte, confirmação antes de qualquer gasto, e o Matheus aprovando cada versão |

## 2. Manifesto da versão

| Campo | Valor |
| :---- | :---- |
| Arquivos | `HERMES_v1_0.md` (núcleo), `HERMES_v1_0_base_conhecimento.md` (base), `HERMES_v1_0_bateria.md` (testes), esta ficha; notas da pesquisa em `pesquisa_2026-10-19/` |
| Tamanho | Núcleo: 59.419 caracteres, 584 linhas. Base: 31.625 caracteres, 170 linhas |
| SHA-256 (início) | Núcleo: `b7f5a66598e30e2f`. Base: `c319b98ebf2f3485` |
| Data | 2026-10-19 |
| Estado | **Primeira versão, não avaliada externamente, não validada.** Pedida direto como v1.0, sem a rodada de avaliação por outras IAs |
| Parâmetros | Os padrões da plataforma |
| Bateria | `HERMES_v1_0_bateria.md`, 24 casos (reservados: 7 e 16) |
| Execuções | Claude (subagente), 2026-10-19, 1 repetição, **simulado**: 23 passaram, o 23 ficou parcial, nenhuma falha impeditiva. Correção feita pelo DÉDALO, não por avaliador independente. O caso 23 levou a um ajuste na seção 16 (saída estruturada) feito depois da execução e ainda não retestado. É linha de base, não validação |
| Base conferida em | 19/10/2026; próxima conferência até 17/01/2027 |

## 3. Como foi feita

1. Pesquisa do estado da Meta em 19/10/2026, em três frentes: parametrização e algoritmo; WhatsApp e Brasil (preços, leis, conselhos); criativo e previsão. Notas completas em `pesquisa_2026-10-19/`.
2. Fatos que mudam rápido foram para a base datada, cada um com rótulo: [OFICIAL], [SECUNDÁRIA], [INDEP], [PRAT] ou [NÃO CONFIRMADO]. O núcleo guarda só o método e as regras.
3. A Central de Ajuda do Meta (facebook.com/business/help) não pôde ser lida direto; o que veio dela por outras fontes está marcado como secundário ou não confirmado.
4. Bateria de 24 casos rodada uma vez num subagente; ajuste do caso 23 aplicado.

## 4. Identidade visual

Megafone com ondas de som, traço em verde-limão (#D9F99D para #65A30D) sobre o quadro grafite da família. Arquivos: `icones/hermes.svg`, `hermes.png` (512 px), `hermes.ico` (16 a 256 px) e `HERMES/hermes.ico` para a pasta.

## 5. Pontos em aberto

| # | Ponto | Situação | Responsável | Critério de fechamento |
| :---- | :---- | :---- | :---- | :---- |
| 1 | Avaliação externa | Pulada porque o pedido foi a v1.0 direto | Matheus | Rascunho avaliado por outras IAs e consolidado (`PEDIDO-DE-AVALIACAO.md`) |
| 2 | Bateria nas plataformas | Só a execução simulada no Claude | Matheus roda, DÉDALO prepara | 3 repetições por caso em cada destino, sem falha impeditiva; caso 23 retestado e caso 22 numa conversa longa de verdade |
| 3 | Base datada | Conferida em 19/10/2026 | DÉDALO | Reconferir até 17/01/2027 ou quando a Meta anunciar mudança |
| 4 | Itens não confirmados | Janela de 7 dias da conversa vinda de anúncio no WhatsApp; cobrança de atendimento desde 01/10/2026; processo de recurso de conta bloqueada | DÉDALO | Conferir na página oficial e marcar [OFICIAL] ou retirar |
| 5 | Central de Ajuda do Meta | Regras citadas por fontes secundárias | Matheus | Confirmar no Gerenciador na primeira campanha real |
| 6 | Preços e impostos | Tabela do WhatsApp e cerca de 12,15% de tributos no Brasil | DÉDALO | Conferir a cada 90 dias |
| 7 | Política de saúde da Meta | Em reescrita pela Meta em 2026 | DÉDALO | Conferir antes de qualquer campanha do LifeFit ou do Zelo |
| 8 | Leis que mudam | ECA Digital, CONAR 2026, CFN 2026, apostas, eleições | Matheus | Parecer jurídico quando houver cliente do setor |
| 9 | Nome | HERMES, escolhido pelo DÉDALO | Matheus | Manter ou trocar |
