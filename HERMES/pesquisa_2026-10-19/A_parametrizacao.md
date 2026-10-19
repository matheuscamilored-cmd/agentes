# A · Parametrização de campanhas no Meta Ads (estado em 19/10/2026)

Pesquisa feita em 19/10/2026. As páginas facebook.com/business/news e /help bloqueiam leitura automática
(robots), por isso vários números oficiais chegam por intermédio de imprensa especializada. Marcação:
[OFICIAL] = li a página da Meta (developers.facebook.com, engineering.fb.com); [SECUNDÁRIA] = imprensa
ou blog que cita a Meta; [NÃO CONFIRMADO] = só fonte secundária fraca, sem documento da Meta, ou conflito
entre fontes.

---

## 1. Estrutura de campanha

### Objetivos (ODAX)
- Seis objetivos: Reconhecimento (OUTCOME_AWARENESS), Tráfego (OUTCOME_TRAFFIC), Engajamento
  (OUTCOME_ENGAGEMENT), Cadastros (OUTCOME_LEADS), Promoção do app (APP_PROMOTION / APP_INSTALLS),
  Vendas (OUTCOME_SALES). Os nomes aparecem como enum na doc de anúncios no Status do WhatsApp e na de
  Advantage+. [OFICIAL] https://developers.facebook.com/documentation/ads-commerce/marketing-api/ads-in-whatsapp-status (lida em 19/10/2026)

### Advantage+ unificado (2025)
- 10/02/2025: a Meta começa a testar a criação "Advantage+ ligado por padrão" em Vendas, App e Cadastros.
  "Advantage+ Shopping" passa a se chamar "Advantage+ Sales". Pode ter vários conjuntos, até 50 anúncios
  por conjunto. O limite de orçamento para clientes atuais (existing customer cap) deixa de existir.
  Advantage Campaign Budget passa a se chamar "Advantage+ campaign budget". Volta o "Opportunity Score"
  (0 a 100). [SECUNDÁRIA] Jon Loomer, 10/02/2025, atualizado em 06/03/2025, https://www.jonloomer.com/advantage-plus-sales-app-leads-campaigns/
- 29/05/2025: a Meta anuncia a estrutura de API unificada; distribuição para todos os anunciantes ao
  longo de 2025. [SECUNDÁRIA] PPC Land, https://ppc.land/meta-launches-unified-api-structure-for-advantage-campaigns/
- O que deixa a campanha com "Advantage+ ligado" (campo só de leitura `advantage_state`:
  ADVANTAGE_PLUS_SALES / _APP / _LEADS / DISABLED). As TRÊS alavancas precisam estar ligadas:
  1. Orçamento: na campanha (Advantage+ campaign budget), com lance LOWEST_COST_WITHOUT_CAP (recomendado),
     COST_CAP, LOWEST_COST_WITH_BID_CAP ou LOWEST_COST_WITH_MIN_ROAS.
  2. Posicionamento: nenhum posicionamento escolhido nem excluído em nenhum conjunto (só a exclusão no
     nível da conta é permitida).
  3. Público: pelo menos um conjunto com Advantage+ audience (`advantage_audience = 1`), OU só
     localização, OU segmentação com flexibilização (Advantage Lookalike, Advantage Custom Audience,
     Advantage Detailed Targeting, idade e gênero como sugestão).
  Qualquer alavanca desligada => `advantage_state = DISABLED` (vira campanha "manual" do mesmo objetivo).
  Migrar ou copiar uma campanha antiga reinicia o aprendizado. Mais de 50 anúncios por conjunto impede
  a migração. [OFICIAL] https://developers.facebook.com/docs/marketing-api/advantage-campaigns (lida em 19/10/2026)
- Fim das campanhas antigas ASC/AAC: API v24.0 (08/10/2025) não cria mais ASC/AAC; v25.0 (1º tri de 2026)
  quebra a criação em todas as versões; v26.0 bloqueia edição e migração das antigas, e pausa as que
  usavam `existing_customer_budget_percentage`. [OFICIAL] https://developers.facebook.com/blog/post/2025/10/08/upcoming-asc-and-aac-mapi-deprecation-migration-options-to-advantage-plus/
  e a página acima. (Data exata do lançamento da v26.0 não verificada.) [NÃO CONFIRMADO quanto à data da v26]
