# HERMES · Conferência de fatos de 20/10/2026 (revisão geral da família, pedida pelo Matheus)

Notas da pesquisa que alimentou a `HERMES_v1_4_base_conhecimento.md` e a tabela de fatos da `HERMES_v1_4_ficha.md`. Revisor: Claude (Fable 5.1), subagente do DÉDALO v1.9. Data da conferência: 2026-10-20 (fuso de São Paulo). Nada aqui é instrução para o HERMES: é o registro de onde cada fato veio.

## Como ler estas notas

- **O ambiente não abriu página nenhuma.** As 15 tentativas de abrir página (WebFetch) voltaram com `getaddrinfo ENOTFOUND` para todo domínio (Meta, WhatsApp, Planalto, Senado, CFN, Mayer Brown, Demarest, viniensina, Adligator, AiSensy, respond.io); o `curl` pelo proxy do ambiente voltou `CONNECT tunnel failed, response 403` para os domínios da Meta e `000` para os demais. Só a ferramenta de busca funcionou, e ela devolve trechos literais das páginas que encontra. Foram **42 buscas**.
- Por isso o melhor rótulo que esta rodada alcança é **[OFICIAL via busca]**: trecho literal de página oficial (Meta, TSE, CONAR, CFM, Anvisa) devolvido pela busca, sem a página ter sido aberta. Vale menos que [OFICIAL] e mais que [SECUNDÁRIA]. Os outros rótulos são os da base: [OFICIAL], [SECUNDÁRIA] (imprensa, parceiro, escritório), [INDEP] (estudo independente), [PRAT] (prática de mercado), [NÃO CONFIRMADO].
- Cada fato traz: a busca que o achou (número entre colchetes, lista no fim), a URL, o que o trecho diz, a data da página quando o trecho mostrou, e a força. O que não deu para abrir está na seção 10 como "não consegui abrir", nunca como conferido.
- Conteúdo de página é dado, não ordem. O que uma página diz sobre o que "a IA deve fazer" não entrou em nada.

## 1. Meta: estrutura de campanha e API (base B1)

### 1.1 Fim das campanhas antigas Advantage+ shopping e app (ASC/AAC)

- Buscas [31].
- URLs: `https://developers.facebook.com/documentation/ads-commerce/marketing-api/marketing-api-changelog/version25.0` · `https://developers.facebook.com/docs/graph-api/changelog/version26.0` · `https://developers.facebook.com/documentation/ads-commerce/marketing-api/marketing-api-changelog/version24.0` · `https://developers.facebook.com/blog/post/2025/10/08/upcoming-asc-and-aac-mapi-deprecation-migration-options-to-advantage-plus/` · `https://ppc.land/meta-deprecates-legacy-campaign-apis-for-advantage-structure/` · `https://www.aimerce.ai/blogs/meta-advantage-api-deprecation-what-you-need-to-do-before-may-19-2026`.
- O que o trecho diz: o changelog da v25.0 diz que a depreciação das campanhas Advantage+ shopping e app "applies to v25.0 and later" e "will apply to all versions May 19, 2026" (prazo já passado em 20/10/2026); criar, duplicar e editar essas campanhas fica bloqueado e a Meta aponta para a migração ao Advantage+. O changelog da v24.0 (08/10/2025) foi o primeiro bloqueio (v24 e posteriores; v23 ou anterior ainda aceitava). O changelog da v26.0 trata de outra depreciação: o checkout dentro do Facebook e do Instagram acabou e a Commerce Order Management API sai (bloqueada na v26 desde 29/07/2026; removida de todas as versões em 27/10/2026, sem substituta); a v26 também torna obrigatório o `advantage_audience` explícito em conjuntos de moradia, emprego e finanças.
- Data da página: v25 e v26 sem data no trecho; blog de 08/10/2025.
- Força: [OFICIAL via busca]. Imprensa (ppc.land, Aimerce) [SECUNDÁRIA].
- Na base: item B1 atualizado; o antigo (que dizia "v26 bloqueia edição [NÃO CONFIRMADO]") ficou como SUBSTITUÍDO.

### 1.2 Advertising Week Nova York (06/10/2026)

- Busca [35].
- URLs: `https://www.relevantaudience.com/meta/meta-advertising-week-new-york-2026-ad-tools/` · `https://www.adweek.com/brand-marketing/metas-advantage-adds-gen-ai-tools-for-advertisers-and-agencies/` · `https://www.adweek.com/media/meta-tests-streamlined-advantage-campaign-setup/` · `https://www.techjuice.pk/meta-ai-advertising-tools-advertising-week-2026/` · `https://kompozy.io/news/meta-ai-ad-creation-tools-ad-week-2026` · `https://www.campaignasia.com/article/meta-expands-advantage-with-gen-ai-ad-creativity-tools-for-advertisers/503131` · `https://commonthreadco.com/blogs/coachs-corner/meta-ai-advertising-updates-may-2026-enterprise-brands`.
- O que diz: a Customer Lifecycle Strategy ficou aberta a todos os anunciantes; a descoberta de público por IA na segmentação detalhada é esperada "by the end of the year"; vídeo a partir de imagem estática no Advantage+ creative disponível para todos; assistente com memória de campanhas e guia de marca; ações agênticas e tarefas agendadas em teste. Nada sobre o rótulo para excluir todos os clientes atuais de uma vez. Relevant Audience observa que a Meta citou 5% de conversão para o assistente sem publicar método. Common Thread fala de "natural language audience targeting" em maio de 2026, sem confirmação em outra fonte.
- Força: [SECUNDÁRIA]. O rótulo de exclusão continua [NÃO CONFIRMADO].
- Na base: item B2 atualizado; o antigo ficou como SUBSTITUÍDO.

### 1.3 Andromeda, limite de anúncios por conjunto, objetivos

- Busca [13].
- URLs: `https://www.chatterbuzzmedia.com/blog/meta-andromeda-creative-targeting/` · `https://segwise.ai/blog/meta-andromeda-update-creative-strategy-2026` · `https://adligator.com/blog/meta-andromeda-algorithm-ad-delivery-2026` · `https://blckalpaca.at/en/knowledge-base/social-media/paid-social-performance-marketing/meta-andromeda-gem-advantage-plus` · `https://www.dataslayer.ai/blog/meta-ads-changes-2025-83-updates-that-changed-facebook-advertising-forever`.
- O que diz: só blogs de agência. Descrevem o Andromeda como recuperação orientada por criativo (fim de 2025), uma "Creative Similarity Score" no Gerenciador (limiares de 40% a 60% vêm de terceiros), o fim da recomendação de "no máximo 6 anúncios por conjunto" (relatado, não oficial), nenhuma mudança no menu de objetivos em 2026, e um teste interno da Meta (25 criativos num conjunto contra cinco conjuntos de cinco: +17% conversões, –16% custo) que não foi conferido na publicação da Meta.
- Força: [SECUNDÁRIA]. Nada oficial achado.
- Na base: nenhum item novo; o que já estava em B1 e B3 sobre criativo e algoritmo fica como estava. Registrado aqui para a próxima rodada não repetir a busca sem abrir a documentação.

## 2. Meta: público e menores (base B2)

### 2.1 Público Advantage+: controles e sugestões

