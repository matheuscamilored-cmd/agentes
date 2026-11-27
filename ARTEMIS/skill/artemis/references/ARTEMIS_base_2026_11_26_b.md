# ÁRTEMIS · Base viva de 26/11/2026 (b)

Base do `ARTEMIS_v1_3.md` (a de 26/11/2026 inteira, mais a parte D, da célula local; a anterior serviu da v1.0 à v1.2). Fatos que mudam: onde cada público deixa o sinal, o que cada site deixa ler, a regra de dado pessoal e de contato, e de onde veio a ideia. Selos: **[OFICIAL]** página da própria fonte ou lei, lida nesta data; **[SECUNDÁRIA]** blog, imprensa ou ferramenta de terceiro; **[CASA]** decisão da família; **[CONFERIR]** não lido na fonte nesta data, o Matheus ou o MURDOCK confirmam. **Reconferir até 26/02/2027.** Nesta primeira base, nenhuma página de site foi lida pelo agente: o que está aqui é o mapa de onde procurar, marcado `[CONFERIR]` até a primeira caçada de verdade abrir cada um.

---

## A. Onde o sinal aparece (Brasil primeiro)

| # | Fonte | Frente que mais rende | Público | Leitura | Selo |
| :-- | :---- | :---- | :---- | :---- | :---- |
| A1 | Reclame Aqui (página pública da empresa concorrente) | troca, dor | consumidor e pequena empresa que reclama de serviço | Página pública; a leitura automática pode ser recusada: aí `[CONFERIR]` ou o ULISSES com o Matheus. Reclamação traz o primeiro nome e a cidade: **não guardar**, usar só a empresa reclamada e o tipo de dor | [CONFERIR] |
| A2 | Avaliações do Google Maps do concorrente (1 e 2 estrelas) | troca | cliente local | Leitura por página aberta; ficha pública da **empresa** (telefone comercial, site) pode ser canal; o autor da avaliação é pessoa física: não vira contato, vira padrão de dor | [CONFERIR] |
| A3 | Buscador de clientes do Estúdio de Vídeo (Google Maps por categoria e cidade) | momento (sem site, sem agenda online) | negócio local | Lista de empresas vem pronta; a ÁRTEMIS só acrescenta o sinal e a nota | [CASA] |
| A4 | Perguntas e avaliações do Mercado Livre e da Shopee em produto do concorrente | troca, pedido | comprador | Pergunta pública; o perfil do comprador não é contato. Serve para padrão de dor e para o ARGOS e o TALES | [CONFERIR] |
| A5 | Instagram: comentários públicos em posts do concorrente, perfis profissionais ("agenda pelo direct") | pedido, dor, gambiarra | profissional liberal, loja | Perfil profissional público pode ser canal (Direct da conta comercial, pelo Matheus); comentário de pessoa física, só responder ali, pelo Matheus | [CONFERIR] |
| A6 | LinkedIn: posts públicos e vagas | momento (vaga para a função), pedido | empresas (Veloce, Zelo, Linktor) | Sem login não lê quase nada: `[CONFERIR]` ou o ULISSES com o login do Matheus, só leitura, sem conectar com ninguém | [CONFERIR] |
| A7 | Vagas (Gupy, Indeed, sites de carreira) | momento | empresas que contratam "analista de tráfego", "social media", "recepcionista" | Vaga para a função que o produto faz é gatilho forte (empresa está pagando por isso) | [CONFERIR] |
| A8 | Grupos e comunidades **abertos** (Facebook público, Reddit, fóruns de nicho) | pedido, dor | varia | Grupo fechado ou que pede entrada: **fora**. Reddit em português é pequeno; útil para SaaS e público técnico | [CONFERIR] |
| A9 | Avaliações de apps (Google Play, App Store) do concorrente | troca | usuário de app (LifeFit, Zelo) | Avaliação pública; serve muito para padrões e para o encaixe | [CONFERIR] |
| A10 | Hacker News (API Algolia), GitHub (issues e pedidos de recurso) | pedido | público técnico (Linktor) | API oficial aberta | [SECUNDÁRIA] |

## B. Dado pessoal e contato (a confirmar com o MURDOCK)

| # | Ponto | Regra da casa | Selo |
| :-- | :---- | :---- | :---- |
| B1 | Base legal | Prospecção B2B com dado de **empresa** publicado pela própria empresa costuma se apoiar em legítimo interesse (LGPD, art. 7º, IX, e art. 10), com teste de equilíbrio e opção fácil de sair. Pessoa física: só falar onde ela escreveu, sem guardar dado | [CONFERIR] com o MURDOCK |
| B2 | Dado tornado público pelo titular | Pode ser tratado respeitando a finalidade e a boa-fé (LGPD, art. 7º, §§ 3º e 4º); não autoriza montar cadastro nem cruzar fontes | [CONFERIR] com o MURDOCK |
| B3 | Dado sensível | Saúde, religião, política, orientação, origem: nunca usado (LGPD, art. 11) | [CASA] |
| B4 | Menor de 18 | Fora da lista (ECA Digital, base do MURDOCK) | [CASA] |
| B5 | Guardar | Lista com nome de pessoa física fica no caderno de prospecção do Matheus, fora do repositório e do `/mnt/project-files/`; apagar o que não virou conversa em 30 dias | [CASA] |
| B6 | Mensagem não pedida | Uma mensagem por pessoa, sem segunda sem resposta, com saída fácil ("se não fizer sentido, sem problema"); nada em massa (regras das redes contra spam e o limite do WhatsApp Business) | [CASA], regras das redes [CONFERIR] |

