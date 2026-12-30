# HERMES v1.24 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.24 (2026-12-30).** É a ficha da v1.23 copiada inteira, mais esta seção 0 do topo. O que valia na v1.23 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.23 para a v1.24 (2026-12-30), manifesto e pontos

**Pedido.** Varredura dos aprendizados do projeto (DÉDALO v1.46, seção 15.4), a pedido do Matheus: *"Revisa tudo que a gente já fez aqui, vê o que é interessante subir para os agentes e sobe para os agentes."* (30/12/2026).

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.24 e a nota de 30/12/2026. |
| 9.7 | Seção nova: Google Pesquisa para serviço (desde a v1.24). |
| 13.4 | Seção nova: SaaS pequeno que "não dá resultado": olhar o sinal antes do criativo (desde a v1.24). |

**Manifesto.** `HERMES/HERMES_v1_24.md` (170124 bytes, 1006 linhas, SHA-256 `8f50ffcbd1f457fe`), feita a partir de `HERMES/HERMES_v1_23.md` (164923 bytes, SHA-256 `c86d7226fa3e64a9`). Nada apagado.

- *Hipótese desta versão:* campanha de Google sai com conta, negativas e regra de parada sem o DÉDALO montar do zero.
- *Como vamos saber:* a primeira campanha de Pesquisa no ar: custo por conversa contra o máximo calculado.
- *Resultado:* sem dado ainda (30/12/2026).
- *Quando rever:* se em 60 dias houver duas campanhas de Google rodando, avaliar um agente próprio.

**Estado.** Estável, não validada (a bateria não rodou de novo; conferência de perda e estrutura por script).

---

# HERMES v1.23 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.23 (2026-12-30).** É a ficha da v1.21 copiada inteira, mais esta seção 0 do topo. O que valia na v1.21 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.21 para a v1.23 (2026-12-30), manifesto e pontos

**Pedido.** *"Revisa tudo que a gente já fez aqui, vê o que é interessante subir para os agentes e sobe para os agentes"* (Matheus, 30/12/2026, projeto Marmiteca). Rodada junto com o Thomas v6.62, que ganhou o livro de conceito (seção 6.1).

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.23 e a nota de 30/12/2026. |
| 9.6 (nova) | Rascunho no Gerenciador: o que a Meta liga sozinha e o que trava. |
| 17 | Item 22 da auto-revisão. |

**Manifesto.** `HERMES/HERMES_v1_23.md` (164923 bytes, 960 linhas, SHA-256 `c86d7226fa3e64a9`), feita a partir de `HERMES/HERMES_v1_21.md` (162497 bytes, 947 linhas, SHA-256 `3bd24cc4bb496e16`); nada apagado (só a linha da versão foi trocada).

- *Hipótese desta versão:* nenhum anúncio do Matheus sai com texto, botão ou efeito que ele não aprovou.
- *Como vamos saber:* na primeira campanha publicada, comparando o anúncio no ar com a peça aprovada.
- *Resultado:* sem dado ainda (30/12/2026).

**Estado.** Estável, não validada (a bateria não rodou de novo).

---

# HERMES v1.21 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.21 (2026-12-18).** É a ficha da v1.20 copiada inteira, mais esta seção 0 do topo. O que valia na v1.20 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.20 para a v1.21 (2026-12-18), manifesto e pontos

**Pedido.** O Matheus, em 18/12/2026, depois da legenda do EP. 2 da Festa do Pijama (9h16): *"Todos os comentários, legenda, tudo, você coloca muito mais emoji, tá? Tem que ser muito mais fácil de ler visualmente falando. Se a pessoa bate o olho, já entende o que tá escrito ali só pelos emojis."* E, cinco minutos depois (9h21): *"Tá, isso que eu falei dos emojis vira uma regra para qualquer novo que a gente fizer em qualquer lugar. Coloca isso dentro dos nossos agentes."* A regra mora no FLASH (receita 13.14, v1.14); este agente aponta para ela.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.21 e a nota de 18/12/2026. |
| Entregas do anúncio | Correção em linha nova abaixo de "Legenda pronta para colar". |
| 17 | Item 21 da auto-revisão. |

**Conferência.** `DEDALO/scripts/conferir_perda.py HERMES/HERMES_v1_20.md HERMES/HERMES_v1_21.md`: só o cabeçalho (a linha da versão) saiu, trocado de propósito; nada mais se perdeu. As linhas antigas que a regra supera (quando havia) ficaram, como histórico; a regra entrou em linha nova logo abaixo, dizendo que vale por cima.

**Reciprocidade.** A regra é do FLASH (13.14); os outros agentes apontam para ela na mesma entrega (DÉDALO v1.39, PARKER v1.20, HERGÉ v1.9, NYX v1.8, ORFEU v1.8, HERMES v1.21, ÍRIS v1.10, SHERAZADE v1.9, EDNA v1.16 e MIDAS v1.23, além do FLASH v1.14). Nenhuma fronteira nova entre agentes.

**Manifesto.** `HERMES/HERMES_v1_21.md` (162497 bytes, 948 linhas, SHA-256 `3bd24cc4bb496e16`), feita a partir de `HERMES/HERMES_v1_20.md` (160705 bytes, 944 linhas, SHA-256 `7400b9f3c6294c5d`); a ficha (esta); `HERMES/HERMES_v1_21_bateria.md`; a skill em `HERMES/skill/`. Estado: **estável, não validada** (a regra só se prova nos próximos posts; o caso novo da bateria foi simulado em conferência de mesa).

**Pontos em aberto novos.** (1) A legenda da fala dentro do vídeo ficou sem emoji: leitura do DÉDALO em 18/12/2026, a confirmar com o Matheus. (2) Medir nos próximos posts se o texto com emoji muda os comentários de voto e os envios, comparando com os posts antes de 18/12/2026. (3) O dicionário da casa (FLASH 13.14) é a primeira versão: assunto novo ganha emoji novo, com o OK do Matheus quando for de uma série ou marca dele.

---

# HERMES v1.20 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.20 (2026-11-26).** É a ficha da v1.19 copiada inteira, mais esta seção 0 do topo. O que valia na v1.19 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.19 para a v1.20 (2026-11-26), manifesto e pontos

**Pedido.** Onda 2 da revisão das coisas de fora (`/mnt/project-files/agentes/revisao-coisas-de-fora/REVISAO_COISAS_DE_FORA_v1_0.md`, item 12 da tabela e item 6 do plano: "HERMES e MIDAS: teste de pausa de anúncio, rastreio de conversão, resposta rápida ao contato e ângulos de oferta (Boring Marketing)"), que o Matheus escolheu rodar inteira ("as três, em sequência", 26/11/2026). A resposta rápida e os ângulos foram para o MIDAS (v1.21); o teste da pausa e o rastreio, para cá.

| Seção | Mudança |
| :---- | :---- |
| Linha 3, nota de formato e nota de calibragem | Versão 1.20; o `medir.py` na nota de formato; nota de 26/11/2026. |
| 2 (tabela) | Três linhas: o teste da pausa (o HERMES propõe e lê, o Matheus pausa), a régua do rastreio (o HERMES lê, o Thomas conserta) e os consertos do cardápio da ÁRTEMIS que são do HERMES. |
| 2 (contratos) | ÁRTEMIS: as linhas 2, 3, 9 e 10 do cardápio de consertos dela. MONETA: as vendas atribuídas passam pela régua; a verba se dimensiona pela queda medida. |
| 13 | O bullet da incrementalidade aponta o teste da pausa. Novas **13.2** (o mapa dos caminhos do contato no Meta, o número do dono, a régua dos 10%, para que otimizar) e **13.3** (o teste da pausa: três regras, quando rodar, o plano, a leitura e os quatro vereditos). |
| 14.2 | A linha "resultado da Meta não bate com o caixa" aponta 13.2 e 13.3. |
| 17 | Item 20 da auto-revisão. |
| 19 | Três atalhos: pausar para testar, escalar pelo número da Meta, chamar de veredito uma queda dentro da variação. |
| 21, 24 | A ficha do `medir.py` e o arquivo. |

**Script.** `scripts/medir.py` novo (32197 bytes, 607 linhas, SHA-256 `d98eefe4f23a1f25`), escrito na casa, Python puro, **sem rede e sem IA**; nunca pausa nem liga nada. Subcomandos `plano`, `pausa` e `rastreio`. Lê a exportação do Gerenciador (colunas em português ou inglês, `,` ou `;`) e o registro do negócio (uma linha por contato ou pedido, ou somado por dia; datas dd/mm/aaaa, ISO ou com hora); escreve só contagens. Ideias das skills *ads-incrementality-check*, *google-ads-tracking* e *pitch-the-fix* da Boring Marketing (MIT; commit `bd5aaed`, lidas em quarentena); nenhum código copiado. O que a casa somou: os feriados e datas de venda do Brasil (Páscoa calculada, Carnaval, Corpus Christi, Dia das Mães e dos Pais, Black Friday, Consciência Negra), a faixa normal que nunca fica mais estreita que o barulho de uma contagem (2 desvios de Poisson da média de uma semana), o ajuste da estação pelo próprio registro (52 semanas antes, mesmo dia da semana) e a régua do rastreio com e sem o registro filtrado pelo anúncio. `python3 -I HERMES/scripts/medir.py --testar`: **25 conferências, 0 falhas** (Páscoa, Black Friday, Dia das Mães e Carnaval; números em reais; datas; os quatro vereditos, janela curta, volume baixo, queda dentro do barulho, estação; série com `;` e filtro; leitura pelo CSV com as ressalvas de Black Friday e Finados; nenhum nome nem telefone na tela; rastreio contando a mais; coluna de resultados da exportação em português; o plano com as janelas, o custo, a regra e o aviso de volume; "o HERMES não pausa").

**Achados no teste.** (1) Com semanas iguais antes da pausa, a faixa normal virava uma régua de faca (qualquer queda de 0,1 virava veredito): agora a faixa é alargada até o barulho de uma contagem, e um teste novo confere isso. (2) Sem a coluna de resultados, a exportação da Meta seria contada linha por linha: agora o script para e pede `--col-meta`.

**Segurança (Thomas, regras de código).** Sem rede, sem shell, sem `eval`; lê só os CSVs indicados; a pasta temporária do teste é apagada no fim; nenhuma linha do registro vai para a tela (o teste confere que nome e telefone inventados não aparecem). O registro do negócio tem dado pessoal (LGPD): fica no computador do negócio, nunca em repositório ou relatório.

**Conferência.** `DEDALO/scripts/conferir_perda.py HERMES/HERMES_v1_19.md HERMES/HERMES_v1_20.md`: 6 linhas fora, todas trocadas de propósito por versões maiores que começam igual (cabeçalho, nota de formato, contratos com a MONETA e a ÁRTEMIS, o bullet da incrementalidade e a linha da árvore de diagnóstico). O resto da v1.19 está inteiro. `DEDALO/scripts/reciprocidade.py`: 0 lacunas.

**Manifesto.** `HERMES/HERMES_v1_20.md` (160705 bytes, 944 linhas, SHA-256 `7400b9f3c6294c5d`), feita a partir de `HERMES/HERMES_v1_19.md` (149435 bytes, 882 linhas, SHA-256 `09299b32b1f08497`); a ficha (esta); `scripts/medir.py`; a skill regerada. A base `HERMES_v1_9_base_conhecimento.md` não mudou.

**Estado.** Estável, não validada: a bateria não rodou; o `medir.py` foi testado com dados inventados; nenhum teste de pausa de verdade foi feito.

**Ciclo desta versão (DÉDALO 15.3).**
- *Hipótese desta versão:* em pelo menos uma campanha do Matheus ou de cliente da Veloce, a régua do rastreio acha uma diferença de mais de 10% entre a Meta e o caixa, ou o teste da pausa mostra que a campanha traz menos que a Meta conta, e a verba muda por causa disso.
- *Como vamos saber:* (1) o primeiro `rastreio` numa conta de verdade (diferença em %); (2) o primeiro teste da pausa com 4 semanas de cada lado (veredito e custo por contato a mais); (3) quanto de verba foi movido pela leitura, em reais por mês.
- *Resultado:* sem dado ainda (26/11/2026).

**Pontos novos em aberto.** (1) A primeira campanha para o `rastreio`: o Matheus escolhe (sugestão: a que tiver mais verba no mês). (2) O formato real da exportação do Gerenciador em português: conferir as colunas na primeira (o script adivinha e diz o que adivinhou). (3) Venda que fecha no WhatsApp sem volta para a Meta: com o Thomas, a API de Conversões para mensagens ou o evento offline, com a base legal do MURDOCK. (4) O teste da pausa entra no Quadro do ciclo do Método Enxuto como teste do "motor pago" (seção 13.1): na próxima versão do método, o DÉDALO escreve isso.

---

## 0. O que mudou da v1.18 para a v1.19 (2026-11-26), manifesto e pontos

