# B · WhatsApp para marketing e contexto brasileiro de anúncios na Meta

Pesquisa feita em 19/10/2026. Regra de leitura: cada item traz fonte e data. [NÃO CONFIRMADO] = só em fonte
secundária (parceiro/BSP, agência, imprensa) ou a página oficial não abriu / estava desatualizada.

AVISO IMPORTANTE SOBRE AS FONTES OFICIAIS: as páginas de developers.facebook.com que consegui abrir parecem
servidas numa versão de meados de 2026 (o changelog lido termina em 12/05/2026 e a página de preços ainda diz
"FEP 72 horas" e "mensagens de serviço grátis"). Vários parceiros oficiais (BSPs) relatam mudanças de 28/09 e
01/10/2026 que não vi na página da Meta. Onde há conflito, os dois lados estão escritos.

---

## 1. Anúncios de clique para WhatsApp (CTWA)

- **Objetivos e otimização** (WhatsApp Business, "down-funnel optimizations", modificada 30/04/2026,
  https://whatsappbusiness.com/pt-br/resources/resource-library/down-funnel-optimizations-whatsapp/):
  - Otimização por **conversas** (padrão; objetivo Engajamento/Vendas com local de conversão "Destino das mensagens" > WhatsApp).
  - Otimização por **compras** no WhatsApp: objetivo "Vendas ou engajamento" (configuração manual), destino WhatsApp.
    Meta diz ~10% menos custo por compra que campanhas otimizadas por conversa (estudo global de 1 semana, 2º sem. 2024).
  - Otimização por **leads** (objetivo Leads, destino WhatsApp): ~24% menos custo por lead que otimização por conversa
    (experimento com 116 mil campanhas de 43 mil empresas, 4 a 10/11/2024).
  - A opção só aparece se a conta cumprir critérios (não detalhados).
- **Conversions API for Business Messaging** (Meta Developers, https://developers.facebook.com/docs/marketing-api/conversions-api/business-messaging,
  lida 19/10/2026): servidor manda eventos que acontecem na conversa com `action_source = business_messaging`,
  `messaging_channel = whatsapp`, o `ctwa_clid` (vem no objeto `referral` do webhook quando a conversa nasce do anúncio)
  e `whatsapp_business_account_id`. Eventos: Purchase, LeadSubmitted, InitiateCheckout, AddToCart, ViewContent,
  OrderCreated/Shipped/Delivered/Canceled/Returned, CartAbandoned, QualifiedLead, RatingProvided, ReviewProvided.
  É o que habilita otimização por compra em anúncios para WhatsApp e Messenger (não Instagram Direct).
  Evento de site/app usa a CAPI comum.
- **Janela grátis do anúncio (Free Entry Point, FEP)**:
  - Página oficial de preços (https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing, lida 19/10/2026):
    pessoa escreve vindo de CTWA ou do botão da Página do Facebook (app Android/iOS); se a empresa responder em até
    24 h, abre janela de **72 horas** em que tudo é grátis, inclusive modelos (templates).
  - [NÃO CONFIRMADO na página oficial] Desde **28/09/2026** a janela de anúncio CTWA passou a ser "até **7 dias**"
    (botão da Página continua 72 h); respostas do Meta Business Agent continuam cobradas. Fontes: Spur, 05/10/2026
    (cita changelog da Meta de 28/09/2026) https://www.spurnow.com/en/blogs/whatsapp-free-entry-point-window ;
    Wati https://support.wati.io/en/articles/16954666 ; respond.io 03/09/2026 (mod. 06/10/2026)
    https://respond.io/blog/whatsapp-pricing-change-2026.md . Chatfuel (14/10/2026) diz o contrário (72 h mantidas).
    Conferir no Gerenciador/BSP antes de contar com 7 dias.
- **Como medir**: no Gerenciador, "conversas iniciadas por mensagem" e custo por conversa; depois do clique, só
  com o `ctwa_clid` + CAPI for Business Messaging (compras, leads qualificados). Webhooks de status trazem o objeto
  `conversation` só para mensagens dentro da FEP (changelog Meta 08/10/2025).

## 2. WhatsApp Business Platform (API): preços, limites, opt-in

- **Cobrança por mensagem desde 01/07/2025** (página oficial de preços, lida 19/10/2026): acabou a cobrança por
  conversa de 24 h; cobra-se cada **modelo entregue**, por categoria: Marketing, Utilidade, Autenticação.
  A categoria vale a do momento do envio.
- **Grátis (segundo a página oficial)**: mensagens livres (não-modelo) dentro da janela de atendimento de 24 h;
  modelos de **utilidade dentro da janela de atendimento**; tudo dentro da FEP.
- **Mudança de 01/10/2026** [NÃO CONFIRMADO na página oficial; relatada por vários BSPs]: mensagens de serviço
  (respostas livres dentro das 24 h, humano ou robô) passam a ser cobradas pelo preço de utilidade do país, sem
  desconto de volume; **1.000 mensagens de serviço grátis por número por mês** (não acumula); utilidade dentro da
  janela volta a ser cobrada. Conversas vindas de CTWA/FEP seguem isentas. Fontes: respond.io (03/09/2026),
  Wati (s/d), Oman Observer 30/09/2026 https://www.omanobserver.om/ampArticle/1197025 , Chatfuel 14/10/2026
  https://chatfuel.com/docs/whatsapp-pricing-2026 , Baguete 11/08/2026 (R$ 0,035 por mensagem no Brasil)
  https://www.baguete.com.br/noticias/meta-mudou-a-logica-do-whatsapp .
- **Brasil e provedores de IA**: changelog Meta 12/05/2026: "charges for non-template messages delivered to users
  in Brazil remain in effect" (cobrança de "AI Providers" por mensagem livre no Brasil, política de 16/02/2026;
  na UE parou em 13/05/2026). Contexto: Meta proibiu chatbots de propósito geral na API (política de 15/01/2026);
  o CADE mandou suspender e o Brasil virou exceção (Exame, 15/01/2026
  https://exame.com/tecnologia/whatsapp-volta-atras-e-deixa-que-empresas-brasileiras-usem-ias-para-atender-clientes/).
- **Preços Brasil (por mensagem entregue)**:
  - USD (tabela de 01/07/2025, ainda citada em 2026): Marketing ~US$ 0,0625; Utilidade ~US$ 0,0068 (1º nível);
    Autenticação ~US$ 0,0068. [NÃO CONFIRMADO: Eazybe, atualizado 10/07/2026
    https://eazybe.com/br/blog/preco-api-whatsapp-business ; a tabela oficial é CSV/PDF que não abriu].
  - BRL: Marketing ~R$ 0,32 a 0,34; Utilidade ~R$ 0,035 a 0,037; Autenticação ~R$ 0,035 a 0,037.
    [NÃO CONFIRMADO: whautomate, "verificado set/2026", vigência 01/10/2026 https://whautomate.com/whatsapp-business-api-pricing-brazil ;
    Eazybe 10/07/2026]. Outras fontes trazem números diferentes (MessageCentral 21/05/2026: autenticação R$ 0,15 a 0,19;
    Hyperleap: marketing R$ 0,39) — tratar como incerto; ver a tabela oficial ou o seletor em
    https://whatsappbusiness.com/products/platform-pricing/ (Brasil, BRL).
  - Não achei mudança de preço do Brasil em 2026 na lista oficial (jan, abr, jul, out/2026 mexeram em outros países).
- **Cobrança em reais** (oficial, página de preços): desde **01/07/2026** clientes com "Sold-To" Brasil podem criar
  WABA em BRL, faturada pela **Facebook Brasil**; APIs de migração desde 01/06/2026; todas as WABAs desses clientes
  têm de migrar até **30/06/2027** (a partir de 01/07/2027 a Meta não entrega mensagens de WABA não-BRL deles).
- **Faixas de volume**: utilidade e autenticação ficam mais baratas com volume mensal, por portfólio, país e
  categoria; zera todo mês (oficial). Marketing não tem desconto de volume.
- **Preço só muda no 1º dia do trimestre** (oficial).
- **Limite de frequência por usuário (marketing)** (oficial,
  https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/marketing-templates/per-user-limits/):
  o WhatsApp limita quantos modelos de marketing uma pessoa recebe de todas as empresas, conforme a taxa de leitura
  dela; sem número fixo; erro **131049**; esperar 24 h antes de reenviar (insistir bloqueia por até 24 h).
  Não vale na UE/EEE, Reino Unido, Japão, Coreia. Marketing enviado dentro da janela de 24 h aberta pela resposta não conta.
  Para números dos EUA (+1) o WhatsApp não entrega marketing. (Infobip, 25/09/2025, fala em "2 por 24 h" — [NÃO CONFIRMADO].)
- **Marketing Messages API for WhatsApp (ex-"MM Lite")** (oficial,
  https://developers.facebook.com/documentation/business-messaging/whatsapp/marketing-messages/overview):
  endpoint `/marketing_messages`; otimização automática de entrega para quem tende a ler; GIFs, tempo de vida (TTL),
  métricas comparadas com empresas parecidas; mesmo modelo de cobrança da Cloud API. Teste A/B da Meta (Índia,
  jan/2025, ~12 milhões de mensagens): mais leituras e cliques que a Cloud API.
- **Limites por portfólio** (oficial, mudança de **07/10/2025**,
  https://developers.secure.facebook.com/documentation/business-messaging/whatsapp/upcoming-messaging-limits-changes/):
  limite é do portfólio, não do número. Degraus de destinatários únicos por 24 h: 250 (novo) > 2.000 > 10.000 >
  100.000 > ilimitado. Sobe usando ≥ metade do limite em 7 dias com qualidade boa; aplica em 6 h. Estado
  "Flagged" acabou; queda de qualidade não rebaixa o limite. Até 1.000 msg/s para quem é ilimitado.
- **Opt-in (consentimento)** (oficial, https://developers.facebook.com/documentation/business-messaging/whatsapp/getting-opt-in.md):
  precisa do número e de permissão dizendo que a pessoa aceita receber mensagens **daquela empresa** (nomeada);
  pode ser por site, SMS, URA, papel; não precisa citar "WhatsApp" se a lei local permitir; recomenda opt-in
  separado por categoria e saída fácil; denúncias e bloqueios derrubam qualidade e podem limitar a conta.
  (No Brasil somar a LGPD; ver item 6.)

## 3. Status (aba Atualizações), Canais promovidos, assinaturas

- **Anúncio** em 16/06/2025 (blog oficial https://blog.whatsapp.com/helping-you-find-more-channels-and-businesses-on-whatsapp):
  três recursos só na aba Atualizações: **anúncios no Status** (a pessoa toca e conversa com a empresa),
  **Canais promovidos** (destaque no diretório), **assinatura de canal** (mensalidade por conteúdo exclusivo).
  Dados usados: país/cidade, idioma, canais seguidos, interação com anúncios (e Central de Contas se ligada);
  nunca mensagens, grupos ou número de telefone.
- **Global**: em 27/02/2026 a imprensa relatou a liberação mundial de anúncios no Status e canais promovidos, com
  assinatura sem anúncios em parte da Europa (Storyboard18
  https://storyboard18.com/brand-makers/whatsapp-introduces-global-status-ads-promoted-channels-and-new-controls-for-users-in-updates-tab-91018.htm).
  Brasil: não achei data oficial específica; a liberação é gradual por conta [NÃO CONFIRMADO].
- **Como comprar** (YCloud, 12/09/2026, https://www.ycloud.com/pt/blog/whatsapp-status-ads) [NÃO CONFIRMADO]:
  Gerenciador de Anúncios > objetivo (conversas, tráfego, leads, vendas) > Posicionamentos > "Status do WhatsApp";
  vertical 9:16, 1080×1920 recomendado, imagem JPG/PNG ou vídeo MP4/MOV; leilão (sem CPM de referência);
  anúncio no Status não some em 24 h. Canais promovidos também pelo Gerenciador (objetivo de seguidores do canal).

## 4. App Business x API, catálogo, pagamentos, IA, chamadas

- **App WhatsApp Business**: grátis, 1 celular + aparelhos ligados, catálogo, etiquetas, respostas rápidas,
  mensagens de saudação/ausência, anúncio CTWA direto do app. **API (Cloud API via BSP ou direta)**: vários
  atendentes/robôs, modelos aprovados, webhooks, CAPI, pagamentos, chamadas, cobrança por mensagem. On-Premises
  encerrado em 23/10/2025 (oficial, página da CAPI for Business Messaging).
- **Pagamentos no Brasil**:
  - App: pagamento com cartão dentro da conversa desde 11/04/2023 (Cielo, Mercado Pago, Rede), comerciante
    pequeno (CNN Brasil, 2023 https://www.cnnbrasil.com.br/tecnologia/whatsapp-libera-pagamentos-pelo-app-no-brasil-funcionalidade-complementa-pix-diz-empresa/).
  - API (oficial, https://developers.facebook.com/documentation/business-messaging/whatsapp/payments/payments-br/payment-request-cta):
    modelos com botão de pagamento: **Pix (código dinâmico, copia e cola), Boleto e link de pagamento**, até 3
    botões, sem precisar da API de order_details; em liberação gradual; a empresa controla o vencimento.
- **IA da Meta para empresas**:
  - **Meta Business Agent** anunciado em 03/06/2026 no Conversations (Londres) (oficial
    https://whatsappbusiness.com/pt-br/blog/introducing-meta-business-agent-ai/): responde no tom da marca,
    recomenda do catálogo, agenda, qualifica lead, fecha venda, passa para humano; > 1 milhão de empresas já usam
    (WhatsApp e Messenger); grátis para começar, depois planos pagos.
  - Cobrança: PME por assinatura (Meta One); grandes por tokens; via BSP na fatura do parceiro [NÃO CONFIRMADO:
    Digisac 15/06/2026]. Wati: Business Agent passa a cobrança por token em 01/08/2026 [NÃO CONFIRMADO].
  - Chatbots de terceiros: ver item 2 (exceção brasileira pelo CADE; cobrança de "AI Providers" no Brasil).
- **Chamadas pela API (Calling API)** (oficial, https://developers.facebook.com/documentation/business-messaging/whatsapp/calling):
  chamada do cliente para a empresa onde houver Cloud API; da empresa para o cliente em todo lugar menos EUA,
  Canadá, Egito, Vietnã e Nigéria (Brasil não está na exclusão); precisa de permissão do usuário para ligar;
  exige limite ≥ 2.000; changelog: limite subiu para 100 pedidos/dia em 19/12/2025; restrições por baixa taxa de
  atendimento (05/09/2025) e por feedback (27/01/2026). Preço por minuto não aparece na página.

## 5. Brasil: custos de mídia, tributos, pagamento

- **Benchmarks (todos de terceiros; nenhum oficial da Meta)**:
  - Superads (base própria, > US$ 3 bi de gasto, milhares de contas, mediana, todos os setores)
    https://www.superads.ai/facebook-ads-costs/cpm-cost-per-mille/brazil : **CPM Brasil** jul/2025 US$ 4,03;
    ago/2025 US$ 1,77 (mínimo); jan/2026 US$ 3,13; mai/2026 US$ 5,96; jun/2026 US$ 7,45 (máximo, Copa);
    jul/2026 US$ 6,76; média de 13 meses ~US$ 3,46 (global ~US$ 20,59). **CPC Brasil** mediana ~US$ 0,20
    (jul/2026 US$ 0,26; dez/2025 ~US$ 0,11). Sem CTR.
  - AdAmigo (projeção, sem amostra declarada): CPM US$ 4,20 (faixa 3,50 a 5,00), CPC US$ 0,35 [NÃO CONFIRMADO].
  - Trafius (blog de agência, "projeção", sem metodologia), 03/05/2026: CPM varejo R$ 22, infoproduto R$ 38,
    SaaS R$ 45, serviços locais R$ 18, delivery R$ 14. Custo por conversa iniciada no WhatsApp (25/04/2026):
    delivery R$ 1,50 a 5; e-commerce R$ 3 a 8; infoproduto R$ 5 a 15; **clínicas/estética R$ 8 a 25**;
    imóveis R$ 20 a 60+ [NÃO CONFIRMADO: estimativa de agência].
  - ViniEnsina (03/07/2026, revisto 07/10/2026) tirou os benchmarks: "não existe benchmark oficial único e confiável
    para o Brasil". Conclusão: usar a série da própria conta. Não achei custo por lead/conversa de saúde ou fitness confiável.
- **Tributos sobre anúncios** (comunicado oficial da Meta, set/2025,
  https://www.reformatributaria.com/wp-content/uploads/2025/09/Comunicado-oficial-Meta.pdf ; Canaltech):
  desde **01/01/2026** a Meta repassa **PIS/Cofins 9,25% + ISS 2,9%** (antes absorvidos): ~**+12,15%** (R$ 1.000 de
  mídia = R$ 1.138,30). CBS 0,9% + IBS 0,1% aparecem na nota em 2026 só como teste, sem cobrar. O Gerenciador mostra
  o gasto **sem** imposto. Pós-pago (cartão): imposto somado à cobrança; pré-pago (Pix, boleto, Mercado Pago):
  imposto sai do saldo. Emissor: **Facebook Serviços Online do Brasil Ltda., CNPJ 13.347.016/0001-17**, São Paulo,
  serviço 02498 (inserção de publicidade) — nota real de 03/03/2026 com ISS 2,90%, CBS 0,90%, IBS 0,10%
  (https://www.camara.leg.br/cota-parlamentar/documentos/publ/3661/2026/8060894.pdf). Parte pode virar crédito
  tributário (PIS/Cofins não cumulativo).
- **Pagamento**: Pix, boleto e Mercado Pago (pré-pago) e cartão (pós-pago), em reais com o Facebook Brasil (mesmo
  comunicado). Cartão internacional/conta em USD: IOF e câmbio dependem do banco [NÃO CONFIRMADO, não pesquisado a fundo].
- **WhatsApp API em reais** a partir de 01/07/2026 (item 2) tira o câmbio da conta de mensagens.

## 6. Regras e leis no Brasil

- **LGPD** (Lei 13.709/2018): subir lista de clientes (público personalizado) = tratamento e compartilhamento de
  dado pessoal com a Meta; base legal costuma ser consentimento ou legítimo interesse (art. 7º, IX, com teste de
  balanceamento e transparência); **dado de saúde é sensível** (art. 11): para marketing, só consentimento específico
  e destacado; legítimo interesse não serve. Informar na política de privacidade, permitir saída, minimizar.
  [Resumo de leitura jurídica; não achei guia da ANPD específico sobre público personalizado.]
  WhatsApp: opt-in da Meta (item 2) + LGPD; guardar prova do consentimento.
- **CDC** (Lei 8.078/1990): art. 36 (publicidade tem de ser identificável como tal), art. 37 (enganosa e abusiva,
  inclusive que explore medo ou a inexperiência da criança).
- **CONAR**: Guia de Publicidade por Influenciadores Digitais (2020), **nova edição publicada e em vigor em
  13/05/2026**: identificação do conteúdo pago, proteção reforçada a crianças e adolescentes, conteúdo de usuário,
  produtos restritos e **uso de IA** (Meio & Mensagem, mai/2026
  https://www.meioemensagem.com.br/midia/conar-atualiza-guia-para-influenciadores-digitais). Redes sociais = 77% das
  reclamações que viraram processo no ano anterior.
- **ECA Digital (Lei 15.211/2025)**: adequação terminou em **17/03/2026**; Decreto 12.880/2026 (18/03/2026)
  regulamenta; **proibido perfilamento de menores para publicidade**; design que vicia vedado; autodeclaração de
  idade não basta; ANPD fiscaliza (agência autônoma desde 08/04/2026), sanções a partir de nov/2026, fiscalização
  formal jan/2027; multa até 10% do faturamento no Brasil (Mayer Brown, 23/04/2026
  https://www.mayerbrown.com/pt/insights/publications/2026/04/enforcement-of-brazils-eca-digital-introduces-new-obligations-for-companies).
- **Eleições 2026 e Meta**: a Meta **não** proibiu anúncios políticos no Brasil (quem proíbe é o Google, desde 2024,
  mantido em 2026 — CNN Brasil). Exige autorização e "Pago por" para anúncios eleitorais/temas sociais (regra geral
  da Meta). Em **15/10/2026** o TSE mandou a Meta bloquear anúncios com propaganda eleitoral, salvo de anunciantes
  autorizados (candidatos, partidos, federações, coligações). Meta também segue a pausa legal de anúncios eleitorais
  perto do dia da votação (em 2024: 2 dias antes, o dia e o dia seguinte) e restringiu conteúdo feito por IA nas 72 h
  antes da votação. Conta de anúncios da campanha de Lula ficou fora do ar ~1 h em 23/09/2026 por filtro antigolpe
  (acordo Meta-AGU de 13/04/2026). Fontes: Meta, 16/10/2026
  https://about.fb.com/br/news/2026/10/a-meta-nao-esta-interferindo-nas-eleicoes-brasileiras-estes-sao-os-fatos/
  e comunicado em PDF (Poder360). [NÃO CONFIRMADO: post "Nosso trabalho para as eleições de 2026" de jun/2026 não abriu.]
  Para um app de saúde: evitar qualquer tema de política/saúde pública que a Meta classifique como "tema social".
- **Saúde (conselhos)**:
  - **CFN** (nutricionista): código de ética de 2018 já proibia "antes e depois"; **novo Código de Ética e Conduta
    publicado em 28/04/2026** mantém a proibição de divulgar resultado de paciente (foto antes e depois, composição
    corporal, exames, mesmo por IA), proíbe IA que simule pessoas reais ou resultados irreais, promessa de resultado
    e restringe sorteio/desconto apelativo e publicidade ligada a marcas (O Liberal 28/04/2026
    https://www.oliberal.com/saude/nutricionistas-estao-proibidos-de-usar-ia-em-resultados-de-avaliacoes-em-novo-codigo-entenda-1.1115102 ;
    número da resolução e vigência não achados [NÃO CONFIRMADO]).
  - **CFM** Resolução 2.336/2023 (DOU 13/09/2023, vigor 180 dias depois, ~mar/2024): permite antes e depois com
    regras (mostrar indicações, resultados bons e ruins, complicações) e preço da consulta (CFM 12/09/2023).
  - **CONFEF/CREF** (personal): código de ética veda propaganda enganosa/promessa de resultado; não achei norma
    nova de 2025-2026 sobre antes e depois [NÃO CONFIRMADO].
  - **Anvisa**: medicamentos com tarja não podem ter publicidade ao público (RDC 96/2008); suplemento alimentar
    (RDC 243/2018) não pode alegar cura/tratamento, só alegações aprovadas [conhecimento prévio, não reverificado — NÃO CONFIRMADO].
- **Apostas (bets)**: Lei 14.790/2023 + Portaria SPA/MF 1.231/2024; **Portaria SPA/MF 1.964/2026** (alertas
  obrigatórios desde **17/07/2026**: "Apostar pode causar dependência", "Apostar faz você perder dinheiro", "Aposta não
  é investimento", ≥ 10% da peça) e **Portaria Interministerial MF/SECOM/MJSP 73/2026** (10/07/2026): influenciador e
  plataforma têm de checar se a bet é autorizada; proibido mirar menores, prometer dinheiro fácil; redes devem impedir
  anúncio de bet para contas de menores (Cescon Barrieu https://cesconbarrieu.com.br/novas-portarias-bets/).
- **Bebidas alcoólicas**: Lei 9.294/1996 (TV/rádio 21h-6h para > 13 °GL) e Anexo do CONAR; Meta exige público 18+
  no Brasil [conhecimento prévio — NÃO CONFIRMADO nesta pesquisa].
- **Produtos financeiros**: autorregulação ANBIMA/CVM sobre "finfluencers" em discussão; não achei norma CVM nova
  em vigor [NÃO CONFIRMADO]. Meta exige categoria especial/limites para crédito em alguns países.

## 7. Políticas de anúncios da Meta e reprovações/bloqueios

- **Saúde e aparência pessoal** (oficial, https://transparency.meta.com/policies/ad-standards/objectionable-content/personal-health-and-appearance,
  lida 19/10/2026): não pode gerar autoimagem negativa; **antes e depois de emagrecimento = reprovado**; exemplos
  reprovados: zoom em abdômen, pessoa na balança, rugas; aprovados: foco em atividade física e comida saudável.
  - [NÃO CONFIRMADO] Reescrita de 22-23/07/2026 da política de Saúde e Bem-estar: categorias "Perda de peso" e
    "Cosméticos" fundidas em "Saúde e bem-estar", julgamento pela alegação, antes e depois deixaria de ser
    reprovado automaticamente; 18+ continua para perda/ganho de peso (Adligator; ConductAtlas 23/07/2026
    https://conductatlas.com/change/2026-07-23-meta-ads-meta-advertising-policies-3936/). A página oficial que abri
    ainda diz o contrário: tratar antes e depois como proibido (e o CFN proíbe de qualquer forma).
- **Atributos pessoais**: não afirmar nem insinuar condição de saúde, peso, religião etc. da pessoa ("Você está
  acima do peso?", "Vença sua ansiedade") (ADM, 27/08/2026
  https://www.accelerateddigitalmedia.com/insights/guide-to-social-media-health-ad-restrictions-2025/).
- **Idade**: dieta, perda/ganho de peso e suplementos: público 18+ (mesma fonte).
- **Restrição de dados de saúde** (desde jan-fev/2025): contas classificadas como saúde e bem-estar perdem eventos
  de fundo de funil (compra, agendamento) para otimizar e públicos por conversão; em 2026 a Meta passou a desativar
  públicos e conversões personalizadas com nomes que indiquem condição sensível ("consulta agendada") (ADM 27/08/2026;
  Triple Whale). [Âmbito geográfico não confirmado.]
- **Golpes e marca do governo**: acordo Meta-AGU de 13/04/2026 contra golpes com programas federais; a Meta admite que
  a detecção mais dura pode pegar anúncio legítimo (Meta, 16/10/2026). Anúncio que pareça governo/SUS = risco alto.
- **Motivos comuns de bloqueio de conta** (fontes secundárias 2025-2026 [NÃO CONFIRMADO]): pagamento recusado, login
  estranho/conta nova gastando muito, reprovações repetidas, "práticas comerciais inaceitáveis", página ligada a conta
  já banida, promessa de resultado em saúde/finanças.
- **Recurso**: Central de Qualidade da Conta (Account Quality) > pedir revisão; verificação de identidade/empresa
  ajuda. Meta Verified for Business dá suporte direto (pago). [Processo detalhado não reverificado nesta pesquisa.]
- **Segurança da conta**: "Safe Mode" do WhatsApp para proteger contas comerciais de restrição indevida anunciado no
  Conversations 2026 [NÃO CONFIRMADO: Digisac 15/06/2026].

---

## Para o LifeFit (leitura rápida)
- CTWA + otimização por lead/compra só com `ctwa_clid` e CAPI for Business Messaging; janela grátis 72 h (talvez 7 dias).
- Contar com custo de mensagem de serviço desde 01/10/2026 (1.000 grátis/número/mês) se confirmado; cobrança em reais.
- Saúde: sem antes e depois (Meta e CFN), sem "você" + condição, 18+, sem promessa de resultado; público
  personalizado com dado de saúde precisa de consentimento específico (LGPD art. 11); nada de mirar menores (ECA Digital).
- Orçamento: somar 12,15% de imposto sobre o valor do Gerenciador.