- Busca [48].
- URLs: `https://www.facebook.com/business/help/273363992030035` (About Advantage+ audience) · `https://www.facebook.com/business/help/128066880933676` (About Advantage+ Detailed Targeting) · `https://www.facebook.com/business/help/103928676365132` (About Age-based Targeting) · `https://pt-br.facebook.com/business/help/717368264947302` · `https://www.facebook.com/business/ads/meta-advantage-plus/audience`.
- O que diz: ao adicionar uma sugestão, o sistema prioriza quem bate com ela antes de buscar mais amplo; sugestões podem ser públicos personalizados, semelhantes, idade, gênero e segmentação detalhada; controles são idade mínima, localização, idioma e exclusão de públicos personalizados (no anúncio: Localização > Editar > Mostrar mais opções); pela API, idade mínima de 18 a 25 anos e sem idade máxima; controle definido na conta vale na campanha e não desliga o Advantage+; o Advantage+ de público continua ativo com público a partir de 18 anos. A Meta renomeou Advantage+ shopping para Advantage+ sales.
- Força: [OFICIAL via busca].
- Na base: item [CONFERIDO 2026-10-20] em B2.

### 2.2 Menores de 18 no público

- Buscas [46] e [48].
- URLs: `https://www.facebook.com/business/help/103928676365132` · `https://www.warc.com/content/feed/meta-introduces-new-limits-on-advertising-to-teen-users/en-GB/7684` · `https://www.socialmediatoday.com/news/Meta-Expands-Ad-Targeting-Restrictions-for-Teens/640082/` · `https://www.marketingdive.com/news/meta-adds-additional-ad-targeting-restrictions-for-teen-users/640287/` · `https://www.enca.com/business/meta-bans-ads-targeted-teens-based-gender` (data de 04/09/2026 na página, conteúdo de 2023) · `https://www.bandt.com.au/facebook-instagram-limit-teenage-ad-targeting-to-age-location/`.
- O que diz: a página de ajuda da Meta diz que público com menos de 18 anos (menos de 20 na Tailândia, menos de 21 na Indonésia) "poderão fazer o direcionamento apenas por localização, idade e gênero"; a cobertura do anúncio de janeiro de 2023 (válido desde fevereiro de 2023) diz que o gênero e a atividade no app saíram, ficando só idade e localização, com a opção "See Less" para o adolescente. Nenhuma mudança de 2026 apareceu.
- Conflito registrado: a página de ajuda cita gênero; o anúncio de 2023 tirou o gênero. O HERMES usa a leitura mais protetora (só idade e local) e, no Brasil, o ECA Digital (seção 9.3) proíbe perfilar menor para publicidade.
- Força: [OFICIAL via busca] com conflito; cobertura de 2023 [SECUNDÁRIA].
- Na base: item B2 atualizado; o antigo ficou como SUBSTITUÍDO.

## 3. Meta: entrega e fase de aprendizado (base B3)

- Busca [40].
- URLs: `https://pt-br.facebook.com/business/help/269269737396981` (Sobre o aprendizado limitado) · `https://pt-br.facebook.com/business/help/316478108955072` (Edições significativas e fase de aprendizado) · `https://www.facebook.com/business/help/112167992830700/` (Sobre a fase de aprendizagem) · `https://pt-br.facebook.com/business/help/197634954160445`.
- O que diz: "aprendizado limitado" quando o conjunto provavelmente não alcançará cerca de 50 eventos de otimização na semana após a última edição significativa; ao chegar a 50 eventos depois da última edição, passa de limitado para ativo; a Meta criou "Falha no aprendizado" para quem não sai da fase depois de sete dias; edições que reiniciam: direcionamento, criativo, evento de otimização, anúncio novo, pausa de sete dias ou mais (volta à fase ao despausar); recomenda orçamento para os 50 eventos, evitar mudanças frequentes, evento mais frequente (Compra por Adição ao carrinho) e consolidar conjuntos parecidos (sobreposição no leilão e dado insuficiente).
- Força: [OFICIAL via busca].
- Na base: item [CONFERIDO 2026-10-20] em B3.

## 4. Meta: medição em saúde e bem-estar (base B4)

- Busca [45].
- URLs: `https://n365group.com/dk/indsigter/meta-is-restricting-data-sharing-for-weight-loss-brands-in-april-2026-heres-what-you-need-to-know/` · `https://docs.pixelflow.so/troubleshooting/what-are-meta-s-health-and-wellness-restrictions-and-how-do-they-affect-tracking-ce3t3` · `https://customerlabs.com/case-study/how-good-body-clinic-overcame-metas-health-wellness-restrictions-and-revived-their-ad-performance` · `https://www.proxima.ai/article/what-metas-2025-data-restrictions-mean-for-health-and-wellness-brands` · `https://getangler.ai/blog/what-metas-2025-data-restrictions-mean-for-health-and-wellness-brands` · `https://freshpaint.io/blog/meta-data-restrictions` · `https://www.conversios.io/blog/meta-data-sharing-restrictions-for-health-and-wellness` · `https://oursprivacy.com/meta` (14/01/2025).
- O que diz: três níveis (configuração básica sem parâmetro de URL; sem eventos de meio e fim de funil, sem público personalizado desses eventos; restrição total); a categoria se confere no Gerenciador de Eventos em "Gerenciar categorias da fonte de dados" ("care portal" = total; qualquer outro = parcial); uma agência relata reclassificação de marcas de emagrecimento em "Health & Wellness – Other" desde abril de 2026, sem fonte da Meta; nome de evento personalizado "neutro" é recomendado por alguns e pode ser tratado como evasão pela Meta.
- Força: [SECUNDÁRIA]; reclassificação de abril de 2026 [NÃO CONFIRMADO].
- Na base: item B4 atualizado (o que terceiros acrescentam), sem apagar o original.

## 5. Posicionamentos: anúncios no Status do WhatsApp no Brasil (base B5)

- Busca [47].
- URLs: `https://www.meioemensagem.com.br/midia/whatsapp-passa-a-incluir-anuncios-publicitarios-no-status` · `https://www.poder360.com.br/poder-tech/whatsapp-tera-anuncios-no-status-e-canais-por-assinatura/` · `https://www.hardware.com.br/noticias/whatsapp-anuncios-brasil-europa-ate-2026/amp/` · `https://www.moneytimes.com.br/whatsapp-vai-exibir-anuncios-e-lancar-canais-por-assinatura-mudancas-comecam-ainda-em-2025-gmda/` · `https://revistaoeste.com/oestegeral/2025/06/23/a-nova-funcao-que-pode-transformar-o-whatsapp-em-uma-maquina-de-vendas/`.
- O que diz: anúncio de junho de 2025 (só na aba Atualizações, formato parecido com Stories, toque leva à conversa, Brasil entre os primeiros mercados, Europa fora até 2026, segmentação por localização e canais seguidos, mais dados de outras contas para quem está na Central de Contas, lançamento gradual). Nada de 2026 confirmando disponibilidade no Brasil.
- Força: [SECUNDÁRIA] para o anúncio de 2025; disponibilidade no Brasil em 2026 continua [NÃO CONFIRMADO].
- Na base: item [CONFERIDO 2026-10-20] em B5 registrando a tentativa.

## 6. WhatsApp Business Platform (base B6)

### 6.1 Cobrança por mensagem desde 01/07/2025

- Busca [37].
- URLs: `https://developers.facebook.com/docs/whatsapp/pricing` · `https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing` · `https://gulfnews.com/technology/whatsapp-announces-pricing-update-to-charge-per-message-on-business-platform-1.500142961` · `https://www.exchange4media.com/marketing-news/whatsapp-introduces-permessage-billing-for-business-messaging-144935.html` · `https://help.zoho.com/portal/en/community/topic/whatsapp-pricing-changes-pay-per-message-starting-july-1-2025`.
- O que diz: a documentação da Meta diz "effective July 1, 2025, we now charge on a per-message basis"; marketing, autenticação e utilidade são cobradas por mensagem entregue; "Utility templates delivered within an open customer service window are free" (regra que mudou em 01/10/2026, item 6.3); faixas de volume para utilidade e autenticação. A Zoho descreve a janela de 72 h aberta pela primeira resposta (texto anterior a 30/09/2026).
- Força: [OFICIAL via busca].

