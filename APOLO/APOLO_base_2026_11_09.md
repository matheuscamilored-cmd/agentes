# APOLO · Base viva de 09/11/2026

Arquivo `APOLO_base_2026_11_09.md`: a **primeira base** do APOLO, feita pelo DÉDALO v1.20 na criação do agente (prompt `APOLO_v1_0.md`, seções 7 e 27), com a pesquisa de 09/11/2026 em `pesquisa_2026-11-09/` (`fontes.md`: o que cada página aberta disse, com a data), os itens das bases do ARGOS (24/10/2026), do TALES (03/11/2026) e do ORFEU (03/11/2026) que tratam de título, e a leitura da Central de Lojas (repositório `service_workflow`, v1.75.0 na cópia lida; a tela "Conferir título" existe desde a 1.64.0).

**Como usar:** o APOLO usa sempre a base de data mais recente da pasta `APOLO/`. Cada atualização gera um arquivo novo (`APOLO_base_AAAA_MM_DD.md`, ou `_b` no mesmo dia), partindo deste inteiro; este arquivo nunca é sobrescrito nem apagado. Item contradito vira `SUBSTITUÍDO em DD/MM/AAAA por [id]`; item que passou da data de reconferir sai `[VELHO]` até ser conferido de novo. Os limites e as listas que o script `APOLO/scripts/conferir_titulo.py` lê estão na parte G, em JSON, entre os marcadores; quem muda um número da parte A muda também a parte G e roda `python3 APOLO/scripts/conferir_titulo.py --testar` (tem de dar 0 falhas).

**Legenda de cada item:** `id` · fato · fonte (com a data da publicação ou da atualização da página) · força · conferido em · reconferir até. **Forças:** `[OFICIAL]` página da plataforma (Shopee, Google, Mercado Livre, TikTok) aberta e lida, ou dado do painel do Matheus; `[OFICIAL-TRECHO]` página oficial vista só no resultado da busca; `[SECUNDÁRIA]` blog de ERP, integrador, consultoria ou imprensa, aberto e lido (diz quem é e a data); `[VENDEDORES]` relato de vendedor; `[ESTIMATIVA]` premissa do APOLO ou da casa, dita, com o jeito de trocar pelo valor medido; `[CONFERIR]` não sabemos, com onde conferir. Item que veio de outra base diz de qual (ex.: "ARGOS A6.6") e herda a força de lá.

**Estado em 09/11/2026: 0 itens vencidos.** Itens de plataforma: reconferir até **07/02/2027**. Mapas de palavras (parte B): reconferir em **60 dias** ou na véspera de data grande, porque o que se busca muda com a estação.

**Limite da pesquisa desta base (leia antes de decidir):** a ajuda da Shopee para vendedores (`seller.shopee.com.br/edu`) não apareceu aberta na busca desta rodada e **o limite oficial de caracteres do título na Shopee do Brasil não foi achado em página da Shopee**: duas fontes secundárias dizem 120 e uma diz 255 (A1.1). O teto de trabalho é 120 até o Matheus olhar o contador do campo na tela de edição. **Nenhuma página foi contornada** e **a busca da Shopee não é lida por robô**: o `robots.txt` da Shopee bloqueia as páginas de busca (ARGOS B6.2), então volume de busca e ranking de palavras vêm do que o Matheus cola do painel (parte C2). As regras do Google (A2) são de páginas oficiais abertas e lidas.

---

## A. O TÍTULO POR DENTRO (regras de cada lugar onde ele aparece)

