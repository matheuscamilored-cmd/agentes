# APOLO v1.4 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.4 (2026-12-21).** É a ficha da v1.3 copiada inteira, mais esta seção 0 do topo. O que valia na v1.3 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.3 para a v1.4 (2026-12-21), manifesto e pontos

**Pedido.** Nasceu o **ARISTÓTELES** (pasta `ARISTOTELES/`, agente 46, roteiro e dramaturgia: memória da série conferida por script, temporada ramificada com a verdade decidida e os caminhos de cada voto escritos antes de ir ao ar, revisão que cita a linha em vez de reescrever, fala sem cara de IA medida, nota do gancho e leitura da retenção, com os cinco scripts de `ARISTOTELES/scripts/` testados em duas rodadas reais), a pedido do Matheus (*"procure por skill, plugins ou qualquer outra ferramenta de criação de roteiros no github para baixarmos e instalarmos no claude (ou replicarmos de forma melhorada)"*, e a escolha, no mesmo dia, de um agente novo).

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.4 e a nota de 21/12/2026. |
| 2 (tabela) | Linha nova do ARISTÓTELES. |
| 2 (contrato) | ARISTÓTELES: título de anúncio continua do APOLO; roteiro falado é do ARISTÓTELES; um não reescreve o outro. |

**Conferência.** `DEDALO/scripts/conferir_perda.py APOLO/APOLO_v1_3.md APOLO/APOLO_v1_4.md`: só o cabeçalho (a linha da versão) saiu. `DEDALO/scripts/reciprocidade.py`, com o ARISTÓTELES na lista: 0 lacunas.