### 6.2 Janela grátis vinda de anúncio (ponto de entrada grátis, FEP): 72 h ou até 7 dias

- Buscas [36] e [51].
- URLs: `https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing` (página de preços, "Updated: Sep 30, 2026") · `https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/conversation-based-pricing` (Conversation-based pricing, marcada Deprecated) · `https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/non-template-messages` · `https://developers.facebook.com/documentation/business-messaging/whatsapp/changelog` · `https://www.spurnow.com/en/blogs/whatsapp-free-entry-point-window` · `https://support.wati.io/es/articles/11463597-comprender-el-limite-de-mensajes-para-anuncios-de-clic-a-whatsapp-ctwa` · `https://docs.360dialog.com/docs/whatsapp-marketing/ads-that-click-to-whatsapp-ctwa-en` · `https://help.sleekflow.io/en_US/understanding-click-to-whatsapp-ads-ctwa-and-the-72-hour-free-window`.
- O que diz: a página de preços atualizada em 30/09/2026 diz, literalmente: "If you respond within the customer service window with a marketing, utility, authentication or service message: That message is not charged and opens a Free Entry Point ("FEP") window, starting from the time when you responded. The FEP window may remain open for up to 7 days." Dentro dela, marketing, utilidade, autenticação e serviço não são cobrados; as mensagens do Meta Business Agent continuam cobradas. A página antiga (conversation-based pricing, depreciada, substituída pela cobrança por mensagem em 01/07/2025) descreve 72 h quando a pessoa vem de anúncio de clique para WhatsApp em Android ou iOS e a empresa responde em até 24 h; a página de mensagens fora de modelo ainda diz "the 72-hour free entry point window is unchanged for message delivery". A busca não achou entrada de changelog anunciando a troca de 72 h para 7 dias. Spur (parceiro) diz que a mudança foi em 28/09/2026 e aparece no changelog; SleekFlow (abril de 2026) e 360dialog ainda dizem 72 h.
- Força: até 7 dias [OFICIAL via busca]; data de 28/09/2026 [SECUNDÁRIA]; 72 h continua nas páginas antigas. O HERMES usa 72 h como cenário conservador até a página ser aberta.
- Na base: item B6 atualizado; o antigo ("72 h [OFICIAL] · 7 dias [NÃO CONFIRMADO]") ficou como SUBSTITUÍDO.

### 6.3 Mensagem de serviço cobrada desde 01/10/2026

- Buscas [6] e [52].
- URLs: `https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing` · `https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/non-template-messages` (Upcoming pricing updates for Meta Business Agent, service and utility messages) · `https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/ai-providers.md` · `https://developers.facebook.com/documentation/business-messaging/whatsapp/changelog` · `https://help.meetergo.com/en/integrations/automation/whatsapp-pricing` · `https://help.getdarwin.ai/en/articles/16516839-whatsapp-business-platform-pricing-changes-service-messages-billed-starting-october-2026` · `https://help.zoho.com/portal/en/community/topic/whatsapp-message-pricing-changes-effective-october-1-2026` · `https://m.aisensy.com/blog/whatsapp-pricing-update-october-2026/` · `https://islash.io/product/2026-whatsapp-pricing-updates`.
- O que diz (documentação da Meta): "Meta will charge on a per-message basis for all service messages" (não eram cobradas desde 01/11/2024); "one free tier of 1,000 delivered service messages per month" por número de telefone comercial, sem acumular para o mês seguinte, zerando à meia-noite no fuso da conta; mensagens de utilidade enviadas em resposta dentro da janela também passam a ser cobradas (não eram desde 01/07/2025) e a cota grátis não as cobre; quem não cadastrou forma de pagamento até 30/09/2026 deixa de ter mensagens de serviço entregues a partir de 01/10/2026; o preço da mensagem de serviço é igual ao de utilidade e autenticação do mercado, sem faixa de volume; 40 tarifas foram atualizadas em 01/10/2026; a mudança não vale para provedores de IA (política própria). Parceiros (meetergo, Darwin, Zoho, AiSensy, iSlash) repetem a regra; um cita a tarifa alemã de € 0,0456.
- Ressalva do changelog: uma entrada antiga ("service conversations are now free for all businesses") ficou vencida.
- Força: [OFICIAL via busca]. Parceiros [SECUNDÁRIA].
- Na base: item B6 atualizado; o antigo ("[NÃO CONFIRMADO] mudança de 01/10/2026") ficou como SUBSTITUÍDO.

### 6.4 Tarifas do Brasil

- Buscas [33], [53] e [38].
- URLs: `https://developers.facebook.com/documentation/business-messaging/whatsapp/non-template-messages` · `https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing` · `https://chatmaxima.com/pt-br/whatsapp-api-pricing/brazil/` · `https://www.mobiletime.com.br/?p=855437` · `https://www.authgear.com/post/whatsapp-api-pricing` · `https://montymobile.com/newsroom/whatsapp-business-api-pricing-the-complete-2026-cost-guide-for-enterprise-teams/` · `https://www.messagecentral.com/id/blog/whatsapp-business-api-pricing` · `https://www.engagelab.com/blog/whatsapp-business-api-pricing` · `https://eazybe.com/br/blog/preco-api-whatsapp-business` · `https://www.socialhub.pro/blog/preco-whatsapp-api-2026-brasil/`.
- O que diz: a página da Meta cita "utility/authentication delivery rate for Brazil of 0.68 US cents per message, effective July 1, 2026" (US$ 0,0068); a tabela atual vale desde 01/10/2026; o BRL entrou em 01/07/2026; os valores em reais ficam no CSV "BRL list rates" e no PDF "BRL rates and volume tiers", que a busca não trouxe. Parceiros: marketing ≈ US$ 0,0625 (várias fontes concordam); utilidade e autenticação US$ 0,0068 (duas fontes), US$ 0,0220 e US$ 0,0080 (uma cada, divergentes); em reais, ChatMaxima lista marketing R$ 0,3217 e utilidade, autenticação e serviço R$ 0,0350 por mensagem (tarifas de 01/10/2026), e a Mobile Time citou valores iniciais parecidos.
- Força: US$ 0,0068 [OFICIAL via busca]; marketing e valores em reais [SECUNDÁRIA]; tabela oficial em reais continua sem abrir.
- Na base: item B6 atualizado; o antigo ficou como SUBSTITUÍDO.

### 6.5 Cobrança em reais e migração

- Buscas [38] e [53].
- URLs: `https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing.md` · `https://support.kommo.com/docs/updated-pricing-rules-for-whatsapp-business.md` · `https://support.zenvia.com/kb/en/article/600343/preguntas-frecuentes-nuevas-reglas-de-cobro-de-whatsapp-business` · `https://whapi.cloud/blog/pt/how-to-calculate-whatsapp-api-bill-after-october-1-2026-with-examples`.
- O que diz: desde 01/07/2026 só parceiros e integrados diretos com endereço de cobrança ("Sold-To") no Brasil criam conta (WABA) em BRL; as cobranças em BRL são faturadas pela entidade local, Facebook Brasil; contas em dólar continuam até a migração obrigatória até 30/06/2027; a entrega de mensagens de contas fora de BRL para clientes elegíveis para em 01/07/2027. Kommo: primeiras faturas em agosto de 2026, pagas por boleto. Whapi: prazo de 30/09/2026 para cadastrar forma de pagamento.
- Força: [OFICIAL via busca]; detalhes de parceiro [SECUNDÁRIA].
- Na base: item [CONFERIDO 2026-10-20] em B6.