### A1. Shopee (Brasil)

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| A1.1 | **Limite de caracteres do nome do produto: as fontes discordam.** GoSmarter: *"Atualmente, os títulos de produto na Shopee podem ter até 120 caracteres"*, e manda conferir no painel. Cloud Ecommerce (texto das Filipinas): *"Shopee allows up to 120 characters"*. UpSeller (ERP, tela de criar anúncio da Shopee no Brasil): *"a plataforma limita a 255 caracteres no máximo"*. A página de regras de um integrador (2022) diz 20 a 120 **só para Singapura**. **Teto de trabalho do APOLO: 120**, porque cabe nos dois limites e é o mesmo do Google pela Shopee (A1.11). Se o contador da tela mostrar outro número, vale a tela | GoSmarter `?p=8475`, publicada 04/03/2026, atualizada 05/05/2026; Cloud Ecommerce 09/02/2026; UpSeller `help-doc-article-697`, atualizada 06/07/2026; Shopee Channel (helpscout) artigo 169, 21/01/2022 | [SECUNDÁRIA] `[CONFERIR no contador do campo "Nome do produto" na tela de edição]` | 09/11/2026 | 07/02/2027 |
| A1.2 | **O celular corta o título.** Fonte das Filipinas: o celular costuma cortar o título *"around 60-70 characters"*; o termo principal deve estar nos primeiros 60. Outra fonte (TikTok Shop, mas sobre feed de celular) manda pôr as palavras-chave nos primeiros 50 a 70. **Zona de ouro da casa: os primeiros 50 caracteres** (abaixo do que as fontes dizem, para caber nos celulares pequenos e na grade de 2 colunas da busca), até o Matheus medir com um print | Cloud Ecommerce 09/02/2026; Racklify, atualizada 08/10/2026 | [SECUNDÁRIA] + [ESTIMATIVA] (o 50) `[CONFERIR: print da busca no celular do Matheus, contar onde corta]` | 09/11/2026 | 07/02/2027 |
| A1.3 | **Palavra-chave repetida no título, anúncio duplicado e contato fora da Shopee** (WhatsApp, telefone, link) **são infrações da política de anúncios**; a lista atual com os pontos não pôde ser lida. Fonte secundária acrescenta que encher o título de palavras *"can trigger Shopee's spam filters"* | ARGOS A6.6 (Telegram oficial "Shopee Brasil · Vendedores", posts 1345 e 1425; UpSeller 07/07/2026); Cloud Ecommerce 09/02/2026 | [OFICIAL] (parcial) + [SECUNDÁRIA] | 09/11/2026 | 07/02/2027 |
| A1.4 | **Marca de terceiro no título é arriscado** (pode derrubar o anúncio e virar denúncia de propriedade intelectual); palavra famosa que não é do produto ("iPhone" em capa de Android) também é desencorajada. Robô de raspagem na busca da Shopee, idem (A1.9) | ARGOS B6.2 (shopee.com.br/robots.txt, lido 20/10/2026); Cloud Ecommerce 09/02/2026 | [OFICIAL] (raspagem) + [SECUNDÁRIA] (marca) `[decisão de marca: MURDOCK]` | 09/11/2026 | 07/02/2027 |
| A1.5 | **Palavras que gastam o título e atrapalham:** evitar "O Melhor", "Promoção", "Queima de Estoque", excesso de palavras genéricas, exagero, caractere desnecessário e promessa vaga (Bling); evitar preço e promoção com prazo no título, e tudo em MAIÚSCULAS, que *"may hurt your rankings"* (Cloud Ecommerce); evitar excesso de informação, emoji e repetição (GoSmarter) | Bling "SEO Shopee", publicada 22/01/2026, modificada 27/02/2026; Cloud Ecommerce 09/02/2026; GoSmarter 05/05/2026 | [SECUNDÁRIA], 3 fontes que batem | 09/11/2026 | 07/02/2027 |
| A1.6 | **Como a busca usa o título (o que as fontes dizem):** o título e os atributos são casados com as palavras que o comprador digita; pesam também a categoria, a informação completa e coerente, o desempenho (cliques, conversão, vendas) e a experiência (avaliação, reputação, prazo). **O algoritmo não é público**: isto é orientação de terceiros, não regra da Shopee | Bling 27/02/2026 | [SECUNDÁRIA] | 09/11/2026 | 07/02/2027 |
| A1.7 | **Ordem das palavras: as fontes não batem.** Bling: marca e modelo, depois a palavra principal, depois o diferencial técnico mais forte, depois a variação (cor, voltagem, tamanho). GoSmarter: marca, modelo ou nome, característica principal, palavra de cauda longa. Cloud Ecommerce: **palavra principal primeiro**, marca e modelo quando a marca é buscada, 2 ou 3 diferenciais, variação se couber. **Decisão da casa:** o termo principal vem primeiro, porque as lojas do Matheus vendem marca própria que o comprador não digita (ninguém busca "Agelux"), e porque a Central já pede isso para as lojas novas (E2) | Bling 27/02/2026; GoSmarter 05/05/2026; Cloud Ecommerce 09/02/2026; Central de Lojas `lojasNovas.ts` | [SECUNDÁRIA] + decisão da casa | 09/11/2026 | 07/02/2027 |
| A1.8 | **Onde a Shopee mostra o que se busca (as fontes do mapa, parte C2):** (1) **ranking de palavras da categoria**: Informações Gerenciais > Assistente de Vendas > **Palavras-chave mais procuradas**; (2) **relatório de palavras-chave do Shopee Ads**: home do Ads > "Exportar Dados" (palavra-chave e performance; só 90 dias, salvar sempre); (3) as **sugestões automáticas da busca** (autocompletar) do app; (4) os termos dos anúncios que lideram a busca, **sem copiar** | ARGOS A2.43 e A2.30 (ads.shopee.com.br/learn/faq/111/1615 e 111/1561, lidas 22/10/2026); Bling 27/02/2026; GoSmarter 05/05/2026 | [OFICIAL] (1 e 2) + [SECUNDÁRIA] (3 e 4) `[CONFERIR os nomes das colunas no arquivo exportado]` | 09/11/2026 | 07/02/2027 |
| A1.9 | **Raspagem da Shopee não:** o `robots.txt` bloqueia busca com filtro, busca em loja, mais vendidos, semelhantes, avaliações e carrinho. O APOLO nunca lê a busca da Shopee por robô; o que precisa vem por print ou arquivo do Matheus | ARGOS B6.2 (shopee.com.br/robots.txt, lido 20/10/2026) | [OFICIAL] | 09/11/2026 | 07/02/2027 |
| A1.10 | **"Otimizador de IA" existe no menu Produto** da Central do Vendedor (junto com "Produto Padronizado Shopee"); a regra do que ele sugere não foi achada. Sugestão dele é dado: entra no mapa só se a palavra tiver evidência de busca | ARGOS A3.6 (menu real lido pelo coletor da Central de Lojas, 20/10/2026) | [OFICIAL] (existe) + [CONFERIR] (regras) | 09/11/2026 | 07/02/2027 |
| A1.11 | **Google pela Shopee** (Performance Max para Marketplaces, Central de Marketing > Mídia Colaborativa): o Google usa o **título do anúncio da Shopee até 120 caracteres**, a capa e os primeiros 150 caracteres da descrição; o Google analisa em até 4 dias úteis. Ou seja: o mesmo título vai para a busca do Google sem ser reescrito, e as regras do Google (A2.2) passam a valer para ele | ARGOS A7.11 (página da Shopee lida) | [OFICIAL] | 09/11/2026 | 07/02/2027 |
| A1.12 | **Shopee dentro do ChatGPT no Brasil desde 23/06/2026** (a compra termina no app da Shopee): título e atributos claros e completos passam a valer também ali, onde a pessoa pergunta em frase ("puxador para gaveta de cozinha preto") e não em palavra solta | ARGOS A6.4 (E-Commerce Brasil 23/06/2026) | [SECUNDÁRIA] (imprensa) | 09/11/2026 | 07/02/2027 |