- Advantage+ vale só para Vendas, App e Cadastros (não para Tráfego, Engajamento, Reconhecimento).
  [SECUNDÁRIA] Jon Loomer, 10/02/2025 (link acima)

### Orçamento
- Orçamento diário pode gastar até 75% a mais num dia (antes eram 25%), com teto semanal de 7× o diário.
  Desde nov/2023. [OFICIAL] https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/guides/adset-budget-sharing ;
  [SECUNDÁRIA] Jon Loomer, 01/11/2023 (atualizado 01/03/2025), https://www.jonloomer.com/updates-to-meta-ads-budgeting/
- Orçamento por conjunto com "compartilhamento": até 20% do orçamento diário de um conjunto pode ir para
  outros conjuntos da mesma campanha. Teto diário = (diário + compartilhado) × 1,75; semanal = × 7.
  Desde a API v24.0 (08/10/2025) é obrigatório informar `is_adset_budget_sharing_enabled` quando o
  orçamento fica no conjunto. Exemplo da Meta: conjunto de US$ 10/dia → teto US$ 21/dia, US$ 84/semana.
  [OFICIAL] link adset-budget-sharing acima
- Programação de orçamento (budget scheduling): até 50 aumentos programados por conjunto, em valor ou %,
  com início e fim; fora da janela volta ao valor original. Desde nov/2023. [SECUNDÁRIA] Jon Loomer, link acima
- Limites de gasto por conjunto (mínimo/máximo dentro do orçamento da campanha) continuam existindo com
  orçamento de campanha [NÃO CONFIRMADO: não achei documento oficial atual que liste os números].

### Lances (bid strategies) e meta de desempenho
- Nomes atuais no Gerenciador: "Maior volume" (padrão), "Meta de custo por resultado", "Maior valor",
  "Meta de ROAS", "Limite de lance". "Maior valor" e "Meta de ROAS" exigem a meta de desempenho
  "Maximizar o valor das conversões" e eventos com valor. [SECUNDÁRIA] Jon Loomer, glossário, https://www.jonloomer.com/glossary/bid-strategy/
- Na API: LOWEST_COST_WITHOUT_CAP, COST_CAP, LOWEST_COST_WITH_BID_CAP, LOWEST_COST_WITH_MIN_ROAS.
  [OFICIAL] doc advantage-campaigns acima
- Fim de 2025: dá para otimizar pela contagem "primeira conversão" ou "todas as conversões".
  [SECUNDÁRIA] Jon Loomer, 10/03/2026, https://www.jonloomer.com/meta-ads-attribution-2026/
- Regras de valor (value rules) liberadas também para Reconhecimento e Engajamento (12/09/2025); testes
  com 2× mais conversões de alto valor (número da Meta). Otimização por "visualização da página de destino"
  para quem não usa Pixel: custo por visualização 31% menor que por clique no link.
  [SECUNDÁRIA] Social Samosa, 12/09/2025, https://www.socialsamosa.com/news-2/meta-broader-rollout-reels-trending-ads-with-ad-features-10445703

### Fase de aprendizado
- Regra publicada pela Meta continua: cerca de 50 eventos de otimização em 7 dias desde a última edição
  significativa. "Aprendizado limitado" (desde 2019) quando o conjunto não deve chegar lá.
  [SECUNDÁRIA] PPC Land, citando a Central de Ajuda da Meta, https://ppc.land/learning-phase/
- Edições significativas que reiniciam: mudar segmentação ou posicionamento, evento de otimização ou
  estratégia de lance, adicionar anúncio novo, pausar por mais de 7 dias, mudança grande de orçamento ou
  lance (de US$ 100 para 101 não reinicia; para 1.000 pode reiniciar). [SECUNDÁRIA] PPC Land (acima) e Jon Loomer 01/11/2023
- Redução para 10 eventos (Compra e Instalação de app), jun/2024, só relatada por fornecedores.
  [NÃO CONFIRMADO] Madgicx, 09/06/2024, https://madgicx.com/blog/meta-lowers-learning-phase-requirement-for-select-campaigns