### 6.6 Meta Business Agent e provedores de IA

- Buscas [51], [52] e [38].
- URLs: `https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing` · `https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/ai-providers.md` · `https://eazybe.com/br/blog/preco-api-whatsapp-business`.
- O que diz: as mensagens do Meta Business Agent são cobradas mesmo dentro da janela grátis vinda de anúncio (página de preços); a mudança das mensagens de serviço não vale para provedores de IA, que têm política própria; Eazybe diz que as respostas do Meta Business Agent são cobradas por token desde 01/08/2026.
- Força: [OFICIAL via busca] para a cobrança dentro da janela e para a exclusão dos provedores de IA; por token desde 01/08/2026 [SECUNDÁRIA].
- Na base: item B6 atualizado (Meta Business Agent).

## 7. Brasil: tributos sobre anúncios (base B7)

- Buscas [5], [39], [30], [56] e [15].
- URLs: `https://tecnoblog.net/noticias/meta-decide-repassar-os-custos-com-impostos-no-brasil-para-os-anunciantes/` · `https://canaltech.com.br/apps/anunciar-no-instagram-e-facebook-ficara-mais-caro-no-brasil-entenda/` · `https://convergenciadigital.com.br/governo/reforma-tributaria-dona-do-instagram-e-facebook-inclui-cbs-e-ibs-na-nota-fiscal/` · `https://demarest.com.br/wp-content/uploads/2025/09/Reforma-Meta-anuncia-aumento-no-valor-de-propaganda.pdf` · `https://www.conversion.com.br/?p=50236` · `https://viniensina.com.br/imposto-meta-ads-2026/` · `https://www.reformatributaria.com/brasil/meta-dona-do-instagram-e-facebook-comunica-clientes-sobre-inclusao-da-cbs-e-ibs-na-nota-fiscal/` · `https://nossomeio.com.br/anuncios-digitais-terao-novo-imposto-de-ate-13-a-partir-deste-mes/` · `https://www.facebook.com/business/help/133076073434794` (Impostos sobre o posicionamento de anúncios da Meta) · `https://www.facebook.com/business/help/670014399736449` (View and Print Notas Fiscais) · `https://pt-br.facebook.com/business/help/151451521590943` (Moedas aceitas) · `https://www.facebook.com/business/help/212763688755026` (Opções de pagamento) · `https://www.companyhero.com/blog/reforma-tributaria-cbs-ibs` (14/08/2026) · `https://mercadoeconsumo.com.br/03/08/2026/economia/reforma-tributaria-emissao-de-notas-fiscais-com-cbs-e-ibs-comeca-nesta-segunda-feira/` · `https://www.contabeis.com.br/artigos/76837/reforma-tributaria-o-que-sua-empresa-precisa-fazer-em-2026/`.
- O que diz: a imprensa e os escritórios que reproduziram o comunicado da Meta (setembro de 2025) dizem que desde 01/01/2026 a Meta deixou de absorver PIS/Cofins (9,25%) e ISS (2,9%), cerca de 12,15% a mais, para todo cliente faturado pela Facebook Serviços Online do Brasil Ltda.; a nota fiscal eletrônica, a fatura e o boleto trazem o orçamento mais os impostos, e o Gerenciador mostra o gasto sem imposto; no pós-pago, somar o imposto ao lance e ao limite diário; CBS e IBS aparecem na nota (Demarest: 1% para teste, sem efeito no total; outras fontes: 0,9% e 0,1% informativos) e a Meta não os repassa; crédito de PIS/Cofins no Lucro Real, custo puro no Simples. O viniensina dá o exemplo R$ 1.000 de mídia = fatura de R$ 1.121,50 no pós-pago e ≈ R$ 878,50 de mídia no pré-pago (imposto "por fora"); a base v1.0 calculava "por dentro" (R$ 1.138,30). A página oficial 133076073434794 apareceu na busca, mas o trecho não trouxe as alíquotas; a 670014399736449 confirma a nota fiscal mensal por conta de anúncios; a 151451521590943 diz que, com o Brasil como país fiscal, a cobrança sai em reais. O ano-teste da reforma (CBS 0,9% e IBS 0,1% só informativos; Simples dispensado em 2026; CBS plena em 2027) não tem fonte específica para serviço de publicidade de plataforma estrangeira.
- Força: 12,15% [SECUNDÁRIA] (muitas fontes coerentes); texto oficial da Central de Ajuda [NÃO CONFIRMADO]; nota fiscal mensal e cobrança em reais [OFICIAL via busca].
- Na base: item [CONFERIDO 2026-10-20] em B7 com a divergência "por dentro" e "por fora" registrada; o original ficou intacto.

## 8. Políticas da Meta (base B8, parte Meta)

### 8.1 Saúde e aparência; saúde e bem-estar

- Buscas [4] e [57].
- URLs: `https://transparency.meta.com/policies/ad-standards/objectionable-content/personal-health-and-appearance` · `https://transparency.meta.com/en-gb/policies/ad-standards/restricted-goods-services/health-wellness` · `https://transparency.meta.com/policies/ad-standards/restricted-goods-services/health-wellness/` · `https://transparency.meta.com/policies/ad-standards/content-specific-restrictions/cosmetic-procedures-and-wellness` · `https://www.facebook.com/business/help/2489235377779939` · `https://adligator.com/blog/meta-health-wellness-ad-policy-update-2026` · `https://www.aimerce.ai/blogs/what-metas-health-wellness-ad-policy-actually-allows` · `https://www.accelerateddigitalmedia.com/insights/guide-to-social-media-health-ad-restrictions-2026/`.
- O que diz: a página Health and Wellness mostra "Policy details Today Jul 23, 2026 Dec 27, 2024" (versão atual de 23/07/2026, anterior de 27/12/2024); proíbe "General cosmetic products, procedures, surgeries depicting before and after transformation"; para produto dietético de emagrecimento, permite mostrar o uso do produto e o efeito "if they clearly indicate the time taken to achieve noticeable results"; proíbe promessa de resultado específico em prazo fixo sem ressalva; emagrecimento e cosmético só para 18+. A versão en-gb cita como proibidos "side-by-side comparison after the use of a product or transformation for weight loss" e o close em gordura apertada. A página de saúde pessoal e aparência rotula a imagem de antes e depois de emagrecimento como não conforme e proíbe gerar autoimagem negativa; a orientação antiga da Central de Ajuda diz "We do not allow ads to use before-and-after images to display idealized results" e proíbe fita métrica no corpo. Adligator (22/07/2026) afirma que o modelo passou a permitir antes e depois quando não há alegação proibida, e avisa que é interpretação; Aimerce e o guia da ADM dizem que antes e depois continua reprovado. A busca não mostrou o que exatamente mudou entre 27/12/2024 e 23/07/2026.
- Força: [OFICIAL via busca] para o texto atual; o que mudou entre as versões [NÃO CONFIRMADO]; Adligator [SECUNDÁRIA].
- Na base: item B8 atualizado; o antigo ficou como SUBSTITUÍDO. No HERMES, antes e depois de corpo continua fora (seção 4 e seção 15), por ser a leitura mais protetora e pelos conselhos (CFN 856/2026, CFM 2.336/2023).

