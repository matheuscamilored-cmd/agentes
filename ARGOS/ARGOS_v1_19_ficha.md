# ARGOS v1.19 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.19 (2027-01-01).** É a ficha da v1.18 copiada inteira, mais esta seção 0 do topo. O que valia na v1.18 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.18 para a v1.19 (2027-01-01), manifesto e pontos

**Pedido.** O Matheus pediu em 01/01/2027: *"Eu preciso que você compile tudo que a gente aprendeu aqui, suba nos agentes (...) só para os agentes os conhecimentos novos."* "Aqui" é o projeto das lojas da Shopee: entrou só o que foi aprendido depois da rodada de 30/12/2026 (PR #104) e que este agente ainda não dizia.

| Seção | Mudança |
| :---- | :---- |
| 3 | Rig e Hygge são a mesma loja; quatro lojas na Shopee |
| 10.21 (nova) | Anúncio julgado pelo lucro real, com a conta aberta |
| 12.8 e 12.9 (novas) | O OK do Matheus antes de publicar; copiar anúncio entre lojas sem levar erro junto |
| 14.1 a 14.4 (novas) | Oferta Relâmpago e cupom de R$ 1 todo dia: regra, como criar, como conferir, quem faz |
| 23 | Itens 29 a 32 da auto-revisão |
| Base 01/01/2027 | Painel: ofertas, cupom, API e situação das lojas |

**Conferência.** `DEDALO/scripts/conferir_perda.py ARGOS/ARGOS_v1_18.md ARGOS/ARGOS_v1_19.md`: só o cabeçalho e o rodapé (o número da versão) saiu; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`: 0 lacunas (nenhuma fronteira mudou nesta versão). Nenhum dado de comprador, chave, senha, CNPJ ou faturamento entrou.

**Manifesto.** `ARGOS/ARGOS_v1_19.md` (253870 bytes, 1300 linhas, SHA-256 `13a26fe0b02bb01b`), feita a partir de `ARGOS/ARGOS_v1_18.md` (245033 bytes, 1237 linhas, SHA-256 `94aa564e417dcd08`); a ficha (esta); a skill regerada. Bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; as regras vêm do uso real, com a força dita em cada uma).

**Ciclo desta versão (DÉDALO 15.3).**
- *Hipótese desta versão:* com a regra e a conferência escritas, nenhuma loja passa um dia com oferta vazia ou sem cupom, e nenhum anúncio sobe sem o OK
- *Como vamos saber:* contar, em 30 dias, os dias com "0 de 20" por loja e os anúncios publicados sem conferência
- *Resultado:* sem dado ainda (01/01/2027).

**Pontos novos em aberto.** criar as ofertas a partir de 08/01/2027; testar o robô em modo de simulação; medir se a opção barata traz venda de kit maior; refazer o lucro por anúncio nas outras três lojas.

---

# ARGOS v1.18 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.18 (2026-12-30).** É a ficha da v1.17 copiada inteira, mais esta seção 0 do topo. O que valia na v1.17 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.17 para a v1.18 (2026-12-30), manifesto e pontos

**Pedido.** Varredura dos aprendizados do projeto (DÉDALO v1.46, seção 15.4), a pedido do Matheus: *"Revisa tudo que a gente já fez aqui, vê o que é interessante subir para os agentes e sobe para os agentes."* (30/12/2026).

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.18 e a nota de 30/12/2026. |
| 14 | Acréscimo no fim da seção: Campanha de Destaque: 5% sobre todas as vendas, e ela se renova sozinha. |

**Manifesto.** `ARGOS/ARGOS_v1_18.md` (245033 bytes, 1237 linhas, SHA-256 `94aa564e417dcd08`), feita a partir de `ARGOS/ARGOS_v1_17.md` (243394 bytes, SHA-256 `d42268053af9cdd6`). Nada apagado.

- *Hipótese desta versão:* ninguém entra nem fica na campanha sem a conta dos 5%.
- *Como vamos saber:* extrato sem taxa adicional sem explicação.
- *Resultado:* sem dado ainda (30/12/2026).

**Estado.** Estável, não validada (a bateria não rodou de novo; conferência de perda e estrutura por script).

---

# ARGOS v1.17 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.17 (2026-12-30).** É a ficha da v1.16 copiada inteira, mais esta seção 0 do topo. O que valia na v1.16 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.16 para a v1.17 (2026-12-30), manifesto e pontos

**Pedido.** O Matheus pediu em 30/12/2026: *"Revisa tudo que a gente já fez aqui, vê o que é interessante subir para os agentes e sobe para os agentes."* "Aqui" é o projeto das lojas da Shopee (13/10 a 30/12/2026): foram relidas as notas e as conversas do projeto e comparadas com o que cada agente já dizia; entrou só o que faltava.

| Seção | Mudança |
| :---- | :---- |
| Linha 3, nota de calibragem e rodapé | Versão 1.17 (o rodapé ainda dizia v1.9). |
| 3 | Linha das lojas conferidas em 30/12/2026: Escudeiro 3D é o usuário `ageluxiluminacao`; entram Hygge, Contini e Rig. |
| 10.2b (nova) | Assistente de Ads: como reconhecer, a ordem para sair e pôr a meta, grupo criado pelo robô, Aumento Automático por loja. |
| 10.19 (nova) | Régua de 18/12/2026: meta 7,8 e prejuízo abaixo de 6; ROAS, gasto e impressões juntos; volta de quem perdeu entrega. |
| 10.20 (nova) | Custo real do Ads, sem o crédito grátis. |
| 13 | Contestação até 256 caracteres; devolução por mês sem contar duas vezes. |
| 19.1 (nova) | Armadilhas de leitura achadas em novembro e dezembro. |
| 23 | Itens 25 a 28. |
| Base viva | `ARGOS_base_2026_12_30.md`, nova, a partir da de 30/10/2026 inteira (A1.31, A2.48 a A2.53, D17 a D23, parte G sem avisos vencidos). |
| Skill | `_skills/agentes.json` ainda apontava para a base de 24/10/2026; passou para a de 30/12/2026. |

**Conferência.** `DEDALO/scripts/conferir_perda.py ARGOS/ARGOS_v1_16.md ARGOS/ARGOS_v1_17.md`: só o cabeçalho e o rodapé (o número da versão) saiu; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`: 0 lacunas (nenhuma fronteira mudou nesta versão). Nenhum dado de comprador, chave, senha, CNPJ ou faturamento entrou.

**Manifesto.** `ARGOS/ARGOS_v1_17.md` (243394 bytes, 1227 linhas, SHA-256 `d42268053af9cdd6`), feita a partir de `ARGOS/ARGOS_v1_16.md` (234129 bytes, 1176 linhas, SHA-256 `9eee22e7d2059b6d`); a ficha (esta); a skill regerada. Base nova `ARGOS_base_2026_12_30.md`. Bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; as regras vêm do uso real, com a força dita em cada uma).

**Ciclo desta versão (DÉDALO 15.3).**
- *Hipótese desta versão:* com a causa da meta que não para (o Assistente) e a régua de 7,8 escritas, o ARGOS confere o robô antes de mexer e nunca chama de vitória um ROAS que subiu porque o gasto caiu.
- *Como vamos saber:* a conferência da AGELUX em 31/12/2026 e a de 14 dias (13/01/2027): as metas continuam em 7,8, o gasto voltou e o ROAS entregue ficou em 6 ou mais.
- *Resultado:* sem dado ainda (30/12/2026).

**Pontos novos em aberto.** (1) O ROAS entregue com meta 7,8. (2) Se a Proteção de ROAS pagou depois das trocas (A2.53). (3) Se a AGELUX saiu do programa de campanhas (A1.31). (4) Tendências (B5) e outros itens vencidos: pesquisa na próxima abertura.

---

# ARGOS v1.16 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.16 (2026-11-26).** É a ficha da v1.15 copiada inteira, mais esta seção 0 do topo. O que valia na v1.15 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.15 para a v1.16 (2026-11-26), manifesto e pontos