### A2. Google (gente de fora)

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| A2.1 | **Título no resultado da busca do Google:** *"there's no limit on how long a `<title>` element can be"*, mas o Google corta o título *"as needed, typically to fit the device width"*. O Google monta o título a partir do `<title>`, do `<h1>`, do `og:title` e de outros textos da página. Boa prática: texto *"descriptive and concise"*, sem rótulo vago; repetir palavra não ajuda (*"there's no reason to have the same words or phrases appear multiple times"*). A página do produto na Shopee leva o nome do produto nesses campos `[CONFERIR: abrir um anúncio e ver o título da aba]` | Google Search Central, "Title links", atualizada 2025-12-10 | [OFICIAL] | 09/11/2026 | 07/02/2027 |
| A2.2 | **Título no Google Merchant Center (Shopping e Performance Max):** de **1 a 150 caracteres**; *"Os usuários normalmente se atentam apenas aos primeiros 70 caracteres do título"*; *"Coloque as informações mais importantes primeiro"*. **Proibido:** texto promocional (preço, preço promocional, data de promoção, frete, prazo de entrega, informação de tempo, nome da empresa); letras maiúsculas no texto todo ou para dar ênfase (sigla comum pode); símbolos e tags HTML para chamar atenção; caractere estrangeiro para chamar atenção; espaço em branco a mais; palavra estrangeira pouco conhecida. Tamanho e cor também vão nos atributos próprios. Vale para o título que a Shopee manda ao Google (A1.11) e para a loja própria | support.google.com/merchants/answer/6324415 (pt-BR) | [OFICIAL] | 09/11/2026 | 07/02/2027 |

