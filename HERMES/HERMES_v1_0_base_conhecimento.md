# HERMES v1.0 — Base de conhecimento (estado da Meta em 19/10/2026)

Arquivo de conhecimento do `HERMES_v1_0.md`. Não é instrução: é o retrato datado do que a Meta oferece e cobra, do contexto brasileiro e das evidências sobre criativo e previsão. O prompt manda usar esta base em vez da memória do modelo e conferir de novo o que tiver mais de 90 dias (próxima conferência: **até 17/01/2027**).

**Como ler as etiquetas**

| Etiqueta | Significado |
| :---- | :---- |
| [OFICIAL] | Página da Meta aberta e lida nesta data (developers.facebook.com, engineering.fb.com, transparency.meta.com, blog do WhatsApp, GitHub da Meta) |
| [SECUNDÁRIA] | Imprensa ou especialista que cita a Meta (Jon Loomer, PPC Land, Social Media Today...) |
| [INDEP] | Estudo de terceiros com amostra declarada |
| [PRAT] | Relato ou regra de praticante, sem estudo |
| [NÃO CONFIRMADO] | Fonte fraca, conflito entre fontes ou página oficial que não abriu |

**Limites da pesquisa de 19/10/2026:** a Central de Ajuda para empresas (facebook.com/business/help) bloqueia leitura automática; o que vem dela chegou citado por terceiros. As páginas de developers.facebook.com sobre WhatsApp pareciam de meados de 2026; parceiros oficiais relatam mudanças de setembro e outubro de 2026 que não aparecem nelas. Onde há conflito, as duas versões estão escritas.

---

## B1. Estrutura de campanha e automação

- **Seis objetivos:** Reconhecimento, Tráfego, Engajamento, Cadastros, Promoção do app, Vendas. [OFICIAL] (enums na documentação da Marketing API)
- **Advantage+ unificado (2025):** desde fev/2025 (teste) e ao longo de 2025 (todos), Vendas, App e Cadastros nascem com "Advantage+ ligado". "Advantage+ Shopping" virou "Advantage+ Sales"; o limite de verba para clientes atuais acabou; até 50 anúncios por conjunto. [SECUNDÁRIA] Jon Loomer, 10/02/2025 · [OFICIAL] limite de 50
- **O que mantém o "Advantage+ ligado"** (as três alavancas juntas): (1) orçamento na campanha, com lance Maior volume (recomendado), Meta de custo, Limite de lance ou ROAS mínimo; (2) nenhum posicionamento escolhido ou excluído nos conjuntos (só exclusão no nível da conta); (3) público Advantage+, ou só localização, ou segmentação com flexibilização. Desligar qualquer uma vira campanha "manual" do mesmo objetivo. Migrar ou copiar campanha antiga reinicia o aprendizado. [OFICIAL] developers.facebook.com/docs/marketing-api/advantage-campaigns
- **Fim das campanhas antigas ASC/AAC:** a API v24 (08/10/2025) não cria mais; a v25 (1º tri/2026) bloqueia a criação em todas as versões; a v26 bloqueia edição. [OFICIAL] blog de desenvolvedores, 08/10/2025 (data da v26 [NÃO CONFIRMADO])
- **Advantage+ só existe em Vendas, App e Cadastros.** [SECUNDÁRIA]
- **Orçamento:** o diário pode gastar até 75% a mais num dia, com teto semanal de 7× o diário (desde nov/2023). Orçamento no conjunto pode compartilhar até 20% com outros conjuntos da campanha; teto diário = (diário + compartilhado) × 1,75. Programação de orçamento: até 50 aumentos programados por conjunto. [OFICIAL] guia de compartilhamento de orçamento · [SECUNDÁRIA] programação
- **Lances no Gerenciador:** Maior volume (padrão), Meta de custo por resultado, Maior valor, Meta de ROAS, Limite de lance. "Maior valor" e "Meta de ROAS" pedem a meta "Maximizar o valor das conversões" e eventos com valor. Desde o fim de 2025 dá para otimizar por "primeira conversão" ou "todas as conversões". [SECUNDÁRIA] Jon Loomer
- **Otimização por visualização da página de destino** para quem não tem Pixel completo; regras de valor também em Reconhecimento e Engajamento (set/2025). [SECUNDÁRIA] Social Samosa, 12/09/2025
- **Opportunity Score** (0 a 100) com recomendações da Meta no Gerenciador. [SECUNDÁRIA] — recomendação da Meta é sugestão, não ordem: avalie cada uma contra a conta.

## B2. Público e segmentação