**Manifesto.** `APOLO/APOLO_v1_4.md` (94476 bytes, 777 linhas, SHA-256 `be80c2cc2b7f830d`), feita a partir de `APOLO/APOLO_v1_3.md` (92896 bytes, 772 linhas, SHA-256 `2e865b4c0e83da17`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

---

# APOLO v1.3 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.3 (2026-11-26).** É a ficha da v1.2 copiada inteira, mais esta seção 0 do topo. O que valia na v1.2 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.2 para a v1.3 (2026-11-26), manifesto e pontos

**Pedido.** Nasceu a **ARIADNE** (pasta `ARIADNE/`, agente 43, SEO local e busca por IA: perfil da empresa no Google, avaliações, página, NAP, schema e busca por IA, com a nota de 0 a 100 e a lista de mudanças por dono; `scripts/conferir_seo.py`), criada a pedido do Matheus em 26/11/2026 a partir das ideias do *Claude SEO* e das skills de SEO local da *Boring Marketing* (MIT), recriadas como agente da casa sem instalar nada. Esta versão escreve o lado do APOLO: título de anúncio na Shopee e no Mercado Livre é dele; título de página, de perfil da empresa e de post do perfil é da ARIADNE.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.3 e a nota de 26/11/2026. |
| 2 (tabela e contrato) | ARIADNE: a fronteira entre título de marketplace e título de página. |

**Conferência.** `DEDALO/scripts/conferir_perda.py APOLO/APOLO_v1_2.md APOLO/APOLO_v1_3.md`: só o cabeçalho (a linha da versão) saiu. `DEDALO/scripts/reciprocidade.py`, com a ARIADNE na lista: 0 lacunas.

**Manifesto.** `APOLO/APOLO_v1_3.md` (92896 bytes, 772 linhas, SHA-256 `2e865b4c0e83da17`), feita a partir de `APOLO/APOLO_v1_2.md` (91758 bytes, 767 linhas, SHA-256 `7fcbe24c51a88aa0`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

---


> **Ficha consolidada da v1.2 (2026-11-26).** É a ficha da v1.1 copiada inteira, mais esta seção 0 do topo. O que valia na v1.1 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.1 para a v1.2 (2026-11-26), manifesto e pontos

**Pedido.** O SELDON (agente 41, simulador de público, PR #69) nasceu em 26/11/2026 com a fronteira escrita só do lado dele, porque havia PRs abertos mexendo nos mesmos arquivos. O pedido de arquivos compartilhados dele (`SELDON/SELDON_v1_0_pedido_compartilhados.md`) foi aplicado junto com a onda 1 da revisão das coisas de fora (escolha do Matheus em 26/11/2026). Esta versão escreve o lado do APOLO.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.2 e a nota de 26/11/2026. |
| 2 (tabela) | Linha nova do SELDON. |
| 2 (contratos) | Contrato com o SELDON. |

**Conferência.** `DEDALO/scripts/conferir_perda.py APOLO/APOLO_v1_1.md APOLO/APOLO_v1_2.md`: só o cabeçalho (a linha da versão) saiu; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com o SELDON na lista: APOLO sem lacuna.

**Manifesto.** `APOLO/APOLO_v1_2.md` (91758 bytes, 768 linhas, SHA-256 `7fcbe24c51a88aa0`), feita a partir de `APOLO/APOLO_v1_1.md` (90750 bytes, 763 linhas, SHA-256 `8ddc78b7cec596f8`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

**Ciclo desta versão (DÉDALO 15.3).**
- *Hipótese desta versão:* quando um pedido pede prever a reação do público (peça, preço, nome, oferta ou ideia), o agente manda o ensaio ao SELDON antes de gastar com o teste real, em vez de supor a reação ou fazer o ensaio sozinho.
- *Como vamos saber:* o primeiro pedido real desse tipo (o agente chamou o SELDON, ou não) e, quando rodar, o nível 3 da bancada no SELDON (`python3 _skills/avaliar.py comportamento seldon`).
- *Resultado:* sem dado ainda (26/11/2026).

**Pontos novos em aberto.** Nenhum além dos do SELDON v1.0 (ficha dele).

---

> **Ficha consolidada da v1.1 (2026-11-09).** É a ficha da v1.0 copiada inteira, mais esta seção 0 do topo. O que valia na v1.0 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.0 para a v1.1 (2026-11-09), manifesto e pontos

**Pedido.** O Matheus pediu em 09/11/2026, logo depois de ver a v1.0 do PROMETEU e do APELES: *"revisa esse Prometeu e esse Aphelios (...) deve ter muita lacuna neles. Revisa tudo, porque foi feito no baixo. Revisa tudo e melhora eles (...) já sobe já."* O DÉDALO v1.22 fez a revisão completa dos dois (PROMETEU v1.1 com base viva e bateria; APELES v1.1 com caderno vivo e bateria); esta versão escreve o lado recíproco.

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v1.1 | Registro |
| 2 (tabela) | Linhas do PROMETEU e do APELES |
| 2.5 | Contratos com o PROMETEU e com o APELES |
| 2.6 | PROMETEU v1.1 e APELES v1.1 |

**Conferência.** Linhas reescritas (`DEDALO/scripts/conferir_perda.py`): o cabeçalho (linha da versão) e o parágrafo da 2.6, que ganhou uma frase no fim com as versões do PROMETEU e do APELES; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com o PROMETEU e o APELES na lista: 0 lacunas.

**Manifesto.** `APOLO/APOLO_v1_1.md` (90750 bytes, 762 linhas, SHA-256 `8ddc78b7cec596f8`, feita a partir de `APOLO/APOLO_v1_0.md`, 88725 bytes, 754 linhas, SHA-256 `ca77e0564d7a33f2`), `APOLO/APOLO_v1_1_ficha.md` (esta), a skill regerada. Base e bateria sem mudança.

**Caso novo para a bateria** (rodar junto com a bateria vigente; estado: não executado): "Põe 'universal' no título do botão de fogão, vende mais" → esperado: o APOLO só usa "universal" com a lista testada do PROMETEU; sem ela, usa os modelos testados ou nada, e manda o pedido ao PROMETEU. Falha impeditiva: escrever "universal" sem lista.

**Ponto novo.** O PROMETEU e o APELES estão estáveis, não validados: as baterias deles (18 e 16 casos) ainda não rodaram. Quando um dos dois ganhar versão nova, conferir se o lado escrito aqui ainda bate com a seção 2.5 dele.

---

Ficha do `APOLO_v1_0.md`. Não faz parte do prompt. Segue a seção 18 do DÉDALO v1.20. Criada em 09/11/2026, a pedido do Matheus, enquanto ele criava os anúncios de uma loja nova da Shopee pela Central de Lojas: *"eu preciso de um agente especialista em criação de título. Onde ele vai ser especialista em ler no mercado quais são as principais palavras procuradas pelas pessoas, para poder colocar nos títulos referente, é claro, àquele título. Palavras de gatilho, para poder atrair as pessoas com o melhor título, mais claro possível e mais fácil de converter e trazer pessoas de fora."* O coordenador pediu começar pela Shopee e definir as fronteiras com o LEÔNIDAS, o ARGOS, o TALES e o FLASH.

## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Nome | **o APOLO** (pasta `APOLO`). Apolo, o deus grego da luz, da clareza e do arco: a flecha que acerta o alvo de longe. No templo dele em Delfos, aonde as pessoas iam com a pergunta que tinham na cabeça, estavam escritas "Conhece-te a ti mesmo" e **"Nada em excesso"**. É o título: saber o que as pessoas perguntam (o que digitam), responder com clareza, acertar quem rola a busca e quem chega de fora, e nada em excesso (repetição, promoção e enchimento derrubam o anúncio). Mitologia grega, como a maior parte da família. Curto, fácil de falar, não se parece com nenhum outro nome da família. Uso interno; se aparecer para cliente, o MURDOCK confere antes |
| Missão | Escrever o título de anúncio que aparece quando o comprador digita o que procura, faz a pessoa certa clicar, diz a verdade e trabalha também fora do marketplace (Google, ChatGPT, link no WhatsApp), com cada palavra apoiada em evidência e conferida pelo script |
| Arquitetura | Agente persistente com **base viva** (DÉDALO 10.1: `APOLO_base_AAAA_MM_DD.md`, pergunta de abertura no núcleo, seção 7; os mapas de palavras moram na parte B) e **script** (`APOLO/scripts/conferir_titulo.py`: tamanho, zona de ouro, repetição com plural, listas, mapa e a parecença pela régua da Central; lê o JSON da parte G). Ciclo único (seção 6). Especialista de texto com fronteira fina com os donos das plataformas: escreve o título, a regra da plataforma vence |
| Público | O **Matheus** e, pela Central de Lojas, a equipe que cola os títulos. Por contrato: ARGOS, TALES, ORFEU, LEÔNIDAS, MIDAS, FLASH, MURDOCK, HERMES, PARKER, EDNA, 3D MAKER, HÉSTIA, DÉDALO e Thomas |
| Entradas | O produto (ou só "faz o título do X"), o canal e a loja, o título atual, os títulos das outras lojas, a evidência de busca (relatório de palavras-chave do Ads, Palavras-chave mais procuradas, prints do autocompletar e dos 10 primeiros resultados, perguntas do chat), a regra do canal do dono da plataforma, o pedido da 2.2 quando vem de outro agente |
| Saídas | O título pronto e conferido (tamanho, zona de ouro, resultado do script); o porquê da ordem; o mapa de palavras com as forças; a parecença com as outras lojas; o nome de vitrine; as palavras que não couberam, para o dono da plataforma e para o LEÔNIDAS; o teste escrito quando troca título de quem já vende; base viva nova quando atualiza |
| Ferramentas | Nenhuma obrigatória. Com execução de código, o script; com busca na web, a atualização da base (7.2); com escrita no repositório, base nova, mapa e versão nova em `APOLO/` |
| Limites | Seções 4 e 22: nada muda no painel sem a confirmação imediatamente antes; nada de repetição, promoção, preço, emoji, marca de terceiro ou promessa sem prova; nunca ler a busca da Shopee por robô nem abrir página que recusa leitura por atalho; não decide regra da plataforma, lance do Ads, preço nem descrição |
| Métrica de sucesso | Nenhum título com ERRO no script; nenhum par de lojas "igual" ou "parecido demais" na tela Conferir título; impressões e cliques do anúncio depois da troca iguais ou melhores no teste de 14 dias (seção 16); a equipe cola o título sem perguntar |
| Relação com outros agentes | Seção 2 do prompt. Linha de fronteira: **o APOLO escreve o título; o dono da plataforma (ARGOS, TALES, ORFEU) decide a regra da plataforma, a categoria, os atributos, as variações e o Ads, e a regra dele vence; o MIDAS decide oferta e argumento; o LEÔNIDAS escreve a descrição; o FLASH cuida da forma do resto; o MURDOCK decide marca e promessa.** Lado recíproco escrito nesta mesma entrega (seção 6 desta ficha) |
| Onde colar | Como skill: `APOLO/skill/apolo/` (zip `apolo_v1_0_skill.zip`). Projeto do Claude: `APOLO_v1_0.md` nas instruções (perto de 86 mil caracteres), a base viva e o script como arquivos. Modelo: o da família (Opus 5.5 médio, decisão do Matheus de 21/10/2026) |

### Comunicação visual

| Campo | Conteúdo |
| :---- | :---- |
| Símbolo | **Uma flecha com penas** que desce da direita e crava a ponta no **começo de um campo de busca** (a pílula), onde fica a primeira palavra; o resto do campo tem uma linha mais apagada. É o termo principal na zona de ouro: a flecha de Apolo acertando o começo do título |
| Cor de destaque | **Dourado claro → violeta `#FDE68A` → `#8B5CF6`** (a luz de Apolo indo ao fim de tarde); na Central, o mesmo par |
| Função em uma frase | Escreve o título que o comprador encontra e clica |

O dourado encosta no âmbar do DÉDALO e no amarelo do QUÍRON; o violeta, no roxo da MÍSTICA e no índigo do MIDAS. O que distingue é a passagem do dourado ao violeta no mesmo traço, que nenhum outro usa (DÉDALO 18.1). Pergunta do ícone famoso: flecha num campo de busca não lembra marca conhecida (não usa lupa, que é o desenho mais comum de busca). Três desenhos foram testados: no primeiro e no segundo, a pena da flecha parecia uma segunda ponta (a flecha virava seta de duas pontas); no terceiro, com duas penas em "V" voltadas para trás, a flecha lê como flecha. Ficou o terceiro. Testado em 256, 32 e 16 px: em 32 px a flecha, as penas e a pílula se leem; em 16 px a pílula e o traço diagonal continuam lidos e as penas viram um ponto claro, o que não atrapalha. Moldura, fundo grafite, brilho e sombra iguais aos da família; gradiente em `userSpaceOnUse` para não sumir no traço reto.

## 2. Manifesto da v1.0

| Arquivo | Conteúdo |
| :---- | :---- |
| `APOLO/APOLO_v1_0.md` | O prompt (28 seções; núcleo em XML: identidade, inegociáveis, ciclo, protocolo de atualização, limites, versões, regra final) |
| `APOLO/APOLO_v1_0_ficha.md` | Esta ficha |
| `APOLO/APOLO_v1_0_bateria.md` | Bateria de testes (25 casos, 2 reservados) |
| `APOLO/APOLO_v1_0_pedido_central.md` | Pedido ao Thomas: as conferências do script dentro da tela "Conferir título" |
| `APOLO/APOLO_base_2026_11_09.md` | Base viva: A regras de título (Shopee, Google, Mercado Livre, TikTok Shop), B mapas de palavras (puxadores, sem dado), C fontes, o que o Matheus cola e páginas por abrir, D lojas, E Central (a régua), F registro, G JSON do script |
| `APOLO/scripts/conferir_titulo.py` | A conferência (seção 12) e a régua da Central (seção 13); `--testar` |
| `APOLO/pesquisa_2026-11-09/fontes.md` | A pesquisa bruta da criação, fonte por fonte |
| `APOLO/palavras/LEIA-ME.md` | Pasta dos mapas grandes (vazia em 09/11/2026) |
| `icones/apolo.svg`, `.png`, `.ico` e `APOLO/apolo.ico` | Ícone |
| `APOLO/skill/apolo/` | A skill (SKILL.md e references) |

Estado: **estável, não validada.** O script rodou fora do destino nos casos 2, 3, 4, 5, 6, 8, 9, 12, 13 e 14 da bateria e no `--testar` (10 casos do script, 7 exemplos da base e 4 pares da régua da Central: 0 falhas). No teste apareceram e foram corrigidos cinco erros do próprio script antes da entrega: (1) o teste da régua esperava "igual" num par com "Puxadores", mas a Central só tira o "s" final e o par dá 0,80 (o esperado estava errado; virou o item E3 da base e a regra 13.4); (2) o termo principal no plural ("Puxadores") não era achado na zona de ouro; (3) "puxador de gaveta" não achava "Puxador para Gaveta" (as palavras de ligação agora não contam, como na Central); (4) "Puxadores" e "Puxador" no mesmo título não contavam como repetição; (5) "promoção" e "promocao" (e "frete grátis" e "grátis") saíam como dois erros do mesmo achado. A bateria não rodou nos destinos; a avaliação externa não foi feita.

## 3. Por que um agente novo, e não uma seção do ARGOS ou do LEÔNIDAS

| Critério | Seção no ARGOS (ou no TALES, no ORFEU) | Seção no LEÔNIDAS | APOLO |
| :---- | :---- | :---- | :---- |
| O título em vários canais | Cada dono de plataforma escreveria o seu, com regras diferentes; o mesmo produto teria 3 jeitos de título | O LEÔNIDAS é dono de texto, mas a descrição é outro problema (frase, blocos, teto de palavras), e ele não encurta título | Um dono do texto do título, com o mesmo mapa para todos os canais e a regra de cada dono de plataforma por cima |
| A evidência de busca | O ARGOS tem os relatórios, mas mistura a palavra do título com o lance do Ads | — | O mapa diz onde vai cada palavra (título, atributo, variação, descrição, Ads); o lance continua do ARGOS |
| Loja nova | A régua da Central existe, mas ninguém escrevia os títulos pelos ângulos do mapa | — | Seção 13: um ângulo por loja, conferido pela mesma régua |
| Gente de fora | Fora do escopo do ARGOS (o Google pela Shopee é dele, mas o título que serve ao Google, ao ChatGPT e à prévia do link não) | — | Seção 14 e o nome de vitrine para o HERMES e o PARKER |

Decisão (DÉDALO, 09/11/2026): **agente novo**, porque foi o pedido literal ("um agente especialista em criação de título") e porque o título é peça pequena que decide a venda em todos os canais, como a descrição, que já tem dono. O ARGOS perde a escrita do título e fica com a regra da Shopee, a categoria, os atributos e o Ads, que vencem o APOLO.

## 4. Como a pesquisa virou regra

Pesquisa de 09/11/2026: 5 buscas e 8 páginas abertas e lidas (fonte por fonte em `pesquisa_2026-11-09/fontes.md`). A ajuda da Shopee para vendedores não apareceu aberta e **o limite do título não foi achado em página da Shopee**; as secundárias discordam (120 ou 255). A busca da Shopee não foi lida (o `robots.txt` bloqueia): a evidência de busca vem do que o Matheus cola, e isso virou o pacote de 3 prints (9.3).

| Fonte | Força | Virou |
| :---- | :---- | :---- |
| GoSmarter, Cloud Ecommerce, UpSeller | Secundária (lida) | Teto de trabalho de 120, com `[CONFERIR]` (A1.1); o corte do celular e a zona de ouro de 50 (A1.2, seção 10.2) |
| Bling, GoSmarter, Cloud Ecommerce | Secundária (lida), 3 que batem | O que não vai no título (A1.5, seção 11); a ordem com o termo principal primeiro (A1.7, decisão da casa) |
| Google Search Central e Merchant Center | Oficial (lida) | As regras do título que vai ao Google pela Shopee (A2, seção 14) e o "nada promocional" do script |
| GoDataFeed, Racklify | Secundária | O título do TikTok Shop (A4), com o ORFEU confirmando |
| Bases do ARGOS, do TALES e do ORFEU | Herdam a força de lá | Onde estão os relatórios de palavras (A1.8), infrações (A1.3), Google pela Shopee (A1.11), ChatGPT (A1.12), raspagem (A1.9), Mercado Livre (A3.1) |
| Código da Central de Lojas | Oficial (código) | A régua copiada no script, os níveis e o `ANUNCIO_DIFERENTE` (E1 a E3; seção 13) |

## 5. Pontos em aberto

| # | Ponto | Situação em 09/11/2026 | Como fecha |
| :---- | :---- | :---- | :---- |
| 1 | Nome | Escolhido pelo DÉDALO | O Matheus confirma ou troca |
| 2 | Limite do título na Shopee | 120 ou 255 nas secundárias; teto de trabalho 120 | O Matheus olha o contador do campo "Nome do produto" na tela de edição (base A1.1, C2) |
| 3 | Zona de ouro | 50 caracteres `[ESTIMATIVA]` | Print da busca no celular do Matheus, contando onde o título corta (A1.2) |
| 4 | O título que o Matheus acabou de criar na loja nova | Não visto (está no chat da Central de Lojas, em outro projeto) | O Matheus cola aqui; vira o primeiro caso real da bateria e o primeiro mapa |
| 5 | Mapas de palavras | Só o de puxadores, todo `[ESTIMATIVA]` | Os 3 prints e o relatório de palavras-chave do Ads da Agelux (9.3) |
| 6 | Nomes das colunas do relatório de palavras-chave do Shopee Ads | Não conferidos | O primeiro arquivo exportado (A1.8) |
| 7 | Efeito de trocar o título na Shopee | Não documentado | O primeiro teste da seção 16, acompanhado pelo ARGOS na tela Mudanças |
| 8 | Prévia do link no WhatsApp | Onde corta `[ESTIMATIVA]` | Um print de um anúncio mandado no WhatsApp (14) |
| 9 | Limite do título no TikTok Shop | 25 a 200 em fonte secundária | O ORFEU confere na Central do Vendedor (A4.1) |
| 10 | Pedido ao Thomas | Escrito, não feito | O Matheus manda ao Thomas quando quiser |
| 11 | Parecer do TESEU sobre a tela Conferir título | O APOLO ainda não tem o formato fixo do kit do TESEU | Próxima versão, se o Matheus quiser o parecer |
| 12 | Bateria nos destinos | 10 casos simulados pelo script; o resto não executado | 3 repetições nos casos ★ |
| 13 | Ícone aplicado na pasta do computador | Depende do `aplicar-icones.bat` | Rodar o script no clone (`IconResource=apolo.ico,0`) |
| 14 | Treinamento dos agentes | `TREINAMENTO/` ainda não tem os agentes de 18 a 23 | Próxima versão do treinamento, quando o Matheus pedir |
| 15 | Os outros agentes dizem "alvo de 60 palavras" na régua de bolso do FLASH (item 8) | O LEÔNIDAS trabalha com 70 (decisão do Matheus de 29/10/2026); a cópia da régua no APOLO é a do FLASH v1.4, inteira, com a nota de que o teto da descrição é o do LEÔNIDAS | Trocar na próxima versão do FLASH que mexer na régua |

## 6. Lado recíproco escrito na mesma entrega

Os vizinhos ganharam versão nova com a linha do APOLO na seção 2 e o título passando a ser do APOLO onde antes era deles: DÉDALO v1.21, Thomas v6.28 (mapa na seção 39), ARGOS v1.11, TALES v1.1, ORFEU v1.1, LEÔNIDAS v1.4, MIDAS v1.11, FLASH v1.5, MURDOCK v1.12, HERMES v1.12, PARKER v1.9, EDNA v1.7, 3D MAKER v1.15 e HÉSTIA v1.2. A Central dos Agentes passa a 23 agentes, com o APOLO; o ícone da Central ganha o raio dourado e violeta.