### A3. Mercado Livre (o dono das regras é o TALES)

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| A3.1 | **Limite do título depende do domínio** (tipo de produto): a documentação oficial não escreve número fixo; as secundárias dizem **60 caracteres**; emoji "não pertence ao título"; "frete grátis", "promoção", "melhor preço", "imperdível" são desencorajados; mudar o título não apaga vendas nem reputação, mas pode mudar a relevância; **no catálogo, o título é padronizado pela plataforma** (o APOLO não mexe). Um ERP mostra o erro "Family Name length is over of 60 character" ao exportar | TALES A5.1 (Mercado Livre Developers "User Products", 26/08/2024; Go Smarter, atualizada 11/09/2026); Bling, artigo de ajuda 36447585750423 (só título da busca) | [OFICIAL] (domínio) + [SECUNDÁRIA] (60) `[CONFERIR na tela de edição]` | 09/11/2026 | 07/02/2027 |

### A4. TikTok Shop (o dono das regras é o ORFEU)

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| A4.1 | **Título do produto: 25 a 200 caracteres** (*"Shop titles must be 25-200 characters"*), sem país e sem data na página. O ORFEU tem o limite como `[CONFERIR na Central do Vendedor]` | GoDataFeed, página de reprovação "TikTok product title under 25 character minimum" (sem data) | [SECUNDÁRIA] `[CONFERIR na Central do Vendedor do TikTok Shop]` | 09/11/2026 | 07/02/2027 |
| A4.2 | **Forma no TikTok Shop:** o nome do produto e o atributo principal primeiro, nos primeiros 50 a 70 caracteres; sem MAIÚSCULAS em tudo; emoji com parcimônia; superlativo sem prova ("Best", "Only") e promessa ("100% Free", "Guaranteed Results") arriscados; marca de terceiro só com direito de uso; especificação, cor e promoção vão para a descrição e os atributos | Racklify, publicada 02/08/2026, atualizada 08/10/2026 | [SECUNDÁRIA] | 09/11/2026 | 07/02/2027 |

---

## B. MAPAS DE PALAVRAS (por produto; o que o comprador digita)

Cada mapa é de um produto ou de uma família de produtos, com a data e a fonte de cada palavra. **Palavra sem fonte não entra no título** (prompt, seção 9). O formato:

| Palavra | O que diz (intenção) | De onde veio | Força | Posição ou volume | Vai para |
| :- | :- | :- | :- | :- | :- |
| exemplo | o que é · para quê · onde · medida · quantidade · material · estilo · público · ocasião | relatório do Ads, Palavras-chave mais procuradas, autocompletar, títulos líderes, chat, Google | [OFICIAL] dado da loja / [SECUNDÁRIA] / [ESTIMATIVA] | número do relatório ou posição na lista | título · atributo · variação · descrição · Ads · nenhum |

### B1. Puxadores de móveis (Agelux e lojas novas de puxador) — mapa de partida, **sem dado ainda**