- **Advantage+ audience:** **controles** que a Meta respeita (local, idade mínima, idiomas, exclusão de públicos personalizados, restrições de categoria especial) e **sugestões** que ela pode ultrapassar (idade máxima, gênero, interesses, públicos personalizados e semelhantes). Com Advantage+ ligado, a idade mínima rígida vai só de 18 a 25; para faixa rígida, desligar o Advantage+ audience. [SECUNDÁRIA] Jon Loomer; Linear Design
- **Semelhantes e interesses** são tratados como sugestão nas metas de desempenho mais comuns, mesmo com Advantage+ desligado. [SECUNDÁRIA]
- **Exclusões de segmentação detalhada acabaram:** anúncio em 21/01/2025 (API v22); Gerenciador a partir de 31/03/2025. Ficam a exclusão de público personalizado e a de empregador. A Meta citou custo mediano por conversão 22,6% menor sem as exclusões. [OFICIAL] blog de desenvolvedores, 21/01/2025
- **Interesses consolidados:** opções retiradas; conjuntos que ainda as usavam pararam de veicular em 15/01/2026. [SECUNDÁRIA] MediaPost, 18/08/2025
- **Em teste (out/2026):** rótulo para excluir de uma vez todos os clientes atuais; estratégia de ciclo de vida do cliente; descrever o cliente em texto para a IA achar o público. [SECUNDÁRIA] Advertising Week NY, 06/10/2026
- **Menores de 18:** desde fev/2023, só idade e local; sem gênero, interesse ou engajamento. Produtos restritos (álcool, finanças, emagrecimento, suplemento) não vão para menores. No Brasil, o **ECA Digital** proíbe perfilar menores para publicidade (B8). [SECUNDÁRIA] 2023 · nada oficial mais novo achado [NÃO CONFIRMADO]
- **Categorias especiais:** Moradia, Emprego, **Produtos e serviços financeiros** (substituiu "Crédito" em jan/2025), Temas sociais, eleições ou política. Nas três primeiras: idade fixa 18–65+, sem gênero, sem CEP nem exclusão de local, raio mínimo (15 km na Europa), sem comportamento e dados demográficos, interesses só de lista aprovada, sem semelhantes; o país da categoria é obrigatório. Política: autorização do anunciante, rótulo "Pago por", Biblioteca de Anúncios; proibida na União Europeia desde 06/10/2025. [OFICIAL] página de categoria especial da Marketing API
- **Conversas com a Meta AI** personalizam anúncios desde 16/12/2025; temas sensíveis (saúde, religião, política, orientação sexual, origem étnica, sindicato) ficam de fora. [SECUNDÁRIA] PPC Land

## B3. Entrega, aprendizado e criativo no algoritmo

- **Andromeda** (dez/2024): etapa de recuperação que separa alguns milhares de anúncios entre dezenas de milhões antes do ranqueamento. A Meta citou +8% de qualidade dos anúncios e +6% de recall. [OFICIAL] engineering.fb.com, 02/12/2024
- **GEM** (modelo generativo de recomendação de anúncios): +5% de conversões no Instagram e +3% no Feed do Facebook no 2º tri/2025 [OFICIAL] engineering.fb.com, 10/11/2025. Em 13/10/2026, um modelo único para Facebook, Instagram e Reels, com +18,9% de conversões e +12% de CTR segundo a Meta. [SECUNDÁRIA]
- **Criativo é a segmentação:** desde abr/2025 a Meta diz que a principal alavanca para achar público é **diversificar o criativo**: conceitos, formatos e personas diferentes, com diferença "significativa, não sutil". A recomendação antiga de no máximo 6 anúncios por conjunto caiu; Advantage+ aceita até 50. Um anúncio Flexível aceita até 10 imagens ou vídeos e 5 textos e 5 títulos. [SECUNDÁRIA] Jon Loomer, 20/10/2025 · [OFICIAL] limite de 50
- **"Entity ID"** (anúncios parecidos agrupados e disputando uma vaga só): explicação de praticantes, sem documento da Meta. Use como hipótese de trabalho: variações pequenas não contam como anúncios novos. [NÃO CONFIRMADO]
- **Fase de aprendizado:** a referência publicada continua **cerca de 50 eventos de otimização em 7 dias** desde a última edição significativa; "aprendizado limitado" quando o conjunto não chega lá. Relatos de 10 eventos (compra e instalação, 2024) e de 25 compras (Advantage+ Sales) não têm documento da Meta. [SECUNDÁRIA] para os 50 · [NÃO CONFIRMADO] para os demais
- **Edição significativa reinicia o aprendizado:** mudar segmentação, posicionamento, evento de otimização ou estratégia de lance; adicionar anúncio novo; pausar por mais de 7 dias; mudança grande de orçamento ou lance (praticantes usam a referência de até ~20% por vez). [SECUNDÁRIA]/[PRAT] para os 20%
- **Verba mínima por conjunto** ≈ 50 × custo por evento esperado por semana (≈ 7 × por dia). Ex.: CPA de R$ 40 → ≈ R$ 2.000 por semana. [PRAT, conta derivada da regra dos 50]
- **Melhorias do Advantage+ creative:** desde a API v22 (jan/2025) cada melhoria liga e desliga à parte (sobreposições, retoques visuais, melhorias de texto, comentários relevantes, recorte de vídeo...). [OFICIAL] blog de desenvolvedores, 17/01/2025
- **IA generativa da Meta:** imagem para vídeo, vídeo a partir de fotos de produto, destaques de produto e automação com logotipo, fonte e cores da marca (Cannes, jun/2025); vídeo a partir de imagens no Advantage+ creative para todos, vídeo de produto do catálogo em beta, ações "agênticas" do assistente de IA em teste e um servidor MCP de anúncios que cria rascunhos sempre com aprovação (out/2026). Plano reportado de automação completa da criação de anúncios até o fim de 2026. [SECUNDÁRIA] eMarketer; Advertising Week NY; WSJ via Campaign Asia
- **Imagens geradas por IA** em testes internos da Meta: CTR 11% maior e conversão 7,6% maior. [SECUNDÁRIA] Social Media Today, 04/06/2025

