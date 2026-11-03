# TALES · Pesquisa B: regras, reputação, anúncio, promoções e novidades do Mercado Livre Brasil

Pesquisa feita em 03/11/2026 para o DÉDALO (criação do agente TALES). Só fatos, sem prompt.
Tarifas, frete, Full, repasse e Ads ficam com o outro pesquisador; aqui só aparecem quando mudam
reputação ou anúncio.

## Como ler este relatório

- Forma de cada fato: o fato · Fonte (nome e URL) · data de publicação da fonte · lida em 03/11/2026 ·
  força · reconferir até.
- Força:
  - `[OFICIAL]`: documentação para desenvolvedores do Mercado Livre ou comunicado da MercadoLibre, Inc.
    aberto e lido.
  - `[OFICIAL-TRECHO]`: página oficial vista só na busca, sem abrir. A ferramenta de busca desta sessão
    mostrou só o TÍTULO e o endereço das páginas (sem o trecho do texto). Então o "trecho" é o título.
  - `[SECUNDÁRIA]`: blog, consultoria, integrador ou imprensa, aberto e lido (diz quem é e a data).
  - `busca (trecho)`: visto só no título de um resultado de busca, sem abrir.
- "Reconferir até": regra de plataforma 01/02/2027 · campanha: a data dela · mercado: 03/05/2027 ·
  tendência: entre 03/12/2026 e 02/01/2027.
- O que deu certo e o que não deu na leitura:
  - As páginas da documentação para desenvolvedores em português (`developers.mercadolivre.com.br/...`
    e `/pt-br/...`, e `developers.mercadolibre.com.ar/...` em espanhol) **não abriram** (erro do site).
    Abriram as versões em inglês (`/en_us/...`) e as páginas `/devsite/...`. O conteúdo é o mesmo
    sistema (a API é única para os países), mas muitas versões em inglês têm data antiga (2022 a 2024).
    Onde a página em inglês é velha, isso vai escrito ao lado do fato.
  - As páginas de ajuda (`www.mercadolivre.com.br/ajuda`) e da Central de Vendedores
    (`vendedores.mercadolivre.com.br`) não foram tentadas, por regra. Estão na lista "Não abertas".
  - Nenhuma página lida trouxe ordens dirigidas a mim. Uma página de consultoria (Cargoos, produtos
    proibidos) tinha o telefone de suporte dela: é propaganda da própria empresa, não regra do ML, e
    ficou de fora.
- Uso: 35 leituras de página (WebFetch) e 25 buscas (WebSearch), o teto.

---

## 1. Reputação

### 1.1 Termômetro: cores e o que significam

- O termômetro tem 5 cores (vermelho, laranja, amarelo, verde-claro, verde). Sem vendas suficientes,
  fica cinza (sem reputação). A cor é a da **pior** das três métricas.
  · Fonte: Hunter Hub, "Reputação Mercado Livre: cores, limites e frete",
  https://hunterhub.com.br/blog/reputacao-mercado-livre/ · publ. 14/10/2026, atualizado 29/10/2026 ·
  lida em 03/11/2026 · `[SECUNDÁRIA]` (diz ter conferido a Central de Ajuda, a Central de Vendedores e a
  documentação para desenvolvedores) · reconferir até 01/02/2027
- Na API, o nível vem em `level_id` ("nível de reputação na numeração e cor do termômetro", exemplo
  `5_green`). Durante uma proteção, `real_level` mostra a cor real (exemplo `red`) e
  `protection_end_date` a data em que a proteção acaba. `power_seller_status` diz se é MercadoLíder e a
  medalha (a página escreve "Silver, Gold ou Platinum").
  · Fonte: Mercado Livre Developers, "Sellers reputation",
  https://developers.mercadolivre.com.br/en_us/sellers-reputation · sem data na página · lida em
  03/11/2026 · `[OFICIAL]` · reconferir até 01/02/2027
- Cinza = menos de 10 vendas concluídas nos últimos 365 dias. Verde-claro = conta num programa de
  proteção (Decola ou Reputação Protegida), que aparece ao comprador como boa reputação.
  · Fonte: Milewa, "Termômetro do Mercado Livre: o que cada cor significa e os limites para não cair de
  cor", https://milewa.com.br/blog/termometro-mercado-livre-cores · publ. e atualizado 22/10/2026 ·
  lida em 03/11/2026 · `[SECUNDÁRIA]` · reconferir até 01/02/2027

### 1.2 Métricas e limites (Brasil, MLB)

Tabela oficial para o Brasil (porcentagem das vendas do período):

| Métrica | MercadoLíder | Verde | Amarelo | Laranja | Vermelho |
|---|---|---|---|---|---|
| Reclamações | 1% | 2% | 4,5% | 8% | acima de 8% |
| Cancelamentos pelo vendedor | 0,5% | 1,5% | 3,5% | 4% | acima de 4% |
| Atraso no despacho (delayed handling time) | 6% | 10% | 18% | 22% | acima de 22% |

· Fonte: Mercado Livre Developers, "Sellers reputation",
https://developers.mercadolivre.com.br/en_us/sellers-reputation · sem data na página · lida em
03/11/2026 · `[OFICIAL]` · reconferir até 01/02/2027.
Os mesmos números aparecem no Hunter Hub (29/10/2026) e na Milewa (22/10/2026), `[SECUNDÁRIA]`.

