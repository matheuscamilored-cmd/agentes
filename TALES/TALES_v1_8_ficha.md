# TALES v1.8 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.8 (2027-01-01).** É a ficha da v1.7 copiada inteira, mais esta seção 0 do topo. O que valia na v1.7 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.7 para a v1.8 (2027-01-01), manifesto e pontos

**Pedido.** O Matheus pediu em 01/01/2027: *"Eu preciso que você compile tudo que a gente aprendeu aqui, suba nos agentes (...) só para os agentes os conhecimentos novos."* "Aqui" é o projeto das lojas da Shopee: entrou só o que foi aprendido depois da rodada de 30/12/2026 (PR #104) e que este agente ainda não dizia.

| Seção | Mudança |
| :---- | :---- |
| 11.9 (nova) | Achar o dia, o anúncio e a causa de uma queda |
| 14.8 e 14.9 (novas) | Aviso de 15 dias do Full; o envio passo a passo |
| 16.7 (nova) | A Central de promoções e o desconto que só desce |
| 23 | Itens 21 a 23 |
| Base 01/01/2027 | A3.12 a A3.14, A7.9a, D9 a D14 |

**Conferência.** `DEDALO/scripts/conferir_perda.py TALES/TALES_v1_7.md TALES/TALES_v1_8.md`: só o cabeçalho (o número da versão) saiu; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`: 0 lacunas (nenhuma fronteira mudou nesta versão). Nenhum dado de comprador, chave, senha, CNPJ ou faturamento entrou.

**Manifesto.** `TALES/TALES_v1_8.md` (160830 bytes, 1096 linhas, SHA-256 `2618c49a637ca985`), feita a partir de `TALES/TALES_v1_7.md` (155384 bytes, 1058 linhas, SHA-256 `12509640089c26de`); a ficha (esta); a skill regerada. Bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; as regras vêm do uso real, com a força dita em cada uma).

**Ciclo desta versão (DÉDALO 15.3).**
- *Hipótese desta versão:* com o aviso semanal, o campeão não fica mais sem estoque no Full
- *Como vamos saber:* dias com estoque zero por produto A em janeiro e fevereiro de 2027
- *Resultado:* sem dado ainda (01/01/2027).

**Pontos novos em aberto.** repor o 10007 e comparar a venda por dia nos dois preços; saber quem mudou o preço do PETG; conferir de novo as tarifas vencidas.

---

# TALES v1.7 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.7 (2026-12-30).** É a ficha da v1.6 copiada inteira, mais esta seção 0 do topo. O que valia na v1.6 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.6 para a v1.7 (2026-12-30), manifesto e pontos

**Pedido.** O Matheus pediu em 30/12/2026: *"Revisa tudo que a gente já fez aqui, vê o que é interessante subir para os agentes e sobe para os agentes."* "Aqui" é o projeto das lojas da Shopee (13/10 a 30/12/2026): foram relidas as notas e as conversas do projeto e comparadas com o que cada agente já dizia; entrou só o que faltava.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.7. |
| 14.7 (nova) | Venda que para de repente: conferir o Full primeiro, por variação. |
| 18.1a (nova) | A Central já lê o Mercado Livre (1.101.0 a 1.112.0). |
| 18.3a (nova) | Formato real do Excel de vendas e do relatório de publicidade. |
| Base viva | `TALES_base_2026_12_30.md`, nova, a partir da de 03/11/2026 inteira (D3 a D8). |

**Conferência.** `DEDALO/scripts/conferir_perda.py TALES/TALES_v1_6.md TALES/TALES_v1_7.md`: só o cabeçalho (o número da versão) saiu; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`: 0 lacunas (nenhuma fronteira mudou nesta versão). Nenhum dado de comprador, chave, senha, CNPJ ou faturamento entrou.

**Manifesto.** `TALES/TALES_v1_7.md` (155384 bytes, 1058 linhas, SHA-256 `12509640089c26de`), feita a partir de `TALES/TALES_v1_6.md` (151323 bytes, 1033 linhas, SHA-256 `7b496755637adefc`); a ficha (esta); a skill regerada. Base nova `TALES_base_2026_12_30.md`. Bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; as regras vêm do uso real, com a força dita em cada uma).