## B4. Medição e atribuição

- **Pixel + API de Conversões** com deduplicação (`event_id`, `external_id`, `fbp`). A API de qualidade do conjunto de dados mostra: qualidade de correspondência (EMQ, 0 a 10), cobertura de eventos (meta: **75%** dos eventos do Pixel também pela API), atualidade, deduplicação e conversões adicionais relatadas (desde 28/05/2025). [OFICIAL] documentação da Dataset Quality API
- **Gateway da API de Conversões:** produto da Meta hospedado na nuvem do anunciante, sem código próprio. [OFICIAL]
- **Aggregated Event Measurement:** acabou a priorização de 8 eventos, a verificação de domínio para configurar eventos e os conjuntos de valor. [SECUNDÁRIA] Jon Loomer
- **Janelas de atribuição** (site): clique 7 dias (ou 1), "engage-through" 1 dia, visualização 1 dia; modelo padrão ou **incremental**. Clique de 28 dias só para comparar em relatório. Desde 12/01/2026 as janelas de visualização de 7 e 28 dias saíram da API de Insights. [SECUNDÁRIA] Jon Loomer, 10/03/2026; Dataslayer
- **Desde mar/2026:** "clique" é só clique no link (inclui ligar, mensagem, formulário); curtir, comentar, compartilhar, salvar e vídeo assistido viram "engage-through", e o vídeo assistido caiu de 10 para 5 segundos. Comparar períodos antes e depois de mar/2026 exige cuidado. [SECUNDÁRIA] PPC Land
- **Atribuição incremental:** desde 2025, estima a conversão causada pelo anúncio; a Meta citou +46% e depois +24% de conversões incrementais. Vale para Vendas e Cadastros com meta de conversões ou valor; não para Tráfego, Reconhecimento, formulário, Messenger ou ligação. [SECUNDÁRIA]
- **Mensagens:** eventos que acontecem na conversa (compra, lead qualificado, pedido) voltam pela **API de Conversões para mensagens comerciais** (`action_source = business_messaging`, `messaging_channel = whatsapp`, `ctwa_clid` vindo do objeto `referral` do webhook). É o que permite otimizar anúncio de WhatsApp e Messenger por compra (não Direct). [OFICIAL] developers.facebook.com/docs/marketing-api/conversions-api/business-messaging
- **Testes:** A/B do Gerenciador (vencedor marcado a partir de ~65% de confiança [NÃO CONFIRMADO]); **teste de criativo nativo** (2 a 5 anúncios, até ~20% da verba, 7 dias por padrão, só com Maior volume; desde set–out/2025) [SECUNDÁRIA]; **Conversion Lift** com grupo de controle de 10 a 20%, em geral com o representante da Meta [PRAT]; **GeoLift** (código aberto): histórico de 4 a 5× a duração do teste, ≥ 25 períodos e ≥ 20 regiões, ≥ 15 dias com dado diário ou 4 a 6 semanas com dado semanal, análise de poder antes [OFICIAL] GitHub facebookincubator/GeoLift; **Robyn** (modelo de mix de mídia aberto) [OFICIAL, versão atual não conferida]. Com poucas conversões, lift e geo quase nunca têm poder estatístico: prefira liga e desliga por período ou região e uma métrica de negócio (faturamento total, conversas, vendas no caixa). [PRAT]
- **Incrementalidade na prática:** em 640 testes (Haus, ago/2025), a receita incremental média foi 1,15× a atribuída pela Meta (clique 7 dias), com variação grande; Advantage+ teve ROAS incremental 12% menor que campanhas manuais. Amostra de marcas grandes (≈ US$ 14 mi/ano). [INDEP] haus.io/blog/is-meta-incremental
- **Saúde e bem-estar (desde o começo de 2025):** contas classificadas como saúde, em três níveis: não mandam à Meta parâmetros personalizados nem partes da URL; perdem a otimização por eventos de meio e fim do funil (carrinho, compra, agendamento), ficando visualização da página, ver conteúdo e eventos personalizados com nome neutro; em algumas regiões, nenhum evento. Em 2026 a Meta passou a desativar públicos e conversões personalizadas com nomes que indicam condição ("consulta agendada"). Atinge suplementos, telemedicina, apps de condicionamento físico e coaches de bem-estar. [SECUNDÁRIA] Search Engine Land, 11/03/2025; ADM, 27/08/2026 · lista de países [NÃO CONFIRMADO]