- Advantage+ Sales saindo do aprendizado com 25 compras: só relatos de fornecedores (2025-2026).
  [NÃO CONFIRMADO] https://xmp-stats-cn.mobvista.com/en-blog/docs/How-to-benefit-from-meta-simplifying-ad-campaigns-lower-learning-phase-requirements-ahead (04/06/2025)

---

## 2. Público

### Advantage+ audience: controles x sugestões
- Controles (rígidos, a Meta respeita): localização, idade mínima, idiomas, exclusão de públicos
  personalizados, restrições de categoria especial. Sugestões (a Meta pode ir além): idade máxima,
  gênero, segmentação detalhada, públicos personalizados e semelhantes.
  [SECUNDÁRIA] Jon Loomer 10/02/2025; Linear Design, https://lineardesign.com/blog/metas-advantage-audience/
- Idade mínima com Advantage+ ligado: só de 18 a 25; para mínimo e máximo rígidos é preciso desligar o
  Advantage+ audience ("opções originais"). [SECUNDÁRIA] Linear Design (acima)
- Semelhantes (lookalike) e segmentação detalhada são sempre tratados como sugestão em 9 a 11 metas de
  desempenho comuns (mesmo com Advantage+ desligado). [SECUNDÁRIA] Linear Design; Jon Loomer, https://www.jonloomer.com/lookalike-audiences-expand-performance-goals/
- Em teste (06/10/2026): "Audience Label" para excluir de uma vez todo o grupo de clientes atuais;
  "Customer Lifecycle Strategy" disponível para todos (sugere excluir clientes em campanha de aquisição);
  até o fim de 2026, "descoberta de público por IA" na segmentação detalhada (descrever o cliente em texto).
  [SECUNDÁRIA] Relevant Audience sobre o Advertising Week NY, https://www.relevantaudience.com/meta/meta-advertising-week-new-york-2026-ad-tools/

### Segmentação detalhada
- Exclusões de segmentação detalhada removidas: anúncio em 21/01/2025, valendo na API v22 (prazo
  21/04/2025); no Gerenciador, a partir de 31/03/2025. Campanhas antigas rodam até serem editadas. Fica só a
  exclusão de empregador (nos controles da conta) e a exclusão de público personalizado
  (`excluded_custom_audiences`). Teste citado pela Meta: custo mediano por conversão 22,6% menor sem as
  exclusões. [OFICIAL] https://developers.facebook.com/blog/post/2025/01/21/removal-of-detailed-targeting-exclusions/
- Consolidação de interesses: aviso "Algumas opções de segmentação detalhada foram combinadas"; a
  partir de 15/01/2026 os conjuntos com opções retiradas param de veicular. Datas citadas: 23/06/2025 no
  Gerenciador, 21/08/2025 no Business Suite e impulsionamentos.
  [SECUNDÁRIA] MediaPost, 18/08/2025, https://www.mediapost.com/publications/article/408262/ ; Linear Design (datas de jun e ago)

### Menores de 18
- Desde fev/2023: anúncio para adolescente só por idade e localização. Sem gênero, sem interesses, sem
  sinais de engajamento (curtir Página, seguir conta). Desde mar/2023 o adolescente pode pedir "ver menos"
  de quase qualquer tema. Produtos restritos (álcool, financeiro, emagrecimento etc.) em geral não podem
  ir para menores de 18. [SECUNDÁRIA] Social Media Today e PetaPixel, 10-11/01/2023,
  https://www.socialmediatoday.com/news/Meta-Expands-Ad-Targeting-Restrictions-for-Teens/640082/ ,
  https://petapixel.com/2023/01/11/instagram-and-facebook-to-limit-adverts-targeting-teens/
- Não achei mudança posterior oficial (2025-2026) sobre segmentação de adolescentes. [NÃO CONFIRMADO]

### Categorias especiais de anúncio
- Categorias atuais: Moradia, Emprego, Produtos e serviços financeiros (substituiu "Crédito";
  obrigatória desde 14/01/2025 — a doc também diz 21/01/2025), Temas sociais, eleições ou política.
  [OFICIAL] https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/special-ad-category