| Palavra | O que diz | De onde veio | Força | Posição ou volume | Vai para |
| :- | :- | :- | :- | :- | :- |
| puxador | o que é | nome do produto em todos os anúncios das lojas | [ESTIMATIVA] | sem dado | título (primeira palavra) |
| puxador de gaveta / puxador para gaveta | o que é + onde | descrição aprovada do Aurora ("Puxador Aurora para gaveta e armário", LEÔNIDAS 8) | [ESTIMATIVA] `[CONFERIR qual das duas formas é a mais digitada]` | sem dado | título (zona de ouro) |
| armário, guarda-roupa, cômoda, cozinha | onde | uso dito na descrição aprovada; os outros são sinônimos de lugar a confirmar | [ESTIMATIVA] | sem dado | título (1 ou 2 com evidência) · descrição |
| kit 10, kit 6 | quantidade | kits do Aurora (LEÔNIDAS 3) | [ESTIMATIVA] | sem dado | título (o kit do anúncio) · variação |
| com parafuso | o que acompanha | o kit vem com parafuso (LEÔNIDAS 3) | [ESTIMATIVA] | sem dado | título se couber · descrição |
| 3 cm | medida | ficha do Aurora (3 cm x 3,5 cm) | [ESTIMATIVA] | sem dado | título · atributo |
| botão, minimalista, moderno | estilo e formato | "formato de botão" (LEÔNIDAS 8); tendência de acabamentos (ARGOS B5.1: champanhe, cobre fosco, ônix escuro, aço escovado) | [ESTIMATIVA] | sem dado | título só com evidência |
| preto, branco, rosa, cinza, dourado | cor | cores do Aurora | [ESTIMATIVA] | sem dado | variação (título só se uma cor for o produto) |

**Para virar mapa de verdade:** o pacote de 3 prints da seção 9.3 do prompt (autocompletar de "puxador", Palavras-chave mais procuradas da categoria, os 10 primeiros títulos da busca "puxador de gaveta") e o relatório de palavras-chave do Shopee Ads da Agelux (A1.8). Reconferir até: **na primeira tarefa de título de puxador**.

---

## C. FONTES, PRAZOS E O QUE O MATHEUS COLA

### C1. Fontes lidas nesta base (datas na parte A)

GoSmarter (`gosmarter.com.br/?p=8475`), Bling (`blog.bling.com.br/seo-shopee/`), UpSeller (`upseller.com/pt/help-doc-article-697`), Cloud Ecommerce (`cloudecomm-website.pages.dev/blog/how-to-write-product-titles-that-dominate-shopee-search-in-2026`), Shopee Channel helpscout (artigo 169), base.com (boas práticas da Shopee, 06/05/2025, sem número nem estrutura: só "título claro, objetivo e com palavras-chave relevantes"), Google Search Central (`developers.google.com/search/docs/appearance/title-link`), Google Merchant Center (`support.google.com/merchants/answer/6324415`), GoDataFeed (reprovação de título do TikTok), Racklify (título do TikTok Shop). A página do MageShop sobre títulos nos marketplaces veio em binário e não foi lida.

### C2. O que só o Matheus consegue trazer (a parte do mapa que a web não dá)

| O que | Onde fica | Força quando chega |
| :- | :- | :- |
| Print do autocompletar da busca para o termo principal (digitar devagar, sem apertar buscar) | App da Shopee no celular | [OFICIAL] (o que aparece), sem volume |
| Palavras-chave mais procuradas da categoria | Central do Vendedor > Informações Gerenciais > Assistente de Vendas | [OFICIAL] |
| Relatório de palavras-chave do Shopee Ads (90 dias) | Shopee Ads > Exportar Dados > palavra-chave | [OFICIAL] dado da loja (o mais forte: busca que virou clique e pedido) |
| Os 10 primeiros títulos da busca do termo principal | Print da busca no app | [SECUNDÁRIA] (mostra concorrência, não demanda) |
| Perguntas do chat e trechos de avaliação com as palavras do comprador | Chat e avaliações (o ARGOS manda) | [VENDEDORES] (fala do comprador) |
| O contador do campo "Nome do produto" | Tela de edição do anúncio | [OFICIAL] (fecha A1.1) |
| Print da busca no celular, para contar onde o título corta | App da Shopee | [OFICIAL] (fecha A1.2) |