## B5. Posicionamentos, formatos e especificações

- **Threads:** anúncios para todos os anunciantes desde 23/04/2025 e para todos os usuários desde a semana de 26/01/2026; ligado por padrão em campanhas novas; imagem, vídeo, carrossel (out/2025), catálogo (out/2025), 4:5. [SECUNDÁRIA] PPC Land
- **Status do WhatsApp (aba Atualizações):** anunciado em 16/06/2025, junto com Canais promovidos e assinatura de canal; liberação mundial relatada em 27/02/2026; Brasil sem data oficial própria. Especificação: imagem ou vídeo **9:16**, sem carrossel, coleção, Advantage+ creative, teste A/B nem alcance e frequência; vai sempre junto com Stories do Instagram; fora da UE e do Reino Unido; **categorias especiais e os ramos farmacêutico e de saúde não entram**. Público só por cidade ou país, idioma, canais seguidos e interação com atualizações (mais Facebook e Instagram se a conta estiver na Central de Contas); nunca mensagens, grupos ou número. [OFICIAL] documentação "ads in WhatsApp Status" e blog do WhatsApp, 16/06/2025
- **Proporções:** 1:1 (1080×1080) e 4:5 (1080×1350) no feed; 9:16 (1080×1920) em Stories, Reels e Status; 16:9 horizontal. [SECUNDÁRIA]
- **Zona segura 9:16** (Stories e Reels do Instagram, Reels do Facebook): deixe livres **14% em cima, 35% embaixo e 6% de cada lado** (em 1080×1920: 269 px, 672 px e 65 px). Stories do Facebook: 13,7% em cima e 13% embaixo. [SECUNDÁRIA] citando a Central de Ajuda
- **Texto:** principal até ~125 caracteres antes do "Ver mais"; título ~40 (o Feed do Facebook corta em ~27); descrição 25 a 30. **Vídeo:** feed 15 a 60 s; Stories e Reels idealmente menos de 15 s; anúncio em Reels até 90 s; arquivo até 4 GB. [SECUNDÁRIA] Vizup, 16/04/2026
- **Som:** a Meta diz que mais de 80% dos Reels tocam com som; legenda continua útil no Feed e para acessibilidade. [SECUNDÁRIA] estudo Meta + Toluna
- **Reels trending ads** (ao lado dos Reels mais populares): só com representante de vendas da Meta (set/2025). [SECUNDÁRIA]
- **Anúncios de parceria** (com criador): central de parcerias ampliada em dez/2025; a Meta cita CPA 19% menor e CTR 13% maior em média; num white paper de 07/10/2026, com ≥ 30% de anúncios de parceria somados às campanhas, custo por compra incremental 45% menor (20 estudos de lift na Europa, Oriente Médio e África, confiança de 92%, amostras pequenas). [SECUNDÁRIA] eMarketer; PPC Land
- **Marketplace, Audience Network, Messenger, Explorar:** seguem no conjunto de posicionamentos automáticos; nada novo com fonte em 2025–2026. [NÃO CONFIRMADO]

## B6. WhatsApp