- Como cada métrica é calculada (mesma fonte oficial):
  - Reclamações = vendas com reclamação ÷ total de vendas. **Só pesa a partir de 3 vendas com
    reclamação.**
  - Cancelamentos = cancelamentos pelo vendedor ÷ total de vendas (a página diz "cancelamentos do
    vendedor sem reclamação").
  - Atraso no despacho = vendas despachadas com atraso ÷ vendas despachadas pelo Mercado Envios (me2).
    Conta do "pronto para enviar" (`ready_to_ship`) até "enviado" (`shipped`); no Cross Docking, de
    `in_hub` até `shipped`. **Só vale para quem usa Mercado Envios e tem 10 ou mais vendas
    despachadas.** Várias vendas no mesmo pacote contam um atraso só.
  · `[OFICIAL]` (URL acima) · lida em 03/11/2026 · reconferir até 01/02/2027
- Mediações: para MercadoLíder, reclamações mediadas abaixo de 0,5%. Nas demais cores a mediação **não
  é critério de cor** (o Hunter Hub diz "não é critério de cor"; a Milewa diz que a mediação aberta nunca
  sai da conta, isto é, a reclamação mediada continua contando como reclamação).
  · Fontes: Hunter Hub (29/10/2026) e Milewa (22/10/2026), URLs acima · lidas em 03/11/2026 ·
  `[SECUNDÁRIA]` · reconferir até 01/02/2027
- Limites na janela de 365 dias (quem não tem volume para a janela de 60 dias):

| Métrica (365 dias) | Verde | Amarelo | Laranja | Vermelho |
|---|---|---|---|---|
| Reclamações | até 2% | 2% a 4,5% | 4,5% a 8% | acima de 8% |
| Cancelamentos pelo vendedor | até 2,5% | 2,5% a 5,5% | 5,5% a 6,5% | acima de 6,5% |
| Envios atrasados | até 13% | 13% a 23,5% | 23,5% a 28,5% | acima de 28,5% |

  · Fonte: Milewa (22/10/2026), URL acima · lida em 03/11/2026 · `[SECUNDÁRIA]` · reconferir até
  01/02/2027. O Hunter Hub (29/10/2026) confirma só a coluna verde (13%, 2,5%, 2%).
  A página oficial em inglês **não traz** limites diferentes para 365 dias. Não achei fonte oficial
  aberta para esta tabela.
- A Milewa diz que a tabela de limites está "em vigor desde 10/09/2026". Não achei fonte oficial para
  essa data nem notícia de mudança de limites em setembro de 2026. Tratar como não confirmado.

### 1.3 Período avaliado (60 ou 365 dias): as fontes discordam

- Oficial (página em inglês, sem data): no Brasil, a janela é de **60 dias se a conta tiver 60 ou mais
  vendas nos últimos 60 dias**; abaixo disso, 365 dias. A mesma regra vale para o atraso no despacho.
  · Fonte: Mercado Livre Developers, "Sellers reputation",
  https://developers.mercadolivre.com.br/en_us/sellers-reputation · sem data · lida em 03/11/2026 ·
  `[OFICIAL]` · reconferir até 01/02/2027
- Secundárias (outubro de 2026): a janela de 60 dias vale para quem tem **101 ou mais vendas
  concluídas em 60 dias**; abaixo disso, 365 dias. A reputação só existe a partir de 10 vendas
  concluídas em 365 dias. O cálculo é refeito todo dia.
  · Fontes: Hunter Hub (publ. 14/10/2026, atual. 29/10/2026; diz citar a documentação para
  desenvolvedores atualizada em 11/08/2025) e Milewa (22/10/2026), URLs acima · lidas em 03/11/2026 ·
  `[SECUNDÁRIA]` · reconferir até 01/02/2027
- Leitura dos dois lados: a página oficial em inglês não tem data e pode estar velha; o Hunter Hub diz
  que a versão de 11/08/2025 da documentação traz 101. **O Matheus deve abrir a página em português
  (lista "Não abertas", item 2) para fechar se é 60 ou 101 vendas.**

### 1.4 O que acontece em cada cor

- Vermelho e laranja: sem promoções, sem Flex, sem Mercado Ads; frete sem desconto. Amarelo:
  promoções, Flex e Mercado Ads liberados; frete sem desconto. Verde: tudo liberado e frete com
  desconto.
  · Fonte: Milewa (22/10/2026), URL acima · lida em 03/11/2026 · `[SECUNDÁRIA]` · reconferir até
  01/02/2027
- Frete: desconto de até 50% no verde, **até 40% no amarelo**, nenhum no laranja e no vermelho; a tabela
  verde vale também para MercadoLíder e para quem ainda não tem reputação. Exposição: o verde tem mais
  visibilidade e o MercadoLíder ganha prioridade.
  · Fonte: Hunter Hub (29/10/2026), URL acima · lida em 03/11/2026 · `[SECUNDÁRIA]` · reconferir até
  01/02/2027
  · **Discordância**: no amarelo, a Milewa diz "frete sem desconto" e o Hunter Hub diz "até 40%". Os
  valores do frete são do outro pesquisador (grupo A); conferir com ele.
- Desconto individual (`PRICE_DISCOUNT`, o "desconto tradicional" pela API) exige **reputação verde** e
  pelo menos 1 venda.
  · Fonte: Mercado Libre Developers, "Price discount",
  https://developers.mercadolibre.com.mx/en_us/price-discountt · atualizada 10/07/2024 · lida em
  03/11/2026 · `[OFICIAL]` · reconferir até 01/02/2027
- Campanha do vendedor para afiliados exige reputação amarela ou melhor e nenhuma fatura vencida com o
  ML. · Fonte: Hunter Hub, "Programa de Afiliados Mercado Livre 2026",
  https://hunterhub.com.br/blog/programa-de-afiliados-mercado-livre-como-funciona-comissao-afiliados-ml/
  · publ. 07/04/2026, atual. 28/10/2026 · lida em 03/11/2026 · `[SECUNDÁRIA]` · reconferir até
  01/02/2027
- Na competição de catálogo, reputação baixa tira a publicação da disputa
  (`reputation_below_threshold`, `winner_has_better_reputation`): ver item 3.
- Liberação do dinheiro por cor: **não achei** (nenhuma fonte lida trata disso; é assunto de repasse, do
  grupo A).

### 1.5 MercadoLíder (Líder, Gold, Platinum)

| Medalha | Vendas concretizadas | Faturamento mínimo |
|---|---|---|
| MercadoLíder | 230 | R$ 37.000 |
| MercadoLíder Gold | 575 | R$ 118.400 |
| MercadoLíder Platinum | 1.725 | R$ 296.000 |

- Período: os 3 meses anteriores mais os dias do mês atual. Requisitos iguais nas três medalhas: mais de
  4 meses de cadastro; documento, contato e dados fiscais; termômetro verde; reclamações abaixo de 1%;
  reclamações mediadas abaixo de 0,5%; cancelamentos abaixo de 0,5%; envios com atraso abaixo de 6%.
  Benefícios citados: prioridade nas buscas (maior quanto mais alta a medalha), atendimento
  personalizado pelo chat, capacitação. O selo não muda comissão nem tarifa.
  · Fonte: Hunter Hub, "MercadoLíder Platinum: requisitos 2026 e como manter",
  https://hunterhub.com.br/blog/mercadolider-platinum-como-alcancar-e-manter-o-selo/ · publ.
  29/09/2025, atual. 29/10/2026 (diz ter conferido as páginas oficiais em 08/10/2026) · lida em
  03/11/2026 · `[SECUNDÁRIA]` · reconferir até 01/02/2027
- A Cargoos dá os mesmos números ("cerca de"; Gold "R$ 118 mil") e diz que o Platinum costuma ser
  exigido para virar Loja Oficial. · Fonte: Cargoos, "MercadoLíder: como virar e o que muda no Gold e
  Platinum", https://cargoos.com.br/blog/mercado-lider-mercado-livre · publ. 27/07/2026 · lida em
  03/11/2026 · `[SECUNDÁRIA]` · reconferir até 01/02/2027
- O Hunter Hub avisa que guias antigos (dele e de outros) traziam números errados (120 vendas e
  R$ 120 mil, janelas de 60 ou 90 dias, reclamações abaixo de 3%). Desconfiar de números diferentes da
  tabela acima.
- A página oficial em inglês confirma os limites do MercadoLíder (1%, 0,5%, 6%), mas **não** traz vendas
  nem faturamento. As páginas oficiais com esses valores não abriram (lista "Não abertas").
- Existe nota oficial "Como ser um MercadoLíder" e ajuda "Tudo sobre ser MercadoLíder".
  · https://vendedores.mercadolivre.com.br/nota/como-ser-um-mercadolider e
  https://www.mercadolivre.com.br/ajuda/como-se-tornar-mercadolider_1359 · `[OFICIAL-TRECHO]` (só o
  título) · reconferir até 01/02/2027