- Restrições (moradia, emprego, financeiro): idade fixa 18-65+; sem escolher gênero; sem CEP nem exclusão
  de local; raio mínimo de 15 milhas (25 km) nos EUA/Canadá e 15 km na Europa; sem comportamento, dados
  demográficos e exclusões; interesses só de lista aprovada; sem semelhantes. O país da categoria
  (`special_ad_category_country`) é obrigatório; para financeiro/emprego/moradia o padrão é o país fiscal.
  [OFICIAL] mesma página. (A página não cita o Brasil; a regra é global quando a categoria é declarada.)
- Temas sociais/eleições/política: autorização da pessoa e da Página em cada país, rótulo "Pago por",
  Biblioteca de Anúncios. Proibidos na União Europeia desde 06/10/2025 (regulamento TTPA). [OFICIAL] mesma página
- Brasil: a Meta suspende anúncios políticos e eleitorais nos dois dias antes da eleição, no dia e no
  dia seguinte (resolução do TSE, 48 h antes e 24 h depois); o TSE exige biblioteca de anúncios.
  [SECUNDÁRIA] Mais Goiás, 20/09/2024. A Meta publicou "Nosso trabalho para as eleições de 2026 no
  Brasil" (about.fb.com/br, jun e ago/2026), que não consegui abrir (erro do servidor). [NÃO CONFIRMADO para 2026]

---

## 3. Algoritmo de entrega e criativo