- **Anúncio de clique para WhatsApp:** otimização por **conversas** (padrão), por **compras** (Vendas, destino WhatsApp) ou por **leads** (Cadastros, destino WhatsApp). Pelos testes da Meta, compra ~10% mais barata e lead ~24% mais barato do que otimizando por conversa (2024). Só aparece se a conta cumprir critérios. Precisa do `ctwa_clid` e da API de Conversões para mensagens (B4). [OFICIAL] whatsappbusiness.com, página de otimizações, mod. 30/04/2026
- **Destino automático:** anúncio de mensagem pode mandar a pessoa para WhatsApp, Direct ou Messenger conforme a preferência dela (Conversations 2025). [SECUNDÁRIA]
- **Janela grátis vinda de anúncio:** a página oficial diz **72 horas** grátis (inclusive modelos) quando a empresa responde em até 24 h. Parceiros relatam que desde 28/09/2026 a janela de anúncio passou a até **7 dias**; outro parceiro diz que continua 72 h. Confira no Gerenciador ou no parceiro antes de contar com 7 dias. [OFICIAL] 72 h · [NÃO CONFIRMADO] 7 dias
- **Preço da plataforma (API):** desde **01/07/2025** cobra-se por **modelo entregue**, por categoria (marketing, utilidade, autenticação); preço só muda no 1º dia do trimestre; utilidade e autenticação têm desconto por volume, marketing não. Pela página oficial, mensagem livre dentro da janela de atendimento de 24 h e utilidade dentro da janela são grátis. Parceiros relatam que **desde 01/10/2026** a mensagem de serviço passou a custar o preço de utilidade, com **1.000 grátis por número por mês**. [OFICIAL] modelo por mensagem · [NÃO CONFIRMADO] mudança de 01/10/2026
- **Preços Brasil por mensagem** (referência, confira o seletor oficial em whatsappbusiness.com/products/platform-pricing): marketing ≈ US$ 0,0625 (≈ R$ 0,32 a 0,34); utilidade ≈ US$ 0,0068 (≈ R$ 0,035 a 0,037); autenticação ≈ igual à utilidade. Outras fontes trazem valores diferentes. [NÃO CONFIRMADO] tabela oficial não abriu
- **Cobrança em reais:** desde 01/07/2026 contas brasileiras podem ser faturadas em BRL pela Facebook Brasil; migração obrigatória até 30/06/2027. [OFICIAL]
- **Limites:** por portfólio (desde 07/10/2025): 250 → 2.000 → 10.000 → 100.000 → ilimitado destinatários únicos por 24 h; sobe usando ≥ metade do limite em 7 dias com qualidade boa. [OFICIAL] **Limite por pessoa para marketing:** dinâmico, conforme o quanto a pessoa lê; erro 131049; espere 24 h antes de reenviar. [OFICIAL]
- **API de mensagens de marketing** (antiga "MM Lite", endpoint `/marketing_messages`): otimiza a entrega para quem tende a ler, com mesma cobrança. [OFICIAL]
- **Consentimento:** a pessoa precisa aceitar receber mensagens **daquela empresa, nomeada**; recomenda-se consentimento por categoria e saída fácil; bloqueios e denúncias derrubam a qualidade. No Brasil, somar a LGPD (B8). [OFICIAL]
- **App WhatsApp Business x plataforma:** app grátis para um celular e aparelhos ligados, catálogo, etiquetas, respostas rápidas e anúncio direto do app; plataforma para vários atendentes, robôs, modelos, webhooks, API de Conversões, pagamentos e chamadas. On-Premises encerrado em 23/10/2025. [OFICIAL]
- **Pagamento na conversa (Brasil):** pela API, modelos com botão de **Pix (código dinâmico), boleto e link de pagamento**, em liberação gradual; no app, cartão pela conversa desde 2023 com parceiros. [OFICIAL]/[SECUNDÁRIA]
- **IA da Meta para empresas:** Meta Business Agent (03/06/2026) responde no tom da marca, recomenda do catálogo, agenda, qualifica e passa para humano; grátis para começar, depois planos pagos. [OFICIAL] blog do WhatsApp Business. **Robôs de terceiros:** no Brasil continuam permitidos por ordem do CADE (jan/2026), com cobrança por mensagem para provedores de IA. [OFICIAL] changelog 12/05/2026; Exame, 15/01/2026
- **Chamadas pela API:** a empresa pode ligar no Brasil com permissão da pessoa; exige limite ≥ 2.000. [OFICIAL]

## B7. Brasil: custo, tributo, pagamento e referências de preço