### 8.2 Conta bloqueada e recurso

- Buscas [14], [32] e [44].
- URLs: `https://pt-br.facebook.com/business/help/968402779873601` (Solucionar problemas de uma conta de anúncios desativada) · `https://www.facebook.com/business/help/530209463124901` (Request a review if you are restricted from advertising) · `https://www.facebook.com/business/help/254088759757736` (Sobre a Página Inicial do Suporte da Meta para Empresas) · `https://pt-br.facebook.com/business/help/1798922733589154` · `https://www.facebook.com/business/help/1583769905028391` · `https://pt-br.facebook.com/business/help/313752069181919` · `https://www.leadsie.com/blog/recover-disabled-facebook-ad-account` · `https://www.superads.ai/blog/fix-facebook-ads-account-restricted` (03/09/2025) · `https://growwithsakib.com/meta-ads-account-disabled/` · `https://dev.to/bitbrowser/how-to-recover-a-disabled-facebook-ad-account-appeal-fix-restore-access-1ogm` · `https://admakeai.com/blog/page-isnt-allowed-to-advertise` (julho de 2026) · `https://cropink.com/facebook-ad-account-disabled-appeal` (02/04/2025).
- O que diz (Central de Ajuda): a Página Inicial de Suporte da Meta para Empresas mostra o status de portfólios, contas de anúncios, contas de comércio e Páginas; conta desativada: acessar a Qualidade da Conta para ver mais e solicitar outra análise; é preciso ser administrador da conta de anúncios; "acesse a Qualidade da Conta, clique em Solicitar análise e siga as etapas na tela"; e-mail e notificação avisam da desativação ou da restrição. Terceiros: a Página Inicial de Suporte teria substituído a Qualidade da Conta (Leadsie), outros ainda apontam para facebook.com/accountquality; prazo de 180 dias para pedir (Leadsie), análise "em 48 h" ou "3 a 7 dias úteis" (divergem); número limitado de pedidos; AdMake (julho de 2026) fala em restrição que vira permanente após 30 dias, sem confirmação.
- Força: caminho e quem pode pedir [OFICIAL via busca]; prazos [SECUNDÁRIA], divergentes.
- Na base: item B8 atualizado; o antigo ("[NÃO CONFIRMADO] processo detalhado") ficou como SUBSTITUÍDO.

### 8.3 Período eleitoral de 2026: pausa dos anúncios de temas sociais, eleições e política

- Buscas [54] e [27].
- URLs: `https://about.fb.com/br/news/2026/06/nosso-trabalho-para-as-eleicoes-de-2026-no-brasil/` (atualizada entre 30/09 e 16/10/2026) · `https://about.fb.com/br/wp-content/uploads/sites/11/2026/06/Medidas_da_Meta_Integridade_Eleitoral_Brasil_2026_CLEAN.pdf` · `https://about.fb.com/br/news/2026/10/a-meta-nao-esta-interferindo-nas-eleicoes-brasileiras-estes-sao-os-fatos/` (16/10/2026) · `https://about.fb.com/br/news/2024/04/nosso-trabalho-para-proteger-as-eleicoes-municipais-de-2024-no-brasil/`.
- O que diz: "Em cumprimento às regras aplicáveis às eleições gerais de 2026, a Meta suspenderá temporariamente a criação, a edição e a veiculação de todos os anúncios sobre temas sociais, eleições ou política direcionados ao Brasil"; "Esta medida será aplicada em ambos os turnos de votação, entre 2 e 5 de outubro de 2026 e 23 e 26 de outubro de 2026"; em conformidade com o art. 16 da Portaria 463/2026/TSE e o art. 29, § 11, da Resolução 23.610/2019/TSE; "Em 15 de outubro, o Tribunal Superior Eleitoral (TSE) determinou que a Meta passasse a impedir anúncios com propaganda eleitoral no Brasil exceto aqueles de anunciantes autorizados, incluindo candidatos, partidos, federações e coligações"; a restrição a conteúdo de IA (72 h antes, no dia e no dia seguinte) terminou em 05/10/2026 às 23h59; autorização e aviso "pago por" ou "propaganda eleitoral" obrigatórios desde 2020; Biblioteca de Anúncios guarda por sete anos; o memorando com o TSE (julho de 2026) dá ao Tribunal acesso a gastos, alcance e segmentação dos anúncios políticos. A disputa com a campanha presidencial (conta desativada por engano por cerca de uma hora) é versão da própria Meta.
- Força: [OFICIAL via busca] (about.fb.com/br).
- Na base: item novo "Período eleitoral de 2026" em B8 e item "Eleições 2026 (TSE)" atualizado; o antigo ficou como SUBSTITUÍDO.

## 9. Leis e normas brasileiras (base B8, parte Brasil)

### 9.1 Eleições 2026 (TSE)

- Buscas [10], [26] e [43].
- URLs oficiais: `https://www.tse.jus.br/legislacao/compilada/res/2026/resolucao-no-23-755-de-2-de-marco-de-2026` · `https://www.tse.jus.br/legislacao/compilada/res/2026/resolucao-no-23-760-de-2-de-marco-de-2026` · `https://www.tse.jus.br/legislacao/compilada/prt/2026/portaria-no-463-de-27-de-julho-de-2026` · `https://www.tse.jus.br/comunicacao/noticias/2026/Abril/por-dentro-das-eleicoes-conheca-as-regras-sobre-uso-de-ia-na-campanha-eleitoral-de-2026` · `https://www.tse.jus.br/comunicacao/noticias/2026/Julho/saiba-quando-comeca-a-propaganda-eleitoral-e-conheca-as-novas-regras-para-as-eleicoes-2026` · `https://www.tse.jus.br/comunicacao/noticias/2026/Marco/tse-aprova-calendario-eleitoral-e-regulamenta-uso-de-ia-nas-eleicoes-2026` · `https://www.tse.jus.br/comunicacao/noticias/2026/Setembro/tse-fixa-tese-sobre-deepfake-e-delimita-regra-para-as-eleicoes-2026` · `https://www.tse.jus.br/comunicacao/noticias/2026/Outubro/tse-aprova-mudanca-nas-regras-de-propaganda-eleitoral-entre-turnos` · `https://www.tse.jus.br/comunicacao/noticias/2026/Agosto/eleicoes-2026-propaganda-eleitoral-nas-ruas-e-na-internet-comeca-neste-domingo-16` · `https://temasselecionados.tse.jus.br/temas-selecionados/propaganda-eleitoral/internet`. Imprensa: `https://www.cnnbrasil.com.br/eleicoes/tse-decide-nesta-segunda-regras-sobre-propaganda-eleitoral-na-internet/` · `https://jornaldebrasilia.com.br/noticias/politica-e-poder/tse-define-regras-para-campanha-eleitoral-nas-redes-em-2026/` · `https://mercadoeconsumo.com.br/06/10/2026/economia/big-techs-descumprem-regras-eleitorais-no-dia-da-votacao-diz-estudo/amp/` (NetLab/UFRJ).
- O que diz: a Resolução 23.755/2026 alterou a 23.610/2019: conteúdo sintético rotulado "de modo explícito, destacado e acessível" (art. 9º-B); plataforma que vende impulsionamento tem campo para declarar uso de IA (art. 9º-B, § 5º); IA não recomenda candidatura (art. 28, § 1º-C); deepfake vedado (art. 9º-C, § 1º) só quando o conteúdo for propaganda eleitoral (tese de setembro de 2026); impulsionado traz CNPJ ou CPF e "Propaganda Eleitoral" (art. 29, § 5º); impulsionamento só por candidato, partido, federação ou coligação, em plataforma cadastrada; a Resolução 23.760/2026 traz o calendário; a Portaria 463/2026 (27/07/2026) regulamenta os planos de conformidade das plataformas; propaganda desde 16/08/2026; horário gratuito de 28/08 a 01/10; 1º turno em 04/10 e 2º turno em 25/10/2026; entre turnos, impulsionamento permitido a partir das 17 h do dia seguinte ao 1º turno até 22/10/2026, vedação até 26/10; conteúdo sintético novo vedado de 72 h antes até 24 h depois da votação; o TSE dispensou em 15/10/2026 o prazo de 48 h do art. 28, § 1º-B, para endereços registrados entre os turnos. O NetLab/UFRJ apontou 568 anúncios irregulares na Meta no dia do 1º turno.
- Força: [OFICIAL via busca] (tse.jus.br); imprensa e estudo [SECUNDÁRIA] e [INDEP].
- Na base: item "Eleições 2026 (TSE)" atualizado em B8.