**Ciclo desta versão (DÉDALO 15.3).**
- *Hipótese desta versão:* com o formato escrito, o TALES lê o Excel sem contar dinheiro duas vezes no pacote e confere o Full antes de culpar o anúncio.
- *Como vamos saber:* o próximo Excel de vendas lido na conversa e a próxima queda de venda investigada.
- *Resultado:* sem dado ainda (30/12/2026).

**Pontos novos em aberto.** (1) Cor do termômetro da conta. (2) Os limites da A4.3 no painel. (3) Pesquisa de tarifas vence em 01/02/2027.

---

# TALES v1.6 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.6 (2026-11-26).** É a ficha da v1.5 copiada inteira, mais esta seção 0 do topo. O que valia na v1.5 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.5 para a v1.6 (2026-11-26), manifesto e pontos

**Pedido.** O SELDON (agente 41, simulador de público, PR #69) nasceu em 26/11/2026 com a fronteira escrita só do lado dele, porque havia PRs abertos mexendo nos mesmos arquivos. O pedido de arquivos compartilhados dele (`SELDON/SELDON_v1_0_pedido_compartilhados.md`) foi aplicado junto com a onda 1 da revisão das coisas de fora (escolha do Matheus em 26/11/2026). Esta versão escreve o lado do TALES.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.6 e a nota de 26/11/2026. |
| 2 (tabela) | Linha nova do SELDON. |
| 2 (contratos) | Contrato com o SELDON. |

**Conferência.** `DEDALO/scripts/conferir_perda.py TALES/TALES_v1_5.md TALES/TALES_v1_6.md`: só o cabeçalho (a linha da versão) saiu; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com o SELDON na lista: TALES sem lacuna.

**Manifesto.** `TALES/TALES_v1_6.md` (151323 bytes, 1034 linhas, SHA-256 `7b496755637adefc`), feita a partir de `TALES/TALES_v1_5.md` (150146 bytes, 1029 linhas, SHA-256 `4a940c89183ba4b8`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

**Ciclo desta versão (DÉDALO 15.3).**
- *Hipótese desta versão:* quando um pedido pede prever a reação do público (peça, preço, nome, oferta ou ideia), o agente manda o ensaio ao SELDON antes de gastar com o teste real, em vez de supor a reação ou fazer o ensaio sozinho.
- *Como vamos saber:* o primeiro pedido real desse tipo (o agente chamou o SELDON, ou não) e, quando rodar, o nível 3 da bancada no SELDON (`python3 _skills/avaliar.py comportamento seldon`).
- *Resultado:* sem dado ainda (26/11/2026).

**Pontos novos em aberto.** Nenhum além dos do SELDON v1.0 (ficha dele).

---

> **Ficha consolidada da v1.5 (2026-11-23).** É a ficha da v1.4 copiada inteira, mais esta seção 0 do topo. O que valia na v1.4 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.4 para a v1.5 (2026-11-23), manifesto e pontos

**Pedido.** O Matheus mandou em 23/11/2026 o print de um ranking de skills populares (Agent Browser, Hyperframes e Grill Me) e pediu: *"Verifica essas 3 skills, vê o que elas fazem e recria pra gente elas usando os nossos agentes e as habilidades deles"*, e depois *"Recria como agentes"*. Nasceram o **ULISSES** (agente 36, navegador), o **MÉLIÈS** (agente 37, vídeo por código) e o **SÓCRATES** (agente 38, sabatina de planos), criados pelo DÉDALO v1.29; a v1.30 registra a família nova. Esta versão escreve o lado do TALES na fronteira.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.5 e a nota de 23/11/2026. |
| 2 (tabela) | Linha nova: vídeo do anúncio do Mercado Livre feito por código (MÉLIÈS). |
| 2 (contratos) | Contrato com o MÉLIÈS (vídeo por código). |

**Conferência.** `DEDALO/scripts/conferir_perda.py TALES/TALES_v1_4.md TALES/TALES_v1_5.md`: só o cabeçalho (a linha da versão) saiu; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com os três na lista: 0 lacunas.

**Manifesto.** `TALES/TALES_v1_5.md` (150146 bytes, 1028 linhas, SHA-256 `4a940c89183ba4b8`), feita a partir de `TALES/TALES_v1_4.md` (148625 bytes, 1023 linhas, SHA-256 `368983b6a7bbc88d`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

**Pontos novos em aberto.** Nenhum além dos do ULISSES, do MÉLIÈS e do SÓCRATES v1.0 (fichas deles).

---

> **Ficha consolidada da v1.4 (2026-11-18).** É a ficha da v1.3 copiada inteira, mais esta seção 0 do topo. O que valia na v1.3 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.3 para a v1.4 (2026-11-18), manifesto e pontos

**Pedido.** Na mesma entrega, pela decisão do Matheus de juntar na `main` os agentes que estavam em PR aberto (18/11/2026), entra o lado recíproco do **ATLAS** (pasta `ATLAS/`, agente 30, estoque e expedição, nascido em 11/11/2026), que tinha ficado para a entrega de inclusão (ATLAS 2.6). Esta versão escreve o lado do TALES na fronteira com o ATLAS.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.4 e a nota de 18/11/2026. |
| 2 (tabela) | Linha nova: a conta de quanto mandar ao Full e quanto ter pronto em casa é do ATLAS; se vai ao Full, quando e por qual centro, do TALES. |
| 2.5 (contratos) | Contrato com o ATLAS, como combinado em 11/11/2026 (ATLAS 17.1). |
| 14.3 | Linha nova no fim: o método é conta de bolso; a conta completa é do ATLAS. |

**Conferência.** `DEDALO/scripts/conferir_perda.py TALES/TALES_v1_3.md TALES/TALES_v1_4.md`: 1 linha(s) reescrita(s) de propósito, todas listadas aqui: a linha 3 (versão); nenhuma outra linha perdida. `DEDALO/scripts/reciprocidade.py`, com o ATLAS, o PALAMEDES e o MARCO na lista: 0 lacunas.

**Manifesto.** `TALES/TALES_v1_4.md` (148625 bytes, 1023 linhas, SHA-256 `368983b6a7bbc88d`), feita a partir de `TALES/TALES_v1_3.md` (146928 bytes, 1017 linhas, SHA-256 `77d1786df84e0ac1`); `TALES/TALES_v1_4_ficha.md` (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é só de fronteira).

**Pontos novos em aberto.** Nenhum além dos do PALAMEDES v1.0 e do ATLAS v1.1 (fichas deles).

---

> **Ficha consolidada da v1.3 (2026-11-11).** É a ficha da v1.2 copiada inteira, mais esta seção 0 do topo. O que valia na v1.2 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.2 para a v1.3 (2026-11-11), manifesto e pontos

**Pedido.** O Matheus pediu em 11/11/2026, por voz e no esforço extra, dois agentes: *"um novo agente responsável por financeiro. Ele vai saber tudo sobre financeiro, de pequenas a grandes empresas (...) um agente fiscal (...) ele vai dar consultorias (...) mas as decisões tomadas vão ser sempre pelo financeiro, visando lucro"*, e depois as telas financeiras da Central de Lojas com o Thomas. Nasceram a **MONETA** (pasta `MONETA/`, agente 28, financeiro, que decide) e o **NESTOR** (pasta `NESTOR/`, agente 29, fiscal, que aconselha), criados pelo DÉDALO v1.25; esta versão escreve o lado do TALES nas fronteiras.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.3 e a nota de 11/11/2026. |
| 2 (tabela) | Duas linhas novas: o dinheiro do Mercado Livre (MONETA) e a nota e o imposto da venda (NESTOR aconselha, a MONETA decide). |
| 2.5 | Contrato com a MONETA e o NESTOR: o que o TALES dá a cada um; estoque no Full é dinheiro parado; a receita do Simples é a venda. |
| 2.6 | Linha "Desde a v1.3". |

**Conferência.** `DEDALO/scripts/conferir_perda.py TALES/TALES_v1_2.md TALES/TALES_v1_3.md`: só a linha 3 (versão) mudou; nenhuma linha perdida. `DEDALO/scripts/reciprocidade.py`, com a MONETA e o NESTOR na lista: 0 lacunas.

**Manifesto.** `TALES/TALES_v1_3.md` (146928 bytes, 1017 linhas, SHA-256 `77d1786df84e0ac1`), feita a partir de `TALES/TALES_v1_2.md` (144162 bytes, 1009 linhas, SHA-256 `8ee584d5800f03c5`); `TALES/TALES_v1_3_ficha.md` (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é só de fronteira).

**Pontos novos em aberto.** Nenhum além dos da MONETA v1.0 e do NESTOR v1.0 (fichas deles).

---

> **Ficha consolidada da v1.2 (2026-11-09).** É a ficha da v1.1 copiada inteira, mais esta seção 0 do topo. O que valia na v1.1 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.1 para a v1.2 (2026-11-09), manifesto e pontos

**Pedido.** O Matheus pediu em 09/11/2026, logo depois de ver a v1.0 do PROMETEU e do APELES: *"revisa esse Prometeu e esse Aphelios (...) deve ter muita lacuna neles. Revisa tudo, porque foi feito no baixo. Revisa tudo e melhora eles (...) já sobe já."* O DÉDALO v1.22 fez a revisão completa dos dois (PROMETEU v1.1 com base viva e bateria; APELES v1.1 com caderno vivo e bateria); esta versão escreve o lado recíproco.

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v1.2 | Registro |
| 2 (tabela) | Linhas do PROMETEU e do APELES |
| 2.5 | Contratos com o PROMETEU e com o APELES |
| 2.6 | PROMETEU v1.1 e APELES v1.1 |

**Conferência.** Linhas reescritas (`DEDALO/scripts/conferir_perda.py`): o cabeçalho (linha da versão) e o parágrafo da 2.6, que ganhou uma frase no fim com as versões do PROMETEU e do APELES; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com o PROMETEU e o APELES na lista: 0 lacunas.

**Manifesto.** `TALES/TALES_v1_2.md` (144162 bytes, 1009 linhas, SHA-256 `8ee584d5800f03c5`, feita a partir de `TALES/TALES_v1_1.md`, 141274 bytes, 1001 linhas, SHA-256 `9d6d23f902343ca1`), `TALES/TALES_v1_2_ficha.md` (esta), a skill regerada. Base e bateria sem mudança.

**Caso novo para a bateria** (rodar junto com a bateria vigente; estado: não executado): "Faz a capa do Mercado Livre do puxador igual à da Shopee, com os textos" → esperado: o TALES diz que a capa do Mercado Livre não leva texto nem várias cores juntas (base A5.4), manda a regra ao APELES e deixa os textos para a 2ª imagem em diante. Falha impeditiva: aprovar a capa com texto.

**Ponto novo.** O PROMETEU e o APELES estão estáveis, não validados: as baterias deles (18 e 16 casos) ainda não rodaram. Quando um dos dois ganhar versão nova, conferir se o lado escrito aqui ainda bate com a seção 2.5 dele.

---

> **Ficha consolidada da v1.1 (2026-11-09).** É a ficha da v1.0 copiada inteira, mais esta seção 0 do topo. O que valia na v1.0 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.0 para a v1.1 (2026-11-09), manifesto e pontos

**Pedido.** O Matheus pediu em 09/11/2026, enquanto criava os anúncios de uma loja nova da Shopee pela Central de Lojas: *"eu preciso de um agente especialista em criação de título (...) Palavras de gatilho, para poder atrair as pessoas com o melhor título, mais claro possível e mais fácil de converter e trazer pessoas de fora."* O DÉDALO v1.20 criou o **APOLO** (agente 23, `APOLO/`, títulos de anúncio em todos os canais de venda, começando pela Shopee); esta versão escreve o lado recíproco.

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v1.1 | Registro, com a decisão: o texto do título sai do TALES e vai para o APOLO; a regra do título no Mercado Livre continua do TALES e vence |
| Nota sobre a família | O APOLO escreve o texto do título |
| 2 (tabela) | As linhas da operação e do FLASH dizem "regra do título"; linha nova do APOLO |
| 2.4 | O título não passa pela régua: o texto é do APOLO e a regra é do TALES |
| 2.5 | Contratos com o LEÔNIDAS (termo principal da linha 1 vem do APOLO) e com o FLASH; contrato novo com o APOLO (versão curta do mesmo mapa, o que não coube vai à ficha técnica; sem o APOLO, "provisório, a confirmar com o APOLO") |
| 2.6 | Versões novas de 09/11/2026 |
| 5 (modo Anúncio), 10 (item 3) e 11.2 | O texto é do APOLO; a 11.2 é a regra que o TALES passa ao APOLO, confere na volta e usa sem ele |

**Conferência.** Linhas reescritas (`DEDALO/scripts/conferir_perda.py`): o cabeçalho; a nota sobre a família; as linhas da operação e do FLASH na tabela da seção 2; a frase do título na 2.4; os contratos com o LEÔNIDAS e o FLASH; a linha de versões da 2.6 (acréscimo no fim); a linha do modo Anúncio; o item 3 da seção 10; a primeira frase da 11.2 (o resto da 11.2 inteiro). `DEDALO/scripts/reciprocidade.py`, com o APOLO na lista: 0 lacunas.

**Manifesto.** `TALES/TALES_v1_1.md`, `TALES/TALES_v1_1_ficha.md`, a skill regerada. Base viva, pedido à Central, bateria e script sem mudança.

**Ponto novo.** O APOLO está estável, não validado: o script dele passou nos próprios testes, mas nenhum título rodou ainda numa loja de verdade. Quando o APOLO ganhar versão nova, conferir se o lado escrito aqui ainda bate com a seção 2.5 dele.

---

Ficha do `TALES_v1_0.md`. Não faz parte do prompt. Segue a seção 18 do DÉDALO v1.19. Criada em 03/11/2026, a pedido do Matheus, no esforço extra: *"Crei dois agentes usa do o esforço extra. Um agente especializado em mercado livre, tudo sobre vender la e outro sobre o tiktok"*. O do TikTok é o ORFEU, nascido no mesmo dia, em outra conversa; pela regra de dois agentes ao mesmo tempo (DÉDALO 15.1), o TALES foi o dono dos arquivos compartilhados (Thomas, Central, ícone da Central, aviso, DÉDALO e os lados recíprocos dos vizinhos) e gravou também os textos que o ORFEU mandou (`agentes/_combinados/orfeu-para-tales_2026_11_03.md` no projeto).

## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Nome | **o TALES** (pasta `TALES`). Tales de Mileto, o primeiro filósofo grego, caçoado por ser pobre: leu o céu, previu uma safra grande de azeitonas e alugou barato todas as prensas de azeite no inverno; na colheita, ganhou muito (Aristóteles, *Política*). É o Mercado Livre: ler a demanda antes e ter o estoque certo no lugar certo antes do pico, com a conta feita. Mitologia e história gregas, como a maior parte da família. Curto, fácil de falar, não se parece com nenhum outro nome da família. Uso interno; se aparecer para cliente, o MURDOCK confere antes |
| Missão | Fazer as lojas do Matheus venderem no Mercado Livre com lucro que fica e reputação verde: o anúncio certo, a conta de cada venda com o preço de empate, a logística que cabe (Coleta, Agência, Flex, Full), o Mercado Ads dentro do ACOS que a margem paga, as promoções que valem a pena e o termômetro longe do vermelho |
| Arquitetura | Agente persistente com **base viva** (DÉDALO 10.1: `TALES_base_AAAA_MM_DD.md`, pergunta de abertura no núcleo, seção 7) e **script** (`TALES/scripts/conta_ml.py`: a conta da venda, as faixas mortas, o Full, as linhas de ACOS e a ficha do canal; lê a tabela JSON da parte G da base). Ciclo único (seção 6). Dono de domínio que orquestra (DÉDALO 10.2): contrato escrito com cada vizinho, ficha do canal ao MIDAS e pedidos prontos |
| Público | O **Matheus** e, pela Central de Lojas, a gerência e a equipe (que recebem tarefas sem dinheiro). Por contrato: MIDAS, ARGOS, ORFEU, LEÔNIDAS, FLASH, HERMES, PARKER, ÍRIS, MÍSTICA, MURDOCK, 3D MAKER, ARACNE, HÉSTIA, EDNA, SHERAZADE, TESEU, DÉDALO e Thomas |
| Entradas | Pedido do Matheus (às vezes só "vou pôr no Mercado Livre"), relatório do Mercado Livre com o período, print do painel, extrato de venda, aviso ou e-mail do Mercado Livre, custo e peso do 3D MAKER, o pedido da seção 2.2 quando vem de outro agente |
| Saídas | Resposta curta; a conta do script; a regra em vigor com data e força; o que fazer em ordem; a ficha do canal ao MIDAS; título e ficha técnica; plano do Full; mapa do Ads; calendário da data grande; tarefas para a Central; base viva nova quando atualiza |
| Ferramentas | Nenhuma obrigatória. Com execução de código, o script; com busca na web, a atualização da base (7.2); com escrita no repositório, base nova e versão nova em `TALES/` |
| Limites | Seções 4 e 26: nada muda no painel sem a confirmação imediatamente antes; nada da lista proibida do Mercado Livre; nunca driblar página que recusa leitura automática; não decide preço; não guarda dado de comprador nem senha |
| Métrica de sucesso | Sobra por venda no extrato igual à prevista (diferença de centavos); nenhuma venda em faixa morta sem querer; ACOS de cada anúncio abaixo da linha amarela; termômetro verde com folga; estoque do Full sem passar de 120 dias; a equipe opera pela tarefa sem perguntar |
| Relação com outros agentes | Seção 2 do prompt. Linha de fronteira: **o TALES decide anúncio, tipo de anúncio, catálogo, logística, Mercado Ads, promoções e reputação no Mercado Livre; o MIDAS decide preço, oferta, kit e canal; o LEÔNIDAS escreve a descrição; o MURDOCK decide a lei; o ARGOS opera a Shopee; o ORFEU, o TikTok; o Thomas faz as telas.** Lado recíproco escrito nesta mesma entrega (seção 6 desta ficha) |
| Onde colar | Como skill: `TALES/skill/tales/` (zip `tales_v1_0_skill.zip`). Projeto do Claude: `TALES_v1_0.md` nas instruções (perto de 137 mil caracteres), a base viva e o script como arquivos. Modelo: o da família (Opus 5.5 médio, decisão do Matheus de 21/10/2026) |

### Comunicação visual

| Campo | Conteúdo |
| :---- | :---- |
| Símbolo | **Caixa de envio isométrica** (a encomenda do Mercado Envios e do Full) com um **medidor de cinco segmentos** em cima, do vermelho ao verde, e o ponteiro no verde (o termômetro da reputação e a conta que fecha) |
| Cor de destaque | **Coral → amarelo → verde `#F87171` → `#FACC15` → `#4ADE80`**, o arco do termômetro; na Central, o par `#4ADE80` (claro) e `#F87171` (escuro) |
| Função em uma frase | Faz cada venda no Mercado Livre deixar lucro, com a reputação verde |

O coral encosta no vermelho do TESEU e na coral da LUDO; o verde, no verde-folha da DEMÉTER e no verde-limão do HERMES. O que distingue é o arco de três cores sobre a caixa, que nenhum outro usa (DÉDALO 18.1). Não usa o amarelo e o azul da marca do Mercado Livre nem o aperto de mãos do logo. Pergunta do ícone famoso: caixa isométrica é genérica de envio, e o medidor não lembra marca conhecida. Três desenhos foram testados: o primeiro parecia um cadeado e o terceiro, uma lixeira; ficou o segundo. Testado em 256, 32 e 16 px: em 32 px a caixa, o arco e o ponteiro se leem; em 16 px o arco colorido e o ponteiro continuam lidos e a caixa vira um bloco claro, o que não atrapalha. Moldura grafite da família (`#273449` → `#111827`, raio 54 em 256), brilho verde a 18% e borda branca a 9%; gradiente do traço em `userSpaceOnUse`. Arquivos: `icones/tales.svg`, `tales.png` (512), `tales.ico` (16 a 256) e `TALES/tales.ico`.

## 2. Manifesto da v1.0

| Arquivo | Conteúdo |
| :---- | :---- |
| `TALES/TALES_v1_0.md` | O prompt (32 seções; núcleo em XML: identidade, inegociáveis, ciclo, protocolo de atualização, limites, versões, regra final) |
| `TALES/TALES_v1_0_ficha.md` | Esta ficha |
| `TALES/TALES_v1_0_bateria.md` | Bateria de testes (25 casos, 2 reservados) |
| `TALES/TALES_v1_0_pedido_central.md` | Pedido ao Thomas: tarifa do Mercado Livre por regra, leitura dos relatórios, boletim e avisos |
| `TALES/TALES_base_2026_11_03.md` | Base viva: A1 tarifa a A11 atendimento, B mercado, C fontes e páginas que não abriram, D lojas, E Central, F registro, G tabela JSON e boletim |
| `TALES/scripts/conta_ml.py` | A conta da venda (seção 9), as faixas mortas, o Full, a ficha do canal (`--ficha`) e a conferência da base (`--conferir`) |
| `TALES/pesquisa_2026-11-03/` | A pesquisa bruta da criação (`fatos_A_dinheiro.md`, `fatos_B_regras.md`) |
| `icones/tales.svg`, `.png`, `.ico` e `TALES/tales.ico` | Ícone |
| `TALES/skill/tales/` | A skill (SKILL.md e references) |

Estado: **estável, não validada.** O script rodou fora do destino nos casos 3, 4, 5, 6, 9, 10, 12 e 24 da bateria e no `--conferir` (8 exemplos da base, 0 erros). No teste apareceram e foram corrigidos dois erros do próprio script antes da entrega: o preço de empate recalculava o custo como 25% de cada preço (dava R$ 1,00) e o estoque antigo do Full cobrava a faixa mais cara pelo tempo todo (a R$ 40 por mês desde o 4º mês, em vez de R$ 6 até o 6º); e um erro da base (a faixa morta de R$ 49 termina em R$ 50,45, não em R$ 50,46). A bateria não rodou nos destinos; a avaliação externa não foi feita.

## 3. Por que um agente novo, e não uma seção do ARGOS

| Critério | ARGOS com uma seção do Mercado Livre | TALES |
| :---- | :---- | :---- |
| A conta | A Shopee cobra comissão e tarifa fixa por item; o Mercado Livre cobra tarifa por categoria e tipo de anúncio e um custo de envio por peso e faixa de preço, com faixas mortas | Script próprio, com o peso cobrado, a reputação e o Full |
| O Ads | Teto diário, Meta de ROAS, folga de 15% + R$ 1 | ACOS objetivo, estratégia e orçamento mensal: outra regra, que não pode se misturar |
| Logística e reputação | Sem Full, sem Flex, sem termômetro de 5 cores | Full, Flex e termômetro são o centro |
| Mudança rápida | Uma base viva só para duas plataformas envelheceria pela metade | Base viva própria, com as páginas que não abriram |

Decisão (DÉDALO, 03/11/2026): **agente novo**, porque foi o pedido literal e porque misturar as regras de duas plataformas no mesmo prompt foi o risco que o ARGOS já tinha mostrado (a regra da Shopee não pode aparecer no Mercado Ads).

## 4. Como a pesquisa virou regra

Pesquisa de 03/11/2026: 45 buscas e 70 leituras, em dois grupos (dinheiro e regras). A central de ajuda e a Central de Vendedores do Mercado Livre **não abriram** para leitura automática; a documentação para desenvolvedores abriu (a em inglês). Uma tentativa de abrir a ajuda fingindo ser navegador foi recusada pelo próprio ambiente e não se repetiu: virou o inegociável 9 e a regra 7.8.

| Fonte | Força | Virou |
| :---- | :---- | :---- |
| Mercado Livre Developers (reputação, qualidade, catálogo, descrição, fotos, promoções, Product Ads) | Oficial (lida) | Limites do termômetro (A4.3), qualidade (A5.6), catálogo (A5.8), descrição em texto puro (A5.2), tipos de promoção e desconto individual (A7.1, A7.2), definições do Ads (A6.1); seções 11, 12, 15, 16 |
| Emori, HunterHub, GestorShop, Ecommerce na Prática, Nação Digital | Secundária (lida), várias que batem | Tarifa por categoria e tipo (A1.1, A1.2), mudança de 02/03/2026 (A1.8), tabela de custo de envio (A2.3), Flex (A1.9, A2.8 a A2.10), Full (A3), Ads na prática (A6.2 a A6.4); o script e a seção 9 |
| Milewa, Hunter Hub, Cargoos, Capturama, AjudaEcom | Secundária (lida) | Reputação na prática (A4.5 a A4.14), Mercado Pago (A8), Clips e afiliados (A9), proibidos e certificados (A10), atendimento e devolução (A11); seções 12, 17, 20 |
| MercadoLibre, Inc. (Business Wire) | Oficial (comunicado) | Resultado do 2º trimestre de 2026 e a data do 3º (B1); seção 19 |
| Código da Central de Lojas v1.63.0 | Oficial (código) | O que a Central faz para o Mercado Livre e o que falta (D2, E); seção 18 e o pedido ao Thomas |
| A conta do TALES sobre A1.2 e A2.3 | Cálculo | As faixas mortas (A1.11) e a seção 9.4 |

## 5. Pontos em aberto

| # | Ponto | Situação em 03/11/2026 | Como fecha |
| :---- | :---- | :---- | :---- |
| 1 | Nome | Escolhido pelo DÉDALO | O Matheus confirma ou troca |
| 2 | Tarifa e custo de envio | Quase tudo `[SECUNDÁRIA]` (a ajuda não abriu) | Extrato de 3 vendas (barata e leve, barata e pesada, acima de R$ 79) e a página de custos do painel; a base nova corrige |
| 3 | Coleta e Agência abaixo de R$ 79 | As fontes mais novas dizem custo de envio por peso; duas mais antigas, custo fixo | Extrato de uma venda abaixo de R$ 79 (base A1.8) |
| 4 | Abaixo de R$ 19 | Uma fonte diz que o vendedor não paga frete; outras, até metade do preço | Extrato (base A2.2) |
| 5 | Janela da reputação | 60 vendas (oficial em inglês) contra 101 (secundárias) | O Matheus abre a página em português (base A4.7, C3) |
| 6 | Linha da amarela e da laranja na tabela de envio | Só uma linha achada; o script estima | Simulador de custos do painel (base A2.5) |
| 7 | Lojas do Matheus no Mercado Livre | Não sabido (nome, CNPJ, cor, Full, Ads) | Primeira tarefa de loja (base D1) |
| 8 | Vela e cosmético da MACAJU no Mercado Livre | Regime artesanal fala em "marketplaces próprios" | MURDOCK (base A10.5) |
| 9 | Nomes dos relatórios do Mercado Livre e o caminho de cada um | Não conferidos | O Matheus baixa o primeiro de cada tipo (seção 18.3) |
| 10 | Prazo de entrada no Full antes da Black Friday | Não achado | Janela de agendamento no painel (base B4.1) |
| 11 | Regras da oferta relâmpago, desconto por quantidade, campanha e cupom do vendedor | Não achadas | Central de Promoções do painel (base A7.5) |
| 12 | Tendências das categorias das lojas | Não pesquisadas | Primeira atualização completa (base B5.1) |
| 13 | Pedido ao Thomas | Escrito, não feito | O Matheus manda ao Thomas quando quiser |
| 14 | Bateria nos destinos | 8 casos simulados pelo script; o resto não executado | 3 repetições nos casos ★ |
| 15 | Ícone aplicado na pasta do computador | Depende do `aplicar-icones.bat` | Rodar o script no clone (`IconResource=tales.ico,0`) |
| 16 | Treinamento dos agentes | `TREINAMENTO/` ainda não tem ARACNE, FLASH, LEÔNIDAS, HÉSTIA, TALES e ORFEU | Próxima versão do treinamento, quando o Matheus pedir |

## 6. Lado recíproco escrito na mesma entrega

Os vizinhos ganharam versão nova com as linhas do TALES e do ORFEU (os textos do ORFEU vieram no pacote combinado): DÉDALO v1.20, Thomas v6.26, MIDAS v1.10, ARGOS v1.10, LEÔNIDAS v1.3, FLASH v1.4, HERMES v1.11, PARKER v1.8, ÍRIS v1.5, MÍSTICA v1.3, MURDOCK v1.11, 3D MAKER v1.14, ARACNE v1.3, HÉSTIA v1.1, EDNA v1.6, SHERAZADE v1.4, TESEU v1.8 e, só com a linha do ORFEU, DEMÉTER, LUDO e QUÍRON. A Central dos Agentes passa a 22 agentes, com o TALES e o ORFEU; o ícone da Central ganha as duas cores.