- **Tributos sobre anúncios:** desde **01/01/2026** a Meta repassa **PIS/Cofins 9,25% + ISS 2,9% ≈ +12,15%** sobre o valor mostrado no Gerenciador (R$ 1.000 de mídia ≈ R$ 1.138,30 pagos). O Gerenciador mostra o gasto **sem** imposto. CBS e IBS aparecem na nota em 2026 só como teste. Pós-pago: imposto somado; pré-pago: sai do saldo. Nota emitida por Facebook Serviços Online do Brasil Ltda., CNPJ 13.347.016/0001-17; parte pode virar crédito de PIS/Cofins conforme o regime da empresa (pergunte ao contador). [OFICIAL] comunicado da Meta, set/2025
- **Pagamento:** Pix, boleto e Mercado Pago (pré-pago) e cartão (pós-pago), em reais. [OFICIAL] mesmo comunicado
- **Não existe benchmark oficial para o Brasil.** Referências de terceiros, todas com baixa confiança:
  - CPM mediano Brasil ≈ **US$ 3,46** (média jul/2025–jul/2026; mínimo US$ 1,77 em ago/2025, máximo US$ 7,45 em jun/2026), muito volátil; CPC mediano ≈ US$ 0,20. Global ≈ US$ 20,6. [INDEP, baixa confiança] Superads (base própria, > US$ 3 bi de gasto)
  - Agência brasileira (projeção sem metodologia, 05/2026): CPM varejo R$ 22, infoproduto R$ 38, SaaS R$ 45, serviço local R$ 18, delivery R$ 14; custo por conversa no WhatsApp: delivery R$ 1,50–5, e-commerce R$ 3–8, infoproduto R$ 5–15, clínicas e estética R$ 8–25, imóveis R$ 20–60+. [NÃO CONFIRMADO] Trafius
- **Regra:** para conta com histórico, a série da própria conta vence qualquer referência. Para conta nova, use faixas largas e diga a fonte.

## B8. Políticas da Meta e leis brasileiras

**Meta**

- **Saúde e aparência:** nada que gere autoimagem negativa; **antes e depois de emagrecimento é reprovado**; exemplos reprovados: zoom em abdômen, pessoa na balança, rugas; aprovados: atividade física e comida saudável. [OFICIAL] transparency.meta.com, política de saúde e aparência pessoal, lida em 19/10/2026. Uma reescrita relatada em 22–23/07/2026 teria afrouxado o antes e depois; a página oficial ainda diz o contrário. [NÃO CONFIRMADO]
- **Atributos pessoais:** não afirmar nem insinuar condição de saúde, peso, religião, orientação, situação financeira etc. de quem vê ("Você está acima do peso?", "Vença sua ansiedade"). [SECUNDÁRIA]
- **Idade:** dieta, perda ou ganho de peso e suplementos: público 18+. [SECUNDÁRIA]
- **Golpes e governo:** acordo Meta–AGU de 13/04/2026 contra golpes com programas federais; a própria Meta admite que a detecção pode pegar anúncio legítimo que pareça do governo ou do SUS. [OFICIAL] about.fb.com/br, 16/10/2026
- **Bloqueio de conta, causas comuns:** pagamento recusado, conta nova gastando muito de repente, login estranho, reprovações repetidas, página ligada a conta banida, promessa de resultado em saúde ou finanças. **Recurso:** Qualidade da Conta → pedir revisão; verificação de identidade ou da empresa ajuda; Meta Verified para empresas dá suporte direto (pago). [NÃO CONFIRMADO] processo detalhado

**Brasil**

- **LGPD (Lei 13.709/2018):** subir lista de clientes é tratamento e compartilhamento de dado pessoal; base legal costuma ser consentimento ou legítimo interesse (com teste de balanceamento e transparência). **Dado de saúde é sensível (art. 11): para marketing, só consentimento específico e destacado.** Guarde prova do consentimento do WhatsApp. [Leitura jurídica, não parecer]
- **CDC:** publicidade identificável como tal (art. 36); proibida a enganosa e a abusiva, inclusive a que explora medo ou a inexperiência da criança (art. 37).
- **CONAR:** nova edição do **Guia de Publicidade por Influenciadores Digitais** em vigor desde **13/05/2026**: identificação do conteúdo pago, proteção a crianças e adolescentes, conteúdo de usuário, produtos restritos e uso de IA. [SECUNDÁRIA] Meio & Mensagem
- **ECA Digital (Lei 15.211/2025):** em vigor desde 17/03/2026 (Decreto 12.880/2026); **proibido perfilar menores para publicidade**; autodeclaração de idade não basta; ANPD fiscaliza, com sanções a partir de nov/2026 e multa de até 10% do faturamento no Brasil. [SECUNDÁRIA] Mayer Brown, 23/04/2026
- **Eleições 2026:** a Meta **não** proibiu anúncios políticos no Brasil (o Google proíbe); exige autorização e "Pago por"; em 15/10/2026 o TSE mandou a Meta bloquear propaganda eleitoral que não venha de candidato, partido, federação ou coligação; há pausa legal perto do dia da votação e restrição a conteúdo de IA nas 72 h antes. Tema de saúde pública pode ser classificado como "tema social": cuidado com anúncios de saúde em período eleitoral. [OFICIAL] about.fb.com/br, 16/10/2026
- **Conselhos de saúde:**
  - **CFN (nutricionista):** novo Código de Ética e Conduta (28/04/2026) mantém proibido divulgar resultado de paciente (antes e depois, composição corporal, exames, inclusive por IA), proíbe IA que simule pessoas reais ou resultados e promessa de resultado. [SECUNDÁRIA] O Liberal · número da resolução [NÃO CONFIRMADO]
  - **CFM (médico):** Resolução 2.336/2023 permite antes e depois com regras (indicação, resultados bons e ruins, complicações) e divulgar preço da consulta. [SECUNDÁRIA]
  - **CONFEF/CREF (educação física) e CFP (psicologia):** códigos de ética vedam promessa de resultado e propaganda enganosa; regras específicas de 2025–2026 não conferidas. [NÃO CONFIRMADO] — consulte o profissional responsável.
  - **Anvisa:** medicamento de tarja sem publicidade ao público (RDC 96/2008); suplemento alimentar só com alegações aprovadas, sem cura ou tratamento (RDC 243/2018). [NÃO CONFIRMADO nesta pesquisa]