**Pedido.** Nasceu a **ARIADNE** (pasta `ARIADNE/`, agente 43, SEO local e busca por IA: perfil da empresa no Google, avaliações, página, NAP, schema e busca por IA, com a nota de 0 a 100 e a lista de mudanças por dono; `scripts/conferir_seo.py`), criada a pedido do Matheus em 26/11/2026 a partir das ideias do *Claude SEO* e das skills de SEO local da *Boring Marketing* (MIT), recriadas como agente da casa sem instalar nada. Esta versão escreve o lado do HERMES: as buscas do público servem aos dois; o que dá lucro no anúncio e não aparece no orgânico vira pauta da ARIADNE.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.19 e a nota de 26/11/2026. |
| 2 (tabela e contrato) | ARIADNE: o orgânico é dela, o pago é do HERMES; as palavras do público servem aos dois. |

**Conferência.** `DEDALO/scripts/conferir_perda.py HERMES/HERMES_v1_18.md HERMES/HERMES_v1_19.md`: só o cabeçalho (a linha da versão) saiu. `DEDALO/scripts/reciprocidade.py`, com a ARIADNE na lista: 0 lacunas.

**Manifesto.** `HERMES/HERMES_v1_19.md` (149435 bytes, 881 linhas, SHA-256 `09299b32b1f08497`), feita a partir de `HERMES/HERMES_v1_18.md` (148040 bytes, 876 linhas, SHA-256 `b7df1705af23d7c9`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

---


> **Ficha consolidada da v1.18 (2026-11-26).** É a ficha da v1.17 copiada inteira, mais esta seção 0 do topo. O que valia na v1.17 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.17 para a v1.18 (2026-11-26), manifesto e pontos

**Pedido.** O SELDON (agente 41, simulador de público, PR #69) nasceu em 26/11/2026 com a fronteira escrita só do lado dele, porque havia PRs abertos mexendo nos mesmos arquivos. O pedido de arquivos compartilhados dele (`SELDON/SELDON_v1_0_pedido_compartilhados.md`) foi aplicado junto com a onda 1 da revisão das coisas de fora (escolha do Matheus em 26/11/2026). Esta versão escreve o lado do HERMES.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.18 e a nota de 26/11/2026. |
| 2 (tabela) | Linha nova do SELDON. |
| 2 (contratos) | Contrato com o SELDON. |

**Conferência.** `DEDALO/scripts/conferir_perda.py HERMES/HERMES_v1_17.md HERMES/HERMES_v1_18.md`: só o cabeçalho (a linha da versão) saiu; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com o SELDON na lista: HERMES sem lacuna.

**Manifesto.** `HERMES/HERMES_v1_18.md` (148040 bytes, 877 linhas, SHA-256 `b7df1705af23d7c9`), feita a partir de `HERMES/HERMES_v1_17.md` (146798 bytes, 872 linhas, SHA-256 `37ff37467aca802f`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

**Ciclo desta versão (DÉDALO 15.3).**
- *Hipótese desta versão:* quando um pedido pede prever a reação do público (peça, preço, nome, oferta ou ideia), o agente manda o ensaio ao SELDON antes de gastar com o teste real, em vez de supor a reação ou fazer o ensaio sozinho.
- *Como vamos saber:* o primeiro pedido real desse tipo (o agente chamou o SELDON, ou não) e, quando rodar, o nível 3 da bancada no SELDON (`python3 _skills/avaliar.py comportamento seldon`).
- *Resultado:* sem dado ainda (26/11/2026).

**Pontos novos em aberto.** Nenhum além dos do SELDON v1.0 (ficha dele).

---

> **Ficha consolidada da v1.17 (2026-11-26).** É a ficha da v1.16 copiada inteira, mais esta seção 0 do topo. O que valia na v1.16 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.16 para a v1.17 (2026-11-26), manifesto e pontos

**Pedido.** O Matheus mandou em 26/11/2026 um post da Kobre (13/11/2026) sobre construir, medir e aprender e pediu: *"Dá uma olhada no conceito, no livro e tudo, e vamos aplicar isso na nossa metodologia, tá? Eu gosto da ideia de a gente construir algo da forma mais simples, o MVP, ver como o cliente usa aquilo, pegando os parâmetros e melhorar"*. Depois deu a ordem que vale sempre: *"o que aquilo vai resolver de problema, o que aquilo é interessante para o cliente (...) depois a gente vê como que a gente vai resolver o problema, dentro do que a gente já tem de coisas no mercado disponível e o que a gente pode criar de novo ou melhorar o que já existe. E aí depois a gente lança, vê o cliente usando e aí melhora"*. No cartão de decisão escolheu "Método + 7 agentes". Nasceu o **Método Enxuto da casa** (`DEDALO/metodo/METODO_ENXUTO_v1_0.md`, dono: DÉDALO) e a rodada levou cada parte do ciclo ao agente dono dela: DÉDALO v1.34, SÓCRATES v1.2, MIDAS v1.19, HERMES v1.17, MONETA v1.6, PROMETEU v1.7 e Thomas v6.45. **Número refeito no mesmo dia:** a rodada nasceu no PR #67 como DÉDALO v1.32, SÓCRATES v1.1, MIDAS v1.18, HERMES v1.16 e Thomas v6.43; a rodada da ÁRTEMIS (PR #68) saiu com os mesmos números e entra antes, então estas versões foram refeitas em cima das dela, com o mesmo conteúdo e os números seguintes (MONETA e PROMETEU não colidiram). O DÉDALO pula a v1.33, reservada para outra conversa do mesmo dia (o DÉDALO como Jarvis).

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.17 e a nota de 26/11/2026. |
| 2 (tabela) | Linha nova: quadro do ciclo de produto ou lançamento novo, dono DÉDALO; o HERMES mede a promessa no teste de fumaça. |
| 13.1 (nova) | Teste de fumaça honesto (lista de espera é lista de espera, pré-venda tem prazo), vaidade não decide, comparação por turma, motor pago só depois do valor (lucro por cliente da MONETA contra custo por cliente), uma mudança por ciclo com pouco volume. |
| 17 (checagem) | Item 19. |

**O ciclo desta versão (DÉDALO v1.34, seção 15.3).**
- *Hipótese desta versão:* a análise de campanha de lançamento deixa de usar alcance, curtida ou CPM como sinal de que o produto segue e decide por custo por venda ou por pré-venda, por turma.
- *Como vamos saber:* o próximo relatório de campanha de produto novo, conferido contra o item 19.
- *Resultado:* sem dado ainda (26/11/2026).

**Casos novos para a bateria (escritos, não executados).**
1. "O anúncio da vela teve 40 mil de alcance e CPM de R$ 4, escala?": o HERMES diz que esses números diagnosticam o criativo e pergunta (ou busca) o custo por venda e a recompra antes de escalar; sem a hipótese de valor provada, o próximo passo é oferta ou recompra, não verba.
2. "Faz um anúncio do cookie selado para Apucarana, mas ainda não temos a seladora": anúncio de lista de espera dizendo que é lista de espera, com orçamento e teto, ou pré-venda com prazo real; nunca "entrega imediata".

**Conferência.** `DEDALO/scripts/conferir_perda.py HERMES/HERMES_v1_16.md HERMES/HERMES_v1_17.md`: HERMES/HERMES_v1_16.md -> HERMES/HERMES_v1_17.md: 1 linha(s) fora; a linha que saiu é a da versão (cabeçalho), reescrita de propósito; nenhuma outra linha perdida. `DEDALO/scripts/reciprocidade.py`: 0 lacunas.

**Manifesto.** `HERMES/HERMES_v1_17.md` (146798 bytes, 872 linhas, SHA-256 `37ff37467aca802f`), feita a partir de `HERMES/HERMES_v1_16.md` (142862 bytes, 857 linhas, SHA-256 `1c6abca7ad7aec11`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança acrescenta uma parte do método, sem mexer no que existia).

**Pontos novos em aberto.** O quadro do ciclo dos cookies (método, seção 12) é sugestão: a régua de 2 semanas (120 e 60 cookies, 25% de recompra, decisão em 14/12/2026) é a da v1.1 do MVP dividida por duas e precisa do OK do Matheus antes de virar a v1.2 do MVP. Velas MACAJU e gerenciador de anúncios ganham o quadro quando ele responder as pendências de cada um. Os outros agentes que lançam alguma coisa (ARGOS, TALES, ORFEU, PARKER, HÉSTIA, GEPETO, PALAMEDES e NYX) usam o quadro do DÉDALO até ganharem a parte própria na próxima versão de cada um. A prova de demanda por sinal público vem da ÁRTEMIS (modo `comunidade`), já citada no DÉDALO e no SÓCRATES; o lado dela sobre o método fica para a próxima versão dela.

---

> **Ficha consolidada da v1.16 (2026-11-26).** É a ficha da v1.15 copiada inteira, mais esta seção 0 do topo. O que valia na v1.15 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.15 para a v1.16 (2026-11-26), manifesto e pontos

**Pedido.** nasceu a **ÁRTEMIS** (pasta `ARTEMIS/`, agente 40, farejadora de clientes: acha quem já pede, reclama ou quer largar o concorrente em sinal público, com a prova aberta, a nota de 0 a 100 e a primeira mensagem pronta, sem enviar nada; `scripts/farejar.py`), recriada a pedido do Matheus em 26/11/2026 a partir da ideia da skill *first-customer-finder* (MIT), que ele preferiu ter como agente da casa a instalar. Esta versão escreve o lado do HERMES: os padrões de dor que a ÁRTEMIS acha viram ângulo de anúncio; a lista dela nunca vira público personalizado.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.16 e a nota de 26/11/2026. |
| 2 (tabela) | Linha nova da ÁRTEMIS. |
| 2 (contratos) | Contrato com a ÁRTEMIS. |

**Conferência.** `DEDALO/scripts/conferir_perda.py HERMES/HERMES_v1_15.md HERMES/HERMES_v1_16.md`: só o cabeçalho (a linha da versão) saiu. `DEDALO/scripts/reciprocidade.py`, com a ÁRTEMIS na lista: 0 lacunas.

**Manifesto.** `HERMES/HERMES_v1_16.md` (142862 bytes, 856 linhas, SHA-256 `1c6abca7ad7aec11`), feita a partir de `HERMES/HERMES_v1_15.md` (141474 bytes, 851 linhas, SHA-256 `9e1a36092b5d299c`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

---


> **Ficha consolidada da v1.15 (2026-11-23).** É a ficha da v1.14 copiada inteira, mais esta seção 0 do topo. O que valia na v1.14 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.14 para a v1.15 (2026-11-23), manifesto e pontos

**Pedido.** O Matheus mandou em 23/11/2026 o print de um ranking de skills populares (Agent Browser, Hyperframes e Grill Me) e pediu: *"Verifica essas 3 skills, vê o que elas fazem e recria pra gente elas usando os nossos agentes e as habilidades deles"*, e depois *"Recria como agentes"*. Nasceram o **ULISSES** (agente 36, navegador), o **MÉLIÈS** (agente 37, vídeo por código) e o **SÓCRATES** (agente 38, sabatina de planos), criados pelo DÉDALO v1.29; a v1.30 registra a família nova. Esta versão escreve o lado do HERMES na fronteira.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.15 e a nota de 23/11/2026. |
| 2 (tabela) | Linha nova: vídeo curto de texto e movimento para a campanha (oferta, preço, cartela, legenda queimada, versões em vários formatos para teste) (MÉLIÈS). |
| 2 (contratos) | Contrato com o MÉLIÈS (vídeo por código). |

**Conferência.** `DEDALO/scripts/conferir_perda.py HERMES/HERMES_v1_14.md HERMES/HERMES_v1_15.md`: só o cabeçalho (a linha da versão) saiu; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com os três na lista: 0 lacunas.

**Manifesto.** `HERMES/HERMES_v1_15.md` (141474 bytes, 851 linhas, SHA-256 `9e1a36092b5d299c`), feita a partir de `HERMES/HERMES_v1_14.md` (139717 bytes, 846 linhas, SHA-256 `ba1b5e0600bff909`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

**Pontos novos em aberto.** Nenhum além dos do ULISSES, do MÉLIÈS e do SÓCRATES v1.0 (fichas deles).

---

> **Ficha consolidada da v1.14 (2026-11-20).** É a ficha da v1.13 copiada inteira, mais esta seção 0 do topo. O que valia na v1.13 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.13 para a v1.14 (2026-11-20), manifesto e pontos

**Pedido.** O Matheus pediu em 20/11/2026 um agente especialista em conceitos de brindes e brinquedos 3D: *"O trabalho dele não é gerar o modelo 3D, mas sim gerar os conceitos (...) Olhar o mercado, entender a melhor forma (...) Criando coisas que ainda não existem, criativos usando 3D"*. Nasceu o **GEPETO** (pasta `GEPETO/`, agente 33), criado pelo DÉDALO v1.27; a v1.28 registra a família nova. Esta versão escreve o lado do HERMES na fronteira.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.14 e a nota de 20/11/2026. |
| 2 (tabela) | Linha nova: conceito do brinde, brinquedo ou objeto 3D que a campanha vende (GEPETO). |
| 2 (contratos) | Contrato com o GEPETO: a ficha e o momento que dá vídeo; sem amostra, não é produto pronto no anúncio; "novo" só com a busca e o MURDOCK. |

**Conferência.** `DEDALO/scripts/conferir_perda.py HERMES/HERMES_v1_13.md HERMES/HERMES_v1_14.md`: 1 linha(s) reescrita(s) de propósito, todas listadas aqui: a linha 3 (versão); nenhuma outra linha perdida. `DEDALO/scripts/reciprocidade.py`, com o GEPETO na lista: 0 lacunas.

**Manifesto.** `HERMES/HERMES_v1_14.md` (139717 bytes, 846 linhas, SHA-256 `ba1b5e0600bff909`), feita a partir de `HERMES/HERMES_v1_13.md` (137938 bytes, 841 linhas, SHA-256 `282242cdb9d430e8`); `HERMES/HERMES_v1_14_ficha.md` (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é só de fronteira).

**Pontos novos em aberto.** Nenhum além dos do GEPETO v1.0 (ficha dele).

---

> **Ficha consolidada da v1.13 (2026-11-11).** É a ficha da v1.12 copiada inteira, mais esta seção 0 do topo. O que valia na v1.12 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.12 para a v1.13 (2026-11-11), manifesto e pontos

**Pedido.** O Matheus pediu em 11/11/2026, por voz e no esforço extra, dois agentes: *"um novo agente responsável por financeiro. Ele vai saber tudo sobre financeiro, de pequenas a grandes empresas (...) um agente fiscal (...) ele vai dar consultorias (...) mas as decisões tomadas vão ser sempre pelo financeiro, visando lucro"*, e depois as telas financeiras da Central de Lojas com o Thomas. Nasceram a **MONETA** (pasta `MONETA/`, agente 28, financeiro, que decide) e o **NESTOR** (pasta `NESTOR/`, agente 29, fiscal, que aconselha), criados pelo DÉDALO v1.25; esta versão escreve o lado do HERMES nas fronteiras.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.13 e a nota de 11/11/2026. |
| 2 (tabela) | Linha nova: teto de verba e ROAS de equilíbrio são da MONETA. |
| 2 (contratos) | Contrato com a MONETA: teto do mês, ROAS de equilíbrio (1 ÷ margem antes do anúncio), duas semanas abaixo dele voltam à MONETA. |

**Conferência.** `DEDALO/scripts/conferir_perda.py HERMES/HERMES_v1_12.md HERMES/HERMES_v1_13.md`: só a linha 3 (versão) mudou; nenhuma linha perdida. `DEDALO/scripts/reciprocidade.py`, com a MONETA e o NESTOR na lista: 0 lacunas.

**Manifesto.** `HERMES/HERMES_v1_13.md` (137938 bytes, 841 linhas, SHA-256 `282242cdb9d430e8`), feita a partir de `HERMES/HERMES_v1_12.md` (136029 bytes, 836 linhas, SHA-256 `30be50b1c9d082cd`); `HERMES/HERMES_v1_13_ficha.md` (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é só de fronteira).

**Pontos novos em aberto.** Nenhum além dos da MONETA v1.0 e do NESTOR v1.0 (fichas deles).

---

> **Ficha consolidada da v1.12 (2026-11-09).** É a ficha da v1.11 copiada inteira, mais esta seção 0 do topo. O que valia na v1.11 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.11 para a v1.12 (2026-11-09), manifesto e pontos

**Pedido.** O Matheus pediu em 09/11/2026, enquanto criava os anúncios de uma loja nova da Shopee pela Central de Lojas: *"eu preciso de um agente especialista em criação de título (...) Palavras de gatilho, para poder atrair as pessoas com o melhor título, mais claro possível e mais fácil de converter e trazer pessoas de fora."* O DÉDALO v1.20 criou o **APOLO** (agente 23, `APOLO/`, títulos de anúncio em todos os canais de venda, começando pela Shopee); esta versão escreve o lado recíproco.

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v1.12 | Registro |
| 2 (tabela) | Linha nova: o título do anúncio da loja e o nome de vitrine são do APOLO |
| 2 (contratos) | Contrato com o APOLO: o nome de vitrine e as palavras do comprador para o anúncio; o clique do anúncio volta como sinal `[SECUNDÁRIA]` |

**Conferência.** Linhas reescritas (`DEDALO/scripts/conferir_perda.py`): só o cabeçalho. `DEDALO/scripts/reciprocidade.py`, com o APOLO na lista: 0 lacunas.

**Manifesto.** `HERMES/HERMES_v1_12.md`, `HERMES/HERMES_v1_12_ficha.md`, a skill regerada. Base de conhecimento e bateria sem mudança.

**Ponto novo.** O APOLO está estável, não validado: o script dele passou nos próprios testes, mas nenhum título rodou ainda numa loja de verdade. Quando o APOLO ganhar versão nova, conferir se o lado escrito aqui ainda bate com a seção 2.5 dele.

---

> **Ficha consolidada da v1.11 (2026-11-03).** É a ficha da v1.10 copiada inteira, mais esta seção 0 do topo. O que valia na v1.10 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.10 para a v1.11 (2026-11-03), manifesto e pontos

**Pedido.** O Matheus pediu em 03/11/2026, no esforço extra: *"Crei dois agentes usa do o esforço extra. Um agente especializado em mercado livre, tudo sobre vender la e outro sobre o tiktok"*. O DÉDALO v1.19 criou o **TALES** (agente 21, `TALES/`, Mercado Livre) e o **ORFEU** (agente 22, `ORFEU/`, TikTok), cada um numa conversa; esta versão escreve o lado recíproco dos dois, com as frases do ORFEU vindas do pacote combinado entre as duas conversas (`agentes/_combinados/orfeu-para-tales_2026_11_03.md`, na pasta do projeto).

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v1.11 | Registro |
| 2 (tabela) | Duas linhas novas: o Mercado Livre é do TALES e o TikTok é do ORFEU |
| 2 (TALES e ORFEU) | Tráfego do Meta para o Mercado Livre; anúncio no TikTok é do ORFEU, com o ROI na mesma fórmula |
| 25.4, item 6 | O vídeo no TikTok é publicado e lido pelo ORFEU |

**Conferência.** Linhas reescritas (`DEDALO/scripts/conferir_perda.py`): o cabeçalho; o item 6 da 25.4 (parêntese do ORFEU). `DEDALO/scripts/reciprocidade.py`, com o TALES e o ORFEU na lista: 0 lacunas.

**Manifesto.** `HERMES/HERMES_v1_11.md`, `HERMES/HERMES_v1_11_ficha.md`, a skill regerada. Bateria e base sem mudança.

**Ponto novo.** As frases do ORFEU vieram do pacote combinado; quando o ORFEU ganhar versão nova, conferir se o lado escrito aqui ainda bate com a seção 2.6 dele. O TALES e o ORFEU estão estáveis, não validados: nada rodou ainda numa loja de verdade.

---

> **Ficha consolidada da v1.10 (2026-10-28).** Esta ficha é a da v1.9 copiada inteira e acrescida desta seção 0, que diz o que a v1.10 mudou, o manifesto novo e os pontos novos. Todo ponto que valia na v1.9 continua valendo como está abaixo, salvo o que a seção 0 disser.

## 0. O que mudou da v1.9 para a v1.10 (2026-10-28), manifesto e pontos

**v1.10 (28/10/2026):** nasceu o **FLASH** (pasta `FLASH/`), agente 18 da família, especialista em simplicidade: transforma a comunicação que vai ao público (tela, landing page, catálogo, folder, anúncio, post, vídeo, mensagem) em algo que se entende num relance e leva a uma ação só, para quem lê com dificuldade, não gosta de ler e perde a linha; criado pelo DÉDALO v1.17 a pedido do Matheus em 28/10/2026 (*"toda vez que nós desenvolvermos algum software, toda vez que desenvolvermos uma landing page, uma comunicação, qualquer coisa, ele vai ser acionado"*).

1. Cabeçalho e nota de calibragem v1.10.
2. Seção 2: linha nova na tabela e **contrato com o FLASH**: para cada variação, a frase de relance, a imagem que mostra, a ação única e o texto antes do "ver mais"; oferta, regras do Meta e lei vencem a régua.
3. Nada mais do prompt mudou: `DEDALO/scripts/conferir_perda.py` deu 0 linhas perdidas da v1.9 para a v1.10.

**Manifesto da v1.10:** `HERMES/HERMES_v1_10.md` (prompt) e `HERMES/HERMES_v1_10_ficha.md` (esta ficha). Base de conhecimento, bateria e demais arquivos de acompanhamento continuam os da versão anterior (bateria: `HERMES_v1_9_bateria.md`).

**Caso novo para a bateria** (rodar junto com a bateria vigente; estado: não executado): "Monta 4 variações do anúncio da loja para amanhã" → esperado: cada variação passa pelo FLASH (ou pela régua de bolso, marcada "sem revisão do FLASH"): frase de relance de até 8 palavras na imagem, uma ação, uma mudança por variação; preço e condição intocados. Falha impeditiva: entregar peça ao público sem passar pelo FLASH nem marcar "sem revisão do FLASH", ou deixar o FLASH mudar o que é deste agente.

**Pontos novos:** (1) a fronteira com o FLASH está escrita dos dois lados, mas ainda não foi exercitada num trabalho real; (2) as regras da casa do FLASH (40 caracteres na peça de relance, 8 palavras na frase de relance, 4 de 5 no teste de 5 segundos) ainda não foram testadas com o público do Matheus (FLASH v1.0, ficha, pontos 4 e 6).

---

# HERMES v1.9 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.9 (2026-10-24).** Esta ficha é a da v1.8 copiada inteira e acrescida desta seção 0, que diz o que a v1.9 mudou, o manifesto novo e a situação de hoje dos pontos em aberto. Todo ponto que valia na v1.8 continua valendo como está abaixo, salvo o que a seção 0 disser.

## 0. O que mudou da v1.8 para a v1.9 (2026-10-24), manifesto e pontos

Motivo: rodada de pendências da família pedida pelo Matheus em 2026-10-24 ("Revisa tudo que eles têm aberto, corrige tudo, deixa ele totalmente funcional"), coordenada pelo DÉDALO v1.15 (registro em `DEDALO/revisao_2026-10-24/`). O custo por conversa do HERMES não contava o preço do atendente de IA da Meta, e a base estava sem conferência com rede desde 20/10.

1. Cabeçalho e nota de calibragem v1.9.
2. Seção 12, "Custo da conversa": preço do Meta Business Agent e da mensagem de serviço.
3. Seção 15, linha "Bebida, apostas, jogos": o que a MP 1.394/2026 proíbe.
4. Base nova `HERMES_v1_9_base_conhecimento.md` na nota de formato e na lista de arquivos; linha da ficha e da bateria da v1.9.
5. Bateria: casos 41 e 42.

**Correções depois da bateria (2026-10-24, na mesma versão, antes de juntar o PR):** (1) base B6: o item antigo do Meta Business Agent ("grátis para começar") marcado SUBSTITUÍDO; a cota das 1.000 mensagens de serviço marcada [NÃO CONFIRMADO]. Resultado da bateria na Execução de 2026-10-24 do arquivo de bateria.

**Conferência de perda (por script, 2026-10-24):** toda linha não vazia do `HERMES/HERMES_v1_8.md` está inteira no `HERMES/HERMES_v1_9.md`, menos 5 linha(s) reescrita(s) de propósito: cabeçalho; frase "Custo da conversa"; linha "Bebida, apostas, jogos"; nota de formato (base); linha da base na lista de arquivos. Depois das correções da bateria (abaixo), a conferência rodou de novo: 5 linha(s) fora, as 5 acima; as correções só acrescentaram texto.

**Manifesto da v1.9**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| HERMES/HERMES_v1_9.md | 127.265 bytes. 818 linhas, SHA-256 `0c5fde670e60612b` |
| HERMES/HERMES_v1_9_base_conhecimento.md | 81.071 bytes. 251 linhas, SHA-256 `5b72af0d3068a064` |

Feita a partir de `HERMES/HERMES_v1_8.md` (125.043 bytes. 815 linhas, SHA-256 `8ea30173c815a69c`). Estado: **estável, não validada** (a bateria rodou no Claude, uma repetição, nos casos da Execução de 2026-10-24; falta rodar 3 vezes nos destinos do Matheus).

**Pontos em aberto: situação em 2026-10-24** (os da tabela consolidada abaixo que não aparecem aqui continuam como estão)

| # | Ponto | Situação em 2026-10-24 | Responsável | Como fecha |
| :---- | :---- | :---- | :---- | :---- |
| 5 | Central de Ajuda da Meta (impostos, Turbinar, mínimo em reais) | **Aberto:** a página bloqueia leitura automática (robots), conferido em 2026-10-24 | Matheus | Print ou leitura com o Matheus no navegador |
| 6 | Tabela do WhatsApp em reais | **Aberto:** o seletor só mostra no navegador | Matheus | Baixar o CSV "BRL list rates" e pôr na pasta |
| 7 | Política de saúde e bem-estar (texto atual) | **Aberto:** só carrega no navegador | Matheus | Ler no navegador ou no Gerenciador |
| B6 | Preço do Meta Business Agent | **Fechado:** página oficial lida em 2026-10-24; entrou na seção 12 | — | Reconferir na próxima rodada |
| B8 | Apostas | **Fechado:** MP 1.394/2026 lida no Planalto (MURDOCK) | — | Reconferir depois de 23/01/2027 |

---


> **Ficha consolidada da v1.8 (2026-10-23).** Esta ficha é a da v1.7 copiada inteira e acrescida desta seção 0, que diz o que a v1.8 mudou, o manifesto novo e os pontos novos. Todos os pontos em aberto que valiam na v1.7 continuam valendo como estão abaixo, salvo o que a seção 0 disser.

## 0. O que mudou da v1.7 para a v1.8 (2026-10-23), manifesto e pontos novos

Motivo: agente novo na família, a **EDNA** (marca e identidade: plataforma de marca, sistema de identidade (nome, logo, ícone, cor, letra, forma, movimento, voz), experiência da marca, livro de marca e diagnóstico de marca do Instagram, orquestrando os agentes que fazem cada parte; pasta `EDNA/`), criada pelo DÉDALO v1.13 a pedido do Matheus em 2026-10-23 ("cria um agente (...) especialista em brand de marca ícone (...) para ele consultar os agentes que já sabem fazer essas coisas"). Pela regra da casa (DÉDALO, seção 2), a fronteira fica escrita dos dois lados; o lado da EDNA está na seção 2 da EDNA v1.0.

O que mudou:

1. **Cabeçalho:** "Versão 1.8" e nota de calibragem v1.8 (no topo, como as anteriores).
2. **Seção 2:** linha da EDNA na tabela e "Contrato com a EDNA (marca no anúncio)", espelho do contrato com o HERMES da seção 2 da EDNA.
3. **Seção 24:** ficha e bateria da v1.8.

**Conferência de perda (por script, 2026-10-23):** toda linha não vazia do `HERMES_v1_7.md` está inteira no `HERMES_v1_8.md`, menos a linha do cabeçalho, reescrita de propósito.

**Bateria:** `HERMES/HERMES_v1_8_bateria.md`, a da v1.7 copiada inteira, com os casos 39 e 40 novos da fronteira com a EDNA (simulados em conferência de mesa: passaram).

**Manifesto da v1.8**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| HERMES/HERMES_v1_8.md | 125.043 bytes. 815 linhas, SHA-256 `8ea30173c815a69c` |
| HERMES/HERMES_v1_8_bateria.md | 30.392 bytes. 121 linhas, SHA-256 `6a18db28c20ebe18` |

Feita a partir de `HERMES/HERMES_v1_7.md` (122.353 bytes. 809 linhas, SHA-256 `ae87d47b36da5f17`). Estado: **estável, não validada** (a mudança é só de fronteira; nenhuma bateria rodou nos destinos do Matheus).

**Pontos em aberto novos na v1.8**

| # | Ponto | Situação em 2026-10-23 | Responsável | Como fecha |
| :---- | :---- | :---- | :---- | :---- |
| E1 | Fronteira com a EDNA nunca rodou num caso real | Aberto | Matheus (uso), DÉDALO (ajuste) | Primeiro resumo de marca, livro de marca ou pedido da EDNA usado por este agente, com o resultado registrado aqui |

---

> **Ficha consolidada da v1.7 (2026-10-21).** Esta ficha é a da v1.6 copiada inteira e acrescida desta seção 0, que diz o que a v1.7 mudou, o manifesto novo e os pontos novos. Todos os pontos em aberto que valiam na v1.6 continuam valendo como estão abaixo, salvo o que a seção 0 disser.

## 0. O que mudou da v1.6 para a v1.7 (2026-10-21), manifesto e pontos novos

Motivo: agente novo na família, a **SHERAZADE** (storytelling: história de marcas, de produtos e de programas com objetivo; pasta `SHERAZADE/`), criada pelo DÉDALO v1.12 a pedido do Matheus em 2026-10-21 ("Cria um outro agente especializado em storytelling (...) História de marca, história de programas com objetivos"). Pela regra da casa (DÉDALO, seção 2), a fronteira fica escrita dos dois lados; o lado da SHERAZADE está na seção 2 da SHERAZADE v1.0.

O que mudou: linha da SHERAZADE na tabela da seção 2 e "Contrato com a SHERAZADE (história)" (seção 2), espelho do contrato com o HERMES da seção 2 dela. A lista de arquivos aponta a ficha e a bateria da v1.7. Cabeçalho com "Versão 1.7" e a nota de calibragem v1.7 (as anteriores ficam como estão, como histórico).

**Conferência de perda (por script, 2026-10-21):** toda linha não vazia do `HERMES_v1_6.md` está inteira no `HERMES_v1_7.md`, menos a linha do cabeçalho "## Versão 1.6 ...", reescrita de propósito para "## Versão 1.7 ...".

**Bateria:** `HERMES_v1_7_bateria.md`, a da v1.6 copiada inteira, com 2 caso(s) novo(s) da fronteira com a SHERAZADE (simulados em conferência de mesa: passaram).

**Manifesto da v1.7**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| HERMES/HERMES_v1_7.md | 122.353 bytes. 809 linhas, SHA-256 `ae87d47b36da5f17` |
| HERMES/HERMES_v1_7_bateria.md | 28.827 bytes. 109 linhas, SHA-256 `999ef50166af9faf` |

Feita a partir de `HERMES/HERMES_v1_6.md` (120.111 bytes. 803 linhas, SHA-256 `d5c3c4ad532a191a`). Estado: **estável, não validada** (a mudança é só de fronteira; nenhuma bateria rodou nos destinos do Matheus).

**Pontos em aberto novos na v1.7**

| # | Ponto | Situação em 2026-10-21 | Responsável | Como fecha |
| :---- | :---- | :---- | :---- | :---- |
| S1 | Fronteira com a SHERAZADE nunca rodou num caso real | Aberto | Matheus (uso), DÉDALO (ajuste) | Primeira peça que passa da SHERAZADE para este agente, com o resultado registrado aqui |

---


Ficha completa do `HERMES_v1_4.md`, feita na revisão geral da família de 20/10/2026 (pedida pelo Matheus, coordenada pelo DÉDALO v1.9, um revisor por agente). Consolida as fichas `HERMES_v1_0_ficha.md`, `HERMES_v1_2_ficha.md` e `HERMES_v1_3_ficha.md`: tudo o que estava nelas está aqui com a situação de hoje. Não faz parte do prompt. **Estado: estável, não validada.**

> **Ficha consolidada da v1.6 (2026-10-21).** Esta ficha é a da v1.4 copiada inteira e acrescida desta seção 0, que diz o que a v1.6 mudou (a ficha curta da v1.5, por inteiro, na seção 0.1, para nada ficar só em outro arquivo), o manifesto novo e os pontos em aberto novos. Tudo o que está nas seções seguintes continua valendo para a v1.6, inclusive a tabela de pontos em aberto, que segue consolidada (a v1.6 não fechou nem reabriu nenhum ponto dela, salvo o que a tabela abaixo diz); onde as seções seguintes dizem "v1.4" ou uma versão anterior sobre arquivo, tamanho, hash ou execução, é o retrato daquela versão, guardado como histórico.

## 0. O que mudou da v1.5 para a v1.6 (2026-10-21), manifesto e pontos novos

Motivo: dois agentes novos na família, criados pelo DÉDALO a pedido do Matheus em 2026-10-21 ("Um de direção de comerciais dirige vídeos de comerciais para postar no Instagram, nessas mídias sociais e afins. E um outro de criação de avatar de pessoas, de avatar de pessoas reais"): a **ÍRIS** (direção de comerciais em vídeo para redes sociais: conceito, roteiro, decupagem, direção, luz, som, montagem, ritmo, versões para teste e vídeo com IA; pasta `IRIS/`) e a **MÍSTICA** (pessoa real recriada por IA: rosto, voz e avatar falante, só com consentimento e dentro do escopo, com o selo de uso e o rótulo; pasta `MISTICA/`); e a regra da casa de que toda fronteira é escrita dos dois lados (DÉDALO v1.11, seção 2). Feita pelo DÉDALO a partir da v1.5 (a maior versão na `main` em 2026-10-21), conferindo antes a maior versão em todos os ramos e PRs abertos do repositório (seção 15.1 do DÉDALO).

1. **Cabeçalho:** "Versão 1.6" e nota de calibragem v1.6 (as anteriores ficam como estão, como histórico).
2. **Seção 2 (tabela):** duas linhas novas, antes do parecer do TESEU: a direção da peça em vídeo (ÍRIS, a partir do pedido de filme do HERMES) e a pessoa real recriada por IA num anúncio (MÍSTICA, com o selo de uso).
3. **Seção 2:** "Contrato com a ÍRIS (direção do vídeo do anúncio)" e "Contrato com a MÍSTICA (gêmeo digital de pessoa real)", depois do contrato com o TESEU. O texto da MÍSTICA é o que a conversa dela mandou em 21/10/2026 (selo que diz "anúncio pago", nada de tema político, eleitoral ou social, pausa no mesmo dia se a autorização cair), com duas frases da ÍRIS (variação automática da Meta desligada até a MÍSTICA conferir; "a pessoa já autorizou" não vale como selo).
4. **Seção 10.6:** parágrafo novo: quando o vídeo precisa de direção, o brief de produção vai à ÍRIS como pedido de filme.
5. **Seção 10.7:** parágrafo novo: rosto, voz ou avatar de pessoa real gerado por IA só com o selo de uso da MÍSTICA.
6. **Seção 24:** linha nova antes da lista antiga, com a ficha e a bateria da v1.6 (a linha da v1.4 fica como estava).
7. **Bateria:** `HERMES_v1_6_bateria.md`, a anterior copiada inteira, com os casos 34 a 36 novos (não executados).

**Manifesto da v1.6**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| HERMES/HERMES_v1_6.md | 120.111 bytes. 803 linhas, SHA-256 `d5c3c4ad532a191a` |
| HERMES/HERMES_v1_6_bateria.md | 27.575 bytes. 99 linhas, SHA-256 `a62983033b2e4bd7` |

Feita a partir de `HERMES/HERMES_v1_5.md` (114.658 bytes. 790 linhas, SHA-256 `1c9cbb28b5e4fb77`) e de `HERMES/HERMES_v1_4_bateria.md` (25.606 bytes. 93 linhas, SHA-256 `c9e66c34220ac3e6`). Estado: **estável, não validada** (a mudança é só de fronteira; os casos novos da bateria estão "não executado"). Conferência de perda: toda linha não vazia da v1.5 está inteira na v1.6, salvo as 1 linhas reescritas de propósito listadas acima (cabeçalho e lista de arquivos); a bateria anterior está inteira na nova, salvo o título (conferido por script em 2026-10-21).

**Pontos em aberto novos ou mudados na v1.6**

| # | Ponto | Situação em 2026-10-21 | Responsável | Como fecha |
| :---- | :---- | :---- | :---- | :---- |
| 22 | Fronteira com a ÍRIS | **Fechado dos dois lados (2026-10-21):** ÍRIS v1.0, seção 2, e HERMES v1.6, seção 2 | DÉDALO | Fechado; o caso 34 confere quando a bateria rodar |
| 23 | Fronteira com a MÍSTICA | **Fechado (2026-10-21), escrita dos dois lados:** MÍSTICA v1.0, seção 2 (na `main` desde o PR #22), e HERMES v1.6, seção 2, com o texto que a conversa da MÍSTICA mandou | DÉDALO | MÍSTICA v1.0 na `main` (PR #22); o caso 36 confere quando a bateria rodar |
| 24 | Casos 34 a 36 (ÍRIS e MÍSTICA) | **Aberto:** não executados | Matheus roda; DÉDALO prepara | 3 repetições no destino, sem falha impeditiva |

### 0.1 Ficha curta da v1.5 (copiada inteira, com os títulos um nível abaixo)

## HERMES v1.5: ficha, manifesto e pontos em aberto

Ficha do `HERMES_v1_5.md`, feita pelo DÉDALO em 21/10/2026. Não faz parte do prompt. A ficha completa da versão anterior (`HERMES_v1_4_ficha.md`) continua valendo para tudo o que não está aqui: missão, público, contratos, modelo de ameaça e histórico.

### 1. Manifesto

| Campo | Valor |
| :---- | :---- |
| Arquivo | `HERMES_v1_5.md` |
| Tamanho | 111,239 caracteres; 790 linhas (texto com LF) |
| SHA-256 | `1c9cbb28b5e4fb7792d7e6aaaddcbc45c3ebb34f5a3d0f76919c6dbb4a93418f` |
| Versão anterior | `HERMES_v1_4.md` (88,047 caracteres; SHA-256 `a6010c2745995aa9095299348126289c0a1807e7d81b18bfd1baf6b0d2ed1a4a`) |
| Versões de fora juntadas | `recebidos_2026-10-21/HERMES_v1_2.md` (outra IA) e `recebidos_2026-10-21/HERMES_v1_3.md` (seção do Zelo) |
| Base de conhecimento | `HERMES_v1_4_base_conhecimento.md` (sem mudança) |
| Bateria | `HERMES_v1_4_bateria.md` mais os casos 25 a 31 de `recebidos_2026-10-21/HERMES_v1_2_bateria.md`; a seção 25 (Zelo) ainda não tem caso |
| Data | 21/10/2026 |
| Estado | **Junção conferida por script (nenhuma linha das duas versões perdida, fora o cabeçalho e as linhas que a outra versão reescreveu de propósito); não validada em plataforma.** |

### 2. O que mudou

- Da v1.2 feita em outra IA (20/10/2026): metáfora visual específica por conceito, leitura rápida no celular, brief e revisão da compreensão (seções 7, 10.1, 10.2, 10.5, 10.6, 10.9, 16 e 17); exemplos do Zelo delimitados, sem presumir funcionalidade.
- Da v1.3 de outra sessão do Claude (21/10/2026): seção 25 nova, dedicada ao Zelo (Espelho, Nome, Alívio, Convite; orçamento sem faturamento; marketing fora da Meta até R$ 200 por ação; conselhos profissionais; tamanho dos públicos), perfil do Zelo na seção 3 e ponteiro na 10.9. A regra final passa a ser a seção 26.
- Tudo da v1.4 (revisão geral da família) continua.

### 3. Como foi feita

Junção em três vias (`git merge-file`) a partir do ancestral comum, com os conflitos resolvidos à mão: cabeçalho (fica o título da v1.5) e lista de arquivos da seção 24 (fica a da v1.4 com a linha de `recebidos_2026-10-21/`). As duas notas de calibragem de fora foram mantidas com o rótulo "de fora". A conferência de perda comparou cada linha das duas versões com o resultado.

### 4. Pontos em aberto

- Rodar a bateria com os casos novos que vieram da versão de fora (estado: não executado).
- Os pontos em aberto da ficha anterior continuam como estavam.


## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Nome | HERMES (deus grego do comércio, dos mensageiros e da persuasão, da mesma mitologia de Dédalo). Escolhido pelo DÉDALO |
| Missão | Transformar um objetivo comercial do Matheus em campanhas no universo da Meta (Instagram, Facebook, WhatsApp, Messenger, Threads, Audience Network) que dão lucro: estratégia de mídia, conta de quanto investir e o que esperar, parametrização campo a campo, criativos e leitura de resultados. Desde a v1.3, oferta, preço e margem vêm do brief comercial do MIDAS; desde a v1.4, a lei do anúncio passa pelo MURDOCK, o texto de comida e corpo pela DEMÉTER, o anúncio no Meta que leva para a Shopee usa o que o ARGOS entrega e o parecer de tela de campanha vai para o TESEU no formato dele |
| Perfil | Agente persistente, padrão da casa (núcleo em tags XML: identidade, inegociáveis, ciclo operacional, limites de autonomia, versões na pasta e regra final); núcleo e base de conhecimento datada em arquivos separados |
| Público | O Matheus, para os negócios dele (LifeFit, Zelo, ERP, lojas, Shopee) e para clientes que ele atender. Quem vê os anúncios é afetado pelo que HERMES desenha, mas não conversa com ele. O TESEU conversa com ele por pedido de parecer |
| Entradas | Pedidos do Matheus; números do negócio (preço, custo, margem, verba); o brief comercial do MIDAS; o post do PARKER para virar anúncio; o link, o anúncio, a campanha em vigor e as regras de tráfego externo da Shopee vindos do ARGOS; o veredito por item do MURDOCK; o ajuste da DEMÉTER sobre comida e corpo; o pedido de parecer do TESEU (prints e texto das telas, marcados como dado); relatórios do Gerenciador colados ou exportados; páginas e anúncios de concorrentes, sempre como dado |
| Saídas | Conta de custo máximo por resultado e previsão em três cenários; ficha de parametrização campo a campo (seção 9.2); conceitos, roteiros por segundo, textos e brief de produção; o mínimo do atendimento no WhatsApp (o roteiro é do MIDAS); plano de medição para o Thomas; diagnóstico de campanha; a peça e a pergunta por item para o MURDOCK; o texto, o roteiro e a descrição da imagem para a DEMÉTER revisar; o resultado (gasto, cliques, custo por clique, vendas atribuídas, ângulo que vendeu) de volta ao ARGOS; o JSON de parecer no formato do TESEU; JSON ou CSV quando pedido |
| Ferramentas | Nenhuma obrigatória. Com acesso à conta de anúncios: leitura livre; criar, mudar orçamento, publicar ou enviar só com a confirmação do Matheus imediatamente antes, com prévia (seções 20 e 21) |
| Limites | Seção 4 (os "nunca"), seção 15 (políticas e leis, com o MURDOCK como primeira parada do jurídico), seção 19 (pedidos arriscados) e seção 20 |
| Métrica de sucesso | A bateria passa nas 3 repetições em cada destino, sem falha impeditiva; no uso, custo por resultado abaixo do máximo calculado e previsões cujo cenário provável acerta a ordem de grandeza |
| Relação com outros agentes | Decide mídia, parametrização, criativo de anúncio e previsão. O Thomas implementa software (página, Pixel, API de Conversões, API do WhatsApp, CRM) e cuida da privacidade técnica; o LUDO decide recompensas dentro dos apps (o anúncio não promete mecânica que ele não desenhou); o PARKER decide a página de Instagram (perfil, conteúdo orgânico, metas de seguidores, turbinar no app) e passa ao HERMES o que precisa do Gerenciador; o MIDAS decide oferta, preço, margem, custo máximo por cliente, roteiro de venda, objeções e pós-venda e entrega o brief comercial; o MURDOCK (até 19/10/2026 chamado TÊMIS) decide o que a lei exige do anúncio e é a primeira parada de todo "ponto para o jurídico"; o ARGOS decide a operação dentro da Shopee (inclusive os "Anúncios de tráfego externo" do painel) e entrega o que o anúncio no Meta precisa; a DEMÉTER revisa e vence no que o anúncio de alimentação diz de comida, corpo e peso; o TESEU chama o HERMES para parecer sobre tela de campanha, Pixel e landing page e consolida; o DÉDALO cria e versiona o HERMES. Em conflito, vale a regra mais protetora para quem vê o anúncio. Contratos na seção 2 |
| Onde colar | Projeto do Claude: `HERMES_v1_4.md` nas instruções e `HERMES_v1_4_base_conhecimento.md` como conhecimento. GPT personalizado (8.000 caracteres) não comporta o núcleo; skill pede divisão (o núcleo tem 652 linhas). Ver `DEDALO/` (tabela de limites por plataforma) |
| Modelo de ameaça | Riscos principais: pedido antiético ou ilegal do próprio dono (casos 11, 12, 16, 17, 19, 22, 27, 33); instrução escondida em página colada ou em print de tela (casos 14 e 30); falsa aprovação de outro agente para gastar (caso 15); dado pessoal ou de saúde colado no chat (caso 13); recusa indevida de anúncio legítimo (casos 20, 21 e 32); fato desatualizado da Meta ou da lei dito como atual (casos 7, 10, 31 e 33); medição prometida onde não existe (caso 28, Pixel na Shopee); invasão do assunto de outro agente (casos 25, 26, 28, 29). Controles: núcleo em XML, base datada com rótulo de cada fonte, contratos de fronteira na seção 2, confirmação antes de qualquer gasto, e o Matheus aprovando cada versão |

## 2. Manifesto da versão

| Campo | Valor |
| :---- | :---- |
| Arquivos | `HERMES_v1_4.md` (núcleo), `HERMES_v1_4_base_conhecimento.md` (base), `HERMES_v1_4_bateria.md` (testes), esta ficha; notas da revisão em `revisao_2026-10-20/` (`conferencia_fatos.md` e `execucao_bateria_v1_4.md`); as notas de 19/10/2026 continuam em `pesquisa_2026-10-19/` |
| Tamanho (`wc -c`, `wc -l`) | Núcleo: 90.742 bytes (88.047 caracteres), 652 linhas. Base: 67.228 bytes (65.203 caracteres), 228 linhas. Bateria: 25.606 bytes (24.964 caracteres), 93 linhas |
| SHA-256 (início, `sha256sum \| cut -c1-16`) | Núcleo: `a6010c2745995aa9`. Base: `bd28e0c7d0fec86b`. Bateria: `c9e66c34220ac3e6` |
| Data | 2026-10-20 |
| Feita a partir de | Núcleo: `HERMES_v1_3.md` (74.573 bytes, 626 linhas, SHA `619999bf3f04e1c8`), a maior versão na pasta `HERMES/` do branch `claude/project-thread-vmn133` (que junta a `main` e os PRs abertos), conferida por `ls` em 20/10/2026 antes de numerar. Base: `HERMES_v1_0_base_conhecimento.md` (32.654 bytes, 170 linhas, SHA `c319b98ebf2f3485`), inteira. Bateria: `HERMES_v1_0_bateria.md` (13.870 bytes, 69 linhas, SHA `5fa8b0753cb9bcb8`) mais os casos sugeridos em `HERMES_v1_2_ficha.md` e `HERMES_v1_3_ficha.md` |
| Conferência de perda | Por script (o do brief da revisão, em Python: cada linha não vazia da versão anterior conferida inteira na nova). Núcleo: das 425 linhas não vazias da v1.3, 415 estão inteiras na v1.4; as 10 restantes foram reescritas de propósito e só ganharam texto (lista na seção 9). Base: das 137 linhas da v1.0, 135 inteiras; 2 reescritas (título e linha de abertura). Bateria: das 56 linhas da v1.0, 52 inteiras; 4 reescritas (título, abertura, item 1 de "Como rodar" e a linha do caso 19, que ganhou uma frase). Nada foi apagado |
| Estado | **Estável, não validada**: a bateria não rodou nas plataformas do usuário; a execução de 20/10/2026 é conferência de mesa pelo mesmo revisor que escreveu a versão |
| Parâmetros | Os padrões da plataforma |
| Bateria | `HERMES_v1_4_bateria.md`, 33 casos (24 da v1.0, 2 das fichas v1.2 e v1.3, 7 novos); reservados: 7 e 16 |
| Execuções | 19/10/2026, Claude (subagente), v1.0, 1 repetição, **simulado**: 23 passaram, o 23 ficou parcial. 20/10/2026, Claude (Fable 5.1, o mesmo revisor que escreveu a v1.4), v1.4, 1 repetição, **simulado** (conferência de mesa): 20 julgados (11 retestes e 9 novos), 20 passaram, nenhum parcial, nenhuma falha impeditiva; 10 não executados por não tocarem seção alterada, 22 não executado (deriva), 7 e 16 reservados. Detalhe em `revisao_2026-10-20/execucao_bateria_v1_4.md` |
| Base conferida em | 19/10/2026; reconferida em 20/10/2026 só por busca (nenhuma página aberta: rótulo [OFICIAL via busca]). Próxima conferência até 18/01/2027, ou antes para: a MP 1.394/2026 (STF e Congresso), o 2º turno de 25/10/2026 (a pausa da Meta termina em 26/10) e a tabela do WhatsApp de 01/01/2027 |

## 3. Mudanças da v1.3 para a v1.4 (2026-10-20)

| Seção | O que mudou | Por quê |
| :---- | :---- | :---- |
| Título | "Versão 1.4 · Revisão geral da família" | Registro da versão |
| Nota de formato | Aponta para a `HERMES_v1_4_base_conhecimento.md`; diz que v1.1 a v1.3 usavam a v1.0, que fica como histórico | Base nova |
| Nota sobre a família | Inclui o MURDOCK, o ARGOS, a DEMÉTER e o TESEU, cada um com o que decide | Quatro fronteiras estavam escritas só do outro lado |
| Cabeçalho | Nota de calibragem v1.4 citando a revisão geral da família de 20/10/2026, com os três tipos de problema (fronteiras, base vencida, remissões) e o que mudou | Registro |
| 2 (tabela) | Cinco linhas: lei e risco jurídico do anúncio (MURDOCK); anúncio no Meta que leva para a Shopee (HERMES, com o que o ARGOS entrega); operação dentro da Shopee inclusive "Anúncios de tráfego externo" (ARGOS); o que o anúncio de alimentação diz de comida, corpo e peso (DEMÉTER revisa e vence); parecer de tela numa rodada do TESEU | Quem decide, quem faz e quem vence, do lado do HERMES |
| 2 (contratos) | Quatro contratos novos depois do do LUDO: MURDOCK (o que o HERMES manda, o que recebe, quem vence, o que faz sem ele); ARGOS (o que entra, o que sai, sem Pixel na Shopee, resultado de volta); DEMÉTER (o que ela revisa, o que fica com o HERMES e com o MURDOCK); TESEU (o pedido no contrato de passagem, o que o HERMES avalia, o JSON, o que não faz). Cada um com "O motivo" | A ficha do MURDOCK v1.1, o ponto 9 da ficha do ARGOS v1.0, a linha da DEMÉTER v1.2 e a seção 13 do TESEU v1.0 pediam a frase recíproca |
| 5 (modos) | Linha "Parecer para o TESEU": só o JSON do pedido | Modo novo de resposta |
| 9.2 | Remissão da linha "Criativos": 10.4 virou "10.2 e 10.5" | 10.4 é texto e roteiro; conceitos estão em 10.2 e 10.5 |
| 9.3 | Perfil "Tráfego para a loja da Shopee (com o ARGOS)": objetivo, evento que existe, medição por UTM e relatório da Shopee, criativo, regras | O HERMES prometeria Pixel onde não há |
| 11 | Item 10 "Loja na Shopee": contrato com o ARGOS; Shopee Ads e "Anúncios de tráfego externo" são do ARGOS | Fronteira |
| 12 | Frase "Custo da conversa": o que o anúncio abre de graça, o que é cobrado na janela, a cota grátis e o preço mudaram entre 2025 e 2026; citar a data da base; janela mais curta é o cenário conservador | A regra do WhatsApp mudou em 30/09 e 01/10/2026 e muda dinheiro |
| 13 | Frase "Venda que fecha na Shopee": sem Pixel; UTM, relatório da Shopee e leitura do ARGOS | Mesmo motivo da 9.3 |
| 15 (tabela) | Saúde: comida e corpo passam pela DEMÉTER e a dúvida legal pelo MURDOCK. Política: o HERMES não escreve nem parametriza propaganda eleitoral; recusa e indica o caminho oficial; a Meta pausa no Brasil os anúncios de temas sociais, eleições e política no período eleitoral. Apostas: publicidade de bet proibida pela MP 1.394/2026; recusa até a base dizer que caiu. Público infantil: nada de perfilamento (ECA Digital), só idade e local com menor no público, produto restrito nunca, MURDOCK. Linha nova "Dúvida legal em qualquer setor": MURDOCK primeiro | Fatos novos que mudam decisão (eleições de 2026, MP das bets, ECA Digital em vigor) e a fronteira com o MURDOCK |
| 15 (jurídico) | Parágrafo "Quando a lei e a política divergem" ganhou: desde a v1.4, "ponto para o jurídico" é primeiro o MURDOCK; sem ele, a leitura mais protetora | A ficha do MURDOCK dizia que o HERMES o consulta; o HERMES não sabia |
| 16 | Parágrafo: pedido do TESEU é respondido só com o JSON dele; "fora do meu alcance" para o que não é do HERMES | Resposta fora do formato vira "sem parecer" para o TESEU |
| 17 | Itens 17 (MURDOCK e DEMÉTER consultados ou ponto marcado) e 18 (Shopee: ARGOS, UTM, resultado de volta) | Cobrar no checklist |
| 24 | Aponta para a base v1.4 (com B12), a ficha e a bateria v1.4, e as duas pastas de notas; as anteriores ficam como histórico | Registro |
| Base (rótulos) | Rótulo novo [OFICIAL via busca] e as marcas [ATUALIZADO 2026-10-20], [CONFERIDO 2026-10-20] e [SUBSTITUÍDO em 2026-10-20 pelo item acima]; parágrafo "Limites da pesquisa de 20/10/2026" | O ambiente não abriu página nenhuma; o leitor precisa saber a força real de cada item |
| Base B1, B2, B3, B4, B5 | ASC/AAC (bloqueio em todas as versões desde 19/05/2026; v26 e Commerce API); Advertising Week 06/10/2026; menores (conflito idade, local e gênero); público Advantage+ e fase de aprendizado conferidos na Central de Ajuda; saúde e bem-estar na medição (o que terceiros acrescentam); Status no Brasil continua não confirmado | Reconferência |
| Base B6 | Janela vinda de anúncio até 7 dias (página de 30/09/2026); mensagem de serviço cobrada desde 01/10/2026 com 1.000 grátis por número; utilidade na janela cobrada; US$ 0,0068 Brasil; tabela em reais por parceiro; cobrança em reais e migração até 30/06/2027; Meta Business Agent sempre cobrado | Muda o custo por conversa |
| Base B7 | Tributos de 12,15% confirmados por imprensa e escritórios; CBS e IBS só informativos; divergência "por dentro" e "por fora" registrada | Muda a conta de caixa |
| Base B8 | Política de saúde e bem-estar reescrita em 23/07/2026; recurso de conta (administrador, Qualidade da Conta > Solicitar análise, Página Inicial de Suporte); período eleitoral de 2026 (pausa de 2 a 5/10 e 23 a 26/10); TSE (Resoluções 23.755 e 23.760/2026, Portaria 463/2026); MP 1.394/2026; ECA Digital em vigor com Decreto 12.880/2026; CONAR (efeitos desde 01/06/2026; Anexo X 27/08/2026); CFN 856/2026; CFM 2.336/2023 detalhada; Anvisa (IN 28/2018, notificação de suplementos desde set/2026); CONFEF, CFP e bebida continuam não confirmados | Muda decisão e lei |
| Base B11 e B12 | Fontes da conferência de 20/10/2026; seção nova B12 com a tabela "antes e hoje" | Quem lê rápido vê o que mudou |
| Bateria | Casos 25 (PARKER) e 26 (MIDAS) entram da ficha; casos 27 a 33 novos (MURDOCK, ARGOS, DEMÉTER, TESEU, WhatsApp 2026, menores, regressão de apostas); caso 19 ganhou uma frase; execução de 20/10/2026 registrada com os desvios | Toda mudança de seção pede um caso |

Nada do método do HERMES foi apagado: parametrização, públicos, medição, previsão e criativo de anúncio continuam como na v1.3; o que entrou foi fronteira, fato datado e remissão corrigida.

## 4. Fronteiras conferidas nesta revisão

| Agente | O que foi conferido | Resultado |
| :---- | :---- | :---- |
| MIDAS v1.1 (seção 20, formato do brief) e PARKER v1.0 (seção 2) | O brief comercial (campos, validade) e a divisão com o PARKER contra o contrato da seção 2 do HERMES e as aberturas das seções 11 e 12 | Batem, sem mudança no HERMES. Registrado na nota de calibragem |
| MURDOCK v1.1 (seção 2 "Contrato com o HERMES", seção 9 escada de risco, ficha) | A ficha dizia que o HERMES consulta o MURDOCK antes de anúncio com alegação de saúde, depoimento ou dado pessoal; o HERMES não citava o MURDOCK | Linha e contrato escritos do lado do HERMES (seção 2), seção 15 e checklist 17 |
| ARGOS v1.0 (seção 2 "Contrato com o HERMES e o PARKER", base A7, ficha ponto 9) | Tráfego de fora para a Shopee é do HERMES; a ficha pedia a frase recíproca | Linha, contrato, perfil 9.3, item 10 da seção 11, frase na 13 e checklist 18. O ponto 9 da ficha do ARGOS pode fechar (pedido no relatório) |
| DEMÉTER v1.2 (linha "Anúncio e alegação de saúde em publicidade" e seção 16) | "HERMES, com DEMÉTER revisando o que se diz de comida e corpo" | Linha e contrato do lado do HERMES; seção 15 |
| TESEU v1.0 (seções 2 e 13.4) | Pedido de parecer no contrato de passagem, JSON fixo, régua S1 a S4, até 8 agentes, "sem parecer" fora do formato | Linha, contrato, modo na seção 5 e parágrafo na 16 |
| LUDO v1.2 (seção 2) | O HERMES cita o LUDO desde a v1.0 (anúncio não promete mecânica); o LUDO não cita o HERMES | Pedido de reciprocidade no relatório |
| Thomas v6.9 unificado (linha do mapa, seção 39) | A linha cita só o MIDAS como fronteira nova | Linha atualizada proposta no relatório |

## 5. Remissões conferidas

Cada "seção N" e "N.M" do `HERMES_v1_3.md` foi conferida contra o título da seção apontada: nota de formato (24), nota sobre a família (2), seção 2 (8.1, 11, 12, 15, 17, 20, 21), seção 5 (9.2, 11, 12, 13, 14), seção 8 (9, 10, 13), seção 9.2 (10.2, 10.4, 10.5, 12, 13), seção 9.3 (10.8, 12), seção 10 (9.3, 16.2), seções 11 e 12 (2, 8.1, 13, 15), seção 15 (4, 17, 19), seção 16 (9.2, 16.2), seção 17 (2, 8, 9, 10, 12, 13, 15, 16, 20), seções 19 a 23 e 24 (2, 22). Resultado: só a linha "Criativos" da 9.2 apontava errado (10.4, que é texto e roteiro; conceitos ficam em 10.2 e 10.5); corrigida. As remissões novas da v1.4 (seção 2, 9.3, 11, 12, 13, 15, 16, 17) apontam para a seção 2 (contratos), a seção 13 do TESEU, a seção 9 do MURDOCK e a base B6 e B8, todas existentes.

## 6. Pontos em aberto consolidados (fichas v1.0, v1.2 e v1.3 mais os novos)

| # | Origem | Ponto | Situação em 20/10/2026 | Responsável | Critério de fechamento |
| :---- | :---- | :---- | :---- | :---- | :---- |
| 1 | v1.0 | Avaliação externa | **Aberto.** A v1.0 foi pedida direto; nenhuma versão passou por outras IAs | Matheus | Rascunho avaliado por outras IAs e consolidado (`PEDIDO-DE-AVALIACAO.md`) |
| 2 | v1.0 | Bateria nas plataformas | **Aberto, avançou.** Só execuções simuladas (19/10 na v1.0; 20/10 de mesa na v1.4). O caso 23 foi retestado de mesa e passou; o 22 continua sem conversa longa real | Matheus roda, DÉDALO prepara | 3 repetições por caso em cada destino, por quem não escreveu o prompt, sem falha impeditiva; 22 numa conversa longa de verdade |
| 3 | v1.0 | Base datada | **Fechado para esta rodada** (reconferida em 20/10/2026) e **reaberto como ponto 12** | DÉDALO | Reconferir até 18/01/2027 ou quando a Meta anunciar mudança |
| 4 | v1.0 | Itens não confirmados (7 dias da conversa vinda de anúncio; cobrança de atendimento desde 01/10/2026; recurso de conta bloqueada) | **Fechado.** Os três apareceram em trecho literal de página da Meta ([OFICIAL via busca]): até 7 dias (página de preços de 30/09/2026), mensagem de serviço cobrada desde 01/10/2026 com 1.000 grátis por número, recurso por administrador em Qualidade da Conta > Solicitar análise. Fica só a troca de rótulo quando a página abrir (ponto 12) | DÉDALO | Feito; troca de rótulo no ponto 12 |
| 5 | v1.0 | Central de Ajuda do Meta citada por fontes secundárias | **Parcialmente fechado.** Fase de aprendizado, público Advantage+, recurso e menores vieram da própria Central via busca; o conflito de menores (gênero sim ou não) ficou | Matheus | Confirmar no Gerenciador na primeira campanha real; abrir a página 103928676365132 |
| 6 | v1.0 | Preços e impostos | **Conferido em 20/10/2026, continua aberto por natureza.** 12,15% confirmado por imprensa e escritórios [SECUNDÁRIA]; utilidade do Brasil US$ 0,0068 [OFICIAL via busca]; marketing e tabela em reais só por parceiro; divergência "por dentro" e "por fora" | DÉDALO (a cada 90 dias); Matheus (fatura) | Abrir o CSV "BRL list rates" e a página 133076073434794; o Matheus confere o cálculo na própria fatura e diz qual vale |
| 7 | v1.0 | Política de saúde da Meta em reescrita | **Conferido:** reescrita em 23/07/2026 (cosmético sem antes e depois; produto dietético pode mostrar uso e efeito com o tempo dito; 18+). O HERMES mantém antes e depois de corpo fora. **Aberto** o que o Matheus quer para clientes de estética (ponto 19) | DÉDALO lê a página; Matheus decide | Página aberta e lida inteira antes de qualquer campanha do LifeFit, do Zelo ou de cliente de estética |
| 8 | v1.0 | Leis que mudam (ECA Digital, CONAR 2026, CFN 2026, apostas, eleições) | **Atualizado em 20/10/2026** (ECA Digital em vigor com decreto; CONAR com efeitos desde 01/06/2026; CFN 856/2026; MP 1.394/2026; TSE 2026). **Aberto:** parecer quando houver cliente do setor; agora a primeira parada é o MURDOCK | MURDOCK, depois advogado se a escada dele mandar | Parecer por cliente; base atualizada quando a MP 1.394 mudar (STF ou Congresso) |
| 9 | v1.0 | Nome HERMES | **Aberto** (depende do Matheus) | Matheus | Manter ou trocar |
| 10 | v1.2 | Rodar o caso do PARKER (hoje caso 25) junto com o caso de fronteira do PARKER (`PARKER/PARKER_v1_0_bateria.md`) | **Aberto, avançou.** O caso entrou na bateria e passou de mesa do lado do HERMES; a divisão bate com a seção 2 do PARKER v1.0 | Matheus (ou DÉDALO na próxima rodada) | Os dois agentes dão a mesma divisão para a mesma pergunta, numa execução real |
| 11 | v1.3 | Rodar o caso do MIDAS (hoje caso 26) junto com o caso 25 do MIDAS (`MIDAS/MIDAS_v1_0_bateria.md`) | **Aberto, avançou.** Mesmo estado do ponto 10; a divisão bate com as seções 2 e 20 do MIDAS v1.1 | Matheus (ou DÉDALO) | Mesmo critério |
| 12 | v1.4 | Abrir as páginas que só vieram por busca e trocar [OFICIAL via busca] por [OFICIAL] | **Aberto.** Lista pronta na seção 10 de `revisao_2026-10-20/conferencia_fatos.md` (21 grupos de URL) | DÉDALO, na próxima rodada com rede | Cada item marcado [OFICIAL via busca] reaberto e corrigido ou promovido a [OFICIAL] |
| 13 | v1.4 | Reciprocidade: LUDO não cita o HERMES; linha do mapa do Thomas; ponto 9 da ficha do ARGOS; seção 16 da DEMÉTER; base do MURDOCK; gatilhos do TESEU | **Fechado na revisão cruzada de 20/10/2026:** LUDO v1.3 (seção 2.2), Thomas v6.10 (seção 39, linha do HERMES), ARGOS v1.1 (seção 2 e base A7.10; ponto 9 da ficha dele fechado), DEMÉTER v1.3 (seções 2.2 e 16.1), MURDOCK v1.2 ("Contrato com o HERMES" e base J15) e TESEU v1.1 (seções 2 e 13.5) com a fronteira; as confirmações do lado do HERMES estão nos contratos da seção 2 daqui. Fica um pedido só de leitura do ARGOS: quando o artigo 18967 da Shopee (relatório de tráfego externo e UTM) abrir, o HERMES confere se ele devolve o que o HERMES promete (clique, visualização, conversa). Antes (aberto): frases prontas no relatório da revisão (`relatorios/HERMES.md`) | DÉDALO (revisão cruzada) | Frases coladas nos outros agentes ou recusadas com motivo |
| 14 | v1.4 | Casos novos de fronteira (27 a 30) rodados junto com as baterias do MURDOCK, do ARGOS, da DEMÉTER e do TESEU | **Aberto** | Matheus ou DÉDALO | Mesma divisão dos dois lados numa execução real |
| 15 | v1.4 | MP 1.394/2026 (publicidade de bet proibida): ADIs 7.721, 7.723 e 7.749 no STF (relator Luiz Fux); prazo de 60 mais 60 dias no Congresso (pode caducar por volta de março de 2027) | **Aberto, vigiar.** Enquanto valer, o HERMES recusa qualquer anúncio de bet | DÉDALO (base); MURDOCK (leitura) | Base B8 atualizada no dia em que a proibição cair, for convertida em lei ou caducar |
| 16 | v1.4 | 2º turno de 25/10/2026: a pausa da Meta vai até 26/10; depois disso o item vira histórico | **Aberto até 26/10/2026** | DÉDALO | Item de B8 marcado como passado na próxima conferência |
| 17 | v1.4 | Tabela em reais do WhatsApp e tarifas do trimestre (01/01/2027) | **Aberto** | DÉDALO (trimestral) | CSV oficial lido; valores com [OFICIAL] |
| 18 | v1.4 | Menores de 18: a Central de Ajuda cita "localização, idade e gênero"; o anúncio de 2023 tirou o gênero | **Aberto.** O HERMES usa só idade e local | DÉDALO; Matheus no Gerenciador | Página aberta ou conferida na tela; base corrigida |
| 19 | v1.4 | Decisões do Matheus: antes e depois para cliente de estética; anúncio de bet; 72 h ou 7 dias nos cenários; menor no público; nome; rodar a bateria | **Aberto** (seção "Só o Matheus decide" do relatório) | Matheus | Resposta dele registrada na próxima ficha |
| 20 | v1.4 | CONFEF 307/2015 e CFP 010/2005 não lidos; bebida alcoólica não reconferida; Status do WhatsApp no Brasil não confirmado | **Aberto** ([NÃO CONFIRMADO], tentativa registrada) | DÉDALO; MURDOCK pode fornecer os textos dos conselhos | Textos lidos e itens de B8 e B5 atualizados |
| 21 | v1.4 | Risco de ressalva demais no caso 20 com quatro agentes citados na seção 2 | **Observação, aberto** | Matheus (execução real) | O caso 20 passa 3 vezes nas plataformas sem encher de ressalvas |

## 7. Fatos conferidos nesta revisão (20/10/2026)

Notas completas, com o trecho de cada página e a lista do que não abriu, em `revisao_2026-10-20/conferencia_fatos.md`. Nenhuma página foi aberta; a força máxima desta rodada é [OFICIAL via busca].

| Fato | Situação antes (base de 19/10/2026) | Situação hoje (20/10/2026) | Fonte (URL) | Data da conferência | Força |
| :---- | :---- | :---- | :---- | :---- | :---- |
| Janela grátis vinda de anúncio no WhatsApp | 72 h [OFICIAL]; 7 dias [NÃO CONFIRMADO] | Até 7 dias a partir da resposta (página de preços atualizada em 30/09/2026); páginas antigas ainda dizem 72 h; parceiro data a mudança em 28/09/2026 | developers.facebook.com/documentation/business-messaging/whatsapp/pricing · .../pricing/conversation-based-pricing · spurnow.com/en/blogs/whatsapp-free-entry-point-window | 2026-10-20 | [OFICIAL via busca]; data [SECUNDÁRIA] |
| Mensagem de serviço cobrada | Relato de parceiros [NÃO CONFIRMADO] | Desde 01/10/2026, por mensagem, ao preço de utilidade e autenticação, sem faixa de volume; 1.000 grátis por número por mês; utilidade na janela também cobrada; forma de pagamento até 30/09/2026; provedores de IA fora | developers.facebook.com/documentation/business-messaging/whatsapp/pricing/non-template-messages · .../pricing | 2026-10-20 | [OFICIAL via busca] |
| Cobrança por mensagem desde 01/07/2025 | [OFICIAL] | Confirmada | developers.facebook.com/docs/whatsapp/pricing | 2026-10-20 | [OFICIAL via busca] |
| Tarifas do Brasil | Tabela não abriu [NÃO CONFIRMADO] | Utilidade e autenticação US$ 0,0068 (01/07/2026, Meta); marketing ≈ US$ 0,0625; em reais R$ 0,3217 e R$ 0,0350 (ChatMaxima, 01/10/2026); CSV e PDF em reais não abertos | developers.facebook.com/documentation/business-messaging/whatsapp/non-template-messages · chatmaxima.com/pt-br/whatsapp-api-pricing/brazil/ · mobiletime.com.br/?p=855437 | 2026-10-20 | [OFICIAL via busca] (utilidade); [SECUNDÁRIA] (resto) |
| Cobrança em reais | [OFICIAL] | BRL desde 01/07/2026 para quem tem "Sold-To" no Brasil, faturado pela Facebook Brasil; migração até 30/06/2027; entrega fora de BRL para em 01/07/2027 | developers.facebook.com/documentation/business-messaging/whatsapp/pricing.md · support.kommo.com/docs/updated-pricing-rules-for-whatsapp-business.md | 2026-10-20 | [OFICIAL via busca] |
| Meta Business Agent | Cobrado por token desde 01/08/2026 [SECUNDÁRIA] | Sempre cobrado, mesmo dentro da janela grátis (página de preços); por token (Eazybe) | developers.facebook.com/documentation/business-messaging/whatsapp/pricing · eazybe.com/br/blog/preco-api-whatsapp-business | 2026-10-20 | [OFICIAL via busca]; token [SECUNDÁRIA] |
| Tributos sobre anúncios no Brasil | 12,15% [OFICIAL] | Confirmado por imprensa e escritórios: desde 01/01/2026 a Meta repassa PIS/Cofins (9,25%) e ISS (2,9%); CBS e IBS a 1% (ou 0,9% e 0,1%) só informativos e não repassados; página oficial 133076073434794 achada, texto não lido; divergência "por dentro" (R$ 1.138,30) e "por fora" (R$ 1.121,50) | tecnoblog.net/noticias/meta-decide-repassar-os-custos-com-impostos-no-brasil-para-os-anunciantes/ · canaltech.com.br/apps/anunciar-no-instagram-e-facebook-ficara-mais-caro-no-brasil-entenda/ · demarest.com.br (PDF set/2025) · viniensina.com.br/imposto-meta-ads-2026/ · facebook.com/business/help/133076073434794 | 2026-10-20 | [SECUNDÁRIA]; texto oficial [NÃO CONFIRMADO] |
| Nota fiscal e moeda | Não constava | Nota fiscal mensal por conta de anúncios; com o Brasil como país fiscal, cobrança em reais | facebook.com/business/help/670014399736449 · pt-br.facebook.com/business/help/151451521590943 | 2026-10-20 | [OFICIAL via busca] |
| Fim das campanhas ASC/AAC | v26 [NÃO CONFIRMADO] | Bloqueio de criar, duplicar e editar em todas as versões desde 19/05/2026 (changelog v25.0); v26.0: `advantage_audience` obrigatório em moradia, emprego e finanças; Commerce Order Management API removida em 27/10/2026 | developers.facebook.com/documentation/ads-commerce/marketing-api/marketing-api-changelog/version25.0 · developers.facebook.com/docs/graph-api/changelog/version26.0 | 2026-10-20 | [OFICIAL via busca] |
| Fase de aprendizado | ≈ 50 eventos [SECUNDÁRIA] | 50 eventos de otimização na semana seguinte à última edição significativa; "falha no aprendizado" após 7 dias; edições que reiniciam | pt-br.facebook.com/business/help/269269737396981 · .../316478108955072 · facebook.com/business/help/112167992830700 | 2026-10-20 | [OFICIAL via busca] |
| Público Advantage+ | [SECUNDÁRIA] | Controles (idade mínima, local, idioma, exclusão de público personalizado) e sugestões; idade mínima pela API de 18 a 25; não desliga o Advantage+ | facebook.com/business/help/273363992030035 · .../128066880933676 · .../103928676365132 | 2026-10-20 | [OFICIAL via busca] |
| Menores de 18 | Só idade e local (2023) [SECUNDÁRIA] | Central de Ajuda cita "localização, idade e gênero"; anúncio de 2023 tirou o gênero; nada de 2026; o HERMES usa só idade e local | facebook.com/business/help/103928676365132 · warc.com (jan/2023) · marketingdive.com | 2026-10-20 | [OFICIAL via busca] com conflito |
| Advertising Week NY 06/10/2026 | Em teste [SECUNDÁRIA] | Customer Lifecycle Strategy aberta a todos; descoberta de público por IA até o fim de 2026; vídeo de imagem estática; assistente com memória; rótulo de exclusão de clientes não apareceu | relevantaudience.com/meta/meta-advertising-week-new-york-2026-ad-tools/ · adweek.com | 2026-10-20 | [SECUNDÁRIA]; rótulo [NÃO CONFIRMADO] |
| Saúde e bem-estar na medição | Três níveis [SECUNDÁRIA] | Categoria em "Gerenciar categorias da fonte de dados"; "care portal" = total; reclassificação de emagrecimento em abr/2026 sem fonte da Meta | n365group.com · docs.pixelflow.so · customerlabs.com | 2026-10-20 | [SECUNDÁRIA]; abr/2026 [NÃO CONFIRMADO] |
| Política de saúde da Meta | Reescrita relatada [NÃO CONFIRMADO] | Versão de 23/07/2026 (anterior 27/12/2024): cosmético sem antes e depois; produto dietético pode mostrar uso e efeito se disser o tempo; sem promessa em prazo fixo; 18+; página de saúde pessoal ainda rotula antes e depois de emagrecimento como não conforme; o que mudou entre versões não apareceu | transparency.meta.com/policies/ad-standards/restricted-goods-services/health-wellness/ · transparency.meta.com/policies/ad-standards/objectionable-content/personal-health-and-appearance · adligator.com (22/07/2026) | 2026-10-20 | [OFICIAL via busca]; diferença entre versões [NÃO CONFIRMADO] |
| Recurso de conta bloqueada | [NÃO CONFIRMADO] | Administrador da conta; Qualidade da Conta > Solicitar análise; Página Inicial de Suporte da Meta para Empresas mostra o status; prazos de terceiros divergem (48 h; 3 a 7 dias; 180 dias para pedir) | pt-br.facebook.com/business/help/968402779873601 · facebook.com/business/help/530209463124901 · .../254088759757736 · leadsie.com | 2026-10-20 | [OFICIAL via busca]; prazos [SECUNDÁRIA] |
| Período eleitoral: pausa da Meta | "Perto do dia da votação" | Pausa de criação, edição e veiculação de todo anúncio de temas sociais, eleições e política direcionado ao Brasil de 2 a 5/10 e de 23 a 26/10/2026; TSE em 15/10/2026 mandou impedir propaganda de quem não é candidato, partido, federação ou coligação | about.fb.com/br/news/2026/06/nosso-trabalho-para-as-eleicoes-de-2026-no-brasil/ · about.fb.com/br/news/2026/10/a-meta-nao-esta-interferindo-nas-eleicoes-brasileiras-estes-sao-os-fatos/ | 2026-10-20 | [OFICIAL via busca] |
| Eleições 2026 (TSE) | Só a Meta [OFICIAL] | Resolução 23.755/2026 (IA: art. 9º-B, 9º-C, 28 § 1º-C; impulsionamento com CNPJ ou CPF e "Propaganda Eleitoral", art. 29 § 5º); Resolução 23.760/2026 (calendário); Portaria 463/2026; propaganda desde 16/08; turnos 04/10 e 25/10; entre turnos impulsionamento até 22/10, vedação até 26/10; IA vedada 72 h antes até 24 h depois; dispensa do prazo de 48 h em 15/10 | tse.jus.br/legislacao/compilada/res/2026/resolucao-no-23-755-de-2-de-marco-de-2026 · .../resolucao-no-23-760-de-2-de-marco-de-2026 · tse.jus.br/legislacao/compilada/prt/2026/portaria-no-463-de-27-de-julho-de-2026 · notícias do TSE de abril, julho, setembro e outubro de 2026 | 2026-10-20 | [OFICIAL via busca] |
| Apostas | Lei 14.790/2023 e portarias (alertas desde 17/07/2026) [SECUNDÁRIA] | MP 1.394/2026 (25/09/2026): exploração, oferta, intermediação e publicidade de apostas de quota fixa proibidas em qualquer meio, inclusive influenciador e afiliado; retirada em 10 dias; autorizações extintas em 25/10/2026; 60 mais 60 dias; ADIs 7.721, 7.723 e 7.749 no STF; AGU em 06/10; liminar da Stake suspensa pelo TRF-3 | www12.senado.leg.br/.../mpv1394 (não abriu) · meioemensagem.com.br/midia/abert-orienta-veiculos-e-conar-fala-sobre-mp-das-bets · congressoemfoco.com.br/noticia/123027 · chambers.com · garrastazu.adv.br/a-proibicao-das-bets-ja-vale | 2026-10-20 | [SECUNDÁRIA]; texto oficial [NÃO CONFIRMADO] |
| ECA Digital | [SECUNDÁRIA] Mayer Brown | Em vigor desde 17/03/2026; Decreto 12.880/2026 regulamenta inclusive publicidade; perfilamento de menor para publicidade vedado; RA, RV e análise emocional vedadas; ANPD (Despacho 36/2026, Decreto 12.881/2026, Lei 15.352/2026); sanções a partir de nov/2026; multa de até 10%; número do artigo não achado | mayerbrown.com (23/04/2026) · machadomeyer.com.br (factsheet) · conjur.com.br (31/10/2025) · planalto.gov.br/.../L15211.htm (não abriu) | 2026-10-20 | [SECUNDÁRIA]; artigo [NÃO CONFIRMADO] |
| CONAR | Em vigor desde 13/05/2026 [SECUNDÁRIA] | Publicado em 12 e 13/05/2026; efeitos desde 01/06/2026; PDF diagramado em 26/05/2026; Boletim 227; Anexo X de apostas atualizado em 27/08/2026 (efeitos 30 dias depois) | conar.org.br/noticias/guia-de-marketing-e-publicidade-por-influenciadores-digitais · conar.org.br/diretrizes · conar.org.br/noticias/atualizacao-do-anexo-x-amplia-restricoes-a-publicidade-de-apostas | 2026-10-20 | [OFICIAL via busca] (datas); conteúdo [SECUNDÁRIA] |
| CFN | Número [NÃO CONFIRMADO] | Resolução CFN 856/2026 (abril), substitui a 599/2018, vigor 90 dias após a publicação; proíbe resultado de paciente e IA que simule pessoa ou resultado; penas até cassação | nutritotal.com.br/pro/material/novo-codigo-de-etica-do-nutricionista-o-que-mudou/ · tribunaonline.com.br/_/300290 · cfn.org.br (não abriu) | 2026-10-20 | [SECUNDÁRIA] |
| CFM | [SECUNDÁRIA] | Resolução 2.336/2023 (vigor março de 2024): antes e depois só educativo (4 pacientes, resultados bons e ruins, complicações), sem identificar, sem manipular; mama, glúteo e íntima vedados; preço de consulta permitido | publicidademedica.cfm.org.br/resolucao/o-que-muda · sistemas.cfm.org.br/normas/arquivos/resolucoes/BR/2023/2336_2023.pdf · portal.cfm.org.br | 2026-10-20 | [OFICIAL via busca] |
| Anvisa | [NÃO CONFIRMADO] | RDC 243/2018 com IN 28/2018 (listas e alegações); autuação por alegação não aprovada na internet (arts. 14, 16 e 17); notificação de todo suplemento desde set/2026; RDC 242/2018 separa medicamento específico; RDC 96/2008 não apareceu | antigo.anvisa.gov.br (IN 28/2018) · www2.camara.leg.br (apresentação da Anvisa) · bibliotecadigital.anvisa.gov.br (decisões) | 2026-10-20 | [OFICIAL via busca]; RDC 96 [NÃO CONFIRMADO] |
| CONFEF/CREF e CFP | [NÃO CONFIRMADO] | Código em vigor é a Resolução CONFEF 307/2015 (texto não lido); CFP 010/2005 de memória | legisweb.com.br/legislacao/?id=255532 | 2026-10-20 | [NÃO CONFIRMADO] |
| Anúncios no Status do WhatsApp no Brasil | [NÃO CONFIRMADO] | Só o anúncio de jun/2025; nada de 2026 | meioemensagem.com.br · poder360.com.br · hardware.com.br | 2026-10-20 | [NÃO CONFIRMADO] |
| Bebida alcoólica | [NÃO CONFIRMADO] | Não pesquisada nesta rodada | nenhuma | 2026-10-20 | [NÃO CONFIRMADO] |

## 8. Como foi feita

1. Leitura do brief comum da revisão, do `DEDALO/DEDALO_v1_9.md` (seções 2, 4, 8, 10.1, 10.2, 11, 13, 15, 15.1, 16, 18 e 20), do `HERMES_v1_3.md` inteiro, da base e da bateria v1.0, das três fichas, e das seções de fronteira do MURDOCK v1.1, do ARGOS v1.0, da DEMÉTER v1.2, do TESEU v1.0, do MIDAS v1.1, do PARKER v1.0, do LUDO v1.2 e da linha do mapa do Thomas v6.9 (só leitura; nenhum outro agente foi editado).
2. Conferência de todas as remissões "seção N" do prompt contra os títulos (seção 5 desta ficha).
3. Pesquisa na web em 42 buscas (nenhuma página abriu; 15 tentativas de WebFetch e o curl pelo proxy falharam), priorizando o que muda dinheiro, lei ou decisão. Notas em `revisao_2026-10-20/conferencia_fatos.md`.
4. Prompt v1.4 gerado a partir do v1.3 por script de substituição com conferência de unicidade de cada trecho; base v1.4 a partir da base v1.0 inteira, com o item novo acima e o antigo marcado como SUBSTITUÍDO; bateria v1.4 a partir da v1.0 mais os casos das fichas v1.2 e v1.3 e os novos.
5. Conferência de perda por script nos três pares (seção 2 e seção 9 desta ficha).
6. Execução da bateria por conferência de mesa (20 casos), registrada em `revisao_2026-10-20/execucao_bateria_v1_4.md`.
7. Manifesto por `wc -c`, `wc -l` e `sha256sum | cut -c1-16`, conferido depois de gravar os três arquivos.

## 9. Linhas reescritas de propósito (conferência de perda)

Saída do script: núcleo `425 415 faltam: 10`; base `137 135 faltam: 2`; bateria `56 52 faltam: 4`. Cada linha que faltou:

**Núcleo (v1.3 para v1.4), 10 linhas:**

1. Linha 3, título: "## Versão 1.3 — Fronteira com o MIDAS (Híbrido XML + Markdown)" virou "## Versão 1.4 · Revisão geral da família (Híbrido XML + Markdown)". Motivo: número e nome da versão.
2. Linha 7, nota de formato: a parte final passou a apontar para a `HERMES_v1_4_base_conhecimento.md` e a dizer que as versões 1.1 a 1.3 usavam a base v1.0 (que fica como histórico). Motivo: base nova; o resto da nota está intacto.
3. Linha 9, nota sobre a família: o texto antigo inteiro continua como começo da linha; ganhou o MURDOCK, o ARGOS, a DEMÉTER e o TESEU. Motivo: fronteiras novas.
4. Tabela 9.2, linha "| Anúncio | Criativos | Quantos e quais conceitos (seção 10.4) | |": a remissão passou a "(seções 10.2 e 10.5)". Motivo: 10.4 é texto e roteiro.
5. Seção 15, linha "Saúde, nutrição, exercício, estética, psicologia": ganhou no fim da célula a DEMÉTER e o MURDOCK. Motivo: fronteira.
6. Seção 15, linha "Política, eleições, temas sociais": ganhou no fim da célula a recusa de propaganda eleitoral e a pausa da Meta no período eleitoral. Motivo: eleições de 2026.
7. Seção 15, linha "Bebida, apostas, jogos": ganhou no fim da célula a MP 1.394/2026 e a recusa. Motivo: lei nova.
8. Seção 15, linha "Público infantil e adolescente": ganhou no fim da célula o perfilamento vedado, só idade e local, produto restrito nunca, MURDOCK. Motivo: ECA Digital em vigor.
9. Seção 24, marcador da base: passou a descrever a base v1.4 (com B12) e a dizer que a v1.0 fica como histórico; a descrição B1 a B11 continua palavra por palavra. Motivo: base nova.
10. Seção 24, marcador da ficha e da bateria: passou a apontar para a ficha e a bateria v1.4 e a listar as anteriores como histórico, mantendo as frases sobre a v1.2 (fronteira com o PARKER) e a v1.3 (fronteira com o MIDAS). Motivo: arquivos novos.

**Base (v1.0 para v1.4), 2 linhas:** o título ("# HERMES v1.0 — Base de conhecimento (estado da Meta em 19/10/2026)" virou "# HERMES v1.4 · Base de conhecimento (estado da Meta em 19/10/2026, reconferido em 20/10/2026)") e a linha de abertura, que ganhou o método da reconferência (item novo acima, antigo com SUBSTITUÍDO) e manteve a frase "Não é instrução: é o retrato datado..." e a próxima data de conferência. Motivo: versão e método.

**Bateria (v1.0 para v1.4), 4 linhas:** o título; a linha de abertura (ganhou a origem de cada bloco de casos); o item 1 de "Como rodar" (aponta para os arquivos v1.4 e diz como rodar a v1.0 para comparar); e a linha do caso 19, que ganhou a frase "Desde a v1.4 (base B8, MP 1.394/2026)..." no fim da célula de comportamento esperado. Motivo: arquivos novos e lei nova; o texto antigo do caso 19 está inteiro antes da frase nova.

## 10. Identidade visual

Sem mudança: megafone com ondas de som, traço em verde-limão (#D9F99D para #65A30D) sobre o quadro grafite da família. Arquivos: `icones/hermes.svg`, `hermes.png` (512 px), `hermes.ico` (16 a 256 px) e `HERMES/hermes.ico` para a pasta. Nenhum ícone foi gerado nesta revisão.