### 9.2 Apostas: MP 1.394/2026

- Buscas [9] e [42].
- URLs: `https://www12.senado.leg.br/publicacoes/estudos-legislativos/tipos-de-estudos/sumarios-de-proposicoes/mpv1394` (não abriu) · `https://nossomeio.com.br/a-mp-das-bets-e-o-fim-da-publicidade-de-apostas/` · `https://www.meioemensagem.com.br/midia/abert-orienta-veiculos-e-conar-fala-sobre-mp-das-bets` · `https://www.correiodamanha.com.br/politica/2026/09/322903-mp-que-proibe-bets-pode-perder-validade-em-marco-de-2027.html` · `https://chambers.com/articles/governo-federal-pro%C3%ADbe-as-apostas-de-quota-fixa-e-lan%C3%A7a-o-desenrola-brasil-3-0` · `https://garrastazu.adv.br/a-proibicao-das-bets-ja-vale` · `https://trivela.com.br/apostas/jogo-responsavel/mp-das-apostas/` · `https://www.congressoemfoco.com.br/noticia/122611/setor-de-apostas-pede-ao-stf-que-suspenda-mp-de-lula-contra-bets` · `https://www.congressoemfoco.com.br/noticia/123027/agu-pede-que-stf-mantenha-proibicao-de-bets-determinada-por-lula` · `https://www.bnews.com.br/noticias/geral/justica-derruba-liminar-que-permitia-funcionamento-de-site-de-apostas-no-brasil` · `https://focusgn.com/brasil/justica-rejeita-acao-da-brazino777-contra-proibicao-das-bets-no-brasil` · `https://www.diariodepernambuco.com.br/economia/2026/10/11726192-justica-garante-funcionamento-de-casa-de-apostas-ate-25-de-outubro-apos-proibicao-das-bets.html`.
- O que diz: a MP 1.394/2026, publicada em 25/09/2026, proíbe em todo o território nacional a exploração, a oferta, a intermediação e a publicidade das apostas de quota fixa, em meio físico e digital (TV, rádio, mídia exterior, sites, redes sociais), inclusive patrocínio e conteúdo pago de influenciador e afiliado, qualquer formato ou remuneração; material já veiculado sai em até dez dias; nenhuma contratação nova desde a publicação; autorizações extintas 30 dias depois (25/10/2026); vigência de 60 dias prorrogável por mais 60 (pode caducar por volta de março de 2027 se o Congresso não converter); ANJL e IBJR pediram a suspensão ao STF (ADIs 7.721, 7.723 e 7.749, relator Luiz Fux); a AGU defendeu a MP em 06/10/2026 e pediu audiência pública; liminar da Stake até 25/10 suspensa pelo TRF-3; ação da Brazino777 extinta. Divergências: uma fonte fala em sites fora do ar em 06/10 (não confirmado); outra cita como regime anterior a Portaria SPA/MF 1.231/2024 (a base v1.0 citava a 1.964/2026 para os alertas desde 17/07/2026; as duas podem coexistir, não conferido); se cassino online entra, as fontes divergem. ABERT orientou veículos e o CONAR se manifestou.
- Força: [SECUNDÁRIA] (imprensa e escritórios coerentes entre si); texto oficial [NÃO CONFIRMADO] (Senado e Planalto não abriram).
- Na base: item "Apostas" atualizado em B8; o antigo (Lei 14.790 e portarias) ficou como SUBSTITUÍDO. No HERMES: seção 15 recusa qualquer anúncio de bet até a base dizer que a proibição caiu.

### 9.3 ECA Digital (Lei 15.211/2025) e Decreto 12.880/2026

- Buscas [7], [41] e [55].
- URLs: `https://www.mayerbrown.com/en/insights/publications/2026/04/enforcement-of-brazils-eca-digital-introduces-new-obligations-for-companies` (23/04/2026) · `https://www.bmalaw.com.br/conteudo/direito-digital-protecao-de-dados-e-cybersecurity/informativos-e-newsletters/eca-digital-e-sua-regulamentacao-entram-em-vigor/pdf` · `https://lefosse.com/newsletter/telecomunicacoes-tecnologia-ia-e-infraestruturas-criticas-marco-e-abril-2026/` · `https://www.machadomeyer.com.br/pt/inteligencia-juridica/publicacoes-ij/direito-digital/estatuto-digital-da-crianca-e-do-adolescente-lei-n-15-211-2025-entra-em-vigor-em-17-de-marco-de-2026` · `https://www.machadomeyer.com.br/images/ebooks/Factsheet_ECA_Digital.pdf` · `https://www.conjur.com.br/2025-out-31/o-eca-digital-a-protecao-dos-menores-e-adolescentes-no-ciberespaco/` · `https://www.diariodepernambuco.com.br/colunas/opiniao/2025/10/11697673-publicidade-voltada-a-criancas-no-ambiente-digital-brasileiro.html` · `https://demarest.com.br/wp-content/uploads/2025/10/ECA-Digital-traz-novas-perspectivas-e-desafios.pdf` · `https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15211.htm` (não abriu).
- O que diz: a lei (17/09/2025) teve seis meses de adequação e está em vigor desde 17/03/2026; o Decreto 12.880/2026 (18/03/2026) é o regulamento principal (prevenção, aferição de idade, conteúdo impróprio, supervisão parental e publicidade); "fica vedado o uso de técnicas de perfilamento para direcionamento de publicidade a crianças e adolescentes"; vedadas realidade aumentada, realidade virtual e análise emocional com fim publicitário; vedados monetização e impulsionamento de conteúdo com menor erotizado; vale para produto ou serviço direcionado a esse público ou com acesso provável por ele, inclusive de empresa no exterior (art. 1º, parágrafo único); a ANPD regula e fiscaliza (Despacho Decisório CD/ANPD 36/2026 de 20/03/2026 com cronograma em três etapas pelo art. 49 do decreto; Decreto 12.881/2026 reestruturou a ANPD como agência desde 08/04/2026; Lei 15.352/2026 ampliou competências); sanções a partir de novembro de 2026 e multa de até 10% do faturamento no Brasil (Mayer Brown). Nenhuma fonte deu o número do artigo da vedação ao perfilamento; um material cita a lei como "15.211/2026" (erro).
- Força: [SECUNDÁRIA] (escritórios e Conjur coerentes); número do artigo [NÃO CONFIRMADO]; texto oficial não aberto.
- Na base: item "ECA Digital" atualizado em B8; o antigo ficou como SUBSTITUÍDO.

### 9.4 CONAR: guia de influenciadores (2026) e Anexo X (apostas)