- **Apostas:** Lei 14.790/2023; Portaria SPA/MF 1.964/2026 (alertas obrigatórios desde 17/07/2026, ocupando ≥ 10% da peça); Portaria Interministerial 73/2026 (influenciador e plataforma conferem se a bet é autorizada; proibido mirar menores e prometer dinheiro fácil). [SECUNDÁRIA] Cescon Barrieu
- **Bebida alcoólica:** Lei 9.294/1996 e anexo do CONAR; público 18+. [NÃO CONFIRMADO nesta pesquisa]

## B9. Criativo: evidências e métricas

- **Meta + Toluna (100 anúncios de Reels, 4 países europeus, pesquisa de 2024, publicada em 2025–2026):** chance de ficar entre os 20% melhores — gancho nos primeiros 1–2 s 1,5×; marca e mensagem nos primeiros 5 s 1,7×; CTA claro, falado ou visual, 1,9×; produto mostrado mais de uma vez 2,7×; **produto com contexto (benefício, diferencial) 5,3×**; pessoas em situações comuns 1,5×. Os autores chamam de pontos de partida. [SECUNDÁRIA] PPC Land, 18/05/2026
- **Meta + AppsFlyer + Dentsu (1,1 milhão de variações, apps):** vídeo 9:16 com gancho emocional cedo, pessoa na tela e texto sobreposto: CPA 16% menor e conversão 29% maior; criativos diversos: até 32% melhor CPA. [SECUNDÁRIA] Social Media Today, 04/06/2025
- **Peso do criativo:** Nielsen (≈ 500 campanhas de bens de consumo, 2016–2017): criativo explica 49% do aumento de vendas, mídia 36%, marca 15%. Estudo antigo e de outro setor. [INDEP]
- **Taxa de acerto:** Motion (578 mil criativos, US$ 1,29 bi, set/2025–jan/2026): só **5 a 8%** dos criativos viram vencedores e ficam com ~55% do gasto; metade nunca recebe verba relevante. Taxa de acerto baixa é estatística, não falta de qualidade: o teste precisa de volume de conceitos. [INDEP]
- **Ganchos com mais vencedores** (Motion, ~550 mil anúncios, Black Friday a Natal de 2025): novidade 11,4%, promoção 11,4%, preço âncora 10,9%, urgência 9,7%; "afirmação ousada" 7,2%; formatos: unboxing 9,8%, oferta primeiro 8,7%, demonstração 8,1%, depoimento 6,6%. Época puxa para oferta. [INDEP/PRAT]
- **Métricas de criativo** (definições de praticante; a Meta não define "hook rate"): **taxa de gancho** = reproduções de 3 s ÷ impressões (abaixo de 25% fraco, 25–35% bom, acima de 35% forte); **retenção** = reproduções de 15 s ÷ reproduções de 3 s (40–50% médio). [PRAT] Motion
- **Fadiga:** frequência acima de ~2,5 em público frio; CTR caindo 20–30% em 7 dias em dois ou mais indicadores pede renovação; CPM subindo 50–100% com CTR parado. Fadiga (repetição, resolve com rodízio) é diferente de semelhança (agrupamento, só resolve com conceito novo). [PRAT] Triple Whale; Motion
- **Copy:** AIDA, PAS, BAB, 4U e gancho-corpo-CTA são heurísticas; não há estudo controlado recente comparando-as em anúncios da Meta. Níveis de consciência de Schwartz (1966) são teoria clássica. [PRAT]
- **Texto na imagem:** a regra dos 20% caiu em 2020 e não reduz entrega; a Meta ainda diz que menos texto costuma render mais, mas anúncio só de texto também ganha verba. Decide o teste. [SECUNDÁRIA]
- **Marca e ativação (Binet e Field):** a média de bens de consumo é 60% marca / 40% ativação; o ótimo varia (até 80% marca; ativação nunca acima de 56%). Dados de marcas grandes (IPA); não há número para pequena empresa. [INDEP] System1, 2018; WARC, 2019