### C3. Páginas a abrir no navegador do Matheus e colar (em ordem)

1. A página da Shopee sobre como escrever o nome do produto (Central de Educação do Vendedor, `seller.shopee.com.br/edu`, buscar "nome do produto"): fecha o limite (A1.1) e as proibições.
2. A política de anúncios proibidos e de spam da Shopee com a tabela de pontos (fecha A1.3).
3. A ajuda do Shopee Ads sobre palavras-chave sugeridas (se mostra volume de busca e com que nome).
4. A Central do Vendedor do TikTok Shop, regra do título (fecha A4.1; a página é do ORFEU).

### C4. Prazos de reconferir

Regras de plataforma: 90 dias (próxima: 07/02/2027). Mapas de palavras: 60 dias ou véspera de data grande (11.11, Black Friday, Natal). A régua da Central (E1): sempre que o Thomas mudar `lojasNovas.ts`.

---

## D. AS LOJAS DO MATHEUS E OS TÍTULOS (com data)

| id | Loja | O que se sabe | Fonte | Data |
| :- | :- | :- | :- | :- |
| D1 | Agelux Decoração (Shopee) | Puxadores de móveis impressos em 3D, porta-controles, porta-roteador, vasos, bonecos; cerca de 50 anúncios no Ads; o Puxador Barra (anúncio 58208462067) responde por cerca de um quarto das vendas | ARGOS D1, D2 | 15/10/2026 |
| D2 | Puxador Aurora (Agelux) | Descrição no padrão do LEÔNIDAS desde 29/10/2026; teste de 7 dias acompanhado pela tela Mudanças da Central (29/10 a 05/11). **O título atual não está nesta base** `[CONFERIR: colar o título do anúncio]` | LEÔNIDAS 8; memória do projeto | 09/11/2026 |
| D3 | Loja nova da Shopee (em criação em 09/11/2026) | O Matheus está criando os anúncios de uma loja nova da Shopee pela Central de Lojas (plano "Lojas novas") e acabou de escrever um título lá; **o nome da loja, os produtos e o título** `[CONFERIR]` | Pedido do Matheus, 09/11/2026 | 09/11/2026 |

---

## E. A CENTRAL DE LOJAS EM RESUMO TÉCNICO (o que toca título)

| id | Fato | Onde | Conferido |
| :- | :- | :- | :- |
| E1 | **Régua de parecença entre títulos** (tela "Conferir título", desde a 1.64.0): tira acento, maiúscula, as palavras vazias (de, da, do, das, dos, para, pra, p, com, sem, e, ou, em, no, na, nos, nas, o, a, os, as, um, uma, por, etc, x), palavras de 1 letra e o "s" do fim de palavra com mais de 3 letras (não "ss"); compara **o conjunto de palavras, sem ligar para a ordem**: parecença = 2 × palavras em comum ÷ (palavras de um + palavras do outro). Níveis: **igual ≥ 0,95** ("a Shopee trata como anúncio duplicado (spam)"), **parecido demais ≥ 0,80** ("Reescreva com outras palavras e outra ordem"), **parecido ≥ 0,60** ("Pode usar, com fotos e kits próprios"), **diferente** abaixo. A própria Central diz: *"Régua nossa, não da Shopee"* | `src/lib/regras/lojasNovas.ts` (`palavrasDoTitulo`, `parecenca`, `NIVEL_PARECENCA`, `maisParecidos`, `paresParecidos`) | 09/11/2026 |
| E2 | **Anúncio da loja nova não pode ser igual ao de outra loja** (`ANUNCIO_DIFERENTE`): título *"Escrito do zero, com outra ordem e outras palavras, termo principal no início. Nunca copiar e colar."*; fotos e vídeo de sessão própria; descrição com outra voz e outra ordem dos blocos; kits com outras quantidades ou outra cor em primeiro; SKU com o final da loja | `src/lib/regras/lojasNovas.ts` | 09/11/2026 |
| E3 | **Plural com "es" não é tirado:** a régua só tira o "s" final, então "Puxadores" vira "puxadore" e **não casa com "puxador"** (conta como palavra diferente). Trocar "Puxador" por "Puxadores" baixa a parecença na tela sem mudar o anúncio de verdade: o APOLO não usa isso como truque (prompt 13.4) | Teste do script em 09/11/2026: "Puxador de Gaveta Aurora Kit 10" × "Kit 10 Puxadores Aurora para Gaveta" = 0,80 (parecido demais), × "Kit 10 Aurora Puxador para Gaveta" = 1,00 (igual) | 09/11/2026 |
| E4 | **A tela "Conferir título" ainda não confere** tamanho, zona de ouro, palavra repetida nem palavra proibida: isso é o script do APOLO (pedido ao Thomas em `APOLO_v1_0_pedido_central.md`) | Leitura de `src/app/(sistema)/conferir-titulo/page.tsx` | 09/11/2026 |
| E5 | **Tela Mudanças:** a Central registra a mudança feita num anúncio e compara antes e depois (foi usada no teste da descrição do Aurora, 29/10 a 05/11/2026). É onde a troca de título de quem já vende fica registrada (prompt 16) | Memória do projeto (acompanhamento do Puxador Aurora) `[CONFERIR o nome exato da tela]` | 09/11/2026 |