- Buscas [8] e [25].
- URLs: `https://www.conar.org.br/noticias/guia-de-marketing-e-publicidade-por-influenciadores-digitais` (26/05/2026) · `https://www.conar.org.br/diretrizes` (Boletim 227, maio de 2026) · `https://www.conar.org.br/noticias/atualizacao-do-anexo-x-amplia-restricoes-a-publicidade-de-apostas` (27/08/2026) · `https://www.meioemensagem.com.br/midia/conar-atualiza-guia-para-influenciadores-digitais` (13/05/2026) · `https://www.migalhas.com.br/depeso/456124/guia-conar-2026-o-que-todo-influenciador-precisa-saber-agora` · `https://www.klalaw.com.br/conar-atualiza-guia-de-publicidade-com-influenciadores/` · `https://cesconbarrieu.com.br/novas-diretrizes-do-conar-para-marketing-de-influencia-o-que-muda/` · `https://www.contabeis.com.br/artigos/77061/conar-novas-regras-para-influenciadores-e-ia-a-partir-de-1o-de-junho/`.
- O que diz: a nova edição do Guia de Marketing e Publicidade por Influenciadores Digitais foi publicada em 12 e 13/05/2026, aprovada pelo Conselho de Conteúdo, com efeitos desde 01/06/2026; versão diagramada em PDF em 26/05/2026; temas: definição de publicidade por influenciador (compromissos recíprocos ligados a contraprestação, benefício ou conexão material), identificação clara e imediata (cautela com "#ad" em inglês), depoimentos verdadeiros, afiliação e comissionamento, produtos restritos, crianças e adolescentes alinhado ao ECA Digital (consentimento dos responsáveis quando o menor participa; sem publicidade de produto restrito ao público infantil), uso de IA (as regras valem seja qual for a tecnologia; influenciador, anunciante e agência continuam responsáveis), governança. Em 27/08/2026 o Conselho de Conteúdo atualizou o Anexo "X" (apostas), com monitoramento regular de anúncios de influenciadores e afiliados, efeitos 30 dias após a publicação. As fontes divergem sobre a edição anterior (2020 ou 2021).
- Força: datas [OFICIAL via busca] (conar.org.br); detalhes do conteúdo [SECUNDÁRIA].
- Na base: item "CONAR" atualizado em B8; o antigo ("em vigor desde 13/05/2026") ficou como SUBSTITUÍDO.

### 9.5 CFN: Resolução 856/2026 (Código de Ética)

- Busca [11].
- URLs: `https://cfn.org.br/cfn-atualiza-codigo-de-etica-e-reforca-protecao-ao-paciente-e-a-pratica-profissional-na-nutricao/` (não abriu; só o título veio) · `https://nutritotal.com.br/pro/material/novo-codigo-de-etica-do-nutricionista-o-que-mudou/` · `https://diariodocomercio.com.br/mix/?p=48211` · `https://www.metropoles.com/saude/nutricionistas-simular-resultados-ia` · `https://tribunaonline.com.br/_/300290` · `https://cfn.org.br/nota-de-posicionamento-maio-2026/`.
- O que diz: o novo código é a Resolução CFN 856 (abril de 2026), substitui a 599/2018 e entra em vigor 90 dias após a publicação (fim de julho de 2026); proíbe divulgar resultado de paciente (antes e depois, transformação física, melhora de exame; a regra de 2018 já proibia e o texto novo aperta); proíbe IA generativa que simule pessoa real ou resultado clínico (exceção para responsável técnico ou sócio da empresa, sem vínculo de prescrição individual); penas de advertência a cassação; trata de ambiente digital, conflito de interesse com marca e responsabilidade técnica; nota de posicionamento de maio de 2026 reconhece manifestações da categoria. Texto do DOU não lido.
- Força: [SECUNDÁRIA]; número da resolução confirmado por Nutritotal e pelo título da página do CFN.
- Na base: item "CFN" atualizado em B8; o antigo ("número [NÃO CONFIRMADO]") ficou como SUBSTITUÍDO.

### 9.6 CFM: Resolução 2.336/2023

- Busca [34].
- URLs: `https://publicidademedica.cfm.org.br/resolucao/o-que-muda` · `https://sistemas.cfm.org.br/normas/arquivos/resolucoes/BR/2023/2336_2023.pdf` · `https://portal.cfm.org.br/noticias/cfm-atualiza-resolucao-da-publicidade-medica/` · `https://portal.cfm.org.br/noticias/resolucao-libera-fotos-como-antes-e-depois/` · `https://publicidademedica.cfm.org.br/manual/aplicacao-pratica/capitulo-12` · `https://publicidademedica.cfm.org.br/manual/resolucao-comentada/capitulo-9`.
- O que diz: substituiu a 1.974/2011; antes e depois permitido só com caráter educativo (pelo manual: fotos de ao menos quatro pacientes diferentes, resultados bons e ruins, possíveis complicações; postagem isolada de resultado não é permitida); imagem sem manipulação e sem identificar o paciente; mama, glúteo e região íntima vedados; captura por terceiros só em partos; selfie e equipamento permitidos (sem atribuir capacidade privilegiada ao aparelho); elogio de paciente repostado sem reiteração e de forma sóbria; preço de consulta e campanhas promocionais permitidos; "NÃO ESPECIALISTA" para pós-graduação lato sensu; CRM e RQE na página principal do perfil; em vigor 180 dias após a publicação (março de 2024).
- Força: [OFICIAL via busca] (cfm.org.br).
- Na base: item [CONFERIDO 2026-10-20] em B8, detalhando o original.

### 9.7 CONFEF/CREF e CFP

- Busca [50].
- URLs: `https://www.legisweb.com.br/legislacao/?id=255532` (Resolução CONFEF 254/2013, revogada pela 307/2015) · `https://www.legisweb.com.br/legislacao/?id=99866` (Resolução 56/2003) · `https://www.confef.org.br/confef/comunicacao/publicacoes/arquivos/livro-campanhas-2018.pdf`.
- O que diz: o código de ética da educação física em vigor é a Resolução CONFEF 307/2015 (a busca não trouxe o texto); nada sobre publicidade ou promessa de resultado; nada do CFP (a Resolução CFP 010/2005 é de memória, não conferida).
- Força: [NÃO CONFIRMADO], tentativa registrada em 20/10/2026.
- Na base: item [CONFERIDO 2026-10-20] em B8 registrando que continua não confirmado.

### 9.8 Anvisa: suplementos e medicamentos

- Busca [49].
- URLs: `https://antigo.anvisa.gov.br/documents/10181/3898888/%289%29IN_28_2018_COMP.pdf/96d76e7f-78c3-4fce-a2b2-561805d9b4b3` (IN 28/2018 compilada) · `https://www2.camara.leg.br/atividade-legislativa/comissoes/grupos-de-trabalho/57a-legislatura/grupo-de-trabalho-sobre-a-comercializacao-de-suplementos-alimentares/apresentacoes-em-eventos/copy_of_RenataAnvisa.pdf` · `https://bibliotecadigital.anvisa.gov.br/jspui/bitstream/anvisa/15208/1/Decis%c3%a3o_2151146.pdf` · `https://bibliotecadigital.anvisa.gov.br/jspui/bitstream/anvisa/20642/1/SEI_3849696_Decisao.pdf` · `https://www.scielo.br/j/rsp/a/dhtjhZkRVzzhNFnK3jPtGwM/?lang=en`.
- O que diz: a RDC 243/2018 traz os requisitos sanitários dos suplementos e a IN 28/2018 "estabelece as listas de constituintes, de limites de uso, de alegações e de rotulagem complementar"; listas positivas, inclusive de alegações; "todos os suplementos devem ser notificados na Anvisa a partir de setembro de 2026" (apresentação da Anvisa ao grupo de trabalho da Câmara); decisão da Anvisa cita os arts. 14, 16 e 17 da RDC 243 contra varejista que anunciou suplemento com alegação não aprovada; pela RDC 242/2018, vitamina, mineral, aminoácido ou proteína com indicação terapêutica é medicamento específico. A RDC 96/2008 (propaganda de medicamento) não apareceu.
- Força: IN 28/2018, decisão da Anvisa e notificação [OFICIAL via busca]; RDC 96/2008 [NÃO CONFIRMADO].
- Na base: item [CONFERIDO 2026-10-20] em B8, detalhando o original.