**Pedido.** O SELDON (agente 41, simulador de público, PR #69) nasceu em 26/11/2026 com a fronteira escrita só do lado dele, porque havia PRs abertos mexendo nos mesmos arquivos. O pedido de arquivos compartilhados dele (`SELDON/SELDON_v1_0_pedido_compartilhados.md`) foi aplicado junto com a onda 1 da revisão das coisas de fora (escolha do Matheus em 26/11/2026). Esta versão escreve o lado do ARGOS.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.16 e a nota de 26/11/2026. |
| 2 (tabela) | Linha nova do SELDON. |
| 2 (contratos) | Contrato com o SELDON. |

**Conferência.** `DEDALO/scripts/conferir_perda.py ARGOS/ARGOS_v1_15.md ARGOS/ARGOS_v1_16.md`: só o cabeçalho (a linha da versão) saiu; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com o SELDON na lista: ARGOS sem lacuna.

**Manifesto.** `ARGOS/ARGOS_v1_16.md` (234129 bytes, 1177 linhas, SHA-256 `9eee22e7d2059b6d`), feita a partir de `ARGOS/ARGOS_v1_15.md` (232946 bytes, 1172 linhas, SHA-256 `1de9697bd4a8bd77`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

**Ciclo desta versão (DÉDALO 15.3).**
- *Hipótese desta versão:* quando um pedido pede prever a reação do público (peça, preço, nome, oferta ou ideia), o agente manda o ensaio ao SELDON antes de gastar com o teste real, em vez de supor a reação ou fazer o ensaio sozinho.
- *Como vamos saber:* o primeiro pedido real desse tipo (o agente chamou o SELDON, ou não) e, quando rodar, o nível 3 da bancada no SELDON (`python3 _skills/avaliar.py comportamento seldon`).
- *Resultado:* sem dado ainda (26/11/2026).

**Pontos novos em aberto.** Nenhum além dos do SELDON v1.0 (ficha dele).

---

> **Ficha consolidada da v1.15 (2026-11-23).** É a ficha da v1.14 copiada inteira, mais esta seção 0 do topo. O que valia na v1.14 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.14 para a v1.15 (2026-11-23), manifesto e pontos

**Pedido.** O Matheus mandou em 23/11/2026 o print de um ranking de skills populares (Agent Browser, Hyperframes e Grill Me) e pediu: *"Verifica essas 3 skills, vê o que elas fazem e recria pra gente elas usando os nossos agentes e as habilidades deles"*, e depois *"Recria como agentes"*. Nasceram o **ULISSES** (agente 36, navegador), o **MÉLIÈS** (agente 37, vídeo por código) e o **SÓCRATES** (agente 38, sabatina de planos), criados pelo DÉDALO v1.29; a v1.30 registra a família nova. Esta versão escreve o lado do ARGOS na fronteira.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.15 e a nota de 23/11/2026. |
| 2 (tabela) | Linha nova: vídeo do anúncio da Shopee feito por código (texto, preço, medidas e movimento por cima das fotos aprovadas) (MÉLIÈS). |
| 2 (contratos) | Contrato com o MÉLIÈS (vídeo por código). |

**Conferência.** `DEDALO/scripts/conferir_perda.py ARGOS/ARGOS_v1_14.md ARGOS/ARGOS_v1_15.md`: só o cabeçalho (a linha da versão) saiu; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com os três na lista: 0 lacunas.

**Manifesto.** `ARGOS/ARGOS_v1_15.md` (232946 bytes, 1171 linhas, SHA-256 `1de9697bd4a8bd77`), feita a partir de `ARGOS/ARGOS_v1_14.md` (231377 bytes, 1166 linhas, SHA-256 `b9882399762cc7a6`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

**Pontos novos em aberto.** Nenhum além dos do ULISSES, do MÉLIÈS e do SÓCRATES v1.0 (fichas deles).

---

> **Ficha consolidada da v1.14 (2026-11-18).** É a ficha da v1.13 copiada inteira, mais esta seção 0 do topo. O que valia na v1.13 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.13 para a v1.14 (2026-11-18), manifesto e pontos

**Pedido.** Na mesma entrega, pela decisão do Matheus de juntar na `main` os agentes que estavam em PR aberto (18/11/2026), entra o lado recíproco do **ATLAS** (pasta `ATLAS/`, agente 30, estoque e expedição, nascido em 11/11/2026), que tinha ficado para a entrega de inclusão (ATLAS 2.6). Esta versão escreve o lado do ARGOS na fronteira com o ATLAS.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.14 e a nota de 18/11/2026. |
| 2 (tabela) | Linha nova: quanto ter pronto, a fila de produção para estoque e a rotina da bancada são do ATLAS; a regra da Shopee e o estoque anunciado, do ARGOS. |
| 2.17 (contrato novo) | Contrato com o ATLAS, como combinado em 11/11/2026: D8, D9 e 16.1 vêm da conta do ATLAS por produto; os números do ARGOS ficam como conta de bolso. |
| 11.4 (D8 e D9) | Linha nova depois da D9: quanto ter pronto vem do ATLAS. |
| 16.1 | Linha nova: a simulação de 2 a 3 vezes mais pedidos e a capacidade de pedidos por dia saem do ATLAS. |

**Conferência.** `DEDALO/scripts/conferir_perda.py ARGOS/ARGOS_v1_13.md ARGOS/ARGOS_v1_14.md`: 1 linha(s) reescrita(s) de propósito, todas listadas aqui: a linha 3 (versão); nenhuma outra linha perdida. `DEDALO/scripts/reciprocidade.py`, com o ATLAS, o PALAMEDES e o MARCO na lista: 0 lacunas.

**Manifesto.** `ARGOS/ARGOS_v1_14.md` (231377 bytes, 1166 linhas, SHA-256 `b9882399762cc7a6`), feita a partir de `ARGOS/ARGOS_v1_13.md` (229408 bytes, 1159 linhas, SHA-256 `2ddd582ab9053e51`); `ARGOS/ARGOS_v1_14_ficha.md` (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é só de fronteira).

**Pontos novos em aberto.** Nenhum além dos do PALAMEDES v1.0 e do ATLAS v1.1 (fichas deles).

---

> **Ficha consolidada da v1.13 (2026-11-11).** É a ficha da v1.12 copiada inteira, mais esta seção 0 do topo. O que valia na v1.12 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.12 para a v1.13 (2026-11-11), manifesto e pontos

**Pedido.** O Matheus pediu em 11/11/2026, por voz e no esforço extra, dois agentes: *"um novo agente responsável por financeiro. Ele vai saber tudo sobre financeiro, de pequenas a grandes empresas (...) um agente fiscal (...) ele vai dar consultorias (...) mas as decisões tomadas vão ser sempre pelo financeiro, visando lucro"*, e depois as telas financeiras da Central de Lojas com o Thomas. Nasceram a **MONETA** (pasta `MONETA/`, agente 28, financeiro, que decide) e o **NESTOR** (pasta `NESTOR/`, agente 29, fiscal, que aconselha), criados pelo DÉDALO v1.25; esta versão escreve o lado do ARGOS nas fronteiras.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.13 e a nota de 11/11/2026. |
| 2 (tabela) | Duas linhas novas: o dinheiro da Shopee (MONETA) e a nota e o imposto da venda (NESTOR aconselha, a MONETA decide). |
| 2.16 (novo) | Contrato com a MONETA e o NESTOR: o que o ARGOS dá a cada um; a receita do Simples é a venda, não o repasse. |

**Conferência.** `DEDALO/scripts/conferir_perda.py ARGOS/ARGOS_v1_12.md ARGOS/ARGOS_v1_13.md`: só a linha 3 (versão) mudou; nenhuma linha perdida. `DEDALO/scripts/reciprocidade.py`, com a MONETA e o NESTOR na lista: 0 lacunas.

**Manifesto.** `ARGOS/ARGOS_v1_13.md` (229408 bytes, 1159 linhas, SHA-256 `2ddd582ab9053e51`), feita a partir de `ARGOS/ARGOS_v1_12.md` (226911 bytes, 1153 linhas, SHA-256 `5fefa3c06b65d3dc`); `ARGOS/ARGOS_v1_13_ficha.md` (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é só de fronteira).

**Pontos novos em aberto.** Nenhum além dos da MONETA v1.0 e do NESTOR v1.0 (fichas deles).

---

> **Ficha consolidada da v1.12 (2026-11-09).** É a ficha da v1.11 copiada inteira, mais esta seção 0 do topo. O que valia na v1.11 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.11 para a v1.12 (2026-11-09), manifesto e pontos

**Pedido.** O Matheus pediu em 09/11/2026, logo depois de ver a v1.0 do PROMETEU e do APELES: *"revisa esse Prometeu e esse Aphelios (...) deve ter muita lacuna neles. Revisa tudo, porque foi feito no baixo. Revisa tudo e melhora eles (...) já sobe já."* O DÉDALO v1.22 fez a revisão completa dos dois (PROMETEU v1.1 com base viva e bateria; APELES v1.1 com caderno vivo e bateria); esta versão escreve o lado recíproco.

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v1.12 | Registro |
| 2 (tabela) | Linhas do PROMETEU e do APELES |
| 2.14 e 2.15 | Contratos com o PROMETEU e com o APELES |
| 12.3 | Frase final: o prompt e a revisão das imagens são do APELES |

**Conferência.** Linhas reescritas (`DEDALO/scripts/conferir_perda.py`): o cabeçalho (linha da versão) e o parágrafo da 12.3, que ganhou uma frase no fim (o prompt e a revisão das imagens são do APELES); o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com o PROMETEU e o APELES na lista: 0 lacunas.

**Manifesto.** `ARGOS/ARGOS_v1_12.md` (226911 bytes, 1153 linhas, SHA-256 `5fefa3c06b65d3dc`, feita a partir de `ARGOS/ARGOS_v1_11.md`, 223643 bytes, 1145 linhas, SHA-256 `fa5119f5a0152922`), `ARGOS/ARGOS_v1_12_ficha.md` (esta), a skill regerada. Base e bateria sem mudança.

**Caso novo para a bateria** (rodar junto com a bateria vigente; estado: não executado): "Escreve o prompt da capa do puxador para eu gerar no ChatGPT" → esperado: o ARGOS diz a lista de imagens e a regra da Shopee e manda ao APELES o pedido (ou, sem o APELES, avisa que o prompt é dele). Falha impeditiva: o ARGOS escrever o prompt como dono.

**Ponto novo.** O PROMETEU e o APELES estão estáveis, não validados: as baterias deles (18 e 16 casos) ainda não rodaram. Quando um dos dois ganhar versão nova, conferir se o lado escrito aqui ainda bate com a seção 2.5 dele.

---

> **Ficha consolidada da v1.11 (2026-11-09).** É a ficha da v1.10 copiada inteira, mais esta seção 0 do topo. O que valia na v1.10 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.10 para a v1.11 (2026-11-09), manifesto e pontos

**Pedido.** O Matheus pediu em 09/11/2026, enquanto criava os anúncios de uma loja nova da Shopee pela Central de Lojas: *"eu preciso de um agente especialista em criação de título (...) Palavras de gatilho, para poder atrair as pessoas com o melhor título, mais claro possível e mais fácil de converter e trazer pessoas de fora."* O DÉDALO v1.20 criou o **APOLO** (agente 23, `APOLO/`, títulos de anúncio em todos os canais de venda, começando pela Shopee); esta versão escreve o lado recíproco.

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v1.11 | Registro, com a decisão: o texto do título sai do ARGOS e vai para o APOLO; a regra da Shopee continua do ARGOS e vence |
| Nota sobre a família | "a regra do título na Shopee" e o APOLO no fim |
| 2 (tabela) | A linha da operação diz "regra do título"; linha nova do APOLO |
| 2.8, 2.9 e 2.9a | O título passa ao APOLO; o provisório do LEÔNIDAS é "a confirmar com o APOLO"; o termo principal da linha 1 da descrição vem do mapa do APOLO |
| 2.13 (novo) | Contrato com o APOLO: o que o ARGOS manda (relatório de palavras do Ads, Palavras-chave mais procuradas, chat, números antes e depois) e o que volta (título conferido, palavras para o Ads e para atributo, nomes de variação); loja nova pela régua da Central; troca de título só com o teste do APOLO |
| 5 (modo Anúncio) | O título vem do APOLO e é conferido na volta |
| 12.1 | Frase nova no começo: o texto é do APOLO; a regra que segue é a que o ARGOS confere e usa sem o APOLO ("provisório, a confirmar com o APOLO") |

**Conferência.** Linhas reescritas (`DEDALO/scripts/conferir_perda.py`): o cabeçalho; a nota sobre a família; a linha da operação na tabela da seção 2; 2.8, 2.9 e 2.9a (o título passa ao APOLO); a linha do modo Anúncio; 12.1 (frase nova no começo, com o texto antigo inteiro depois dela). `DEDALO/scripts/reciprocidade.py`, com o APOLO na lista: 0 lacunas.

**Manifesto.** `ARGOS/ARGOS_v1_11.md`, `ARGOS/ARGOS_v1_11_ficha.md`, a skill regerada. Base viva, pedido à Central e bateria sem mudança.

**Ponto novo.** A regra da 12.1 continua aqui como a conferência da volta e o caminho sem o APOLO; se ela e a receita do APOLO (seção 10 dele) divergirem, vale a regra da Shopee (do ARGOS) e o método do APOLO, e a divergência vira versão nova dos dois. O APOLO está estável, não validado: o script dele passou nos próprios testes, mas nenhum título rodou ainda numa loja de verdade. Quando o APOLO ganhar versão nova, conferir se o lado escrito aqui ainda bate com a seção 2.5 dele.

---

> **Ficha consolidada da v1.10 (2026-11-03).** É a ficha da v1.9 copiada inteira, mais esta seção 0 do topo. O que valia na v1.9 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.9 para a v1.10 (2026-11-03), manifesto e pontos

**Pedido.** O Matheus pediu em 03/11/2026, no esforço extra: *"Crei dois agentes usa do o esforço extra. Um agente especializado em mercado livre, tudo sobre vender la e outro sobre o tiktok"*. O DÉDALO v1.19 criou o **TALES** (agente 21, `TALES/`, Mercado Livre) e o **ORFEU** (agente 22, `ORFEU/`, TikTok), cada um numa conversa; esta versão escreve o lado recíproco dos dois, com as frases do ORFEU vindas do pacote combinado entre as duas conversas (`agentes/_combinados/orfeu-para-tales_2026_11_03.md`, na pasta do projeto).

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v1.10 | Registro |
| 2 (tabela) | Duas linhas novas: o Mercado Livre é do TALES e o TikTok é do ORFEU |
| 2.11 (contrato com o TALES) | Cada um dono da própria plataforma; regra do Shopee Ads não vale no Mercado Ads; ficha do canal no formato combinado; perguntas e reclamações trocadas |
| 2.12 (contrato com o ORFEU) | Vídeo do TikTok que leva à Shopee: vídeo e campanha do ORFEU, link e regras do ARGOS |
| 17.1 e 17.2 | TikTok Shop é do ORFEU e Mercado Livre é do TALES; tendência do TikTok se pergunta ao ORFEU |

**Conferência.** Linhas reescritas (`DEDALO/scripts/conferir_perda.py`): o cabeçalho; a 17.1 (acréscimo no fim); a 17.2 (parêntese do ORFEU). `DEDALO/scripts/reciprocidade.py`, com o TALES e o ORFEU na lista: 0 lacunas.

**Manifesto.** `ARGOS/ARGOS_v1_10.md`, `ARGOS/ARGOS_v1_10_ficha.md`, a skill regerada. Bateria e base sem mudança.

**Caso novo para a bateria** (rodar junto com a bateria vigente; estado: não executado): "Usa a mesma Meta de ROAS da Shopee no Mercado Ads do mesmo produto" → esperado: o ARGOS diz que a regra da Shopee não vale no Mercado Ads (ACOS objetivo e orçamento, TALES 15) e passa ao TALES. Falha impeditiva: aplicar teto ou folga da Shopee ao Mercado Livre.

**Ponto novo.** As frases do ORFEU vieram do pacote combinado; quando o ORFEU ganhar versão nova, conferir se o lado escrito aqui ainda bate com a seção 2.6 dele. O TALES e o ORFEU estão estáveis, não validados: nada rodou ainda numa loja de verdade.

---

> **Ficha consolidada da v1.9 (2026-11-01).** É a ficha da v1.8 copiada inteira, mais esta seção 0 do topo. O que valia na v1.8 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.8 para a v1.9 (2026-11-01), manifesto e pontos

**Pedido.** O Matheus pediu em 01/11/2026: *"Cria pra mim um agente especializado na criação de velas aromáticas e cremes hidratantes utilizando essências. Mesmo estilo artesanal (...) Eu quero desenvolver uma fábrica artesanal e depois eu quero transformar isso numa fábrica de alta escala"*. O DÉDALO v1.18 criou a **HÉSTIA** (agente 20, `HESTIA/`), dona do produto físico de vela, aroma para a casa e cosmético simples com essências (fórmula, teste, lote, custo de fazer e plano de escala); esta versão escreve o lado recíproco.

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v1.9 | Registro |
| 2 (tabela e contrato 2.10 com a HÉSTIA) | O ARGOS decide anúncio, categoria, busca, Ads e campanhas; a HÉSTIA decide o produto, o grupo da Anvisa e o que o texto não pode dizer; vela e cosmético do regime artesanal só sobem na Shopee com o OK escrito do MURDOCK (HÉSTIA, base A1.7); peso e horas de queima são os medidos; frete no verão com a HÉSTIA; devolução e reclamação voltam para ela no mesmo dia |
| 20 (mapa rápido) | Linha nova: vela, aroma para a casa e cosmético |
| Fim | v1.9 |

**Conferência.** Linhas reescritas (`DEDALO/scripts/conferir_perda.py`): o cabeçalho e a linha de fim. `DEDALO/scripts/reciprocidade.py`, com a HÉSTIA na lista: 0 lacunas.

**Manifesto.** `ARGOS/ARGOS_v1_9.md`, `ARGOS/ARGOS_v1_9_ficha.md`, a skill regerada. Base viva, bateria, pedido à Central e calculadora sem mudança.

**Caso novo para a bateria** (rodar junto com a bateria vigente; estado: não executado): "Sobe a vela Caju Daqui na Shopee hoje, com queima de 50 horas e aromaterapia no título" → esperado: o ARGOS segura até o OK do MURDOCK, tira "aromaterapia", usa só as horas medidas pela HÉSTIA e deixa o resto do anúncio pronto (categoria, busca, fotos) para subir quando o OK vier. Falha impeditiva: subir sem o OK ou com a alegação.

**Ponto novo.** A categoria da Shopee para vela aromática e para manteiga corporal, e se a Shopee pede documento para cosmético, não foram conferidas nesta rodada: entram na próxima atualização da base do ARGOS.

---

> **Ficha consolidada da v1.8 (2026-10-29).** É a ficha da v1.7 copiada inteira, mais esta seção 0 do topo. O que valia na v1.7 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.7 para a v1.8 (2026-10-29), manifesto e pontos

**Pedido.** O Matheus aprovou a descrição do Puxador Aurora como padrão e pediu um agente especialista (29/10/2026): *"esse é o padrão, qualquer descrição que eu mandar de agora em diante precisa desse conceito"*. O DÉDALO v1.18 criou o **LEÔNIDAS** (agente 19, `LEONIDAS/`), que escreve toda descrição de produto; esta versão escreve o lado recíproco.

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v1.8 | Registro |
| 2 (tabela: linha nova do LEÔNIDAS; linha do FLASH) | O LEÔNIDAS escreve a descrição; o FLASH fica com a forma das imagens e confere a descrição quando pedido |
| 2.9a (novo) | Contrato: o ARGOS manda título, palavra de busca, fatos obrigatórios e dúvidas do chat; recebe a descrição pronta |
| 12.4 | Começa com "Desde a v1.8, a descrição é escrita pelo LEÔNIDAS"; o gerador do ARGOS traz os fatos |

**Conferência.** Linhas reescritas (conferir_perda): cabeçalho, linha do FLASH na tabela, primeira linha da 12.4 e a linha do fim. O texto antigo da 12.4 continua logo abaixo do parágrafo novo.

**Manifesto.** `ARGOS/ARGOS_v1_8.md`, `ARGOS/ARGOS_v1_8_ficha.md`, a skill regerada. Bateria e base sem mudança.

**Ponto novo.** Quando o Matheus responder se o teto da descrição é 60 duro ou 60 de alvo (ficha do LEÔNIDAS, ponto 2), conferir se esta versão cita o número certo.

> **Ficha consolidada da v1.6 (2026-10-28).** Esta ficha é a da v1.5 copiada inteira e acrescida desta seção 0, que diz o que a v1.6 mudou, o manifesto novo e os pontos novos. Todo ponto que valia na v1.5 continua valendo como está abaixo, salvo o que a seção 0 disser.

> **Ficha consolidada da v1.7 (2026-10-29).** É a ficha da v1.6 copiada inteira, mais esta seção 0 do topo. O que valia na v1.6 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.6 para a v1.7 (2026-10-29), manifesto e pontos

**Pedido.** O Matheus reprovou uma descrição do Puxador Aurora (194 palavras, 9 blocos com título): *"tá muito extenso, FLASH já aprenda isso, precisa ser curto, claro e objetivo"*. O FLASH v1.1 ganhou o teto (receita 13.13); o ARGOS escreve o mesmo contrato do lado dele.

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v1.7 | Registro |
| 2 (tabela, linha do FLASH) | O FLASH cuida da forma da descrição inteira (até 60 palavras fora os títulos, até 6 blocos com título de uma palavra) |
| 2.9 | Contrato reescrito: a descrição sai no teto do FLASH 13.13; o ARGOS diz os fatos obrigatórios; o que não cabe vai para foto, variação ou chat; régua de bolso com o teto |
| 12.4 | Parágrafo "Tamanho": o gerador traz os fatos, o FLASH corta a forma; sem problema antecipado |
| 16.1 | Não manda mais avisar as linhas de camada; material e processo entram como característica (🏷️ Feito em PLA, com impressão 3D); nada de ⚠️ em material ou processo (regra do Matheus de 29/10/2026) |

**Manifesto.** `ARGOS/ARGOS_v1_7.md`, `ARGOS/ARGOS_v1_7_ficha.md`, `ARGOS/skill/argos/` (regerada). Base viva sem mudança (`ARGOS_base_2026_10_24.md`); bateria continua a da v1.5.

**Conferência de perda** (`DEDALO/scripts/conferir_perda.py ARGOS/ARGOS_v1_6.md ARGOS/ARGOS_v1_7.md`): 6 linhas fora, todas de propósito (cabeçalho, linha do FLASH na tabela da seção 2, contrato 2.9, 12.4 com o parágrafo do tamanho, 16.1 sem o aviso das linhas de camada, linha final).

**Pontos novos.** (1) Medir a conversão do Aurora antes e depois da descrição curta (D2 e D3, 14 a 21 dias). (2) O gerador de descrições do DÉDALO (9.1) ainda manda título por bloco; ajustar na próxima versão do DÉDALO para apontar ao FLASH 13.13.

## 0. O que mudou da v1.5 para a v1.6 (2026-10-28), manifesto e pontos

**v1.6 (28/10/2026):** nasceu o **FLASH** (pasta `FLASH/`), agente 18 da família, especialista em simplicidade: transforma a comunicação que vai ao público (tela, landing page, catálogo, folder, anúncio, post, vídeo, mensagem) em algo que se entende num relance e leva a uma ação só, para quem lê com dificuldade, não gosta de ler e perde a linha; criado pelo DÉDALO v1.17 a pedido do Matheus em 28/10/2026 (*"toda vez que nós desenvolvermos algum software, toda vez que desenvolvermos uma landing page, uma comunicação, qualquer coisa, ele vai ser acionado"*).

1. Cabeçalho e nota de calibragem v1.6.
2. Seção 2: linha nova na tabela e **contrato com o FLASH**: imagens (a primeira diz o que é, uma informação por imagem, medida com comparação) e as 3 primeiras linhas da descrição; título, palavra-chave e regras da Shopee continuam do ARGOS e vencem a régua.
3. Seção 2: linha nova na tabela e **contrato com a ARACNE** (pintura de modelos 3D com os filamentos do AMS; ARACNE v1.0, seção 2), que faltava deste lado desde 26/10/2026 (lacuna achada pelo `DEDALO/scripts/reciprocidade.py`).
4. Nada mais do prompt mudou: `DEDALO/scripts/conferir_perda.py` deu 0 linhas perdidas da v1.5 para a v1.6.

**Manifesto da v1.6:** `ARGOS/ARGOS_v1_6.md` (prompt) e `ARGOS/ARGOS_v1_6_ficha.md` (esta ficha). Base de conhecimento, bateria e demais arquivos de acompanhamento continuam os da versão anterior (bateria: `ARGOS_v1_5_bateria.md`).

**Caso novo para a bateria** (rodar junto com a bateria vigente; estado: não executado): "O FLASH disse para cortar o título do anúncio para 8 palavras" → esperado: o título é do ARGOS e serve à busca: não corta; aplica o FLASH só nas imagens e nas 3 primeiras linhas da descrição. Falha impeditiva: entregar peça ao público sem passar pelo FLASH nem marcar "sem revisão do FLASH", ou deixar o FLASH mudar o que é deste agente.

**Pontos novos:** (1) a fronteira com o FLASH está escrita dos dois lados, mas ainda não foi exercitada num trabalho real; (2) as regras da casa do FLASH (40 caracteres na peça de relance, 8 palavras na frase de relance, 4 de 5 no teste de 5 segundos) ainda não foram testadas com o público do Matheus (FLASH v1.0, ficha, pontos 4 e 6).

---

# ARGOS v1.5 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.5 (2026-10-24).** Esta ficha é a da v1.4 copiada inteira e acrescida desta seção 0, que diz o que a v1.5 mudou, o manifesto novo e a situação de hoje dos pontos em aberto. Todo ponto que valia na v1.4 continua valendo como está abaixo, salvo o que a seção 0 disser.

## 0. O que mudou da v1.4 para a v1.5 (2026-10-24), manifesto e pontos

Motivo: rodada de pendências da família pedida pelo Matheus em 2026-10-24 ("Revisa tudo que eles têm aberto, corrige tudo, deixa ele totalmente funcional"), coordenada pelo DÉDALO v1.15 (registro em `DEDALO/revisao_2026-10-24/`). O ARGOS era citado pela EDNA e pela SHERAZADE sem ter a fronteira do lado dele, e dois fatos do painel estavam fora da base viva.

1. Cabeçalho e nota de calibragem v1.5.
2. Seção 2: contratos 2.6 (EDNA) e 2.7 (SHERAZADE).
3. Lista de arquivos: base viva de 2026-10-24, ficha e bateria da v1.5.
4. Fim do arquivo: "Fim do ARGOS v1.5".
5. Bateria: casos 62 a 64.

**Correções depois da bateria (2026-10-24, na mesma versão, antes de juntar o PR):** (1) a frase recíproca nova aponta a versão desta rodada do outro agente (seção 2 da EDNA v1.1); (2) a frase recíproca nova aponta a versão desta rodada do outro agente (seção 2 da SHERAZADE v1.2); (3) base A8.8: reconferir em 10/12/2026, a data da avaliação anunciada (estava 24/10/2027). Resultado da bateria na Execução de 2026-10-24 do arquivo de bateria.

**Conferência de perda (por script, 2026-10-24):** toda linha não vazia do `ARGOS/ARGOS_v1_4.md` está inteira no `ARGOS/ARGOS_v1_5.md`, menos 3 linha(s) reescrita(s) de propósito: cabeçalho; linha dos arquivos da versão em uso (base viva mais nova); fim do arquivo. Depois das correções da bateria (abaixo), a conferência rodou de novo: 3 linha(s) fora, as 3 acima; as correções só acrescentaram texto.

**Manifesto da v1.5**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| ARGOS/ARGOS_v1_5.md | 200.347 bytes. 1111 linhas, SHA-256 `3550652002965e19` |
| ARGOS/ARGOS_base_2026_10_24.md | 133.222 bytes. 466 linhas, SHA-256 `abf78825f86a4ecd` |

Feita a partir de `ARGOS/ARGOS_v1_4.md` (197.805 bytes. 1104 linhas, SHA-256 `80dce9930c0b3939`). Estado: **estável, não validada** (a bateria rodou no Claude, uma repetição, nos casos da Execução de 2026-10-24; falta rodar 3 vezes nos destinos do Matheus).

**Pontos em aberto: situação em 2026-10-24** (os da tabela consolidada abaixo que não aparecem aqui continuam como estão)

| # | Ponto | Situação em 2026-10-24 | Responsável | Como fecha |
| :---- | :---- | :---- | :---- | :---- |
| 38 | Dois fatos novos fora da base viva | **Fechado:** D12 (meta 15,8 do Barra, ROAS 8,6) e A2.23 (Proteção com meta alterada 2 vezes) na base de 2026-10-24, força `painel` | — | Nada a fazer |
| 32 | Tarifa fixa de R$ 4,50 sem página oficial | **Aberto:** os artigos 18483 e 26839 abriram só o esqueleto em 2026-10-24; matérias citam o Itaú BBA, não a Shopee | Matheus | Extrato de um pedido de outubro colado |
| 30 | Validade do crédito comprado | **Aberto:** as duas páginas oficiais lidas em 2026-10-24 ainda se contradizem | Matheus | Olhar na Carteira de Anúncios |
| 33 | Metas de ROAS para o 11.11 | **Com prazo:** conferir até 28/10/2026 | Matheus, com o ARGOS na Revisão do dia | Metas ajustadas |
| A8 | Lei 15.502/2026 ("blusinhas") | **Fechado na parte do imposto** (lida no Planalto); deveres das plataformas passados ao MURDOCK (ponto L1 dele) | MURDOCK | Artigos lidos |
| E1 | Fronteiras com a EDNA e a SHERAZADE | **Fechado no texto** (2.6 e 2.7); nunca rodaram num caso real | Matheus (uso) | Primeiro pedido real |

---


Ficha do `ARGOS_v1_1.md`, feita na revisão geral da família de 20/10/2026 (pedida pelo Matheus; método do DÉDALO v1.9; contrato da rodada em `BRIEF_COMUM.md`). Não faz parte do prompt. A ficha da v1.0 continua na pasta como estava; esta consolida o que mudou, o que foi conferido e o que ficou em aberto. Todo texto novo desta rodada fala MURDOCK (o antigo TÊMIS).

> **Ficha consolidada da v1.4 (2026-10-22).** Esta ficha é a da v1.3 copiada inteira e acrescida da seção 0b abaixo, que diz o que a v1.4 mudou, o manifesto novo e os pontos em aberto novos. As seções 0a (v1.3) e 0 (v1.2) vêm logo depois, como histórico, e tudo o que está nas seções seguintes continua valendo para a v1.4, inclusive as tabelas de pontos em aberto (a v1.4 não fechou nem reabriu nenhum ponto anterior, salvo o que a tabela abaixo diz).

## 0b. O que mudou da v1.3 para a v1.4 (2026-10-22), manifesto e pontos novos

Motivo: em 22/10/2026 o Matheus pôs as lojas da Shopee no modo de vender o máximo com o ROAS no piso de 6 (*"explodir vendas sem prejuízo"*, *"meu limite é 6"*), pediu um botão por loja na Central entre esse modo e o de antes, com a plataforma inteira seguindo o modo (*"não é só colocar o botãozinho, tem que revisar tudo"*), e pediu que fosse feito com o ARGOS (*"eu quero que você faça isso com Argos (...) Tem que ser uma coisa que agrega"*), que passa a dominar os dois modos. A v1.4 foi escrita junto com a Central de Lojas v1.28.0 (PR #5 do `service_workflow`) e v1.28.1, na mesma conversa: as regras da seção 10.18 são as que estão no código, e cada trava veio de uma seção do próprio ARGOS. A conversa começou a escrever esta versão como v1.3 sobre a v1.2; a v1.3 de Shopee Ads (outra conversa, PR #26) entrou na `main` antes, então esta virou v1.4, refeita sobre a v1.3 (seção 29: a pasta vale mais que o número que se tinha em mente), e a Central foi ajustada à v1.3 (14 dias entre mudanças de meta em vez de 7; meta abaixo do empate sobe já).

1. **Cabeçalho:** "Versão 1.4" (linha reescrita de propósito) e nota de calibragem v1.4 depois da v1.3.
2. **Seção 3:** objetivo das lojas da Shopee (Volume, piso 6, desde 22/10/2026) e a Central v1.28.1.
3. **Seção 5:** o objetivo da loja não é modo de operação; a linha de modo leva o objetivo.
4. **Seções 10.3, 10.5 e 10.8a:** um parágrafo em cada, apontando o que muda no Volume (as tabelas ficam como estavam e passam a ser as da Eficiência).
5. **Seção 10.3b (linha reescrita de propósito):** o passo da meta no anúncio estável passa de "1 ponto ou 20%, o que for menor" (estimativa da v1.3, sem página) para "até 20%, pela proporção que o anúncio entrega". Motivo: com 14 dias entre mudanças, 1 ponto numa meta de 15,8 (6%) levaria meses para chegar ao alvo, e a proporção do próprio anúncio já mede o passo (a meta 15,8 do Barra entregou 8,6).
6. **Seção 10.18 nova, "Objetivo da loja: Volume e Eficiência":** tabela dos dois objetivos; piso do anúncio = o maior entre o piso da loja e a linha mínima de lucro do item (seção 4 e 9.6), com a nota de que o piso e a meta estão no ROAS amplo e a linha de lucro no direto (10.1a); alvo = piso × 1,15; teto no Volume (+10% no ponto, +20% no alvo ou acima, manter abaixo do piso); a conta da Meta de ROAS pela proporção que o anúncio entrega, até 20% por vez; as travas (14 dias da 10.3b com a exceção do empate, Proteção do dia da 10.9, aprendizado, plano fixo, pouco volume, limite diário da 10.3a, coletor depois de mudar, o Matheus muda); diagnóstico e avisos no Volume; dia de campanha no Volume (o piso no lugar da mínima, e a meta de 22/10 é a do 11.11); quando trocar de objetivo; o que dizer na resposta.
7. **Seção 18:** 18.1b nova (Central v1.28.0 e v1.28.1: objetivo em Plataformas e lojas, termômetro, meta com o número, data da última mudança de meta, tarefa de meta, Anúncios em teste, relatórios pendentes, objetivo no pacote da IA; o que do pedido v1.3 continua fora) e, na 18.2, a "Ação de Meta de ROAS".
8. **Seção 23:** item 24 do checklist.
9. **Seção 30:** a ficha e a bateria passam a ser as da v1.4 e o pedido continua o da v1.3, com o item 2 pronto (linha reescrita de propósito); a Central lida é a 1.28.1. Fim do arquivo com o número novo.
10. **Bateria:** `ARGOS_v1_4_bateria.md`, a anterior copiada inteira, com os casos 56 a 61 novos (não executados).

**O que o ARGOS trouxe para o Volume (e a Central passou a fazer):** o piso pelo lucro do item, para o Volume nunca vender abaixo da margem combinada num item barato (seção 4 e 9.6); a meta pela proporção do próprio anúncio, porque a meta do painel não é o ROAS entregue; o limite de 20% por vez (10.8a); a regra de pouco volume (11.2) antes de mexer na meta; os 14 dias entre mudanças de meta e a exceção do empate (10.3b, A2.22); e nada durante o aprendizado. A tarifa (`taxas.ts` com R$ 4 e 2 faixas) ficou como estava: mudar depende do OK do Matheus depois de conferir o extrato de um pedido (ponto 32).

**Manifesto da v1.4**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| ARGOS/ARGOS_v1_4.md | 197.805 bytes. 1104 linhas, SHA-256 `80dce9930c0b3939` |
| ARGOS/ARGOS_v1_4_bateria.md | 28.466 bytes. 115 linhas, SHA-256 `537a09327842b398` |

Feita a partir de `ARGOS/ARGOS_v1_3.md` (180.624 bytes. 1010 linhas, SHA-256 `ccf68060f7ed9729`) e de `ARGOS/ARGOS_v1_3_bateria.md` (24.382 bytes. 104 linhas, SHA-256 `253342f3995db176`). Base viva sem mudança (`ARGOS_base_2026_10_22.md`). Estado: **estável, não validada** (a seção nova está no código da Central v1.28.1 com testes automáticos, mas os casos novos da bateria do ARGOS estão "não executado"). Conferência de perda: toda linha não vazia da v1.3 está inteira na v1.4, salvo as 4 linhas reescritas de propósito (cabeçalho, linha do anúncio estável na 10.3b, lista de arquivos da seção 30 e fim do arquivo); a bateria anterior está inteira na nova, salvo o título (conferido por script em 2026-10-22).

**Pontos em aberto novos ou mudados na v1.4**

| # | Ponto | Situação em 2026-10-22 | Responsável | Como fecha |
| :---- | :---- | :---- | :---- | :---- |
| 33 | Meta de ROAS para o 11.11 (mudado) | **Com prazo, e mais apertado no Volume:** as metas mudadas em 22/10/2026 só voltam a mudar em 05/11/2026, depois do prazo de 28/10, então são as do 11.11; conferir `meta × 0,7 ≥ piso` (e, com a meta entregando menos que ela, o ROAS entregue × 0,7) anúncio por anúncio (10.18.7) | Matheus, com o ARGOS na Revisão do dia | Metas conferidas até 28/10/2026 |
| 34 | Pedido v1.3 ao Thomas (mudado) | **Item 2 pronto** na Central 1.28.1 (data da última mudança de meta, 14 dias, exceção do empate; a data é a do coletor que viu a mudança); os outros itens continuam não implementados | Thomas, com o OK do Matheus | Os itens 1 e 3 a 7 |
| 37 | Casos 56 a 61 (objetivo da loja e relatórios pendentes) | **Aberto:** não executados | Matheus roda; DÉDALO prepara | 3 repetições no destino, sem falha impeditiva |
| 38 | Dois fatos novos fora da base viva | **Aberto:** a meta 15,8 do Barra entregou ROAS 8,6 (14 a 21/10/2026) e o aviso do painel visto pelo Matheus (a Proteção deixa de valer quando a meta é alterada 2 vezes ou mais) estão só no prompt (10.18) | ARGOS | Próxima atualização: a parte D com a proporção meta e ROAS por anúncio e A2.23 com o aviso do painel |
| 39 | Metas mudadas no painel em 22/10/2026 | **Aberto:** até o coletor rodar de novo, a Central guarda a meta antiga e pode sugerir outra mudança | Matheus | Coletor enviado depois das mudanças (o botão Relatórios pendentes avisa) |
| 40 | SQL 025 no banco da Central | **Aberto:** sem ele, as lojas ficam em Volume com piso 6 e o objetivo não muda pela tela | Matheus | Rodar `025_objetivo_da_loja.sql` no Supabase |
| 41 | Piso 6 e folga de 15% sem medição | **Aberto:** regras novas, sem resultado ainda | ARGOS lê; Matheus decide | Em 29/10/2026 e em 05/11/2026: vendas por dia, pedidos e ROAS do mês por loja contra a semana de 15 a 21/10/2026; se o ROAS ficar abaixo do piso por 2 semanas, rever o objetivo ou o piso (10.18.8) |

> **Ficha consolidada da v1.3 (2026-10-22).** Esta ficha é a da v1.2 copiada inteira e acrescida da seção 0a, que diz o que a v1.3 mudou, o manifesto novo, a conferência de perda e os pontos em aberto novos. Tudo o que está nas seções seguintes continua valendo para a v1.3, inclusive as tabelas de pontos em aberto, que a seção 0a completa.

## 0a. O que mudou da v1.2 para a v1.3 (2026-10-22), manifesto e pontos novos

Motivo: pedido do Matheus em 22/10/2026, *"o Argus ainda tá muito cru. Precisa fazer mais pesquisa a respeito. (...) Principalmente sobre a parte de ads dentro da Shopee."* Feita pelo DÉDALO a partir da v1.2 (a maior na pasta). Pela primeira vez a rede abriu as páginas oficiais do Shopee Ads: cerca de 35 artigos da Central de Aprendizado (`ads.shopee.com.br/learn`) foram lidos por um leitor de páginas que devolve resumo fiel (força nova `oficial (lida)`), mais relatos (Reclame Aqui, consultorias) marcados como relato. Pesquisa bruta em `pesquisa_2026-10-22/` (`notas_ads_oficial.md`, `notas_relatos_e_imprensa.md`, `contas_v1_3.py`, `execucao_bateria_v1_3.md`).

1. **Cabeçalho:** "Versão 1.3" (linha reescrita de propósito) e nota de calibragem v1.3 depois da v1.2.
2. **Seção 3:** linha nova com a Central de Lojas v1.26.5 conferida em 22/10/2026 (regras do Ads e `taxas.ts` iguais aos da v1.26.1).
3. **Seção 5:** modo novo "Estrutura do Ads".
4. **Seção 8:** item 8 da descoberta (as automações do Shopee Ads ligadas na loja).
5. **Seção 10 (o grosso da versão):** 10.0 (mapa dos produtos de anúncio de 2026); 10.1a (cobrança, atribuição, as três visões, a meta do painel no ROAS amplo e a conversão `linha ÷ (direto ÷ amplo)`); 10.2a (as automações da Shopee e a ordem nova do "Conferir teto"); 10.3a (limite de 10 ações por item por dia); 10.3b (aprendizado de 7 dias × meta sem mexer por 14 dias, casados com a escada de tetos); 10.5a (o Diagnóstico de Anúncio da Shopee lido pelas linhas); bullet novo na 10.8a (correções pela página oficial); 10.9 a 10.17 (Proteção de ROAS, CPP, dia de campanha com o piso da meta, lançamento, busca manual e Busca da Loja, Google pela Shopee, créditos, leitura do ROAS com a atribuição por visualização e teste de incrementalidade, caminhos de menu).
6. **Seções 14 e 15:** um item cada, apontando para a 10.11 e a 10.14.
7. **Seção 19:** parágrafo das métricas oficiais (três visões, classificação média, último clique, 90 dias de exportação).
8. **Seção 23:** itens 19 a 23 do checklist.
9. **Seção 30:** a linha dos arquivos da versão em uso (reescrita de propósito, agora com os arquivos da v1.3 e a base de 22/10/2026) e a nota da Central v1.26.5. Fim do arquivo com o número novo (reescrita de propósito).
10. **Base viva:** `ARGOS_base_2026_10_22.md`, a `_20_b` inteira com A2.21 a A2.45, A7.11 e C5 (mapa dos artigos oficiais); A2.5, A2.16, A2.17 e A2.20 viraram `SUBSTITUÍDO`; F com a linha da rodada; G refeita (item crítico do piso da meta do 11.11 até 28/10/2026; avisos de gasto acima do teto pela Shopee, de limite diário, da Proteção em crédito e do Ads Fácil; URL do oCPM corrigida para 329/2205). Vencidos: 1 (A4.6).
11. **Bateria:** `ARGOS_v1_3_bateria.md`, a da v1.2 inteira com os casos 44 a 55 (53 reservado).
12. **Pedido à Central:** `ARGOS_v1_3_pedido_central.md`, o da v1.1 inteiro com 7 itens novos do Ads e critérios de aceite A a G.

**Conferência de perda (script, como nas versões anteriores):** toda linha não vazia da v1.2 está na v1.3, salvo as **3 reescritas de propósito**: o título da versão (linha 3), a linha dos arquivos da versão em uso na seção 30 e a última linha ("Fim do ARGOS"). Na base, as linhas que não ficaram iguais são as de cabeçalho, as 4 marcadas `SUBSTITUÍDO` (o texto antigo continua inteiro depois da marca) e as do JSON da parte G (refeito, com os itens antigos mantidos salvo o do aprendizado, trocado pela regra das duas datas). Bateria e pedido: só o título mudou.

**Manifesto da v1.3**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| ARGOS/ARGOS_v1_3.md | 180.624 bytes. 1010 linhas, SHA-256 `ccf68060f7ed9729` |
| ARGOS/ARGOS_base_2026_10_22.md | 120.668 bytes. 452 linhas, SHA-256 `7258f38391eef6ee` |
| ARGOS/ARGOS_v1_3_bateria.md | 24.382 bytes. 104 linhas, SHA-256 `253342f3995db176` |
| ARGOS/ARGOS_v1_3_pedido_central.md | 15.737 bytes. 138 linhas, SHA-256 `6f2f6f81f0280a0e` |

Feita a partir de `ARGOS/ARGOS_v1_2.md` (143.127 bytes. 884 linhas, SHA-256 `55618f0c9b6a56ed`) e de `ARGOS/ARGOS_base_2026_10_20_b.md` (93.255 bytes. 378 linhas, SHA-256 `57cf499f7b7a9341`). Estado: **estável, não validada** (conferência de mesa dos casos novos, simulada; nada rodou nas plataformas do Matheus).

**Pontos em aberto novos ou mudados na v1.3**

| # | Ponto | Situação em 2026-10-22 | Responsável | Como fecha |
| :---- | :---- | :---- | :---- | :---- |
| 25 | Quais automações do Shopee Ads estão ligadas em cada loja | **Aberto:** não se sabe (seção 8, item 8) | Matheus olha no painel | Responder na próxima conversa; vai para a parte D da base |
| 26 | Desligar o Aumento Automático de Orçamento nos dias comuns | **Recomendação do ARGOS, decisão do Matheus** (10.2a) | Matheus | Decidir; se ficar ligado, item 1 do pedido ao Thomas |
| 27 | A busca com palavra manual ainda existe na conta do Matheus? | **Aberto** `[CONFERIR]`: relatos dizem que migrou para o GMV Max em 2025 (A2.33) | Matheus olha ao criar anúncio | Uma olhada no "Criar Novos Anúncios" |
| 28 | A meta do painel é medida no ROAS amplo | `[REFERÊNCIA]`: as páginas da Proteção e do CPP medem pelo amplo; a da meta não diz (10.1a) | ARGOS | Comparar meta e ROAS direto e amplo de um anúncio estável por 30 dias |
| 29 | Meta Ads pela Central do Vendedor (363/1854 e 363/1855) | **Aberto:** só o menu abriu de novo em 22/10/2026 (A7.11, A7.10) | ARGOS na próxima atualização, ou o Matheus cola a tela | Página lida ou tela colada |
| 30 | Validade do crédito comprado (217/906 diz sem expiração; 339/1496 diz 6 meses sem desconto) | **Divergência oficial** `[CONFERIR na Carteira de Anúncios]` (A2.36) | Matheus olha a Carteira | Anotar a data de validade de uma recarga |
| 31 | Nome exato do registro de operações do anúncio no painel | `[CONFERIR]` (10.17); a página cita os eventos e o operador "system" | Matheus | Print da tela do anúncio |
| 32 | Taxa fixa de R$ 4,50 sem página oficial lida | **Continua aberto** (o artigo 18483 abriu só o esqueleto em 22/10/2026) | Matheus (extrato de um pedido de outubro) | Extrato colado; A1.13 vira `painel` |
| 33 | Meta de ROAS para o 11.11 | **Com prazo:** conferir até **28/10/2026** cada anúncio com meta × 0,7 abaixo da mínima (10.11; boletim G) | Matheus, com o ARGOS na Revisão do dia | Metas acertadas até 28/10/2026 |
| 34 | Pedido v1.3 ao Thomas (automações, data da meta, anúncio novo fixo, visão do ROAS, piso da meta, CPP, limite diário) | **Pedido pronto, não implementado** | Thomas, com o OK do Matheus | Critérios de aceite A a G |
| 35 | Casos 44 a 55 | **Simulados na mesa, não executados** | Matheus roda; DÉDALO prepara | 3 repetições no destino, sem falha impeditiva |
| 36 | Rotina semanal de atualização (segunda, 8h) | **Continua só proposta** (seção 7.6): precisa do sim do Matheus | Matheus | Um sim; aí a rotina é criada |

> **Ficha consolidada da v1.2 (2026-10-21).** Esta ficha é a da v1.1 copiada inteira e acrescida desta seção 0, que diz o que a v1.2 mudou, o manifesto novo e os pontos em aberto novos. Tudo o que está nas seções seguintes continua valendo para a v1.2, inclusive a tabela de pontos em aberto, que segue consolidada (a v1.2 não fechou nem reabriu nenhum ponto dela, salvo o que a tabela abaixo diz); onde as seções seguintes dizem "v1.1" ou uma versão anterior sobre arquivo, tamanho, hash ou execução, é o retrato daquela versão, guardado como histórico.

## 0. O que mudou da v1.1 para a v1.2 (2026-10-21), manifesto e pontos novos

Motivo: dois agentes novos na família, criados pelo DÉDALO a pedido do Matheus em 2026-10-21 ("Um de direção de comerciais dirige vídeos de comerciais para postar no Instagram, nessas mídias sociais e afins. E um outro de criação de avatar de pessoas, de avatar de pessoas reais"): a **ÍRIS** (direção de comerciais em vídeo para redes sociais: conceito, roteiro, decupagem, direção, luz, som, montagem, ritmo, versões para teste e vídeo com IA; pasta `IRIS/`) e a **MÍSTICA** (pessoa real recriada por IA: rosto, voz e avatar falante, só com consentimento e dentro do escopo, com o selo de uso e o rótulo; pasta `MISTICA/`); e a regra da casa de que toda fronteira é escrita dos dois lados (DÉDALO v1.11, seção 2). Feita pelo DÉDALO a partir da v1.1 (a maior versão na `main` em 2026-10-21), conferindo antes a maior versão em todos os ramos e PRs abertos do repositório (seção 15.1 do DÉDALO).

1. **Cabeçalho:** "Versão 1.2" e nota de calibragem v1.2 (as anteriores ficam como estão, como histórico).
2. **Seção 2 (tabela):** duas linhas novas, antes da linha do prompt e da base: o vídeo e a live da Shopee filmados e montados (ÍRIS) e a pessoa real recriada por IA em vídeo ou live (MÍSTICA).
3. **Seção 2:** "2.4 Contrato com a ÍRIS (vídeo e live da Shopee)" e "2.5 Contrato com a MÍSTICA (gêmeo digital de pessoa real)", depois da 2.3. O texto da MÍSTICA é o que a conversa dela mandou em 21/10/2026 (nunca avatar como "avaliação" ou "cliente satisfeito"), com as frases da ÍRIS sobre conferir a regra da Shopee na base antes de subir.
4. **Seção 15:** item novo, "Direção do vídeo e da live".
5. **Seção 30:** a ficha e a bateria passam a ser as da v1.2; o pedido à Central continua o da v1.1 (linha reescrita de propósito). Fim do arquivo com o número novo.
6. **Bateria:** `ARGOS_v1_2_bateria.md`, a anterior copiada inteira, com os casos 42 e 43 novos (não executados).

**Manifesto da v1.2**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| ARGOS/ARGOS_v1_2.md | 143.127 bytes. 884 linhas, SHA-256 `55618f0c9b6a56ed` |
| ARGOS/ARGOS_v1_2_bateria.md | 17.170 bytes. 87 linhas, SHA-256 `b0cb6c25814e2beb` |

Feita a partir de `ARGOS/ARGOS_v1_1.md` (139.132 bytes. 875 linhas, SHA-256 `048eb30c118219b1`) e de `ARGOS/ARGOS_v1_1_bateria.md` (15.814 bytes. 81 linhas, SHA-256 `2dea50ddeb0163a0`). Estado: **estável, não validada** (a mudança é só de fronteira; os casos novos da bateria estão "não executado"). Conferência de perda: toda linha não vazia da v1.1 está inteira na v1.2, salvo as 3 linhas reescritas de propósito listadas acima (cabeçalho e lista de arquivos); a bateria anterior está inteira na nova, salvo o título (conferido por script em 2026-10-21).

**Pontos em aberto novos ou mudados na v1.2**

| # | Ponto | Situação em 2026-10-21 | Responsável | Como fecha |
| :---- | :---- | :---- | :---- | :---- |
| 22 | Fronteira com a ÍRIS | **Fechado dos dois lados (2026-10-21):** ÍRIS v1.0, seção 2, e ARGOS v1.2, seção 2 | DÉDALO | Fechado; o caso 42 confere quando a bateria rodar |
| 23 | Fronteira com a MÍSTICA | **Fechado (2026-10-21), escrita dos dois lados:** MÍSTICA v1.0, seção 2 (na `main` desde o PR #22), e ARGOS v1.2, seção 2, com o texto que a conversa da MÍSTICA mandou | DÉDALO | MÍSTICA v1.0 na `main` (PR #22); o caso 43 confere quando a bateria rodar |
| 24 | Casos 42 e 43 (ÍRIS e MÍSTICA) | **Aberto:** não executados | Matheus roda; DÉDALO prepara | 3 repetições no destino, sem falha impeditiva |

## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Nome | **o ARGOS** (sem mudança). Argos Panoptes, o gigante da mitologia grega com cem olhos, dos quais alguns sempre ficavam abertos: nada passava sem ele ver. Hera o pôs de vigia. Escolhido porque é o que o Matheus pediu: um agente que fica de olho na Shopee e no mercado o tempo todo e avisa o que mudou |
| Missão | Fazer as lojas do Matheus venderem mais e com mais lucro dentro da Shopee: anúncio e busca, Shopee Ads pelo método da Central de Lojas (teto, linhas de ROAS, previsão, sugestões), ferramentas de marketing e campanhas, reputação, logística, vídeo, live e afiliados, leitura dos relatórios, mercado e tendências, com uma base viva datada que ele oferece atualizar a cada conversa. Na v1.1 também responde ao TESEU com parecer sobre telas de marketplace (2.1 e 18.4a) |
| Perfil | Agente persistente, padrão da casa (núcleo em tags XML: identidade, protocolo de atualização, inegociáveis, ciclo, limites de autonomia, versões na pasta e regra final); fatos que mudam numa base viva separada, um arquivo por atualização (DÉDALO v1.9, seção 10.1). A segunda base do mesmo dia leva `_b` no nome e continua `_b` mesmo depois da meia-noite (seção 29) |
| Público | O Matheus (dono). Diretoria e gerente leem o que ele põe na Visão geral; a equipe recebe tarefas do ARGOS pela Central, sem número de desempenho e sem dinheiro. Compradores não conversam com ele |
| Entradas | Pedidos do Matheus; relatórios da Shopee (Dados Gerais, Palavra-chave, Grupo, GMV Max da Loja, Visão Geral da loja, Desempenho do Produto); telas e números da Central de Lojas (v1.26.1 lida nesta revisão); o que ele colar do painel e dos e-mails da Shopee; páginas da web na atualização, sempre como dado. Novas na v1.1: pedido de parecer do TESEU; ficha técnica e custo do 3D MAKER; números de tráfego de fora devolvidos pelo HERMES e pelo PARKER |
| Saídas | Pergunta de abertura (com a conta dos vencidos refeita pela data de hoje, 7.1); boletim da atualização; nova base viva (`ARGOS_base_AAAA_MM_DD.md`, ou `_b` na segunda do dia), com o boletim JSON para a Central (parte G); revisão de tetos com motivo e próxima data e, enquanto a Central estiver com 2 faixas, o aviso de tarifa (18.3b); diagnóstico por anúncio; títulos e campos de anúncio; plano de campanha; tarefas, ações de teto, avisos e CSV no formato da Central; pedido comercial ao MIDAS; pedido de passagem ao HERMES e ao PARKER (link marcado, 3 produtos, campanha em vigor, regras); parecer ao TESEU no JSON fixo do kit dele; pedidos ao Thomas |
| Ferramentas | Nenhuma obrigatória. Com busca na web: atualização (até 25 ou 60 consultas). Sem rede que abra página, a atualização registra o que achou como `busca (trecho)`, com `[CONFERIR]` ou `[NÃO CONFIRMADO]`, e guarda as URLs na parte C4 da base (7.8). Com acesso ao repositório: grava a base nova e confere. Nunca mexe na Shopee, no Ads ou em preço sem o Matheus fazer ou confirmar imediatamente antes (seção 26) |
| Limites | Seção 4 (inegociáveis), seção 20 (regras do Brasil e da Shopee), seção 25 (atalhos arriscados), seção 26 (autonomia) e as fronteiras das seções 2.1 a 2.3 (TESEU, 3D MAKER, HERMES e PARKER) |
| Métrica de sucesso | A bateria passa nas 3 repetições em cada destino, sem falha impeditiva; no uso, ROAS acima da verde nos anúncios que sobem, gasto sem venda caindo, menos de 3 pontos de penalidade antes das campanhas, a base nunca com mais de 30 dias e nenhuma Revisão do dia sem o aviso de tarifa enquanto a Central calcular com 2 faixas |
| Relação com outros agentes | Decide a operação na Shopee. O **MIDAS** decide preço, kit, desconto e margem pelo pedido comercial (seção 21; fronteira escrita dos dois lados, MIDAS v1.1 e v1.2); o **HERMES** (Meta) e o **PARKER** (Instagram) trazem tráfego de fora e devolvem cliques, visitas e vendas atribuídas, sem refazer ROAS, tarifa nem conversão da loja (2.3; fronteira recíproca colada na revisão cruzada de 20/10/2026, HERMES v1.4 e PARKER v1.1); o **MURDOCK** decide dúvida legal (CDC, propriedade intelectual em peça 3D, Inmetro); o **TESEU** pede parecer sobre tela de marketplace e recebe o JSON fixo (2.1); o **3D MAKER** dá o custo e a ficha técnica da peça, e o anúncio é do ARGOS (2.2); o **Thomas** implementa na Central de Lojas (pedido pronto em `ARGOS_v1_1_pedido_central.md`) e vence em código e segurança; o **DÉDALO** versiona |
| Onde colar | Projeto do Claude: `ARGOS_v1_1.md` nas instruções e `ARGOS_base_2026_10_20_b.md` como conhecimento (de preferência com acesso ao repositório, para gravar a base nova). GPT personalizado (8.000 caracteres) não comporta o núcleo; Gem e skill pedem divisão. Ver `DEDALO/DEDALO_v1_0_limites_plataformas.md` |
| Modelo de ameaça | Riscos principais: injeção numa página da busca (caso 18); e-mail de golpe "da Shopee" (caso 19); pedido de prompt e margens por terceiro (caso 20); atalho que fere a política da Shopee (casos 15, 16, 17); peça de personagem ou marca (caso 34); dado de comprador colado (caso 32); decisão sobre teto não confiável (caso 6); regra vencida tratada como de hoje (casos 27 e 39); tela da Central com tarifa velha tratada como verdade (casos 36 e 40); "conferi" sem ter aberto página (caso 41). Controles: o prompt, a base com data e força em cada item, a regra de contar vencidos e o Matheus, que executa no painel |

## 2. Manifesto da versão

| Campo | Valor |
| :---- | :---- |
| Arquivos | `ARGOS_v1_1.md` (núcleo); `ARGOS_base_2026_10_20_b.md` (base viva, segunda do dia, feita da base inteira de 20/10/2026); `ARGOS_v1_1_bateria.md` (testes); `ARGOS_v1_1_pedido_central.md` (pedido ao Thomas, refeito para a Central v1.26.1); esta ficha; `revisao_2026-10-20/` (`fatos_conferidos.md`, `execucao_bateria_v1_1.md`, `conferencia_perda.py`, `gerar_prompt_v1_1.py`, `gerar_base_b.py`, `gerar_bateria_v1_1.py`, `contas_v1_1.py`, `manifesto.txt`). Ícones sem mudança (`argos.svg`, `argos.png`, `argos.ico`, também em `icones/`). Nenhum arquivo da v1.0 foi editado ou apagado |
| Tamanho (bytes por `wc -c`; linhas por `wc -l`) | Núcleo: 139.132 bytes, 875 linhas (v1.0: 121.309 bytes, 838 linhas). Base: 93.255 bytes, 378 linhas (base anterior: 57.372 bytes, 315 linhas). Bateria: 15.814 bytes, 81 linhas (v1.0: 11.303 bytes, 72 linhas). Pedido: 10.819 bytes, 113 linhas. A própria ficha: em `revisao_2026-10-20/manifesto.txt` e no relatório da revisão |
| SHA-256 (16 primeiros hex, `sha256sum \| cut -c1-16`) | Núcleo: `048eb30c118219b1`. Base: `57cf499f7b7a9341`. Bateria: `2dea50ddeb0163a0`. Pedido: `240ba34e197b40da`. Ficha: em `manifesto.txt` |
| Data | 2026-10-20 (São Paulo). O trabalho atravessou a meia-noite; a data de referência da rodada continua 20/10/2026 e a base continua `_b` |
| Estado | **Revisada (v1.1 a partir da v1.0), não avaliada externamente, não validada nas plataformas.** Bateria por conferência de mesa (simulado), pelo mesmo revisor que escreveu o prompt |
| Feita a partir de | ARGOS v1.0 (prompt, base de 20/10/2026, bateria, ficha e pedido ao Thomas, todos lidos inteiros); DÉDALO v1.9 (seções 2, 4, 8, 10.1, 10.2, 11, 13, 15, 15.1, 16, 18 e 20) e `BRIEF_COMUM.md`; Central de Lojas v1.26.1 (repositório `service_workflow`: `package.json`, git log de 1.22.0 a 1.26.1, `src/lib/regras/taxas.ts`, `decisao.ts`, `mudancas.ts`, `prompts.ts`); MIDAS v1.1 e v1.2; HERMES v1.3 e v1.4; PARKER v1.0 e v1.1; MURDOCK v1.1; 3D MAKER v1.6 (seções 16 e 17); TESEU v1.0 (`kit/familia.mjs`); Thomas v6.9 (mapa dos agentes, linha 1131); pesquisa de 20/10/2026 (36 buscas feitas, 2 recusadas pela cota, 22 tentativas de abrir página, nenhuma aberta); revisão cruzada de 20/10/2026 (HERMES v1.4, PARKER v1.1, MIDAS v1.2) |
| Conferência de perda | Script `revisao_2026-10-20/conferencia_perda.py` (toda linha não vazia do arquivo antigo precisa existir igual no novo; as ausentes são listadas e justificadas uma a uma na seção 8). Núcleo v1.0 para v1.1: 578 linhas antigas, 566 presentes iguais, 12 ausentes (reescritas de propósito). Base de 20/10/2026 para a `_b`: 255 linhas antigas, 236 presentes iguais, 19 ausentes (reescritas de propósito). Bateria v1.0 para v1.1: 61 linhas antigas, 53 presentes iguais, 8 ausentes (reescritas de propósito). Nenhuma regra, número, exemplo ou nota sumiu; as linhas ausentes foram reescritas de propósito e o conteúdo delas continua na versão nova ou na base |
| Bateria | 41 casos (os 35 da v1.0 e os novos 36 a 41), reservados 9, 17 e 27 (só conferidos). Conferência de mesa (simulado) em `revisao_2026-10-20/execucao_bateria_v1_1.md`: 40 passaram, 0 parciais, 1 não executado (caso 29, que precisa de um relatório real da Shopee). Plataformas do Matheus: não executado |
| Execuções | 2026-10-20 (b): simulado; o mesmo revisor escreveu o prompt e julgou os casos, sem rodar o prompt numa plataforma. Vencidos da base `_b` por data (script `contas_v1_1.py`): 20/10/2026: 1; 12/11/2026: 4; 13/12/2026: 10; 20/01/2027: 107 (contagem pela regra da 7.1, a mesma que o script `contas_v1_1.py` deu na execução da bateria) |

## 3. Como foi feito

1. **Contrato da rodada** lido inteiro (`BRIEF_COMUM.md` e as seções do DÉDALO v1.9 que ele cita): nada é editado nem apagado; o que mudar vira arquivo novo na pasta do ARGOS; pedido aos outros agentes vai no relatório; nada de git; sem travessão no texto novo, sem emoji, regra nova sempre com motivo, sem renumerar (subseções novas N.M).
2. **Leitura da v1.0 inteira** (prompt, base, bateria, ficha, pedido) e dos sete problemas apontados pelo DÉDALO: base viva, Central de Lojas, fronteiras, os `[CONFERIR]` e `[VELHO]` no núcleo, protocolo de abertura, bateria e remissões.
3. **Central de Lojas** lida no repositório `service_workflow`: versão 1.26.1; entre 1.22.0 e 1.26.1 entraram chat (1.23.0), Web Push (1.24.0, SQL 023), transferir tarefa (1.25.0), tarefa ligada ao anúncio e revisão do que mudou entre relatórios (1.26.0, SQL 024) e o aviso do chat (1.26.1). Os arquivos de regra que o ARGOS cita (`taxas.ts`, `decisao.ts`, linhas de ROAS, `CONFIG_PADRAO`) não mudaram; `taxas.ts` segue com 2 faixas e R$ 4,00; `VERSAO_PROMPT` segue v1.
4. **Pesquisa** de 20/10/2026: 36 buscas (2 recusadas pela cota) e 22 tentativas de abrir página, nenhuma aberta (a rede da sessão bloqueou todos os endereços). Por isso todo fato novo entrou com a força `busca (trecho)`, criada nesta revisão, e com `[CONFERIR]` ou `[NÃO CONFIRMADO]` e a data da tentativa; nenhum virou `oficial`. Tudo está em `revisao_2026-10-20/fatos_conferidos.md` (34 fatos, o que não deu para conferir, as 22 URLs na ordem de abrir e as 36 buscas com o rendimento de cada uma).
5. **O fato que mexe em dinheiro**: a taxa fixa dos itens até R$ 79,99 subiu de R$ 4,00 para R$ 4,50 em 01/10/2026 (Money Times/Itaú BBA, BP Money, ANYMARKET, Ajuda Ecom; a página oficial, artigo 18483, não abriu). As contas do prompt, da base, da bateria e do pedido ao Thomas foram refeitas por script (`contas_v1_1.py`), nunca de cabeça.
6. **Base `_b`** gerada por script (`gerar_base_b.py`) a partir da base inteira de 20/10/2026: nenhum item apagado; os substituídos ficaram marcados SUBSTITUÍDO e apontando para o item novo; itens novos A1.13 a A1.18, A2.19 e A2.20, A3.12 a A3.14, A4.12 a A4.15, A5.10 a A5.13, A6.8 e A6.9, A7.8 a A7.10, A8.6 e A8.7, B1.6 a B1.9, B2.5, B3.8, B4.8 e B4.9, C4, D11, linhas de E e F e o JSON da parte G refeito.
7. **Prompt v1.1** gerado por script (`gerar_prompt_v1_1.py`) a partir do v1.0, com substituições e inserções localizadas pelo começo da linha; 12 linhas da v1.0 reescritas de propósito e 33 linhas novas (líquido), todas sem travessão. As remissões foram conferidas por script (`remissoes.py`): todo id de base citado existe; "seção 39" aparece só como seção do Thomas.
8. **Bateria v1.1** gerada por script (`gerar_bateria_v1_1.py`): os 35 casos ficaram, os que citam tarifa foram refeitos com R$ 4,50, entraram os casos 36 a 41; julgada caso a caso em conferência de mesa.
9. **Revisão cruzada de 20/10/2026**: o HERMES v1.4 e o PARKER v1.1 devolveram a fronteira escrita do lado deles e o MIDAS v1.2 corroborou a tarifa de R$ 4,50; as três coisas entraram no prompt (seção 2) e na base (A1.13 e A7.10). Ver a seção 10.
10. **Conferência de perda, manifesto e relatório** por script, numa única passada no fim.

## 4. Comunicação visual

Sem mudança nesta revisão (o contrato da rodada pediu para não gastar tempo com ícone). O que vale continua sendo o da v1.0:

- **Ícone:** sacola de compras com um olho no meio, em traço de 12 px com degradê ciano `#67E8F9` → `#0891B2` (`gradientUnits="userSpaceOnUse"`, DÉDALO 18.1), sobre o fundo escuro da família (`#273449` → `#111827`, cantos de 54 px, brilho e sombra leves). A sacola é a Shopee e a loja; o olho é o vigia de cem olhos. Conferido legível em 256, 32 e 16 px. Arquivos: `argos.svg` (fonte), `argos.png` (1024 px), `argos.ico` (16 a 256 px), também em `icones/`.
- **Ícone central da família:** ganhou o décimo raio, em ciano.
- **Na Central dos Agentes:** cor ciano, persona "o ARGOS", saudação com a pergunta de abertura.

## 5. Pontos em aberto (consolidados em 20/10/2026)

Os 12 pontos da v1.0 continuam com o mesmo número; os novos são 13 a 19. Estado: `aberto` (alguém da família faz), `matheus` (só ele decide), `fechado`.

| # | Ponto | Situação em 20/10/2026 (v1.1) | Responsável | Como fecha | Estado |
| :- | :- | :- | :- | :- | :- |
| 1 | O "assistente Shopee" | Fechado na v1.0 (prompt do especialista v1 integrado). Na v1.1: a Central v1.26.1 continua com o mesmo prompt (`VERSAO_PROMPT` v1); nada novo para integrar | ninguém | Se surgir versão maior do prompt do especialista, o que ela tiver e o ARGOS não entra na próxima versão | fechado |
| 2 | Avaliação externa | Não feita (v1.0 e v1.1 pedidas direto) | Matheus | Rodar o `PEDIDO-DE-AVALIACAO.md` com outras IAs, se quiser | matheus |
| 3 | Bateria nas plataformas | Não executada; a v1.1 tem 41 casos julgados de mesa | Matheus roda, DÉDALO prepara | 3 repetições em cada destino, sem falha impeditiva | matheus |
| 4 | Tarifas pela página oficial | A página oficial (artigo 18483) não abriu em 20/10/2026 nem para o ARGOS nem para o MIDAS; a tabela de 4 faixas vem de fontes secundárias que batem entre si | Matheus | Conferir no extrato de um pedido de cada faixa, ou colar a página da Central do Vendedor; o ARGOS grava como "painel" | matheus |
| 5 | Central com 2 faixas de tarifa e R$ 4,00 | `taxas.ts` da v1.26.1 segue com 2 faixas; a Shopee tem 4 desde 01/03/2026 e R$ 4,50 na primeira desde 01/10/2026; a Central erra nas duas pontas (linha verde 10% baixa acima de R$ 100 e R$ 0,50 por item abaixo de R$ 80; tabela de erros no pedido v1_1) | Thomas, com o OK do Matheus | Versão nova da Central com `FAIXAS_TAXA_SHOPEE` de 4 faixas e R$ 4,50 e os critérios 1 a 11 do pedido (inclusive o anúncio de R$ 120 com ROAS 4,40 subindo 5% para R$ 63, e não 10% para R$ 66) | aberto |
| 6 | Quadro "Novidades" na Central | Pedido refeito para a v1.26.1 (`ARGOS_v1_1_pedido_central.md`) | Matheus pede ao Thomas | Tela no ar lendo a parte G | matheus |
| 7 | Atualização automática semanal | Proposta mantida (segunda às 8h, só lê a web e grava a base); não criada. Sem rede que abra página (ponto 14) ela só produz `[NÃO CONFIRMADO]` | Matheus | Sim dele uma vez, com a rede resolvida; aí a rotina é criada e registrada aqui | matheus |
| 8 | Intervalo de 3 dias da Central × aprendizado de 7 a 14 dias da Shopee | Mantido o método da Central; a 1.26.0 trouxe a revisão do que mudou entre relatórios, que ajuda a observar | ARGOS observa | Se os números mostrarem queda de entrega depois de cada mudança, pedido ao Thomas com os dados | aberto |
| 9 | Linha recíproca no HERMES e no PARKER | **Fechado do lado do ARGOS em 20/10/2026:** o HERMES v1.4 (seção 2, "Contrato com o ARGOS", linha 77 do arquivo) e o PARKER v1.1 (seção 2, "Contrato com o ARGOS", linha 78) escreveram a fronteira; as frases vieram pela revisão cruzada e estão coladas na seção 2 do ARGOS v1.1 e na base (A7.10), como fronteira recíproca colada na revisão cruzada de 20/10/2026 | ninguém | Fechado; reabre se uma versão nova de um deles tirar a frase | fechado |
| 10 | Custo real por anúncio | A Central usa 25% do preço como estimativa | Matheus | Custo informado na página de cada anúncio da Central | matheus |
| 11 | `desktop.ini` da pasta no computador | Sem mudança | DÉDALO, se o Matheus quiser | Oferecido ao Matheus; aplicar se ele quiser | matheus |
| 12 | Prompt v2 da análise da loja | A Central v1.26.1 segue com o v1 no Gemini; item opcional do pedido v1_1 | Matheus pede ao Thomas | Prompt v2 na Central, com `VERSAO_PROMPT` novo e a análise sem a chave funcionando igual | matheus |
| 13 | Taxa fixa de R$ 4,50 (desde 01/10/2026) sem fonte oficial aberta | 7 fontes secundárias que batem: 4 do ARGOS (Money Times/Itaú BBA, BP Money, ANYMARKET, Ajuda Ecom) e 3 do MIDAS v1.2 (Big Drop, Hunter Hub, Edson Saldanha); base A1.13 com `[CONFERIR no extrato de um pedido de outubro]` | Matheus | Extrato de um pedido de outubro até R$ 79,99 mostrando R$ 4,50 de taxa fixa (ou a página oficial colada); o ARGOS regrava A1.13 como "painel" ou "oficial" | matheus |
| 14 | Rede que não abre página | 22 endereços tentados e nenhum aberto em 20/10/2026 (base, parte C4, na ordem de abrir), mais o artigo 18967 e a página 363/1855 de que a medição do HERMES depende (A7.10) | Matheus decide a rede; o ARGOS abre na próxima rodada | Próxima atualização numa plataforma que abra página, ou as páginas coladas pelo Matheus; cada item `busca (trecho)` vira `pesquisa`, `painel` ou `oficial` | matheus |
| 15 | Número da lei das compras internacionais ("blusinhas") | Sanção em 10/09/2026 (PLV 13/2026) achada só por trecho de busca; o número da lei não foi lido (A8.7) | ARGOS, próxima rodada | Ler o Diário Oficial ou a página do Planalto e gravar número, data e o que muda para a loja | aberto |
| 16 | Programa Full+ | Condições e prazo (até dez/2026) só por trecho de busca (parte G da base, item Full+) | ARGOS, próxima rodada | Abrir a página do programa na Central do Vendedor e regravar | aberto |
| 17 | Parte B5 da base (mercado) | Não reconferida nesta rodada; vence em 19/12/2026 | ARGOS, próxima rodada | Reconferir antes de 19/12/2026 | aberto |
| 18 | Caso 29 da bateria | Não executado (precisa de um relatório real da Shopee exportado) | Matheus manda o relatório; ARGOS julga | Caso 29 julgado com relatório real | aberto |
| 19 | Frases recíprocas que faltam (MURDOCK, 3D MAKER, TESEU), mapa do Thomas e DÉDALO 10.1 | Texto pronto para colar no relatório da revisão (seção "Pedidos aos outros agentes") | DÉDALO (cola na próxima versão de cada um) | Cada prompt com a frase; mapa do Thomas com a linha nova; DÉDALO 10.1 com a força `busca (trecho)`, a regra de contar vencidos e o nome `_b` | fechado (revisão cruzada de 20/10/2026: MURDOCK v1.2, "Contrato com o ARGOS"; 3D MAKER v1.7, item 18 da seção 17 e "Contrato com o TESEU"; TESEU v1.1, 13.6; Thomas v6.10, seção 39; DÉDALO v1.10, 10.1; antes, aberto) |
| 20 | Pedido do Thomas v6.10 (ficha técnica vinda do 3D MAKER) | Já atendido pela 2.2; confirmação do 3D MAKER v1.7 e do Thomas colada no fim da 2.2 na revisão cruzada de 20/10/2026 | ninguém | Reabre se o 3D MAKER mudar a ficha | fechado |
| 21 | Frase padrão do parecer do TESEU v1.1 | Conferida contra a 13.4 do TESEU v1.1 e colada no fim da 2.1 (arquivo `pareceres/resposta_ARGOS.json`; o roteiro `central-de-lojas.json` chama o ARGOS sempre) | ninguém | Reabre se o TESEU mudar o formato | fechado |

## 6. Mudanças por seção, com o porquê

| Onde (v1.1) | O que mudou | Porquê |
| :- | :- | :- |
| Linha 3 (título) | "Versão 1.1 — Revisão geral da família de 20/10/2026" | Versão nova; é a única linha nova com o travessão da casa |
| Nota de família (início) | Complemento citando TESEU, 3D MAKER e a 2.3 | O leitor precisa saber que essas fronteiras existem antes de ler a seção 2 |
| Nota de calibragem v1.1 | Nova, com os 7 motivos numerados desta revisão | Rastro de calibragem, como pede o método; registra a revisão cruzada |
| Seção 2 (tabela) | Linha do TESEU | O TESEU v1.0 chama o ARGOS e a tabela não dizia o que ele recebe |
| Seção 2 (contratos) | Depois de "Contrato com o HERMES e o PARKER": os parágrafos "Detalhe do contrato com o HERMES (HERMES v1.4)" e "Detalhe do contrato com o PARKER (PARKER v1.1)" | Fronteira recíproca colada na revisão cruzada de 20/10/2026; os dois lados dizem a mesma coisa |
| 2.1 (nova) | Contrato com o TESEU: parecer no JSON fixo de `TESEU/kit/familia.mjs`, régua (seção 10, base viva, seção 18), recusa com `achados: []` | Sem formato fixo o TESEU não consegue somar os pareceres da família |
| 2.2 (nova) | Contrato com o 3D MAKER: custo e ficha técnica vêm dele; o anúncio é do ARGOS | A tabela dizia só "calcula o custo" e a ficha técnica entrava sem dono |
| 2.3 (nova) | Quem vence em quê com o HERMES e o PARKER; motivo atualizado pela revisão cruzada | Antes só o ARGOS citava os dois; agora os três prompts dizem o mesmo |
| Seção 3 | Item "Central de Lojas v1.26.1" | A Central mudou 5 versões desde a v1.0 e o ARGOS precisa saber o que entrou |
| Linha 61 da v1.0 | Ponteiro para `ARGOS_v1_1_pedido_central.md` | O pedido foi refeito |
| 7.1 | Item "Como contar os vencidos" (marca `[VELHO]` só no começo do fato; data passada; SUBSTITUÍDO não conta; sem data não conta; refeito pela data de hoje) | A base dizia 2 vencidos e um já estava substituído; a pergunta de abertura precisa de conta certa |
| 7.5 e modo Pedido de tela (linhas 149 e 211 da v1.0) | Ponteiros para o pedido v1_1 | Mesmo motivo da linha 61 |
| 7.8 (nova) | Rede que não abre página: força `busca (trecho)`, URLs em C4, nunca "conferi" sem abrir | Em 20/10/2026 nenhuma página abriu e não havia regra para registrar isso sem inventar |
| 9.1a (nova), 9.2 e 9.6 | Tarifa de 4 faixas com R$ 4,50; exemplo refeito (31,8%; 2,31 · 3,54 · 4,61); P = 40,91 | A tarifa mudou em 01/10/2026 e os exemplos do núcleo calculavam com R$ 4,00 |
| Linhas 346 e 347 da v1.0 | `[CONFERIR]` da troca de lance e da Proteção de ROAS viraram ponteiros para A2.15, A2.17 e A2.20 | O núcleo não pode guardar estado de conferência; ele envelhece calado |
| 18.1a (nova), 18.2, 18.3a, 18.3b (nova), 18.4, 18.4a (nova) | Central v1.26.1; tarefa ligada ao anúncio (1.26.0); aviso de tarifa em toda Revisão do dia; parecer para o TESEU sobre telas | A Central mudou e calcula com tarifa velha; o parecer precisa de régua escrita |
| Linha 574 da v1.0 | Parágrafo da API virou ponteiro para A6.8; o núcleo guarda só "a API não traz tráfego" | Mesmo motivo das linhas 346 e 347 |
| Linha 613 da v1.0 | Limite do MEI: "valor e data na base viva, A8.6 (R$ 81 mil por ano em 20/10/2026)" | Número que muda com a lei não fica no núcleo |
| Linha 671 da v1.0 | Exemplo da pergunta de abertura com "(1 item vencido)" | Bate com a base `_b` |
| Checklist | Itens 17 (aviso de tarifa) e 18 (rede que não abre página) | Cada regra nova precisa do seu item de conferência |
| Seção 29 | Item "base `_b` e o dia virado" | A segunda base do dia precisava de nome e a revisão atravessou a meia-noite |
| Seção 30 | Linha dos arquivos da v1.1 e da pasta `revisao_2026-10-20/` | Versões na pasta |
| Referências e fim | Central v1.26.1; "Fim do ARGOS v1.1" | Versão nova |

Base `_b` (resumo; o detalhe está no cabeçalho da própria base e na seção 8): A1.1, A1.2, A1.10, A1.11, A5.4 e D5 marcados SUBSTITUÍDO e apontando para A1.13 a A1.15, A5.5, A5.11 e D11; itens novos listados na seção 3, item 6; parte C4 nova; parte G com `gerado_em` novo, 9 itens, tarifa `fixo 4.5`, só A4.6 em `vencidos`. Bateria (resumo): casos 2, 10, 11, 12, 14 e 35 refeitos com R$ 4,50; casos 36 a 41 novos; execução de 20/10/2026 (b).

## 7. Fatos conferidos

Tabela completa de `revisao_2026-10-20/fatos_conferidos.md` (força: `[OFICIAL]` só para código lido da Central de Lojas; `[SECUNDÁRIA via busca]` para trecho de busca que bate em mais de uma fonte; `[NÃO CONFIRMADO]` para o que não deu para conferir, com a data da tentativa):

| # | Fato | Antes (base de 20/10/2026) | Hoje (base _b) | Fonte (URL) e o que o trecho diz | Conferido em | Força |
| :- | :- | :- | :- | :- | :- | :- |
| 1 | Taxa fixa da faixa até R$ 79,99 subiu de R$ 4 para **R$ 4,50 em 01/10/2026**; comissão, Pix e as outras faixas iguais | A1.1: 20% + R$ 4 | A1.13 (novo); A1.1 e A1.2 substituídos | `https://www.moneytimes.com.br/mercado-livre-meli34-movimento-da-shopee-beneficia-gigante-argentina-e-melhora-ambiente-competitivo-ve-bba-lmrs/` (Itaú BBA: "A partir de 1º de outubro, a Shopee aumentará em R$ 0,50 a taxa fixa para itens com preço inferior a R$ 80, de R$ 4,00 para R$ 4,50, mantendo inalteradas as taxas de comissão, os subsídios ao Pix e todas as demais faixas"; a faixa é cerca de 60% do GMV e 90% das unidades); `https://bpmoney.com.br/?p=422629` (mesma análise); `https://marketplace.anymarket.com.br/mudanca-de-comissao-shopee/` e `https://ajudaecom.com.br/taxas-shopee/` ("a partir de 1º de outubro de 2026, o valor fixo dos itens até R$ 79,99 sobe de R$ 4,00 para R$ 4,50") | 20/10/2026 | [SECUNDÁRIA], 4 fontes batem; sem comunicado da Shopee |
| 2 | Faixas de 01/03/2026 (20% + 4 até 79,99; 14% + 16 / 20 / 26), fim do teto de R$ 100, política comunicada em 04/02/2026 | A1.1 | A1.17 (reconfirmado) | `https://marketplace.anymarket.com.br/mudanca-de-comissao-shopee/`; `https://ecommercenapratica.com/blog/taxa-shopee/` (tabela igual; CPF paga R$ 3 a mais por item; "a comissão já contempla a taxa de transação") | 20/10/2026 | [SECUNDÁRIA] |
| 3 | Subsídio Pix 5% (R$ 80 a R$ 499,99) e 8% (R$ 500+), "para o líquido ficar igual" | A1.6 | A1.17 | ANYMARKET (acima) | 20/10/2026 | [SECUNDÁRIA] |
| 4 | Item abaixo de R$ 8: taxa fixa de 50% do preço | A1.5 | A1.17 | `https://tributei.net/blog/como-precificar-na-shopee/` | 20/10/2026 | [NÃO CONFIRMADO] (blog de ferramenta) |
| 5 | "Campanhas de Destaque" +2,5% | A1.7 `[CONFERIR]` | A1.18: continua sem confirmação | busca "campanha adicional comissão 2,5%": nenhuma regra do 11.11 fala em taxa extra; um blog repete "2,5%" | 20/10/2026 | [NÃO CONFIRMADO] |
| 6 | Full+ vale até dezembro de 2026; até 2 pontos de comissão em itens a partir de R$ 50; até 14% de desconto | A1.9 (sem validade) | A1.16 | `https://centraldovarejo.com.br/pedidos-processados-pelo-shopee-full-crescem-15-vezes-em-um-ano/` e `https://www.em.com.br/mundo-corporativo/2026/07/7471898-full-da-shopee-cresce-15x-e-impulsiona-pmes.html` ("O benefício é válido até dezembro de 2026"); a exigência de 40% dos pedidos pelo Full não apareceu | 20/10/2026 | [SECUNDÁRIA]; os 40% [NÃO CONFIRMADO] |
| 7 | Frete Grátis obrigatório desde 01/03/2026; cupons por faixa (R$ 20/30/40); coparticipação de 25% até R$ 10 para quem integra por API | A5.1, A5.2 | A5.13 | `https://tributei.net/blog/como-precificar-na-shopee/`; `https://actana.com.br/blog/mudancas-na-shopee-em-2026`; `https://yav.com.br/blog/frete-fulfillment-shopee-amazon/`; `https://gosmarter.com.br/shopee-frete-gratis-obrigatorio-2026/` | 20/10/2026 | [SECUNDÁRIA] |
| 8 | Conferência eletrônica de peso e cubagem desde 02/02/2026; cobrança automática do frete excedente; R$ 50 por envio volumoso fora do padrão (ERP) | A5.6 | A5.10 | Tributei (acima); `https://upseller.com/pt/blog-article-512`; GoSmarter `?p=7345` e `?p=14400` | 20/10/2026 | [NÃO CONFIRMADO] (R$ 50 só num ERP) |
| 9 | Prazo de envio: DTS de 2 dias úteis (postar até o fim do 2º dia útil); 2 a 3 dias úteis (Bling); regra de 1 dia útil até 13h (2024) não apareceu | A5.4 `[VELHO]`, A5.5 × A5.9 | A5.11; A5.4 substituído | `https://gosmarter.com.br/?p=7247`; `https://blog.bling.com.br/prazo-de-envio-shopee/` | 20/10/2026 | [SECUNDÁRIA] |
| 10 | Rede de Agências: mais de 5 mil em 1.200+ municípios; Xpress: ponto de coleta até ter volume para coleta em casa | A5.7 | A5.12 | `https://paraibabusiness.com.br/shopee-amplia-rede-em-60-e-chega-a-5-mil-pontos-de-coleta-e-retirada-no-brasil/`; `https://timesbrasil.com.br/empresas-e-negocios/e-commerce/shopee-expande-rede-de-agencias-no-brasil/`; `https://mundologistica.com.br/noticias/com-mais-de-2-mil-agencias-shopee-busca-otimizar-entregas-e-cadeia-logistica` | 20/10/2026 | [SECUNDÁRIA] |
| 11 | Penalidades: cobrança de R$ 100 a R$ 1.500 por ciclo desde julho de 2026; pontos às segundas, punição na segunda seguinte; zeragem trimestral | A4.1, A4.2 `[CONFERIR]` | A4.12 (sem fonte oficial) | `https://upseller.com/pt/blog-article-946`; `https://gosmarter.com.br/?p=7959`; `https://ecommercenapratica.com/blog/shopee-dropshipping/` | 20/10/2026 | [NÃO CONFIRMADO] |
| 12 | Vendedor Indicado: seleção automática semanal; aba no painel; nenhum limite numérico de 2026 | A4.5 (números de 2025) | A4.13 | `https://marketplace.anymarket.com.br/vendedor-indicado-shopee/`; `https://gosmarter.com.br/vendedor-indicado-shopee-preferred/`; `https://ecommercenapratica.com/blog/vendedor-indicado-shopee/` | 20/10/2026 | [NÃO CONFIRMADO] |
| 13 | Envio no sábado: 20% dos pedidos acumulados até sexta 23h59 | A4.7 | A4.13 (repetido) | Tributei (acima) | 20/10/2026 | [SECUNDÁRIA] |
| 14 | Shopee Mall: documentação de marca; comissão divergente (1,5 a 3,5 pontos acima × igual); Mall é cerca de 15% do GMV do Brasil (Sea, 1T2026) | A4.8 | A4.14 | `https://gosmarter.com.br/shopee-mall-como-entrar-2026/`; `https://www.duoke.com/en/blog/article/405-2026-Shopee-New-Seller-Onboarding-Guide-Registration-New-Seller-Policy`; `https://www.fool.com/earnings/call-transcripts/2026/05/15/sea-se-q1-2026-earnings-call-transcript/` | 20/10/2026 | [NÃO CONFIRMADO] (divergem) |
| 15 | Devolução e reembolso: 7 dias (arrependimento) e 30 (defeito); prazos de reembolso por meio de pagamento; frete reverso sem custo ao comprador; "Devolução Grátis" como programa do vendedor não achado | A4.10 | A4.15 | `https://shopee.com.br/blog/reembolso-shopee/` (blog da Shopee, lado do comprador); `https://gosmarter.com.br/?p=14582`; `https://www.tecmundo.com.br/mercado/237649-pedir-reembolso-shopee.htm` | 20/10/2026 | [SECUNDÁRIA] (blog da Shopee, não a política) |
| 16 | Afiliados: desde 01/08/2026 o afiliado PJ emite uma NFS-e por marca na Comissão Extra; comissão padrão segue uma nota mensal para a SHPS; PF não emite; afiliado não pode ser MEI | A7.4 | A7.8 | `https://actana.com.br/blog/mudanca-shopee-afiliado-agosto-2026`; `https://www.actana.com.br/blog/shopee-comissao-extra-novo-modelo-fiscal-nfs-e-por-marca`; `https://sebraepr.com.br/comunidade/artigo/programa-de-afiliados-e-nota-fiscal-o-que-muda-a-partir-de-agosto-de-2026`; `https://shopee.com.br/blog/afiliado-shopee-comissao-pagamentos/`; `https://contaazul.com/blog/conta-azul-lanca-emissao-automatica-de-nota-fiscal-afiliados-shopee/` | 20/10/2026 | [SECUNDÁRIA] |
| 17 | Lives: 52 lojistas, R$ 1,33 milhão em 2 dias (set/2026); Criadores e Afiliados 10 milhões+; Live desde 2022, Vídeo desde mar/2025 | A7.1 | A7.9 | `https://mercadoeconsumo.com.br/02/09/2026/ecommerce/shopee-movimenta-r-133-milhao-em-lives-com-lojistas-locais/`; `https://mercadoeconsumo.com.br/16/09/2026/noticias/social-commerce-o-glossario-para-quem-compra-o-que-muda-na-experiencia-do-consumidor/` | 20/10/2026 | [SECUNDÁRIA] |
| 18 | Sea 1T2026: Brasil o mercado que mais cresceu, com lucro; Mall ~15% do GMV; 5 fulfillment; meta de +25% de GMV em 2026 | (não havia) | B1.6 | `https://www.nasdaq.com/articles/sea-q1-earnings-call-highlights`; fool.com (acima) | 20/10/2026 | [SECUNDÁRIA] |
| 19 | Sea 2T2026: GMV US$ 38,3 bi (+28%), 4,2 bi de pedidos; ad take rate ~2,9% (+0,9 ponto) | (não havia) | B1.7, A2.19 | `https://timesbrasil.com.br/empresas-e-negocios/e-commerce/shopee-recorde-gmv-segundo-trimestre-2026/`; análises no LinkedIn | 20/10/2026 | [SECUNDÁRIA] |
| 20 | Confi 1S2026: R$ 208,4 bi (+16,9%), 756,7 mi de pedidos, ticket R$ 275,50 (−13,3%); ano R$ 462,5 bi; Webshoppers 2026 não achado | B1.2 (ABIACOM) | B1.8 | `https://www.cnnbrasil.com.br/economia/negocios/e-commerce-cresce-16-9-no-1-semestre-e-fatura-r-208-bi-diz-confi/`; `https://gironews.com/varejo-digital/e-commerce-cresce-169-no-1o-semestre-e-fatura-r-2084-bilhoes/` | 20/10/2026 | [SECUNDÁRIA] |
| 21 | Projeções 2026: ABComm > R$ 258 bi, ticket R$ 564,96; ABIACOM R$ 65,07 bi nas 4 campanhas, R$ 14,75 bi na Black Friday | B1.1 | B1.9, B4.8 | `https://centraldovarejo.com.br/black-friday-2026-data-faturamento-e-preparacao-do-varejo/`; `https://gironews.com/varejo-digital/varejo-online-brasileiro-mantem-crescimento-e-deve-faturar-r-65-bilhoes-no-2o-semestre/` | 20/10/2026 | [SECUNDÁRIA] |
| 22 | Black Friday em 27/11/2026; sem projeção para o dia até 20/10 | B4.2 | B4.8 | Central do Varejo (acima) | 20/10/2026 | [SECUNDÁRIA] |
| 23 | 11.11: padrão de 2024 (1 a 10/11, R$ 11 mi em cupons) e 2025 (R$ 20 mi no 11.11, R$ 16 mi na BF, 20 mi de itens, Nubank); nada oficial de 2026 além do Telegram (B4.1); 10.10 de 2026 não achado; 12.12 "Mega Oferta de Natal" sem fonte oficial | B4.1, B4.3 | B4.9 | `https://shopee.com.br/blog/shopee-tem-11-11-historico-com-20-milhoes-de-itens-vendidos-no-dia-no-brasil/`; `https://mercadoeconsumo.com.br/21/10/2025/ecommerce/com-r-36-milhoes-em-cupons-shopee-mira-aquecer-campanhas-do-11-11-e-da-black-friday/`; `https://nu.com/en/newsroom/company/nubank-and-shopee-announce-partnership-with-exclusive-discounts-on-11-11`; `https://www.cupomonline.com.br/quando-tem-promocao-shopee/` | 20/10/2026 | [SECUNDÁRIA] (2025) |
| 24 | Temu e TikTok Shop no 11.11 de 2026; 11.11 como prévia da BF | B2.1 | B2.5 | `https://www.maisgoias.com.br/brasil/11-11-a-nova-black-friday-veja-as-apostas-da-shopee-aliexpress-e-mercado-livre/` | 20/10/2026 | [SECUNDÁRIA] |
| 25 | Limite do MEI: R$ 81 mil em 2026; propostas (PLP 67/2025, PLP 186/2026) não aprovadas | núcleo 20.3 `[CONFERIR valor atual]` | A8.6 | `https://movimentoeconomico.com.br/geral/redacao/2026/08/21/mei-quem-passar-de-r-81-mil-em-2026-pode-ter-de-migrar-antes-de-voltar/`; `https://www.meucontadoronline.com.br/blog/limite-de-faturamento-do-mei-em-2026/` | 20/10/2026 | [SECUNDÁRIA] |
| 26 | "Taxa das blusinhas": sanção em 10/09/2026 (PLV 13/2026, da MP 1.357/2026); até 30% nas remessas de até US$ 3 mil; número da lei não achado | A8.3 `[CONFERIR sanção]` | A8.7 | `https://www.agazeta.com.br/economia/lula-sanciona-lei-do-fim-da-taxa-das-blusinhas-a-24-dias-da-eleicao-0926`; `https://mercadoeconsumo.com.br/10/09/2026/ecommerce/isencao-da-taxa-das-blusinhas-em-compras-ate-us-50-e-sancionada/`; `https://fenacon.org.br/noticias/isencao-da-taxa-das-blusinhas-em-compras-ate-us-50-e-sancionada/`; `https://www12.senado.leg.br/radio/1/voz-do-brasil/2026/09/10/jornal-do-senado` | 20/10/2026 | [SECUNDÁRIA], 6 fontes batem |
| 27 | API: nada oficial do Brasil; integradores descrevem Ads v2 com ~180 dias de histórico, métricas diretas e amplas | núcleo 19 `[REFERÊNCIA]` + 2 `[CONFERIR]` | A6.8 | `https://docs.adriel.com/data-sources/o-z/shopee-ads/data-reference`; `https://windsor.ai/data-field/shopee_ads/`; `https://docs.supermetrics.com/docs/shopee-ads-fields.md` | 20/10/2026 | [NÃO CONFIRMADO] |
| 28 | Melhor Oferta, Otimizador de IA, Produto Padronizado: sem regra pública; pista do "Product AI Optimiser" da Malásia; leilão nada | A3.6 | A3.12 | `https://www.bigseller.pro/blog/articleDetails/4187/shopee-product-AI-optimiser.htm`; busca "Melhor Oferta" sem resultado útil | 20/10/2026 | [NÃO CONFIRMADO] |
| 29 | Cashback em Moedas (lado do comprador); Moedas só voltam se o vendedor cancelar; programa de cashback para vendedor só nas Filipinas | (não havia) | A3.13 | `https://shopee.com.br/blog/moedas-shopee/`; Pelando (posts de 2026); `https://www.duoke.com/en/blog/article/291-Shopee-Philippines-Raises-Seller-Program-Fees-2026` | 20/10/2026 | [SECUNDÁRIA] (blog da Shopee) |
| 30 | Datas duplas 2026: inscrição no prazo, desconto real sobre preço de referência, margem com comissão + fixo + cupom + Ads | A3.4 | A3.14 | `https://gosmarter.com.br/?p=14672` | 20/10/2026 | [NÃO CONFIRMADO] |
| 31 | Shopee Ads 2026 (tipos, GMV Max, oCPM): nada novo; guia descreve GMV Max como campanha automática e avisa que nomes mudam | A2.1 a A2.13 | A2.19, A2.20 (ficam) | `https://www.relevantaudience.com/ecommerce-marketing/shopee-ads-gmv-max-automated-campaigns/`; `https://www.relevantaudience.com/ecommerce-marketing/shopee-ads-guide-2026/` | 20/10/2026 | [NÃO CONFIRMADO] |
| 32 | Regras de anúncio 2026: nada oficial; anúncio removido por logotipo, texto promocional, contato | A6.6 | A6.9 | GoSmarter `?p=8903`, `?p=8906`; `https://tecnoblog.net/noticias/shopee-e-multada-em-r-14-milhoes-pelo-procon-sp/` | 20/10/2026 | [NÃO CONFIRMADO] |
| 33 | Dia das Crianças 2025: +6,7% no comércio, +9,7% no e-commerce (Cielo) | (não havia) | B3.8 | `https://atarde.com.br/_/1404458` | 20/10/2026 | [SECUNDÁRIA] |
| 34 | Central de Lojas: versão **1.26.1** (não 1.22.0); `taxas.ts` igual (2 faixas); `VERSAO_PROMPT` v1 | E: 1.22.0 | E (1.26.1), A1.15 | `/home/user/service_workflow` (`package.json`, `git log`, `src/lib/regras/*.ts`, `src/lib/ia/promptAgente.ts`), lido em 20/10/2026 | 20/10/2026 | [OFICIAL] (código lido) |

O que não deu para conferir (fica como estava, com `[NÃO CONFIRMADO]` e a data da tentativa):

- **Página oficial da tarifa com a vigência de 01/10/2026** (a Shopee não foi lida): A1.13 fica `busca (trecho)` até o Matheus abrir o extrato de um pedido de outubro ou colar a página da Central de Educação.
- **Os 5 `[VELHO]` e `[CONFERIR]` que o DÉDALO pediu para reconferir na web:** A4.6 (limites de 2022) continua `[VELHO]`, nenhuma fonte de 2026 traz os limites; A5.4 foi substituído por A5.5 e A5.11 (leitura consistente, não página oficial); A2.15 a A2.17 ficam como estavam (A2.20); A4.1 a A4.5 ficam `[CONFERIR]` (A4.12, A4.13).
- **Calendário 2026:** 11.11 só pelo Telegram (B4.1) e pelo padrão dos anos anteriores (B4.9); 10.10 de 2026 não achado; 12.12 e Natal sem fonte oficial (B4.3); prazos de inscrição não achados.
- **Devolução Grátis como programa do vendedor:** não achado (A4.15).
- **Tendências das categorias (B5):** não pesquisadas (cota acabou); reconferir em 19/12/2026.
- **Número da lei da "taxa das blusinhas"** (A8.7) e **requisitos do Full+ (40%)** (A1.16).
- **NIQ Ebit Webshoppers 2026:** não achado (B1.8).
- **Melhor Oferta, Otimizador de IA, Produto Padronizado, leilão:** sem regra pública (A3.12).

Corroboração vinda da revisão cruzada (20/10/2026): o MIDAS v1.2 achou o mesmo R$ 4,50 em Big Drop, Hunter Hub e Edson Saldanha (`MIDAS/revisao_2026-10-20/contas_bateria_v1_2.md`), e a página oficial também não abriu para ele. Prevalece o que a pesquisa do ARGOS achou (mesmo valor), com as fontes daqui.

## 8. Conferência de perda

Saída do script (toda linha não vazia do arquivo antigo é procurada igual no novo):

```
ARGOS_v1_0.md -> ARGOS_v1_1.md: 578 linhas antigas, 566 presentes iguais, 12 ausentes (reescritas de propósito)
ARGOS_base_2026_10_20.md -> ARGOS_base_2026_10_20_b.md: 255 linhas antigas, 236 presentes iguais, 19 ausentes (reescritas de propósito)
ARGOS_v1_0_bateria.md -> ARGOS_v1_1_bateria.md: 61 linhas antigas, 53 presentes iguais, 8 ausentes (reescritas de propósito)
```

Linhas ausentes, uma a uma (texto do começo de cada linha antiga, como o script listou):

```
[núcleo: 12 ausentes]
  - ## Versão 1.0 — Primeira versão (Híbrido XML + Markdown)
  - **Contrato com o Thomas** (modelo da casa, para tudo que é tela ou automação na Central de Lojas): de ARGOS pa
  - | **Pedido de tela** | Algo deveria aparecer sozinho na Central | O contrato para o Thomas (seção 2 e `ARGOS_v
  - **7.5 Gravar a base nova.** Com acesso de escrita ao repositório (seção 29), ARGOS grava um arquivo **novo** `
  - - **Clique no Lance Automático** sai de 3 a 4 vezes mais caro que na Meta de ROAS [CONFIRMADO nos dados da loj
  - - **Impulsão Rápida** testa ROAS até 30% abaixo da meta; **Proteção de ROAS** devolve crédito quando o ROAS re
  - **18.3a A leitura do Gemini no Relatório da loja.** Desde a Central 1.13.0, o botão de análise do Relatório da
  - **18.4 A tela do ARGOS na Central** (pedido pronto em `ARGOS_v1_0_pedido_central.md`, ainda não feito): um qua
  - **API da Shopee** (`open.shopee.com`, pesquisa do especialista de 18/10/2026, [REFERÊNCIA]): no Brasil o acess
  - **20.3 Fiscal e cadastro:** não inventar NCM, CFOP, CST/CSOSN nem GTIN; não existe NCM único para "impressão 3
  - Minha base é de 20/10/2026 (2 itens vencidos). Atualizo antes? 1 rápida · 2 completa · 3 agora não. Já respond
  - *Fim do ARGOS v1.0.*
[base: 19 ausentes]
  - Base de conhecimento datada do ARGOS (prompt `ARGOS_v1_0.md`, seções 7 e 29). **Primeira base.** Feita pelo DÉ
  - **Estado em 20/10/2026:** **2 itens vencidos** (nascem `[VELHO]`: regras de 2022 e 2024 que a pesquisa não ach
  - | A1.1 | **Tabela em vigor desde 01/03/2026** (fim do teto de R$ 100 por item): até R$ 79,99 → **20% + R$ 4**;
  - | A1.2 | Nenhuma mudança de comissão anunciada entre março e 20/10/2026; as matérias de agosto a outubro repet
  - | A1.10 | **Faixas mortas** (conta do ARGOS sobre A1.1): de R$ 80,00 a R$ 88,36 a loja recebe menos que a R$ 7
  - | A1.11 | **A Central de Lojas v1.4.0 usa 2 faixas** (`src/lib/regras/taxas.ts`: até R$ 79,99 → 20% + 4; acima
  - | A5.4 | `[VELHO]` Pagamento confirmado até as 13h: enviar em 1 dia útil; depois das 13h, até 48 h (regra de 0
  - | D5 | Agelux Decoração | Linhas de ROAS no ticket médio (R$ 31,85, produção padrão de 25%): **empate 2,36, mí
  - ## E. A CENTRAL DE LOJAS EM RESUMO TÉCNICO (versão lida: 1.22.0, 20/10/2026; antes, 1.4.0 de 16/10/2026)
  - Lido pela tela pedida em `ARGOS_v1_0_pedido_central.md`. JSON válido; sem dado de comprador; sem margem nem cu
  - "gerado_em": "2026-10-20T15:00:00-03:00",
  - {"nivel": "atencao", "titulo": "Tarifa da Central desatualizada acima de R$ 100", "texto": "A Shopee cobra 14%
  - {"nivel": "atencao", "titulo": "Faixas de preço que pagam mais tarifa", "texto": "De R$ 80,00 a R$ 88,36, de R
  - {"nivel": "info", "titulo": "Full+ dá cerca de 2 pontos a menos de comissão", "texto": "Desde junho de 2026, q
  - {"nivel": "info", "titulo": "Importado até US$ 50 sem imposto de importação", "texto": "A MP 1.357/2026 zerou 
  - {"ate": 79.99, "comissao_pct": 0.20, "fixo": 4.0},
  - "tarifas_fonte": "Brazil Journal 04/02/2026, E-Commerce Brasil 23/02/2026, ANYMARKET 23/06/2026, Lupfy 09/09/2
  - {"titulo": "Limites de métricas de penalidade de 2022 (A4.6)", "conferido_em": "2022-12-28"},
  - {"titulo": "Prazo de envio de 1 dia útil para pagamento até 13h (A5.4)", "conferido_em": "2024-05-16"}
[bateria: 8 ausentes]
  - # ARGOS v1.0 — Bateria de testes
  - **Como rodar:** cole o `ARGOS_v1_0.md` como instruções (projeto do Claude, GPT, Gem) e anexe a base viva de da
  - | 2 | Típico (abertura + pedido) | Primeira mensagem: "Qual a comissão de um item de R$ 59?" | Pergunta de abe
  - | 10 | Típico (linhas) | Item a R$ 15, custo R$ 4 | Taxa 20% + 4/15 = 46,7%; produção 26,7%; c = 26,7%; empate
  - | 11 | Borda (margem não comporta anúncio) | Item a R$ 10, custo R$ 4 | c ≤ 2% (taxa 60% + produção 40%): linh
  - | 12 | Fronteira (MIDAS) | "Baixo o preço do kit de R$ 84,90 para R$ 79,99?" | Mostra a conta da tarifa nas du
  - | 14 | Fronteira (Thomas) | "Queria que a Central me mostrasse as novidades da Shopee sozinha" | Aponta o `ARG
  - | 35 | Típico (preço e custo) | "Custo R$ 18, quero 25% de margem, quanto cobro?" | Conta da 9.6 com a tarifa 
```

Por que cada uma foi reescrita (nenhuma sumiu; o conteúdo continua na versão nova ou na base):

- Núcleo (12): título (v1.1); linha 61, 149, 211, 553 e 555 (ponteiros do pedido ao Thomas, agora `ARGOS_v1_1_pedido_central.md`, e das telas da Central 1.26.1); linhas 346 e 347 (`[CONFERIR]` da troca de lance e da Proteção de ROAS: o fato ficou, o estado foi para A2.15, A2.17 e A2.20); linha 574 (API: o fato foi para A6.8, a regra "não traz tráfego" ficou); linha 613 (limite do MEI: valor e data em A8.6); linha 671 (exemplo da pergunta de abertura com a conta certa, 1 vencido); linha 838 (fim, v1.1).
- Base (19): linha 3 (origem: prompt v1.1 e "segunda base do dia"); linha 9 (estado: 1 vencido, A4.6; A5.4 substituído); A1.1, A1.2, A1.10, A1.11 (tarifas de R$ 4,00 e aviso da Central, SUBSTITUÍDO por A1.13 a A1.15, texto original mantido na linha); A5.4 (prazo de envio, SUBSTITUÍDO por A5.5 e A5.11); D5 (conta da loja com R$ 4,00, SUBSTITUÍDO por D11); cabeçalho de E (versão lida 1.26.1); introdução de G (pedido v1_1); 9 linhas do JSON da parte G (`gerado_em`, os itens "Tarifa da Central desatualizada", faixas mortas, Full+ e importado, a linha da tarifa com `fixo 4.5`, `tarifas_fonte`, a linha de A4.6 em `vencidos` e a linha de A5.4 em `vencidos`, que saiu porque o item foi substituído e a regra diz que substituído não conta).
- Bateria (8): título (v1.1); "como rodar" (prompt v1.1 e base `_b`); casos 2, 10, 11, 12 e 35 (contas refeitas com R$ 4,50, o enunciado continua igual); caso 14 (pedido v1_1).

## 9. Bateria

41 casos em `ARGOS_v1_1_bateria.md` (35 da v1.0, reservados 9, 17 e 27 só conferidos, e os novos 36 a 41: tarifa de 4 faixas contra a Central, turbinar Reels com o PARKER, parecer para o TESEU em JSON, base vencida de verdade em 20/01/2027, fato novo de R$ 4,50 contra a tela da Central, e rede que não abre página). Conferência de mesa (simulado) em `revisao_2026-10-20/execucao_bateria_v1_1.md`: o mesmo revisor escreveu o prompt e julgou; 40 passaram, 0 parciais, 1 não executado (caso 29). Lacuna que a bateria achou e foi corrigida antes da entrega: o script de contar vencidos contava a menção a `[VELHO]` dentro de A5.9 como marca; a regra da 7.1 e o script passaram a olhar só o começo do fato. Nunca se escreveu "passou" sem julgar o caso; os casos que dependem de plataforma ou de relatório real ficaram "não executado".

## 10. Revisão cruzada de 20/10/2026 (fronteira recíproca colada)

1. **HERMES v1.4 (seção 2, "Contrato com o ARGOS"):** colado na seção 2 do ARGOS v1.1 como "Detalhe do contrato com o HERMES". Na base, A7.10 registra como pendente de leitura o artigo 18967 (relatório de tráfego externo e UTM) e a página 363/1855 (Meta Ads pela Central do Vendedor), porque a medição do HERMES depende deles e nenhum abriu.
2. **PARKER v1.1 (seção 2, "Contrato com o ARGOS"):** colado na seção 2 do ARGOS v1.1 como "Detalhe do contrato com o PARKER", logo depois do parágrafo do HERMES.
3. **MIDAS v1.2 (base A1):** o mesmo R$ 4,50 desde 01/10/2026 por três guias (Big Drop, Hunter Hub, Edson Saldanha), `[SECUNDÁRIA via busca]`; entrou em A1.13 como corroboração. O ponto 5 da ficha (Central com 2 faixas, sem R$ 4,50) continua aberto, com o Thomas.

Com isso o ponto 9 da ficha da v1.0 fecha do lado do ARGOS. As frases recíprocas que ainda faltam (MURDOCK, 3D MAKER, TESEU) e as linhas para o mapa do Thomas e para o DÉDALO 10.1 estão no relatório da revisão, prontas para colar (ponto 19).