## C. De onde veio a ideia (e o que ficou de fora)

| # | Origem | O que é | O que aproveitamos | Selo |
| :-- | :---- | :---- | :---- | :---- |
| C1 | `carolinacherry/claude-first-customer-finder-skill` (MIT, Daniel An), lida inteira em 26/11/2026, conferida pelo DIÓGENES: THOMAS, 0 crítico | Skill que acha os primeiros clientes de uma startup por sinal público | As 5 frentes, a verificação na fonte, a nota ponderada com corte em 50, os estágios, a abertura de 90 palavras. O relatório e o instalador **não** foram copiados | [OFICIAL] (licença lida) |
| C2 | Vídeo do criador que chama a skill de "vendedor farejador" (Instagram, 16/11/2026) | Propaganda da skill (o nome não aparece; deduzido pela descrição) | Nada além da confirmação do pedido | [SECUNDÁRIA] |
| C3 | `RedReplier/agent` | Serviço pago que vigia palavras no Reddit, HN, X, Bluesky e Facebook e dá nota de 0 a 100 | Descartado: manda as palavras e o produto para servidor de terceiro, com conta e login | [SECUNDÁRIA] |
| C4 | `Big-Pi100/vibedollar-skill` | Skill de achar clientes no Reddit | Descartado: só Reddit, pouco público no Brasil | [SECUNDÁRIA] |

## D. A célula local (desde a v1.3)

| # | Ponto | O que vale | Selo |
| :-- | :---- | :---- | :---- |
| D1 | OpenStreetMap: licença | Dados abertos sob a licença ODbL 1.0: pode usar, inclusive para fins comerciais, **com a atribuição** ("© colaboradores do OpenStreetMap", com o link para openstreetmap.org/copyright) em todo relatório ou página que mostre os dados; uma base derivada que for publicada segue a mesma licença. A lista da ÁRTEMIS não é publicada: fica no relatório do Matheus, com a atribuição. O `cidade.py osm-ler` grava a atribuição em toda saída | [CONFERIR] na página openstreetmap.org/copyright |
| D2 | Overpass API e overpass-turbo.eu | Grátis, sem chave e sem conta. O servidor principal é público e pede uso educado (na política dele, algo como até 10 mil consultas e 1 GB por dia): uma consulta por célula, colada pelo Matheus ou pelo ULISSES, nunca em lote. A consulta do `cidade.py` pede no máximo 300 resultados (`out center tags 300`) e 60 s | [CONFERIR] na wiki do OSM (Overpass API, política de uso) |
| D3 | OSM no Brasil | Incompleto fora das capitais e para profissional liberal (psicólogo em consultório costuma não estar no mapa). Célula com menos de 15 empresas: completar com o Buscador de clientes ou com a ficha pública de cada empresa aberta à mão | [CASA], a medir na primeira célula |
| D4 | Google Maps | Os termos da Plataforma Google Maps proíbem raspar ou extrair conteúdo em massa. A casa não raspa: o Buscador usa a API oficial (com a chave do Matheus), e a ficha aberta à mão é leitura comum de página pública | [CONFERIR] nos termos da Plataforma Google Maps; a regra da casa vale de qualquer jeito |
| D5 | Biblioteca de Anúncios do Meta | Pública: mostra os anúncios ativos de qualquer página no Facebook e no Instagram, com o texto e o link de destino. É dali que sai a promessa do anúncio (`anuncio_promessa`) | [CONFERIR] em facebook.com/ads/library |
| D6 | Central de Transparência de Anúncios do Google | Pública: anúncios do Google por anunciante ou domínio, com o texto. Mesmo uso da D5 | [CONFERIR] em adstransparency.google.com |
| D7 | Leitura do site por regra | O `cidade.py site` lê só a página que o Matheus ou o ULISSES salvou; não abre link, não roda o JavaScript da página (o texto do script não conta) e não guarda o número de telefone, só se ele está no topo | [CASA] |
| D8 | De onde veio | Skills `find-local-clients` e `pitch-the-fix` da Boring Marketing (`boringmarketer/boring-marketing-skills`, licença MIT, commit `bd5aaed` de 17/11/2026, lidas em quarentena em 26/11/2026): a célula, a nota de perdendo cliente por etapa, a faixa de pode pagar, quem fica de fora, a mensagem de um conserto só com prova e plano de medir, e o cardápio de 14 consertos (traduzido, com crédito). Do HARVEY (`ethanplusai/harvey`, AGPL): só as ideias da lista pelo OpenStreetMap e da leitura do site por regra, nenhum código. O que a casa mudou: até 90 palavras (o original deixa umas 120), **nenhum acompanhamento** (o original manda mais dois, no dia 3 ou 4 e no dia 9 ou 10), nada de caçar o e-mail do dono, nenhum valor de perda inventado, Brasil e português | [OFICIAL] (licença MIT lida na cópia em quarentena) |