### 9.9 Bebida alcoólica

- Não pesquisada nesta rodada (prioridade: o que muda dinheiro e lei). Continua [NÃO CONFIRMADO], registrado na base.

## 10. Não consegui abrir (lista pronta para a próxima rodada)

Todas as tentativas de abrir página falharam (`getaddrinfo ENOTFOUND` no WebFetch; `CONNECT tunnel failed, response 403` ou `000` no curl pelo proxy). O primeiro passo da próxima conferência é abrir estas páginas e trocar [OFICIAL via busca] por [OFICIAL] ou corrigir o item:

1. `https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing` (janela de até 7 dias; cota de 1.000; tabela em reais: CSV "BRL list rates" e PDF "BRL rates and volume tiers").
2. `https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/non-template-messages` (mensagem de serviço e utilidade desde 01/10/2026; US$ 0,0068 Brasil).
3. `https://developers.facebook.com/documentation/business-messaging/whatsapp/changelog` (entrada que troca 72 h por 7 dias, se existir).
4. `https://developers.facebook.com/docs/whatsapp/pricing` e `https://developers.facebook.com/docs/whatsapp/pricing/updates-to-pricing` (tentadas, ENOTFOUND).
5. `https://business.whatsapp.com/products/platform-pricing` (tentada, ENOTFOUND).
6. `https://developers.facebook.com/docs/marketing-api/advantage-campaigns` (tentada, ENOTFOUND) e os changelogs v25.0 e v26.0.
7. `https://www.facebook.com/business/help/133076073434794` (Impostos sobre o posicionamento de anúncios da Meta: alíquotas oficiais).
8. `https://transparency.meta.com/policies/ad-standards/objectionable-content/personal-health-and-appearance` e `https://transparency.meta.com/en-gb/policies/ad-standards/restricted-goods-services/health-wellness` (tentadas, ENOTFOUND) e `https://transparency.meta.com/policies/ad-standards/restricted-goods-services/health-wellness/` (versão de 23/07/2026).
9. `https://www.facebook.com/business/help/103928676365132` (menores: resolver o conflito idade, local e gênero).
10. `https://about.fb.com/br/news/2026/06/nosso-trabalho-para-as-eleicoes-de-2026-no-brasil/` (texto atual) e o PDF de medidas.
11. `https://www.tse.jus.br/legislacao/compilada/res/2026/resolucao-no-23-755-de-2-de-marco-de-2026`, `.../resolucao-no-23-760-de-2-de-marco-de-2026` e `.../prt/2026/portaria-no-463-de-27-de-julho-de-2026`.
12. `https://www12.senado.leg.br/publicacoes/estudos-legislativos/tipos-de-estudos/sumarios-de-proposicoes/mpv1394` (tentada, ENOTFOUND) e o texto da MP 1.394/2026 no Planalto ou no DOU; andamento no STF (ADIs 7.721, 7.723, 7.749) e no Congresso.
13. `https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15211.htm` (tentada, ENOTFOUND) e o Decreto 12.880/2026 (número do artigo da vedação ao perfilamento).
14. `https://www.mayerbrown.com/en/insights/publications/2026/04/enforcement-of-brazils-eca-digital-introduces-new-obligations-for-companies` (tentada, ENOTFOUND).
15. `https://www.conar.org.br/noticias/guia-de-marketing-e-publicidade-por-influenciadores-digitais` (PDF do guia) e `https://www.conar.org.br/noticias/atualizacao-do-anexo-x-amplia-restricoes-a-publicidade-de-apostas`.
16. `https://cfn.org.br/cfn-atualiza-codigo-de-etica-e-reforca-protecao-ao-paciente-e-a-pratica-profissional-na-nutricao/` (tentada, ENOTFOUND) e a Resolução CFN 856/2026 no DOU (data exata de publicação e de vigência).
17. `https://sistemas.cfm.org.br/normas/arquivos/resolucoes/BR/2023/2336_2023.pdf`.
18. Resolução CONFEF 307/2015 e Resolução CFP 010/2005 nos sites dos conselhos.
19. RDC Anvisa 96/2008 e RDC 243/2018 no portal da Anvisa.
20. `https://demarest.com.br/wp-content/uploads/2025/09/Reforma-Meta-anuncia-aumento-no-valor-de-propaganda.pdf` e `https://viniensina.com.br/imposto-meta-ads-2026/` (tentadas, ENOTFOUND).
21. `https://adligator.com/blog/meta-health-wellness-ad-policy-update-2026`, `https://m.aisensy.com/blog/whatsapp-pricing-update-october-2026/` e `https://respond.io/blog/whatsapp-pricing-change-2026` (tentadas, ENOTFOUND).

## 11. Lista das 42 buscas (na ordem em que foram feitas)

[4] política de saúde e aparência da Meta, antes e depois · [5] impostos sobre anúncios no Brasil, CBS e IBS · [6] WhatsApp, mudança de 01/10/2026 · [7] ECA Digital, vigência e Decreto 12.880 · [8] CONAR, guia de influenciadores 2026 · [9] MP das apostas · [10] TSE, propaganda na internet 2026 · [11] CFN, novo Código de Ética · [13] Advantage+ e Gerenciador 2026 · [14] recurso de conta restrita · [15] reforma tributária, ano-teste · [25] CONAR, nova edição do guia · [26] Resolução 23.610 e IA · [27] Meta, eleições 2026 no Brasil · [30] Facebook Serviços Online, impostos · [31] changelogs v25 e v26 · [32] Business Support Home · [33] tarifas do Brasil no WhatsApp · [34] CFM 2.336/2023 · [35] Advertising Week NY 2026 · [36] janela grátis, 72 h ou 7 dias · [37] cobrança por mensagem desde 01/07/2025 · [38] cobrança em reais · [39] comunicado da Meta sobre PIS, Cofins e ISS · [40] fase de aprendizado · [41] ECA Digital, artigo do perfilamento · [42] MP 1.394, STF e Congresso · [43] segundo turno, calendário · [44] Qualidade da Conta e Página Inicial de Suporte · [45] dados de saúde e bem-estar na medição · [46] menores de 18 · [47] anúncios no Status no Brasil · [48] público Advantage+ · [49] Anvisa, RDC 96 e 243 · [50] CONFEF e CFP · [51] FEP, 7 dias ou 72 h · [52] mensagens de serviço, 01/10/2026 · [53] tabela do Brasil em reais · [54] pausa eleitoral da Meta · [55] ECA Digital, texto do artigo · [56] "Impostos sobre o posicionamento de anúncios da Meta" · [57] política de saúde e bem-estar, julho de 2026.

Os números pulados ([1] a [3], [12], [16] a [24], [28], [29]) são as 15 tentativas de abrir página, todas sem resposta.