---

## F. REGISTRO DAS ATUALIZAÇÕES

| Data | O que mudou | Quem |
| :- | :- | :- |
| 09/11/2026 | Primeira base, na criação do APOLO v1.0: 12 itens da Shopee, 2 do Google, 1 do Mercado Livre, 2 do TikTok Shop; mapa de partida dos puxadores (sem dado); régua da Central lida no código; parte G com os limites e as listas do script. Pesquisa: 10 buscas e leituras, 8 páginas abertas e lidas, 1 que veio em binário (MageShop) | DÉDALO v1.20, criando o APOLO |

---

## G. O QUE O SCRIPT LÊ (JSON)

Limites por canal (`max` teto, `min` mínimo, `ouro` a zona de ouro, `curto` abaixo disso o script avisa), as listas de palavras e os exemplos que o `--testar` confere. Quem muda um número aqui muda o item da parte A e roda `python3 APOLO/scripts/conferir_titulo.py --testar`. A lista `marcas` é uma amostra das marcas e personagens que mais aparecem perto dos produtos das lojas; marca que não está na lista também é marca (o MURDOCK decide).

<!-- JSON_APOLO_INICIO -->
```json
{
  "data_da_base": "2026-11-09",
  "canais": {
    "shopee": {"max": 120, "ouro": 50, "curto": 40, "nota": "120 é o teto de trabalho; há fonte que diz 255 (A1.1) [CONFERIR na tela de edição]"},
    "mercadolivre": {"max": 60, "ouro": 40, "curto": 30, "nota": "o limite depende do domínio; 60 nas fontes secundárias (A3.1, TALES)"},
    "tiktok": {"max": 200, "min": 25, "ouro": 50, "curto": 30, "nota": "25 a 200 [SECUNDÁRIA, CONFERIR na Central do Vendedor] (A4.1, ORFEU)"},
    "google": {"max": 150, "ouro": 70, "curto": 40, "nota": "Merchant Center: 1 a 150; a pessoa olha os primeiros 70 [OFICIAL] (A2.2)"},
    "loja": {"max": 120, "ouro": 50, "curto": 30, "nota": "loja própria: o mesmo teto de trabalho da Shopee; o Google corta pela largura da tela (A2.1)"}
  },
  "promocao": ["promoção", "promocao", "oferta", "ofertas", "frete grátis", "frete gratis", "grátis", "gratis", "desconto",
               "barato", "barata", "baratinho", "imperdível", "imperdivel", "queima de estoque", "liquidação", "liquidacao",
               "o melhor", "a melhor", "melhor preço", "melhor preco", "nº 1", "nº1", "número 1", "numero 1", "top 1",
               "mais vendido", "mais vendida", "black friday", "cupom", "brinde", "compre já", "compre ja", "aproveite",
               "últimas unidades", "ultimas unidades", "só hoje", "so hoje", "corre"],
  "aviso": ["original", "garantia", "envio imediato", "pronta entrega", "envio rápido", "envio rapido", "lançamento",
            "lancamento", "exclusivo", "exclusiva", "100%", "premium", "luxo", "top", "perfeito", "perfeita", "incrível",
            "incrivel", "qualidade", "alta qualidade", "super", "mega", "novo", "nova"],
  "promessa": ["atóxico", "atoxico", "inquebrável", "inquebravel", "à prova d'água", "a prova d'agua", "a prova dagua",
               "prova d'água", "impermeável", "impermeavel", "antialérgico", "antialergico", "hipoalergênico",
               "hipoalergenico", "relaxante", "aromaterapia", "terapêutico", "terapeutico", "calmante", "medicinal",
               "antibacteriano", "aprovado pela anvisa", "certificado", "inmetro", "resistente ao sol", "resistente ao calor",
               "aguenta", "suporta até", "suporta ate", "seguro para crianças", "seguro para criancas", "brinquedo"],
  "marcas": ["tok&stok", "tok stok", "tokstok", "ikea", "etna", "leroy merlin", "madeiramadeira", "madeira madeira",
             "camicado", "stanley", "tramontina", "lego", "disney", "marvel", "pixar", "pokemon", "pokémon", "pikachu",
             "stitch", "barbie", "hello kitty", "harry potter", "star wars", "minecraft", "mario", "sonic", "naruto",
             "dragon ball", "one piece", "bluey", "patrulha canina", "nike", "adidas", "apple", "iphone", "samsung",
             "xiaomi", "bambu lab", "shein", "zara", "natura", "boticário", "boticario"],
  "comparacao": ["tipo", "estilo", "similar", "réplica", "replica", "inspirado", "inspirada", "compatível com",
                 "compativel com", "igual ao", "igual a", "modelo da"],
  "siglas": ["MDF", "PLA", "PETG", "ABS", "TPU", "LED", "USB", "RGB", "PVC", "EVA", "3D", "XL", "XXL", "PP", "GG", "MM", "CM", "KG"],
  "parecenca": {"igual": 0.95, "demais": 0.8, "parecido": 0.6},
  "exemplos": [
    {"titulo": "Puxador de Gaveta e Armário Aurora Botão 3 cm Kit 10 com Parafuso", "canal": "shopee", "principal": "puxador de gaveta", "esperado": "OK"},
    {"titulo": "Kit 10 Puxadores Botão para Guarda-Roupa e Cômoda 3 cm Aurora com Parafusos", "canal": "shopee", "principal": "puxador", "esperado": "AVISO"},
    {"titulo": "Puxador de Gaveta e Armário Aurora Botão 3 cm Kit 10 com Parafuso", "canal": "shopee", "principal": "puxador de gaveta", "esperado": "ERRO",
     "outras": ["Agelux;Puxador Aurora Botão 3 cm para Gaveta e Armário Kit 10 com Parafuso"]},
    {"titulo": "Puxador Botão Minimalista 3 cm para Cômoda e Guarda-Roupa Kit 10 Aurora", "canal": "shopee", "principal": "puxador", "esperado": "AVISO",
     "outras": ["Agelux;Puxador de Gaveta e Armário Aurora Botão 3 cm Kit 10 com Parafuso"]},
    {"titulo": "Puxador de Gaveta Aurora 3 cm Kit 10 com Parafuso", "canal": "mercadolivre", "principal": "puxador de gaveta", "esperado": "OK"},
    {"titulo": "Vela Aromática de Soja Caju 180 g Pote de Vidro", "canal": "shopee", "principal": "vela aromática", "esperado": "OK"},
    {"titulo": "Vela", "canal": "tiktok", "principal": "vela", "esperado": "ERRO"}
  ]
}
```
<!-- JSON_APOLO_FIM -->