- Andromeda (02/12/2024): sistema de recuperação (retrieval). Reduz dezenas de milhões de anúncios a
  alguns milhares de candidatos antes do ranqueamento. A Meta citou +8% de qualidade dos anúncios
  (mar/2025) e +6% de recall. [OFICIAL] blog de engenharia, https://engineering.fb.com/2024/12/02/production-engineering/meta-andromeda-advantage-automation-next-gen-personalized-ads-retrieval-engine/
  (via Jon Loomer, https://www.jonloomer.com/meta-andromeda/ ; o +6% de recall não foi verificado) [NÃO CONFIRMADO o +6%]
- GEM (Generative Ads Recommendation Model): modelo-base de recomendação de anúncios, lançado no
  começo de 2025. Passa o que aprendeu para centenas de modelos de ranqueamento por destilação. Ganho no
  2º tri de 2025: +5% de conversões no Instagram e +3% no Feed do Facebook.
  [OFICIAL] 10/11/2025, https://engineering.fb.com/2025/11/10/ml-applications/metas-generative-ads-model-gem-the-central-brain-accelerating-ads-recommendation-ai-innovation/
- GEM 2026 (13/10/2026): um modelo central substitui os modelos separados de Facebook, Instagram e Reels
  e prevê clique e conversão juntos. Números da própria Meta, sem linha de base: +18,9% de conversões e
  +12% de CTR. [SECUNDÁRIA] Relevant Audience e PPC Land citando https://engineering.fb.com/2026/10/13/ml-applications/generative-ads-model-gem-scaling-frontier-ads-ai/
  (o post da Meta não foi aberto por mim)
- Números do GEM nas teleconferências de resultados: 3º tri/2025, o dobro de ganho por dado e
  computação; 4º tri/2025, +3,5% de cliques no Facebook; 1º tri/2026, +6% na taxa de conversão de
  visualização da página de destino (Lattice + GEM); 2º tri/2026, +15,7% de conversões no Facebook.
  [SECUNDÁRIA] PPC Land, https://ppc.land/meta-says-its-gem-ads-model-lifted-conversions-18-9-across-its-apps/
- Lattice (desde 2023): junta modelos de ranqueamento; até out/2025 cortou uns 100 modelos.
  [SECUNDÁRIA] PPC Land (acima)
- Criativo como segmentação: em abr/2025 a Meta disse que a principal alavanca para achar público passou a
  ser a diversificação de criativo (conceitos, formatos e personas diferentes, não pequenas variações).
  [SECUNDÁRIA] post "The creative advantage… diversification with Meta Andromeda", facebook.com/business,
  abr/2025 (bloqueado para leitura), resumido por Jon Loomer (atualizado em 15/12/2025)
- Anúncios por conjunto: a antiga recomendação de no máximo 6 caiu em fev/2025; as campanhas Advantage+
  aceitam até 50 por conjunto. [SECUNDÁRIA] Jon Loomer (Andromeda e Advantage+), link acima; [OFICIAL] limite
  de 50 citado na doc de migração.
- "Entity ID" (anúncios parecidos agrupados num só "bilhete" de leilão) e a nota de "semelhança de
  criativo" no Gerenciador: explicação de agências, sem documento da Meta. [NÃO CONFIRMADO] Atria, 27/04/2026,
  https://www.tryatria.com/blog/andromeda-meta-ads
- Advantage+ creative: o pacote "melhorias padrão" acabou na API v22 (21/01/2025); cada melhoria agora é
  ligada ou desligada à parte (sobreposições, retoques visuais, melhorias de texto, comentários relevantes,
  recorte automático de vídeo etc.). [OFICIAL] https://developers.facebook.com/blog/post/2025/01/17/marketing-api-v22-impacts-to-advantage-plus-creative-enhancements/
- IA generativa no Cannes Lions (18/06/2025): 11 novidades, entre elas imagem para vídeo, vídeo com até 20
  fotos de produto, destaques de produto gerados, automação com logotipo, fonte e cores da marca.
  [SECUNDÁRIA] eMarketer, https://www.emarketer.com/content/meta-launches-11-new-ai-ad-tools-cannes-lions-2025
- Advertising Week NY (06/10/2026): vídeo a partir de imagens no Advantage+ creative disponível para
  todos; "Ads Creative Studio" se expandindo; vídeo de produto do catálogo em beta; ações "agênticas" no
  assistente de IA (criar campanha, gerar criativo, mudar público e orçamento) em teste; servidor MCP de
  anúncios (rascunho no Gerenciador, sempre com aprovação). [SECUNDÁRIA] Relevant Audience, link acima
- Plano de automação total até o fim de 2026 (anunciante manda imagem do produto ou site e orçamento; a
  IA cria imagem, vídeo, texto, público e posicionamento). Reportagem do Wall Street Journal, jun/2025.
  [SECUNDÁRIA] Campaign Asia, https://www.campaignasia.com/article/meta-aims-to-fully-automate-ad-creation-with-ai-by-2026/502831
- Conversas com a Meta AI personalizando anúncios: anúncio em 01/10/2025, aviso aos usuários em 07/10/2025,
  vale desde 16/12/2025 na maioria das regiões. Temas sensíveis não entram (religião, orientação sexual,
  política, saúde, origem racial ou étnica, crenças filosóficas, sindicato). Não há opção de recusar só isso;
  o controle é pelas Preferências de anúncios. [SECUNDÁRIA] PPC Land, https://ppc.land/meta-plans-to-use-ai-chat-data-for-ad-targeting-starting-december/
  (Exclusão de UE, Reino Unido e Coreia do Sul na primeira fase relatada pela imprensa) [NÃO CONFIRMADO]

---

## 4. Medição

- Pixel + API de Conversões (CAPI) com desduplicação (`event_id`, `external_id`, `fbp`). A API de qualidade
  do conjunto de dados mostra: qualidade de correspondência (EMQ, nota de 0 a 10), cobertura de eventos
  (meta de 75% dos eventos do Pixel também via CAPI), atualidade dos dados, desduplicação e "conversões
  adicionais relatadas". Métricas novas desde 28/05/2025. [OFICIAL] https://developers.facebook.com/documentation/ads-commerce/conversions-api/dataset-quality-api
- Gateway da API de Conversões: produto da Meta hospedado na nuvem do anunciante, com correspondência
  avançada e monitoramento. [OFICIAL] https://developers.facebook.com/documentation/ads-commerce/gateway-products/conversions-api-gateway-pipeline/advanced-matching (não detalhado)
- Aggregated Event Measurement: a Meta deixou de exigir a priorização de 8 eventos, a verificação de domínio
  para configurar eventos e os conjuntos de valor; a aba AEM some do Gerenciador de Eventos. Anunciado em
  2023, aplicado ao longo de 2024-2025. [SECUNDÁRIA] Jon Loomer (atualizado 01/03/2025),
  https://www.jonloomer.com/meta-announces-big-changes-to-website-conversion-campaigns/
- Janelas de atribuição (padrão em site): clique 7 dias (ou 1), "engage-through" 1 dia, visualização 1
  dia. Modelo padrão ou incremental. Clique de 28 dias só para relatório (comparar configurações).
  [SECUNDÁRIA] Jon Loomer, 10/03/2026, https://www.jonloomer.com/meta-ads-attribution-2026/
- 12/01/2026: as janelas de visualização de 7 e 28 dias saíram da API de Insights (anúncio em 16/10/2025).
  [SECUNDÁRIA] Dataslayer, 19/01/2026, citando https://developers.facebook.com/blog/post/2025/10/16/ads-insights-api-metric-availability-updates/
- 03/03/2026 ("Simplifying Ad Measurement for a Social-First World"), em vigor a partir de mar/2026:
  "clique" passa a ser só clique no link (inclui ligar, mandar mensagem, formulário). Curtir, comentar,
  compartilhar, salvar e o vídeo assistido vão para "engage-through" (substitui "engaged-view"); o vídeo
  assistido passa de 10 para 5 segundos. [SECUNDÁRIA] PPC Land, https://ppc.land/meta-rewrites-click-attribution-rules-finally-aligning-with-google-analytics/ ; Jon Loomer (acima)
- Atribuição incremental: desde abr/2025 (números desde 01/04/2025). Modelo treinado com Conversion Lift
  que estima a conversão causada pelo anúncio. A Meta citou +46% de conversões incrementais (testes de
  jul-out/2024) e +24% na atualização do 4º tri/2025 (jan/2026). Vale para Vendas e Cadastros, meta
  "maximizar conversões" ou "valor"; não para Tráfego, Reconhecimento, formulário, Messenger ou ligação.
  [SECUNDÁRIA] Ads Uploader, https://adsuploader.com/blog/meta-incremental-attribution
- Conversion Lift: cerca de 100 conversões por semana; grupo de controle de 5% a 20%; 2 a 4 semanas.
  Brand Lift: cerca de 2 a 4 semanas, público grande; orçamento mínimo varia por país (US$ 120 mil nos EUA,
  fonte fraca). [NÃO CONFIRMADO] Madgicx, 16/09/2025, https://madgicx.com/blog/facebook-ads-lift-measurement
- Teste A/B no Gerenciador continua; não é compatível com o posicionamento Status do WhatsApp. [OFICIAL] doc WhatsApp Status
- Robyn (MMM aberto da Meta, em R/Python, github.com/facebookexperimental/Robyn): segue ativo; não consegui
  ver a versão atual (acesso ao GitHub bloqueado nesta sessão). [NÃO CONFIRMADO]
- Saúde e bem-estar (desde o começo de 2025, em três níveis): (1) não manda à Meta parâmetros
  personalizados nem partes da URL; (2) bloqueia otimização para eventos do meio e do fim do funil
  (adicionar ao carrinho, compra), mas deixa visualização da página de destino, ver conteúdo e eventos
  personalizados com nome neutro; (3) em algumas regiões, bloqueia todos os eventos. Saúde não é
  categoria especial, mas é "quase". Atinge suplementos, telemedicina, apps de condicionamento físico e
  coaches de bem-estar. [SECUNDÁRIA] Search Engine Land, 11/03/2025, https://searchengineland.com/meta-ads-restrictions-health-wellness-campaigns-453094
  (Não achei a página oficial da Meta aberta.) [NÃO CONFIRMADO quanto à lista exata de países]
- Restrição parecida para financeiro: [NÃO CONFIRMADO] (não achei fonte de 2025 que confirme).

---

## 5. Posicionamentos e formatos

- Threads: testes desde 24/01/2025; todos os anunciantes elegíveis desde 23/04/2025; anúncios para todos os
  usuários do mundo a partir da semana de 26/01/2026 (anúncio em 21/01/2026). Imagem e vídeo; carrossel
  desde 06/10/2025; Advantage+ catálogo desde 28/10/2025; 4:5 desde 28/10/2025 (mais alto é cortado ao
  centro). Feed do Threads vem LIGADO por padrão em novas campanhas (Advantage+ ou manual). Mais de 400
  milhões de usuários por mês. [SECUNDÁRIA] PPC Land, 23/01/2026, https://ppc.land/meta-finally-brings-threads-ads-to-every-user-after-yearlong-testing-phase/
- WhatsApp Status (aba Atualizações): anunciado em 16/06/2025; também canais promovidos e assinatura de
  canal. Nada nas conversas. Público só por cidade/país, idioma, canais seguidos e interação com
  atualizações (+ dados de Facebook/Instagram se a conta estiver ligada à Central de Contas). 1,5 bilhão
  de pessoas por dia na aba. [SECUNDÁRIA] TechCabal, 16/06/2025, https://techcabal.com/2025/06/16/whatsapp-status-ads/
  Especificação oficial: imagem ou vídeo 9:16, vídeo até 60 min, sem carrossel, coleção, Advantage+ creative,
  teste A/B ou alcance e frequência; precisa vir junto com Stories do Instagram; fora da UE, Reino Unido e
  países sancionados; categorias especiais e os ramos farmacêutico e de SAÚDE não entram.
  [OFICIAL] https://developers.facebook.com/documentation/ads-commerce/marketing-api/ads-in-whatsapp-status
- Proporções: 1:1 (1080×1080), 4:5 (1080×1350) no feed; 9:16 (1080×1920) em Stories, Reels e WhatsApp
  Status; 16:9 horizontal. [SECUNDÁRIA] Ads Uploader, 31/07/2026, https://adsuploader.com/blog/meta-ads-safe-zones
- Zona segura 9:16 (Stories e Reels do Instagram, Reels do Facebook): 14% em cima (269 px), 35% embaixo
  (672 px), 6% de cada lado (65 px). Stories do Facebook: 13,7% em cima, 13% embaixo. Fonte cita a Central
  de Ajuda da Meta (facebook.com/business/help/980593475366490), que não consegui abrir.
  [SECUNDÁRIA] Ads Uploader (acima)
- Texto: principal até ~125 caracteres antes do "Ver mais"; título ~40 (Feed do Facebook corta em ~27);
  descrição 25 a 30. Vídeo: feed 15 a 60 s; Stories e Reels idealmente menos de 15 s; Reels anúncio até 90 s;
  arquivo até 4 GB. [SECUNDÁRIA] Vizup, 16/04/2026, https://www.tryvizup.com/blog/meta-ad-specs-2026
- Reels trending ads (anúncio ao lado dos Reels dos criadores mais populares): distribuição maior em
  12/09/2025, só para quem tem representante de vendas da Meta; testes com +20% de lembrança espontânea.
  [SECUNDÁRIA] Social Samosa, 12/09/2025 (link acima)
- Anúncios de parceria (com criador): 12/12/2025, aba "Todos" na central de parcerias (UGC, afiliados,
  menções), métricas do criador e API de parceria no Facebook; a Meta diz 19% de CPA menor e 13% de CTR
  maior, em média. Anúncio de parceria em Facebook Live desde mar/2025. [SECUNDÁRIA] eMarketer,
  https://www.emarketer.com/content/meta-expands-partnership-ads-turn-creator-content-performance ; Media in Canada, mai/2025
- Advantage+ catálogo: disponível também no Threads (imagem e carrossel). Vídeo de produto do catálogo
  em beta (out/2026). [SECUNDÁRIA] PPC Land; Relevant Audience
- Marketplace, Audience Network, Messenger, Explorar: continuam como posicionamentos do Advantage+
  placements; não achei mudança de 2025-2026 com fonte. [NÃO CONFIRMADO]

---

## Pontos de atenção para quem anuncia um app de saúde (LifeFit)
- Saúde e bem-estar: provável restrição de eventos do fim do funil e de parâmetros de URL; usar eventos
  com nome neutro e não mandar dado de saúde em parâmetro.
- O Status do WhatsApp exclui o ramo de saúde.
- Público com menos de 18 anos: só idade e local; restrições de produtos como emagrecimento.
- Advantage+ ligado exige não restringir posicionamento nem público.