- A Tecnoblog publicou "Mercado Livre muda ranqueamento e vai exigir mais vendas de lojistas"
  (https://tecnoblog.net/noticias/mercado-livre-muda-ranqueamento-e-vai-exigir-mais-vendas-de-lojistas/).
  A página não abriu; data e conteúdo: não achei. · `busca (trecho)`

### 1.6 Proteção para vendedor novo e Reputação Protegida

- **Programa Decola**: para quem tem de 0 a 9 vendas concluídas nos últimos 365 dias. Depósito de
  R$ 250; a cor exibida é verde-claro. Dura até 365 dias corridos ou até atingir o máximo de vendas
  afetadas: cada venda afetada consome R$ 50, então 5 vendas afetadas gastam os R$ 250. Só pode ser
  ativado uma vez.
  · Fonte: Hunter Hub (29/10/2026), URL do item 1.1 · lida em 03/11/2026 · `[SECUNDÁRIA]` · reconferir
  até 01/02/2027
- Na competição de catálogo, a API tem o motivo `newbie_program_seller`: "o vendedor atingiu o limite de
  vendas do programa para iniciantes" (deixa de poder ganhar). · Fonte: Mercado Livre Developers,
  "Catalog competition", https://developers.mercadolivre.com.br/en_us/catalog-competition · sem data ·
  lida em 03/11/2026 · `[OFICIAL]` · reconferir até 01/02/2027
- **Reputação Protegida**: mostra reputação verde ao comprador por até 60 dias, com garantia em dinheiro
  de 3% do faturamento dos últimos 60 dias (vermelho ou laranja), 2% (amarelo) ou 1% (verde); mínimo
  R$ 250 e máximo R$ 25.000. Se as vendas com problema passam do limite do programa, a proteção acaba e
  o ML pode ficar com parte ou toda a garantia.
  · Fonte: Milewa (22/10/2026), URL do item 1.1 · lida em 03/11/2026 · `[SECUNDÁRIA]` · reconferir até
  01/02/2027
- Oficial: existe página de "Recuperação de reputação" na documentação
  (https://developers.mercadolivre.com.br/recuperacao-de-reputacao e
  https://developers.mercadolibre.com.ar/en_us/reputation-recovery). Não abertas (teto de leituras).
  · `[OFICIAL-TRECHO]` (só o título)

### 1.7 O que não conta contra a reputação

- Oficial: não contam as vendas com reclamação de usuários inabilitados ou fraudulentos, pagamentos
  recusados e vendas inválidas. Pedidos com mais de uma reclamação ou disputa recebem a marca
  `avoid_reputation`. Algumas medições são ignoradas automaticamente quando certas regras se cumprem
  (campo `excluded`); exceções fora disso passam pelo atendimento.
  · Fonte: Mercado Livre Developers, "Sellers reputation", URL do item 1.1 · sem data · lida em
  03/11/2026 · `[OFICIAL]` · reconferir até 01/02/2027
- Não contam (secundárias): reclamação por arrependimento com produto em perfeito estado, aberta por
  engano, de compra não reconhecida ou usada só como contato; troca de tamanho ou modelo em vestuário,
  calçados, bolsas e autopeças; atraso dos Correios ou do Mercado Envios quando o pacote saiu no prazo;
  notas em estrelas (mexem na conversão, não na cor); reclamação resolvida no prazo (até as 14 h do dia
  útil seguinte se o assistente de pós-venda ajudou, ou 2 dias úteis se não); reembolso parcial nos 2
  primeiros dias.
  · Fontes: Milewa, termômetro (22/10/2026) e "Reclamação no Mercado Livre: passo a passo do vendedor",
  https://milewa.com.br/blog/reclamacao-mercado-livre-vendedor (21/10/2026) · lidas em 03/11/2026 ·
  `[SECUNDÁRIA]` · reconferir até 01/02/2027
- Também não contam: vendas canceladas pelo próprio comprador; atrasos nas categorias de arte e
  artesanato, alianças e kits de brinquedos personalizados; vendas da categoria Imóveis.
  · Fonte: Hunter Hub (29/10/2026) · `[SECUNDÁRIA]` · reconferir até 01/02/2027
- **Nunca saem da conta**: produto com defeito, diferente do anúncio ou incompleto; venda não enviada,
  enviada fora do prazo ou sem estoque; alegação de falsificação; mediação aberta; mensagem sem resposta
  em 24 horas úteis.
  · Fonte: Milewa (21 e 22/10/2026) · `[SECUNDÁRIA]` · reconferir até 01/02/2027
- Problema causado pelo Full: **não achei** fonte que diga, com todas as letras, que não conta. O que a
  fonte oficial diz é que o atraso no despacho mede o tempo entre "pronto para enviar" e "enviado" nas
  vendas despachadas pelo vendedor no Mercado Envios; a conclusão de que o Full fica de fora é inferência
  minha, não fato. Conferir na ajuda oficial de reputação (lista "Não abertas", item 1).

---

## 2. Qualidade da publicação ("experiência de compra")

- Oficial (página antiga, de 2022): a qualidade é uma nota de 0 a 1 ("health"), igual a objetivos
  cumpridos ÷ objetivos que se aplicam. Níveis no Brasil: **básica (basic) de 0 a 0,69; padrão
  (standard) de 0,7 a 0,98; profissional (professional) de 0,99 a 1**. Objetivos avaliados: `buybox`
  (catálogo), ficha técnica (`technical_specification`), variações, códigos do produto
  (`product_identifiers`), foto, preço, Mercado Envios (`me2`), frete grátis, Flex, pagamento imediato,
  anúncio clássico, premium, tabela de medidas (`size_chart`) e publicar. Título, descrição, vídeo e
  garantia **não** estão na lista. A página diz que mais qualidade melhora "a exposição do item" e a
  "experiência de compra e venda".
  · Fonte: Mercado Libre Developers, "Listings quality",
  https://developers.mercadolibre.com.ar/en_us/listings-quality · atualizada 21/12/2022 · lida em
  03/11/2026 · `[OFICIAL]` (velha) · reconferir até 01/02/2027
- O nome do nível do meio no painel em português ("Satisfatória"?): **não achei**. A API em inglês diz
  "standard".
- Existe uma página oficial mais nova chamada "Experiência de compra"
  (https://developers.mercadolivre.com.br/experiencia-de-compra) e outra "Qualidade das publicações"
  (https://developers.mercadolivre.com.br/qualidade-das-publicacoes). Não abriram (português).
  · `[OFICIAL-TRECHO]` (só o título) · conteúdo: não achei
- Fotos certificadas: anúncios com foto em estado `CERTIFIED` "aparecem nas primeiras posições das
  buscas"; os `NOT_CERTIFIED` recebem o motivo e a lista do que corrigir. Para calçados: fundo branco,
  bege ou cinza-claro, sem textura, produto sem corte e sem encostar na borda.
  · Fonte: Mercado Libre Developers, "Recommendations for photo quality",
  https://developers.mercadolibre.com.ar/devsite/recommendations-for-photo-quality · atualizada
  14/03/2023 · lida em 03/11/2026 · `[OFICIAL]` · reconferir até 01/02/2027
- Secundária vaga: os atributos obrigatórios e as validações da ficha técnica "ficaram mais rígidos"
  (sem data nem número). · Fonte: Go Smarter, "Mercado Livre Mudou as Regras 2026",
  https://gosmarter.com.br/mercado-livre-mudou-regras-como-adaptar/ · publ. 01/03/2026, atual.
  05/09/2026 · lida em 03/11/2026 · `[SECUNDÁRIA]` · reconferir até 02/01/2027 (tendência)
- Vídeo (clip) como critério de qualidade: não achei em fonte oficial; ver item 7 (efeito do clip).

---

## 3. Catálogo e competição

- A competição mostra, por publicação, um de quatro estados: `winning` (em primeiro lugar: leva "todas
  as vendas e a visibilidade no catálogo"), `sharing_first_place` (divide o primeiro lugar),
  `competing` (perdendo para um vencedor) e `listed` (não pode ganhar por não cumprir algum requisito,
  mas continua à venda e aparece na busca).
- `price_to_win`: o preço (na moeda do anúncio) para ficar mais competitivo. Exemplo da página: uma
  publicação que dividia o primeiro lugar a 493.000 tinha `price_to_win` 485.109; a que estava em
  `listed` tinha `price_to_win` nulo.
- Vantagens que contam (`boosts`): envio no mesmo dia, Full (`fulfillment`), parcelas sem juros, frete
  grátis, envio normal e Coleta. Estado de cada uma: `boosted` (tem e ajuda), `not_boosted` (tem e não
  ajuda), `opportunity` (não tem; aplicar "melhoraria as chances de ganhar"), `not_apply`. Forma de
  envio em ordem de força: ME2 > ME1 > envio próprio > não especificado.
- Motivos para não competir (`reason`): vendedor marcado como não confiável; reputação do vendedor
  abaixo do mínimo; reputação do item abaixo do mínimo; vencedor com reputação melhor; prazo de
  fabricação (o vencedor tem estoque imediato); item pausado; item fora do programa de catálogo; envio
  pior que o do vencedor; limite de vendas do programa para iniciantes.
- Exposição (`visit_share`): ganhando, sempre máxima; dividindo o primeiro lugar, média; perdendo
  (`competing`), sempre mínima. Quem perde continua visível e comprável pela busca, com menos
  visibilidade no catálogo.
  · Fonte de todos os fatos acima: Mercado Livre Developers, "Catalog competition",
  https://developers.mercadolivre.com.br/en_us/catalog-competition · sem data · lida em 03/11/2026 ·
  `[OFICIAL]` · reconferir até 01/02/2027
- Campanha de preço competitivo (`PRICE_MATCHING`) "busca os melhores preços em comparação com outros
  sites e marketplaces" e tem o ML pagando parte do desconto (detalhes no item 5).
  · `[OFICIAL]` (item 5)
- Categorias com catálogo obrigatório: **não achei** a lista. Existe na documentação uma página de
  "publicações requeridas no catálogo" (citada pela Go Smarter, 05/09/2026, sem detalhes). A página
  oficial "Concorrência em catálogo" em português
  (https://developers.mercadolivre.com.br/concorrencia-em-catalogo) não abriu.
- Título no catálogo: padronizado pela plataforma (o vendedor não escreve). · Fonte: Go Smarter,
  "Título de Anúncio no Mercado Livre 2026", https://gosmarter.com.br/titulo-anuncio-mercado-livre-2026/
  · atual. 11/09/2026 · lida em 03/11/2026 · `[SECUNDÁRIA]` · reconferir até 01/02/2027

---

## 4. Regras de publicação

### 4.1 Título

- Limite de 60 caracteres; emoji "não pertence ao título" e é desencorajado pelo ML; termos como "frete
  grátis", "promoção", "melhor preço", "imperdível" são desencorajados. Mudar o título não apaga vendas
  nem reputação, mas pode mudar a relevância.
  · Fonte: Go Smarter, "Título de Anúncio no Mercado Livre 2026: a fórmula que ranqueia e converte",
  https://gosmarter.com.br/titulo-anuncio-mercado-livre-2026/ · publ. 14/08/2026, atual. 11/09/2026 ·
  lida em 03/11/2026 · `[SECUNDÁRIA]` (sem link para fonte oficial) · reconferir até 01/02/2027
- Oficial: o limite **depende do domínio (tipo de produto)**: o `family_name` "deve ser menor ou igual ao
  `max_title_length` do domínio". A página oficial não escreve um número fixo (não diz 60).
  · Fonte: Mercado Livre Developers, "User Products",
  https://developers.mercadolivre.com.br/en_us/user-products · atualizada 26/08/2024 · lida em
  03/11/2026 · `[OFICIAL]` · reconferir até 01/02/2027
- Emoji ou símbolo no título: regra oficial **não achei**.

### 4.2 Descrição (pedido do coordenador)

- Só texto puro: "não é possível mudar fonte, tamanho nem marcar negrito". A única formatação é a
  quebra de linha com `\n`. Se a publicação mandar HTML e texto puro, vale o texto puro.
- Caractere inválido devolve "The description must be in plain text" (código
  `item.description.type.invalid`, `cause_id` 398, dentro de "Validation error"). Com `api_version=2` no
  pedido, o erro diz a **posição** do caractere que falhou (exemplo `plain_text[7]`).
- Quem já tem descrição não pode mandar outra por POST (dá erro); tem de editar a existente.
- Limite de caracteres da descrição: a página **não diz**.
- Emoji e símbolos (como ✅ e 📏): a página **não tem regra escrita**. O exemplo de erro da página traz
  um emoji e um trecho parecido com HTML, mas não diz qual dos dois causou o erro.
- A mesma página diz que se pode pôr link de vídeo do YouTube no anúncio e subir até 10 fotos.
  · Fonte de todos: Mercado Livre Developers, "Item description",
  https://developers.mercadolivre.com.br/en_us/item-description-2 · atualizada 21/12/2022 · lida em
  03/11/2026 · `[OFICIAL]` (velha) · reconferir até 01/02/2027
- A página em português "Descrição de produtos"
  (https://developers.mercadolivre.com.br/pt_br/descricao-de-produtos) não abriu.
- Não achei nenhuma fonte (oficial ou secundária) que diga se o emoji é aceito, apagado ou recusado na
  descrição. **Inferência, não fato**: como o emoji está no exemplo de erro oficial, a descrição com
  símbolos por bloco não tem garantia de passar. O jeito seguro de saber é publicar um anúncio de teste
  com um emoji por vez e ler a posição do erro com `api_version=2`; até lá, separar os blocos com
  maiúsculas, hífen e linha em branco (`\n\n`).

### 4.3 Modelo "User Products" e preço por variação (pedido do coordenador)

- O que é: "um conceito novo no Mercado Livre para o vendedor escolher condições de venda diferentes para
  cada variante do mesmo produto". Um User Product (UP) é o produto físico que o vendedor tem, com
  `user_product_id`; um UP pode estar em um ou mais anúncios (exemplo: o mesmo iPhone vermelho num
  anúncio com 3 parcelas e noutro com outro preço).
- **Cada variação vira um UP separado**, e o modelo permite "preço e estoque próprios para cada
  variante". Depois da ativação, não se manda mais a lista `variations`.
- `family_name`: une os anúncios da mesma família, que aparecem como opções (seletores) na mesma página
  do produto. Quem define é o vendedor ou o integrador (só na migração automática, "UPtin", o ML cria).
  Deve ser menor ou igual ao `max_title_length` do domínio. **Só pode ser mudado enquanto o item não tem
  vendas.** Não muda com preço nem com tipo de anúncio.
- Estoque fica no UP e é o mesmo em todas as condições de venda; um UP pode ter estoque diferente por
  loja (com a marca `warehouse_management`).
- Marcas na API: `user_product_listing` (item no modelo UP; também se reconhece por `family_name` não
  nulo), `user_product_seller` (vendedor no modelo), `variations_migration_uptin` (anúncio novo criado na
  migração de um item com várias variações).
- Moda precisa de tabela de medidas por variação.
- Desde quando no Brasil: começou em outubro de 2024 na Argentina e no México; "**em 2025, será ativado
  aos poucos no Brasil**" e nos outros países, por vendedor, até 100%. Data exata no Brasil: a página
  **não diz**.
  · Fonte de todos: Mercado Livre Developers, "User Products",
  https://developers.mercadolivre.com.br/en_us/user-products · atualizada 26/08/2024 · lida em
  03/11/2026 · `[OFICIAL]` · reconferir até 01/02/2027
- Página oficial "Preço por variação" (https://developers.mercadolivre.com.br/preco-variacao e
  https://developers.mercadolibre.com.ar/en_us/price-per-variation): não aberta (teto). Se o Brasil já
  está 100% no modelo em 11/2026: **não achei**.
- Limite de 60 caracteres no título e no nome da família: só secundária (Go Smarter, item 4.1). A
  oficial diz "o `max_title_length` do domínio".

### 4.4 Fotos

- Tamanho recomendado 1.200 × 1.200 px (quadrada, 1:1; moda aceita 4:5). Mínimo: lado maior com 500 px
  (para o zoom). Fundo branco **obrigatório na foto de capa** em Tecnologia e Eletrônicos, Beleza e
  Cuidado Pessoal, Saúde e Farmácia, Supermercado e Bebidas; moda aceita branco, cinza ou creme sem
  textura; Casa e Móveis aceita capa com ambiente. Proibido na capa: texto, logo, marca-d'água, borda,
  moldura, contato, QR code, frase de promoção, selos do ML ("Mais Vendido", "MercadoLíder", "Full") e
  vários modelos ou cores juntos (que devem ser variações). Embalagem só da 2ª foto em diante. Quem
  descumpre: moderação automática e anúncio pausado.
  · Fonte: 1001 Clicks, "Fotos para Mercado Livre: Regras por Categoria, Fundo Branco e Tamanho Ideal
  (2026)", https://1001clicks.com.br/blog/post/mudancas-regras-fotos-mercado-livre/ · publ. 21/07/2026
  · lida em 03/11/2026 · `[SECUNDÁRIA]` (cita a ajuda do ML, sem ligar os números a ela) · reconferir
  até 01/02/2027
- Outra secundária: o ML recomenda "pelo menos 1.200 × 1.200 pixels", quadrada. · Fonte: Integrador
  Mercado Livre (blog de terceiro), https://integradormercadolivre.com/2026/03/16/novos-padroes-de-dimensoes-de-imagens-no-mercado-livre-como-ajustar-seus-anuncios/
  · publ. 16/03/2026, atual. 25/06/2026 · lida em 03/11/2026 · `[SECUNDÁRIA]` (sem fonte oficial) ·
  reconferir até 01/02/2027
- Oficial: até 10 fotos por anúncio (página de 2022, item 4.2); foto certificada sobe nas buscas
  (item 2).

### 4.5 Atributos, ficha técnica, código universal

- Ficha técnica e códigos do produto (`product_identifiers`, onde entra o EAN/GTIN) são objetivos da
  nota de qualidade (item 2). `[OFICIAL]` (2022)
- Celular novo exige o número de homologação da Anatel como atributo obrigatório na API (formato
  HHHHH-AA-FFFFF). · Fonte: Cargoos, "Produtos proibidos no Mercado Livre",
  https://cargoos.com.br/blog/produtos-proibidos-mercado-livre · publ. 23/09/2026 · lida em 03/11/2026 ·
  `[SECUNDÁRIA]` · reconferir até 01/02/2027
- Regra oficial atual de quando o EAN/GTIN é obrigatório ou como pedir isenção: **não achei**.

### 4.6 Produtos proibidos e com certificado

- Proibidos (lista não completa): remédio (com ou sem receita, fora do Mercado Livre Farma) e qualquer
  produto com cannabis; tabaco e cigarro eletrônico; falsificação e réplica, **inclusive anúncio que diz
  "tipo", "inspiração" ou "semelhante a" uma marca**; produto vencido, amostra grátis, "proibida a venda",
  caixa misteriosa, bem em comodato; agrotóxico, raticida, formol, metanol, mercúrio; álcool líquido
  acima de 70% em embalagem de até 1 litro; EPI sem certificado do Ministério do Trabalho; TV box ou IPTV
  que libera canais pagos.
- Exigem certificado ou registro: **Anatel** (celular, tablet, relógio inteligente, drone, controle
  remoto, roteador, fone Bluetooth, caixa de som sem fio, câmera Wi-Fi, fechadura inteligente);
  **Inmetro** (brinquedo até 14 anos, pela Portaria 563/2016; itens de bebê; autopeças como pneu,
  amortecedor, lâmpada, bateria, pastilha de freio; fios e cabos; colchão; fogão, micro-ondas, lavadora,
  geladeira, TV; itens com etiqueta de eficiência energética); **Anvisa** (cosmético grau 2, como
  protetor solar, repelente e antisséptico de mão, com número de registro; os demais cosméticos,
  perfumes e itens de higiene com notificação prévia; produtos para saúde classes 1 e 2 notificados, 3 e
  4 registrados; saneante corrosivo ou grau 2 registrado; alimento e suplemento com registro ou
  comunicação).
- Penalidades: anúncio cancelado; conta suspensa em parte, por um tempo ou para sempre; em
  falsificação, podem cair **todos os anúncios daquela marca** e o vendedor ficar proibido de anunciá-la;
  em produto regulado, Anatel e Inmetro podem receber os dados do vendedor.
- Programa de Proteção de Marca (Brand Protection): a denúncia por ele pode cancelar aquele anúncio e
  todos os outros da mesma marca. Exemplos de réplica: fone "estilo AirPods", carregador "tipo
  Motorola", foto editada com logo de outra marca, foto ou descrição copiada do site do fabricante sem
  autorização.
  · Fonte de todos: Cargoos, "Produtos proibidos no Mercado Livre: a lista, as regras do Full e as
  certificações exigidas", https://cargoos.com.br/blog/produtos-proibidos-mercado-livre · publ.
  23/09/2026 · lida em 03/11/2026 · `[SECUNDÁRIA]` (diz citar a ajuda e a Central de Vendedores) ·
  reconferir até 01/02/2027
- Nota oficial: "Como cumprir as regras da Anvisa e evitar o cancelamento do seu anúncio"
  (https://vendedores.mercadolivre.com.br/nota/como-cumprir-as-normas-da-anvisa-e-evitar-o-cancelamento-do-seu-anuncio).
  O título já mostra que anúncio fora da regra da Anvisa é cancelado. · `[OFICIAL-TRECHO]` (só o título)
  · reconferir até 01/02/2027
- **Velas aromáticas (Anvisa, mudança em dezembro de 2026)**: "Sabonete em barra, vela aromática,
  perfume e outros cosméticos artesanais de sete grupos deixam de precisar de registro na Anvisa a
  partir de dezembro de 2026, com validade de até 12 meses e sem promessa terapêutica no rótulo, pela RDC
  1.045 e pela IN 474" (título da notícia).
  · Fonte: Correio Braziliense,
  https://www.correiobraziliense.com.br/cbradar/sabonete-em-barra-vela-aromatica-perfume-e-outros-cosmeticos-artesanais-de-sete-grupos-deixam-de-precisar-de-registro-na-anvisa-a-partir-de-dezembro-de-2026-com-validade-de-ate-12-meses-e-sem-prome/
  · data: não achei · `busca (trecho)`. Na mesma linha: Paraíba Online, "Velas, sabonetes e perfumes:
  Anvisa libera produção artesanal; veja proibições" (12/10/2026,
  https://paraibaonline.com.br/brasil/2026/10/12/velas-sabonetes-e-perfumes-anvisa-libera-producao-artesanal-veja-proibicoes/)
  · `busca (trecho)`. E Agência Gov, "Anvisa proíbe fabricação e venda de cosméticos irregulares"
  (07/2026, https://agenciagov.ebc.com.br/noticias/202607/anvisa-proibe-fabricacao-e-venda-de-cosmeticos-irregulares)
  · `busca (trecho)`. Reconferir na Anvisa (RDC 1.045 e IN 474) até 01/12/2026, porque a regra muda em
  dezembro. Se o ML vai pedir algum número para o artesanal depois disso: **não achei**.

### 4.7 Contato fora da plataforma, duplicidade e moderação

- Telefone, WhatsApp, e-mail e links de rede social, encurtador ou pagamento externo são moderados nas
  mensagens; mensagem automática, repetida ou de modelo é proibida, bloqueada e pode gerar sanção na
  conta. · Fonte: Capturama, "Mensagens pós-venda no Mercado Livre: regras de 2026",
  https://capturama.com.br/marketplaces/mercado-livre/mensagens-pos-venda/ · atual. 19/10/2026 · lida
  em 03/11/2026 · `[SECUNDÁRIA]` (diz citar a documentação oficial "Gestão de mensagens pós-venda" e
  "Mensagens bloqueadas") · reconferir até 01/02/2027
- Contato também é proibido na foto de capa (item 4.4) e no clip (item 7).
- Anúncio duplicado (regra e penalidade): **não achei**.

---

## 5. Promoções (Central de promoções)

### 5.1 Tipos de campanha (tabela oficial da API)

| Tipo na API | Nome | Preço | ML sugere preço | ML põe dinheiro | Estoque | Prazo | Aprovação |
|---|---|---|---|---|---|---|---|
| `DEAL` | Campanha tradicional | o vendedor define | não | não | não | sim | sim |
| `MARKETPLACE_CAMPAIGN` | Campanha com co-participação | o vendedor aceita | não | sim | não | sim | não |
| `VOLUME` | Desconto por quantidade | o vendedor aceita | não | sim | não | sim | não |
| `DOD` | Oferta do dia | o vendedor aceita | sim | não | informativo | não | não |
| `LIGHTNING` | Oferta relâmpago | o vendedor define | sim | não | obrigatório | não | não |
| `PRE_NEGOTIATED` | Desconto pré-negociado por item | o vendedor combina e aceita | não | sim | sim | sim | não |
| `SELLER_CAMPAIGN` | Campanha do vendedor | o vendedor define e aceita | não | não | não | sim | não |
| `SMART` | Co-participação automática | o vendedor aceita | não | sim | não | sim | não |
| `PRICE_MATCHING` | Preço competitivo | o vendedor aceita | não | sim | não | sim | não |
| `UNHEALTHY_STOCK` | Liquidação de estoque do Full | o vendedor aceita | não | sim | sim | sim | não |

- `PRICE_DISCOUNT` (desconto individual) aparece no texto, fora da tabela. O cupom do vendedor
  (`SELLER_COUPON_CAMPAIGN`) "**só existe no Brasil (MLB)**".
  · Fonte: Mercado Libre Developers, "Manage promotion",
  https://developers.mercadolibre.com.mx/en_us/manage-promotion · atualizada 16/07/2024 · lida em
  03/11/2026 · `[OFICIAL]` · reconferir até 01/02/2027

### 5.2 Regras de cada uma (o que a documentação diz)

- **Desconto individual (`PRICE_DISCOUNT`)**: desconto entre **5% e 80%** ("deve estar no intervalo
  5, 80"); prazo máximo de **31 dias**; pode dar um desconto maior para os melhores compradores (Mercado
  Pontos níveis 3 a 6, campo `top_discount_percent`): o desconto geral precisa ser pelo menos 5% menor
  que o desses compradores quando o desconto vai até 35%; acima de 35%, a diferença mínima é de 10%. Exige reputação verde, pelo menos 1 venda, produto novo,
  anúncio ativo ou pausado e exposição que não seja grátis. **Se o preço do anúncio subir, o desconto
  sai sozinho.** Se o item já está numa campanha tradicional (`DEAL`), o desconto individual só entra
  quando ela acaba. Apagar remove a oferta inteira.
  · Fonte: Mercado Libre Developers, "Price discount",
  https://developers.mercadolibre.com.mx/en_us/price-discountt · atualizada 10/07/2024 · lida em
  03/11/2026 · `[OFICIAL]` · reconferir até 01/02/2027
- **Co-participação automática (`SMART`) e preço competitivo (`PRICE_MATCHING`)**: "o Mercado Livre
  paga uma porcentagem do desconto". O ML escolhe os itens convidados. `SMART` dura até 30 dias;
  `PRICE_MATCHING` até 10 dias e compara com "outros sites e marketplaces"; os candidatos mudam todo dia
  (o item pode ser candidato hoje e não amanhã). Exemplos da página (não são regra): SMART com ML 2 e
  vendedor 8 pontos; PRICE_MATCHING com ML 5 e vendedor 5.
  · Fonte: Mercado Libre Developers, "Automated co-participation and competitive pricing campaign",
  https://developers.mercadolibre.com.ar/devsite/automated-co-participation-and-competitive-pricing-campaign
  · atualizada 30/01/2024 · lida em 03/11/2026 · `[OFICIAL]` · reconferir até 01/02/2027
- **Oferta do dia (`DOD`)**: o ML convida e sugere o preço; a API dá o menor e o maior preço permitidos
  (`max_discounted_price` e `min_discounted_price`). Exemplo de campanha de 1 dia (21h às 20h59 do dia
  seguinte, horário UTC).
  · Fonte: Mercado Libre Global Selling Developers, "Deal of the day",
  https://global-selling.mercadolibre.com/devsite/deal-of-day-gs · atualizada 08/03/2024 · lida em
  03/11/2026 · `[OFICIAL]` · reconferir até 01/02/2027
- Oferta relâmpago, desconto por quantidade, campanha do vendedor e cupom do vendedor (desconto mínimo,
  duração, quem paga): **não achei** (as páginas em português não abriram; ver "Não abertas").
- Preço de referência (preço "de" riscado, histórico de preço): **não achei** regra oficial.

### 5.3 Calendário do fim de 2026

- **11.11**: cupons novos todo dia até 11/11/2026; "descontos de até 70%"; frete grátis em compras a
  partir de R$ 19; até 21 vezes sem juros no cartão de crédito Mercado Pago; Mercado Pago com "até 60% no
  Mercado Parcelado". Reportagem, não comunicado oficial; não traz regra para vendedor.
  · Fonte: E-Commerce Brasil (Alice Lopes), "Mercado Livre antecipa 11.11 e Black Friday com descontos
  de até 70%", https://www.ecommercebrasil.com.br/noticias/mercado-livre-11-11-black-friday-descontos ·
  publ. 20/10/2026 · lida em 03/11/2026 · `[SECUNDÁRIA]` · reconferir até 11/11/2026
- "Mais de R$ 100 milhões em cupons" do 11.11 à Black Friday e parcelamento "em até 24 vezes" (título).
  · Fontes: Agência GBC (30/10/2026,
  https://agenciagbc.com/2026/10/30/mercado-livre-vai-distribuir-r-100-milhoes-em-cupons-na-black-friday-veja-como-conseguir-descontos-e-parcelar-compras-em-ate-24-vezes/)
  e Tribuna do Sertão (28/10/2026,
  https://www.tribunadosertao.com.br/financas/2026/10/28/1008213-do-1111-a-black-friday-mercado-livre-anuncia-mais-de-r-100-milhoes-em-cupons-para-a-temporada-de-promocoes)
  · `busca (trecho)` · reconferir até 27/11/2026
  · **Discordância**: 21 vezes (E-Commerce Brasil, 20/10/2026) contra 24 vezes (Agência GBC,
  30/10/2026, só o título). Pode ser cartão diferente ou mudança; não confirmado.
- **Black Friday 2026**: data da campanha do ML (início e fim) **não achei**. Pelo calendário, a sexta
  da Black Friday é 27/11/2026 (fato de calendário, não do ML). Reconferir até 27/11/2026.
- **Natal 2026**: **não achei** data de campanha.
- Regras para o vendedor entrar no 11.11 e na Black Friday (inscrição, desconto mínimo, co-participação):
  **não achei**.

---

## 6. Atendimento e pós-venda

- Reclamação: o vendedor tem **até 2 dias úteis** para resolver; se o assistente de pós-venda já ajudou,
  **até as 14 h do dia útil seguinte**. Resolvida no prazo (troca, reembolso ou devolução), sai da
  reputação; reembolso parcial nos 2 primeiros dias também tira. Vira mediação quando o comprador recusa
  a oferta e pede ajuda; aí uma pessoa do ML decide a solução e se a reputação é afetada. Troca: 5 dias
  úteis para trocar no ponto escolhido; devolução: 7 dias úteis para o comprador mandar de volta.
  Responder a reclamação em menos de 24 horas úteis a partir do primeiro contato; o ML não conta das 21 h
  às 8 h.
  · Fonte: Milewa, "Reclamação no Mercado Livre: passo a passo do vendedor para resolver no prazo e
  proteger a reputação", https://milewa.com.br/blog/reclamacao-mercado-livre-vendedor · publ.
  21/10/2026 · lida em 03/11/2026 · `[SECUNDÁRIA]` (diz citar notas oficiais e a ajuda
  `nova_reputacao_866`) · reconferir até 01/02/2027
- Mensagens pós-venda: o vendedor começa escolhendo um motivo; o comprador escreve quando quiser.
  Limite de **350 caracteres para o vendedor** e 3.500 para o comprador. O vendedor pode responder até 30
  dias depois da última mensagem. Com mediação aberta ou venda cancelada, a conversa trava. Venda Full:
  a conversa abre depois da entrega. Quando a conversa passa pelo agente de IA do ML, o vendedor tem 48
  horas úteis para resolver antes do bloqueio. Emoji: não consta.
  · Fonte: Capturama, URL do item 4.7 · atual. 19/10/2026 · lida em 03/11/2026 · `[SECUNDÁRIA]` ·
  reconferir até 01/02/2027
- Perguntas antes da compra (prazo e efeito): **não achei** regra oficial. Secundária vaga: vendedor com
  resposta "abaixo de 24 horas" é priorizado. · Fonte: Ascendly, "Nova política do Mercado Livre em
  2026", https://www.ascendly.com.br/blog/nova-politica-mercado-livre-2026-vendedores · publ.
  25/07/2026 · lida em 03/11/2026 · `[SECUNDÁRIA]` (sem link oficial; a própria página diz que as
  mudanças são "previstas") · reconferir até 02/01/2027 (tendência)
- Compra Garantida e prazo de 30 dias para devolver: **não abri** fonte. Existem a página do Mercado
  Pago "Compra Garantida: como oferecer, proteger vendas e lidar com reclamações"
  (https://www.mercadopago.com.br/blog/como-oferecer-compra-garantida, `[OFICIAL-TRECHO]`, só o título)
  e o título de terceiro "Mercado Livre: entenda os 30 dias para devolução"
  (https://marketplacecompras.com.br/mercado-livre-30-dias-devolucao, `busca (trecho)`). Número de dias
  não confirmado.
- Avaliações: as estrelas do comprador não mudam a cor do termômetro (mexem na conversão). · Milewa
  (22/10/2026) · `[SECUNDÁRIA]` · reconferir até 01/02/2027. Regra de avaliação do produto: não achei.

---

## 7. Vídeo (Clips), afiliados e lives

### 7.1 Mercado Livre Clips

- Vídeo vertical do produto ligado a um anúncio. Aparece na galeria do anúncio, no carrossel da página
  inicial, no Mercado Play e na seção Clips. Grátis.
- Duração de **10 segundos a 1 minuto**; vertical 9:16; mínimo 360 × 640 px; até 280 MB; mp4, mov,
  mpeg ou avi; com voz ou música (não pode ser só imagem parada).
- Como sobe: seção Clips no menu da conta; lista de anúncios ("Falta enviar clip"); edição do anúncio;
  app ("Criar clip", com roteiro gerado por IA). Com 2 ou mais clips, o mais relevante fica na 2ª
  posição da galeria. Análise em até 2 dias úteis.
- Reprova: preço, oferta, desconto, cupom ou condição de venda; telefone, endereço, rede social, link ou
  marca-d'água com contato (logo pequeno no canto pode); telas do ML; comparação com concorrente e
  superlativo sem prova; menor de idade; música, imagem ou vídeo de terceiros sem autorização; sorteio;
  peça publicitária pronta; produto diferente do anunciado ou kit sem mostrar tudo; vídeo já publicado.
  Conteúdo feito com IA precisa da legenda "Gerado com intervenção de IA".
- Quem pode: anúncio ativo, com estoque, produto novo, usado ou caixa aberta. Fora: adultos, remédios e
  serviços.
- Efeito: segundo a Central de Vendedores, médias de até **5 vezes mais alcance e visitas e 2 vezes
  mais vendas** (número do ML, sem recorte por categoria).
  · Fonte de todos: Cargoos, "Clips no Mercado Livre: como fazer, regras e o que gravar pra vender",
  https://cargoos.com.br/blog/clips-mercado-livre · publ. 15/09/2026 · lida em 03/11/2026 ·
  `[SECUNDÁRIA]` (diz citar a Central de Vendedores e a ajuda) · reconferir até 01/02/2027
- Nota oficial: "Confira os requisitos para aprovar seus clips"
  (https://vendedores.mercadolivre.com.br/nota/confira-os-requisitos-para-aprovar-seus-clips) ·
  `[OFICIAL-TRECHO]` (só o título)

### 7.2 Programa de Afiliados e Criadores

- O afiliado gera link ou ID no painel e divulga nos canais cadastrados; o link não expira. A compra
  precisa sair em **até 24 horas corridas** depois do clique (item 1.6 dos Termos). A venda pode ser
  ajustada por até 60 dias.
- Comissão (venda direta / indireta): **16% / 8%** em Beleza e Cuidado Pessoal, Calçados, Roupas e
  Bolsas, Esportes e Fitness; **12% / 6%** em Acessórios para Veículos, Bebês, Brinquedos e Hobbies,
  Casa, Móveis e Decoração, Construção, Ferramentas, Games, Joias e Relógios, Livros, Mais Categorias;
  **5% / 2,5%** em Câmeras, Celulares, Eletrodomésticos, Eletrônicos, Informática; **0%** em Alimentos e
  Bebidas. O ML pode mudar a tabela quando quiser (item 3.1).
- Quem paga: o ML paga a comissão do afiliado. Na **campanha do vendedor** (valor extra por venda), "o
  Mercado Livre paga o afiliado e depois cobra o valor do vendedor". Campanha aberta a todos ou fechada
  (até 1.000 produtos e 200 afiliados); exige reputação amarela ou melhor e nenhuma fatura vencida.
  Vendedor não pode ser afiliado.
- Afiliado: maior de 18, CPF (ou CNPJ ativo), conta Mercado Pago, perfil público aprovado; sem mínimo
  de seguidores para vendas (10.000 só para ganhar por visualização de vídeo). Pagamento mínimo R$ 30,
  de compras de pelo menos 3 pessoas.
- **Lives**: os Termos incluem lives com comissão; conta a compra feita durante a live ou em até 7 dias
  depois de pôr o item no carrinho na live.
  · Fonte de todos: Hunter Hub, "Programa de Afiliados Mercado Livre 2026: até 16% por venda",
  https://hunterhub.com.br/blog/programa-de-afiliados-mercado-livre-como-funciona-comissao-afiliados-ml/
  · publ. 07/04/2026, atual. 28/10/2026 (diz ter conferido os Termos em 28/10/2026) · lida em
  03/11/2026 · `[SECUNDÁRIA]` · reconferir até 01/02/2027

---

## 8. Novidades de 2025 e 2026 e o mercado

### 8.1 O que mudou e muda decisão

- **Resultado oficial do 2º trimestre de 2026** (MercadoLibre, Inc.): receita líquida US$ 10,2 bilhões
  (+50% no ano); receita do comércio US$ 5,8 bilhões (+50%); volume vendido (GMV) cerca de
  US$ 22 bilhões (+36% sem efeito do câmbio); 795 milhões de itens vendidos (+45%); 89 milhões de
  compradores únicos (+26%). **Brasil: GMV +39% sem efeito do câmbio e itens vendidos +56%.** O texto
  cita "um ano depois de baixar o limite do frete grátis no Brasil" (o valor não está no comunicado; a
  imprensa fala em R$ 19, item 5.3). IA para vendedor: o "AI Advisor" do Mercado Ads manda recomendação
  de orçamento e retorno pelo WhatsApp a "dezenas de milhares de vendedores por mês"; o orquestrador de
  orçamento com IA cresceu 63% no trimestre. Logística: 77% dos envios rápidos entregues em até 48 horas;
  volume do centro de distribuição na China +170% no trimestre.
  · Fonte: comunicado da MercadoLibre, Inc. (Business Wire, reproduzido no Yahoo Finance), "Mercado Libre
  Q2 2026 Revenue Surpasses $10 Billion...",
  https://finance.yahoo.com/markets/stocks/articles/mercado-libre-q2-2026-revenue-212400773.html · publ.
  05/08/2026 · lida em 03/11/2026 · `[OFICIAL]` (comunicado da empresa) · reconferir até 03/05/2027
- **Resultado do 3º trimestre de 2026 sai amanhã, 04/11/2026**, com teleconferência às 17 h (horário
  do leste dos EUA). Site de investidores: http://investor.mercadolibre.com.
  · Fonte: Business Wire, "MercadoLibre, Inc. to Report Third Quarter 2026 Financial Results",
  https://www.businesswire.com/news/home/20261029664909/en/MercadoLibre-Inc.-to-Report-Third-Quarter-2026-Financial-Results
  · publ. 29/10/2026 (pelo número do endereço) · lida em 03/11/2026 · `[OFICIAL]` · reconferir em
  04/11/2026
- 1º trimestre de 2026: título oficial "Mercado Libre Kicks Off 2026 with Fastest Revenue Growth in
  Almost Four Years as Strategic Investments Drive Market Share Gains" (07/05/2026,
  https://www.businesswire.com/news/home/20260507238255/en/Mercado-Libre-Kicks-Off-2026-with-Fastest-Revenue-Growth-in-Almost-Four-Years-as-Strategic-Investments-Drive-Market-Share-Gains)
  · `[OFICIAL-TRECHO]` (só o título; números não lidos)
- **User Products** (preço e estoque por variação; cada variação um item): ativação aos poucos no Brasil
  em 2025 (item 4.3). `[OFICIAL]`
- **Mensagens com agente de IA** do ML no pós-venda (48 horas úteis para o vendedor resolver) (item 6).
  `[SECUNDÁRIA]`
- **Clips com roteiro gerado por IA** no app e legenda obrigatória para conteúdo feito com IA (item 7.1).
  `[SECUNDÁRIA]`
- Mercado Shops encerrado no fim de 2025 e trocado pelo "Minha Página"; Ariel Szarfsztejn virou CEO
  global em 01/01/2026 (Marcos Galperin, presidente executivo). · Fonte: Plugg.to, "Vender no Mercado
  Livre em 2026: Confira tudo o que mudou",
  https://plugg.to/tudo-o-que-voce-precisa-saber-para-vender-no-mercado-livre-em-2026/ · publ.
  27/02/2026 · lida em 03/11/2026 · `[SECUNDÁRIA]` (o fim do Mercado Shops tem link oficial; o CEO cita o
  InfoMoney; o preço do "Minha Página", cerca de R$ 99 por mês, não tem fonte) · reconferir até
  01/02/2027
- Full: restrição de itens grandes desde 20/05/2026 (172 tipos em 20 categorias, bloqueados acima de
  20 kg, lado acima de 80 cm ou volume acima de 125 litros). · Cargoos (23/09/2026) · `[SECUNDÁRIA]` ·
  assunto do grupo A, só para cruzar.
- Ranqueamento: critérios da busca "com mais peso a partir do 1º trimestre de 2026"; regras mais
  rígidas para eletrônicos e importados (mais documentos e fotos). · Ascendly (25/07/2026) ·
  `[SECUNDÁRIA]` vaga, sem fonte oficial · reconferir até 02/01/2027 (tendência)
- Mudança de limites da reputação em 10/09/2026: só a Milewa diz; não confirmada (item 1.2).
- IA para escrever anúncio dentro do ML (título, descrição): **não achei** fonte.

### 8.2 Participação no e-commerce brasileiro

- 2025 (janeiro a dezembro): Mercado Livre 32%, Shopee 22%, Amazon 18%, Magalu 12%; mercado de
  R$ 186 bilhões (+18% sobre 2024); Shopee ganhou 8 pontos; TikTok Shop com 45% do "live commerce" (não
  tem fatia do total). Temu: não aparece.
  · Fonte: BXTData (José Santos), "E-commerce Brasil 2026: Mercado Livre e Shopee Disputam Liderança em
  Crescimento",
  https://www.bxtdata.com/pt/insights/8955/E-commerce%20Brasil%202026:%20Mercado%20Livre%20e%20Shopee%20Disputam%20Lideran%C3%A7a%20em%20Crescimento
  · publ. 21/06/2026 · lida em 03/11/2026 · `[SECUNDÁRIA]` **fraca**: não diz a pesquisa de origem nem se
  mede GMV, acesso ou pedido · reconferir até 03/05/2027
- Fatia oficial do ML no e-commerce brasileiro: **não achei**. Os comunicados da MercadoLibre, Inc.
  falam em "ganho de participação" (título do 1º trimestre de 2026) sem número para o Brasil; o do 2º
  trimestre só dá a fatia na publicidade digital da América Latina ("acima de 10%").
- Temu e TikTok Shop com número de fatia no total do Brasil: **não achei**.
- Outros títulos não abertos: "E-commerce Brasil bate R$ 182 bilhões em GMV no 1º semestre de 2026"
  (Go Smarter, https://gosmarter.com.br/ecommerce-brasil-gmv-182-bilhoes-2026-seller/) · `busca (trecho)`.

---

## Armadilhas que derrubam vendedor

1. **Cancelar por falta de estoque.** O limite do verde é 1,5% em 60 dias (0,5% para MercadoLíder), e a
   venda sem estoque nunca sai da conta. `[OFICIAL]` (limites, sellers-reputation) + Milewa 21/10/2026
   `[SECUNDÁRIA]` (não sai da conta).
2. **Despachar com atraso.** O limite do verde é 10% (6% para MercadoLíder); conta do "pronto para
   enviar" até "enviado". `[OFICIAL]` (sellers-reputation).
3. **Deixar reclamação passar do prazo ou virar mediação.** Fora do prazo (2 dias úteis, ou 14 h do dia
   útil seguinte com o assistente) ela fica na conta; mediação aberta nunca sai; sem resposta em 24 horas
   úteis também nunca sai. Milewa 21 e 22/10/2026 `[SECUNDÁRIA]`.
4. **Produto diferente do anúncio, com defeito ou incompleto.** Nunca sai da reputação. Milewa
   `[SECUNDÁRIA]`.
5. **Cair para laranja ou vermelho.** Perde promoções, Flex e Mercado Ads e o desconto do frete; abaixo
   do verde já perde o desconto individual (`PRICE_DISCOUNT` exige verde). Milewa `[SECUNDÁRIA]` +
   price-discountt `[OFICIAL]`.
6. **Réplica ou "tipo/inspiração/semelhante a" uma marca.** Pode derrubar todos os anúncios daquela
   marca e proibir o vendedor de anunciá-la; a denúncia pelo Programa de Proteção de Marca faz o mesmo.
   Cargoos 23/09/2026 `[SECUNDÁRIA]`.
7. **Produto regulado sem certificado (Anatel, Inmetro, Anvisa).** Anúncio cancelado; a conta pode ser
   suspensa. Cargoos `[SECUNDÁRIA]` + título da nota oficial da Anvisa `[OFICIAL-TRECHO]`.
8. **Mensagem automática, repetida ou de modelo, e contato fora da plataforma.** Bloqueio e possível
   sanção; telefone, WhatsApp, e-mail e links são moderados. Capturama 19/10/2026 `[SECUNDÁRIA]`.
9. **Foto de capa com texto, logo, borda, selo ou contato.** Moderação automática e anúncio pausado.
   1001 Clicks 21/07/2026 `[SECUNDÁRIA]`.
10. **Subir o preço com promoção ativa.** O desconto individual sai sozinho. `[OFICIAL]` (price-discountt).
11. **Perder o catálogo.** Quem perde fica com exposição mínima; reputação baixa, prazo de fabricação e
    envio pior tiram a publicação da disputa. `[OFICIAL]` (catalog-competition).
12. **Decola mal usado.** Só se ativa uma vez; 5 vendas afetadas gastam o depósito de R$ 250. Hunter Hub
    29/10/2026 `[SECUNDÁRIA]`.
13. **Clip reprovado.** Preço, cupom, contato, música sem direito ou vídeo repetido reprovam. Cargoos
    15/09/2026 `[SECUNDÁRIA]`.

---

## Não abertas (o Matheus confere à mão, nesta ordem)

1. https://www.mercadolivre.com.br/ajuda/nova_reputacao_866 — ajuda oficial de reputação: confirmar
   limites, janela de 60 dias (60 ou 101 vendas), tabela de 365 dias, o que não conta (Full e
   transportadora) e se houve mudança em 10/09/2026.
2. https://developers.mercadolivre.com.br/reputacao-de-vendedores (e `/pt-br/`) — a versão em português
   (o Hunter Hub diz que foi atualizada em 11/08/2025): janela de 60 dias com 60 ou 101 vendas.
3. https://www.mercadolivre.com.br/ajuda/como-se-tornar-mercadolider_1359 e
   https://vendedores.mercadolivre.com.br/nota/como-ser-um-mercadolider — vendas, faturamento e período
   do MercadoLíder, Gold e Platinum.
4. https://developers.mercadolivre.com.br/pt-br/gerenciar-ofertas — tipos de promoção em vigor (o que
   abri em inglês é de 16/07/2024).
5. https://developers.mercadolivre.com.br/campanhas-tradicionais,
   https://developers.mercadolivre.com.br/ofertas-relampago,
   https://developers.mercadolivre.com.br/pt-br/campanhas-do-vendedor e
   https://developers.mercadolivre.com.br/campanhas-smart-price-matching — desconto mínimo, prazo e quem
   paga em cada tipo; cupom do vendedor.
6. https://developers.mercadolivre.com.br/experiencia-de-compra e
   https://developers.mercadolivre.com.br/qualidade-das-publicacoes — como a qualidade é medida hoje (o
   que abri é de 21/12/2022) e o nome dos níveis em português.
7. https://developers.mercadolivre.com.br/pt_br/descricao-de-produtos — limite de caracteres e se emoji
   é aceito na descrição.
8. https://developers.mercadolivre.com.br/preco-variacao — preço por variação no Brasil e se o Brasil
   já está 100% no modelo User Products.
9. https://developers.mercadolivre.com.br/concorrencia-em-catalogo — catálogo; e a página de
   "publicações requeridas no catálogo" (categorias obrigatórias).
10. https://vendedores.mercadolivre.com.br/nota/como-cumprir-as-normas-da-anvisa-e-evitar-o-cancelamento-do-seu-anuncio
    — regras da Anvisa no ML; cruzar com a RDC 1.045 e a IN 474 (artesanal a partir de dezembro de 2026).
11. https://www.mercadopago.com.br/blog/como-oferecer-compra-garantida — Compra Garantida e prazo de
    devolução.
12. https://vendedores.mercadolivre.com.br/nota/confira-os-requisitos-para-aprovar-seus-clips —
    requisitos dos clips.
13. https://developers.mercadolivre.com.br/recuperacao-de-reputacao — Decola e Reputação Protegida pela
    fonte oficial.
14. http://investor.mercadolibre.com — resultado do 3º trimestre de 2026, que sai em 04/11/2026.
15. https://tecnoblog.net/noticias/mercado-livre-muda-ranqueamento-e-vai-exigir-mais-vendas-de-lojistas/
    — não é oficial, mas trata de mudança no MercadoLíder; não abriu.