## B10. Previsão: fórmulas e referências

- **Funil reverso:** verba = vendas × CPM ÷ (1.000 × CTR × conversão do clique × fechamento). Some o imposto de ~12,15% (B7) ao custo de caixa.
- **ROAS de equilíbrio** = 1 ÷ margem de contribuição (50% → 2,0; 40% → 2,5). **MER** = receita total ÷ gasto total de marketing; o de equilíbrio também é 1 ÷ margem. ROAS da plataforma usa receita atribuída e não é comparável direto ao MER. [PRAT] Eightx, 11/07/2026
- **LTV ÷ CAC ≥ 3** é regra de mercado, não lei. [PRAT]
- **Cenários:** varie CPM (±30%), CTR (±30%), conversão (±50%) e fechamento; o pessimista junta os piores. [PRAT]
- **Benchmarks globais (EUA ou mundo, em US$):**

| Fonte | Amostra | Números |
| :---- | :---- | :---- |
| WordStream/LocaliQ 2025 (atualizado 14/09/2026) | 1.280 campanhas nos EUA, abr/2024–jun/2025 | Tráfego: CTR 1,71%, CPC US$ 0,70. Leads: CTR 2,59%, CPC US$ 1,92, conversão 7,72%, custo por lead US$ 27,66. Saúde e Fitness (leads): CTR 1,72%, CPC US$ 2,64, conversão 5,63%, custo por lead US$ 52,98 |
| Triple Whale | > 40 mil marcas de e-commerce, ago/2025–jul/2026 | CPM US$ 15,06, CTR 2,39%, ROAS 1,88, CPA US$ 38,99. Saúde e Bem-estar: CPM US$ 21,80, CTR 3,02%, ROAS 1,44, conversão 1,50% |

- **Sazonalidade:** Black Friday 2025 (EUA, Lebesgue): CPM +84% no dia e +59% na semana contra setembro, mas conversão +48% e custo por compra −20% na semana. [INDEP] Brasil: sem estudo confiável; a série da Superads mostra pico de CPM em maio–junho de 2026 (Dia das Mães e Copa do Mundo) e nenhum pico claro em novembro. [baixa confiança] Para planejar, prever CPM de +30 a +80% na semana da Black Friday e antecipar teste de criativo para outubro.
- **Número de marketing da Meta:** "US$ 4,13 de receita por dólar em média" (jun/2026) é número de divulgação, sem método; nunca use como previsão. [SECUNDÁRIA]

## B11. Fontes principais (abertas ou citadas em 19/10/2026)

- Meta para desenvolvedores: campanhas Advantage+ (developers.facebook.com/docs/marketing-api/advantage-campaigns) · remoção de exclusões (blog, 21/01/2025) · fim de ASC/AAC (blog, 08/10/2025) · melhorias do Advantage+ creative (blog, 17/01/2025) · categoria especial · compartilhamento de orçamento · Dataset Quality API · API de Conversões para mensagens comerciais · anúncios no Status do WhatsApp · preços, limites, consentimento, mensagens de marketing, pagamentos no Brasil e chamadas do WhatsApp (developers.facebook.com/documentation/business-messaging/whatsapp/...)
- Engenharia da Meta: Andromeda (02/12/2024) · GEM (10/11/2025)
- Transparência da Meta: política de saúde e aparência pessoal
- WhatsApp: blog de 16/06/2025 (Status, canais) · Meta Business Agent (03/06/2026) · otimizações de funil (30/04/2026)
- Meta Brasil: comunicado de tributos (set/2025) · eleições (about.fb.com/br, 16/10/2026)
- GitHub da Meta: GeoLift (boas práticas) · Robyn
- Imprensa e especialistas: Jon Loomer · PPC Land · Social Media Today · eMarketer · Search Engine Land · MediaPost · Meio & Mensagem · Exame · Mayer Brown · Cescon Barrieu
- Estudos: Motion (Creative Benchmarks 2026) · Haus (640 testes) · WordStream/LocaliQ 2025 · Triple Whale · Lebesgue (Black Friday 2025) · Nielsen (2017) · System1/WARC (Binet e Field) · Superads (Brasil)

As notas completas da pesquisa, com todos os links, estão em `HERMES/pesquisa_2026-10-19/` (A parametrização, B WhatsApp e Brasil, C criativo e previsão). Na próxima conferência, abra de novo as páginas oficiais antes de mudar qualquer número.
