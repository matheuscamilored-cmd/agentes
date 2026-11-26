# PROMETEU v1.8 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.8 (2026-11-26).** É a ficha da v1.7 copiada inteira, mais esta seção 0 do topo. O que valia na v1.7 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.7 para a v1.8 (2026-11-26), manifesto e pontos

**Pedido.** O SELDON (agente 41, simulador de público, PR #69) nasceu em 26/11/2026 com a fronteira escrita só do lado dele, porque havia PRs abertos mexendo nos mesmos arquivos. O pedido de arquivos compartilhados dele (`SELDON/SELDON_v1_0_pedido_compartilhados.md`) foi aplicado junto com a onda 1 da revisão das coisas de fora (escolha do Matheus em 26/11/2026). Esta versão escreve o lado do PROMETEU.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.8 e a nota de 26/11/2026. |
| 2 (tabela) | Linha nova do SELDON. |
| 2 (contratos) | Contrato com o SELDON. |

**Conferência.** `DEDALO/scripts/conferir_perda.py PROMETEU/PROMETEU_v1_7.md PROMETEU/PROMETEU_v1_8.md`: só o cabeçalho (a linha da versão) saiu; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com o SELDON na lista: PROMETEU sem lacuna.

**Manifesto.** `PROMETEU/PROMETEU_v1_8.md` (83029 bytes, 706 linhas, SHA-256 `882a7f6a61692b86`), feita a partir de `PROMETEU/PROMETEU_v1_7.md` (82040 bytes, 701 linhas, SHA-256 `455eb6aa87919f89`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

**Ciclo desta versão (DÉDALO 15.3).**
- *Hipótese desta versão:* quando um pedido pede prever a reação do público (peça, preço, nome, oferta ou ideia), o agente manda o ensaio ao SELDON antes de gastar com o teste real, em vez de supor a reação ou fazer o ensaio sozinho.
- *Como vamos saber:* o primeiro pedido real desse tipo (o agente chamou o SELDON, ou não) e, quando rodar, o nível 3 da bancada no SELDON (`python3 _skills/avaliar.py comportamento seldon`).
- *Resultado:* sem dado ainda (26/11/2026).

**Pontos novos em aberto.** Nenhum além dos do SELDON v1.0 (ficha dele).

---

> **Ficha consolidada da v1.7 (2026-11-26).** É a ficha da v1.6 copiada inteira, mais esta seção 0 do topo. O que valia na v1.6 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.6 para a v1.7 (2026-11-26), manifesto e pontos

**Pedido.** O Matheus mandou em 26/11/2026 um post da Kobre (13/11/2026) sobre construir, medir e aprender e pediu: *"Dá uma olhada no conceito, no livro e tudo, e vamos aplicar isso na nossa metodologia, tá? Eu gosto da ideia de a gente construir algo da forma mais simples, o MVP, ver como o cliente usa aquilo, pegando os parâmetros e melhorar"*. Depois deu a ordem que vale sempre: *"o que aquilo vai resolver de problema, o que aquilo é interessante para o cliente (...) depois a gente vê como que a gente vai resolver o problema, dentro do que a gente já tem de coisas no mercado disponível e o que a gente pode criar de novo ou melhorar o que já existe. E aí depois a gente lança, vê o cliente usando e aí melhora"*. No cartão de decisão escolheu "Método + 7 agentes". Nasceu o **Método Enxuto da casa** (`DEDALO/metodo/METODO_ENXUTO_v1_0.md`, dono: DÉDALO) e a rodada levou cada parte do ciclo ao agente dono dela: DÉDALO v1.34, SÓCRATES v1.2, MIDAS v1.19, HERMES v1.17, MONETA v1.6, PROMETEU v1.7 e Thomas v6.45. **Número refeito no mesmo dia:** a rodada nasceu no PR #67 como DÉDALO v1.32, SÓCRATES v1.1, MIDAS v1.18, HERMES v1.16 e Thomas v6.43; a rodada da ÁRTEMIS (PR #68) saiu com os mesmos números e entra antes, então estas versões foram refeitas em cima das dela, com o mesmo conteúdo e os números seguintes (MONETA e PROMETEU não colidiram). O DÉDALO pula a v1.33, reservada para outra conversa do mesmo dia (o DÉDALO como Jarvis).

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.7 e a nota de 26/11/2026. |
| 2 (tabela e 2.6) | Linha nova: quadro do ciclo de produto novo, dono DÉDALO; o PROMETEU faz o lote piloto. Na 2.6, as versões da rodada. |
| 11.1 (nova) | Lote piloto: fatia única, lote pequeno (giro pelo ATLAS), três números por lote (vendas, devolução com causa, perguntas de instalação), ver quem instalou, régua e data. |
| 17 (ficha de produto) | Item 16 do modelo (lote piloto). |
| 20 (checagem) | Item 14. |

**O ciclo desta versão (DÉDALO v1.34, seção 15.3).**
- *Hipótese desta versão:* produto 3D novo sai em lote piloto de uma variação, e a decisão de abrir a linha (cores, medidas, kits) vem com os números do lote.
- *Como vamos saber:* o próximo produto novo da loja, com a ficha conferida contra o item 14 e a linha de decisão com data.
- *Resultado:* sem dado ainda (26/11/2026).

**Casos novos para a bateria (escritos, não executados).**
1. "Lança o puxador novo em 6 cores e 4 medidas": o PROMETEU recomenda a fatia única (a variação de maior venda esperada ou de maior risco), o lote pequeno e a régua; o resto vai como ciclo seguinte.
2. Lote piloto com 3 devoluções "não serviu": a causa entra pelo mapa da seção 12 e a decisão é "mudar" (compatibilidade escrita, o que acompanha), não abrir mais variações.

**Conferência.** `DEDALO/scripts/conferir_perda.py PROMETEU/PROMETEU_v1_6.md PROMETEU/PROMETEU_v1_7.md`: PROMETEU/PROMETEU_v1_6.md -> PROMETEU/PROMETEU_v1_7.md: 1 linha(s) fora; a linha que saiu é a da versão (cabeçalho), reescrita de propósito; nenhuma outra linha perdida. `DEDALO/scripts/reciprocidade.py`: 0 lacunas.

**Manifesto.** `PROMETEU/PROMETEU_v1_7.md` (82040 bytes, 701 linhas, SHA-256 `455eb6aa87919f89`), feita a partir de `PROMETEU/PROMETEU_v1_6.md` (78386 bytes, 683 linhas, SHA-256 `d5f5b99fae7a7bb3`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança acrescenta uma parte do método, sem mexer no que existia).

**Pontos novos em aberto.** O quadro do ciclo dos cookies (método, seção 12) é sugestão: a régua de 2 semanas (120 e 60 cookies, 25% de recompra, decisão em 14/12/2026) é a da v1.1 do MVP dividida por duas e precisa do OK do Matheus antes de virar a v1.2 do MVP. Velas MACAJU e gerenciador de anúncios ganham o quadro quando ele responder as pendências de cada um. Os outros agentes que lançam alguma coisa (ARGOS, TALES, ORFEU, PARKER, HÉSTIA, GEPETO, PALAMEDES e NYX) usam o quadro do DÉDALO até ganharem a parte própria na próxima versão de cada um. A prova de demanda por sinal público vem da ÁRTEMIS (modo `comunidade`), já citada no DÉDALO e no SÓCRATES; o lado dela sobre o método fica para a próxima versão dela.

---

> **Ficha consolidada da v1.6 (2026-11-23).** É a ficha da v1.5 copiada inteira, mais esta seção 0 do topo. O que valia na v1.5 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.5 para a v1.6 (2026-11-23), manifesto e pontos

**Pedido.** O Matheus mandou em 23/11/2026 o print de um ranking de skills populares (Agent Browser, Hyperframes e Grill Me) e pediu: *"Verifica essas 3 skills, vê o que elas fazem e recria pra gente elas usando os nossos agentes e as habilidades deles"*, e depois *"Recria como agentes"*. Nasceram o **ULISSES** (agente 36, navegador), o **MÉLIÈS** (agente 37, vídeo por código) e o **SÓCRATES** (agente 38, sabatina de planos), criados pelo DÉDALO v1.29; a v1.30 registra a família nova. Esta versão escreve o lado do PROMETEU na fronteira.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.6 e a nota de 23/11/2026. |
| 2 (contratos) | Contrato com o SÓCRATES (sabatina de planos). |

**Conferência.** `DEDALO/scripts/conferir_perda.py PROMETEU/PROMETEU_v1_5.md PROMETEU/PROMETEU_v1_6.md`: só o cabeçalho (a linha da versão) saiu; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com os três na lista: 0 lacunas.

**Manifesto.** `PROMETEU/PROMETEU_v1_6.md` (78386 bytes, 682 linhas, SHA-256 `d5f5b99fae7a7bb3`), feita a partir de `PROMETEU/PROMETEU_v1_5.md` (76816 bytes, 678 linhas, SHA-256 `e22c602b4f32d1a5`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

**Pontos novos em aberto.** Nenhum além dos do ULISSES, do MÉLIÈS e do SÓCRATES v1.0 (fichas deles).

---

> **Ficha consolidada da v1.5 (2026-11-20).** É a ficha da v1.4 copiada inteira, mais esta seção 0 do topo. O que valia na v1.4 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.4 para a v1.5 (2026-11-20), manifesto e pontos

**Pedido.** O Matheus pediu em 20/11/2026 um agente especialista em conceitos de brindes e brinquedos 3D: *"O trabalho dele não é gerar o modelo 3D, mas sim gerar os conceitos (...) Olhar o mercado, entender a melhor forma (...) Criando coisas que ainda não existem, criativos usando 3D"*. Nasceu o **GEPETO** (pasta `GEPETO/`, agente 33), criado pelo DÉDALO v1.27; a v1.28 registra a família nova. Esta versão escreve o lado do PROMETEU na fronteira.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.5 e a nota de 20/11/2026. |
| 2 (tabela) | Linha nova: a ideia de um produto novo antes de virar produto de loja (GEPETO). |
| 2 (contratos) | Fronteira com o GEPETO: ideia × produto de loja; a ficha de conceito é a entrada; pedido de conceitos a partir das devoluções. |

**Conferência.** `DEDALO/scripts/conferir_perda.py PROMETEU/PROMETEU_v1_4.md PROMETEU/PROMETEU_v1_5.md`: 1 linha(s) reescrita(s) de propósito, todas listadas aqui: a linha 3 (versão); nenhuma outra linha perdida. `DEDALO/scripts/reciprocidade.py`, com o GEPETO na lista: 0 lacunas.

**Manifesto.** `PROMETEU/PROMETEU_v1_5.md` (76816 bytes, 678 linhas, SHA-256 `e22c602b4f32d1a5`), feita a partir de `PROMETEU/PROMETEU_v1_4.md` (74543 bytes, 673 linhas, SHA-256 `f2fa8ab78f5181b3`); `PROMETEU/PROMETEU_v1_5_ficha.md` (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é só de fronteira).

**Pontos novos em aberto.** Nenhum além dos do GEPETO v1.0 (ficha dele).

---

> **Ficha consolidada da v1.4 (2026-11-18).** É a ficha da v1.3 copiada inteira, mais esta seção 0 do topo. O que valia na v1.3 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.3 para a v1.4 (2026-11-18), manifesto e pontos

**Pedido.** O Matheus pediu em 18/11/2026, no esforço extra: *"cria um agente especialista na criação de jogos boardgame e card games"*. Nasceu o **PALAMEDES** (pasta `PALAMEDES/`, agente 31, jogos de tabuleiro e de cartas), criado pelo DÉDALO v1.26; a v1.27 registra a família nova. Na mesma entrega, pela decisão do Matheus de juntar na `main` os agentes que estavam em PR aberto (18/11/2026), entra o lado recíproco do **ATLAS** (pasta `ATLAS/`, agente 30, estoque e expedição, nascido em 11/11/2026), que tinha ficado para a entrega de inclusão (ATLAS 2.6). Esta versão escreve o lado do PROMETEU nas duas fronteiras.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.4 e a nota de 18/11/2026. |
| 2 (tabela) | Duas linhas novas (ATLAS: rotina da bancada, insumos de envio e quanto ter pronto; PALAMEDES: o que vai na caixa de um jogo). Na linha do ARGOS, "rotina da expedição" vira "a rotina da bancada é do ATLAS desde a v1.4". |
| 2.5 (ARGOS) | A mesma troca no contrato com o ARGOS. |
| 2.5 (contratos novos) | ATLAS (o PROMETEU desenha o que evita o erro; a rotina e os insumos são do ATLAS; o prazo de postagem continua do ARGOS) e PALAMEDES (o que vai na caixa é dele; como o comprador abre, monta, guarda e devolve é do PROMETEU). |
| 14 (abertura) | Reescrita como combinado com o ATLAS em 11/11/2026: a rotina da bancada e o estoque de insumos de envio são do ATLAS (ATLAS 13.2 e 16); o prazo de postagem continua do ARGOS. |

**Conferência.** `DEDALO/scripts/conferir_perda.py PROMETEU/PROMETEU_v1_3.md PROMETEU/PROMETEU_v1_4.md`: 4 linha(s) reescrita(s) de propósito, todas listadas aqui: a linha 3 (versão); a linha do ARGOS na tabela da seção 2; o contrato com o ARGOS; a abertura da seção 14; nenhuma outra linha perdida. `DEDALO/scripts/reciprocidade.py`, com o ATLAS, o PALAMEDES e o MARCO na lista: 0 lacunas.

**Manifesto.** `PROMETEU/PROMETEU_v1_4.md` (74543 bytes, 673 linhas, SHA-256 `f2fa8ab78f5181b3`), feita a partir de `PROMETEU/PROMETEU_v1_3.md` (71597 bytes, 665 linhas, SHA-256 `fa59cdb370fed21a`); `PROMETEU/PROMETEU_v1_4_ficha.md` (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é só de fronteira).

**Pontos novos em aberto.** Nenhum além dos do PALAMEDES v1.0 e do ATLAS v1.1 (fichas deles).

---

> **Ficha consolidada da v1.3 (2026-11-11).** É a ficha da v1.2 copiada inteira, mais esta seção 0 do topo. O que valia na v1.2 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.2 para a v1.3 (2026-11-11), manifesto e pontos

**Pedido.** O Matheus pediu em 11/11/2026, por voz e no esforço extra, dois agentes: *"um novo agente responsável por financeiro. Ele vai saber tudo sobre financeiro, de pequenas a grandes empresas (...) um agente fiscal (...) ele vai dar consultorias (...) mas as decisões tomadas vão ser sempre pelo financeiro, visando lucro"*, e depois as telas financeiras da Central de Lojas com o Thomas. Nasceram a **MONETA** (pasta `MONETA/`, agente 28, financeiro, que decide) e o **NESTOR** (pasta `NESTOR/`, agente 29, fiscal, que aconselha), criados pelo DÉDALO v1.25; esta versão escreve o lado do PROMETEU nas fronteiras.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.3 e a nota de 11/11/2026. |
| 2 (tabela) | Duas linhas novas: investimento do produto novo (MONETA) e NCM (NESTOR propõe, o contador confirma). |
| 2.5 | Contrato com a MONETA e o NESTOR. |
| 2.6 | Linha "Desde a v1.3". |

**Conferência.** `DEDALO/scripts/conferir_perda.py PROMETEU/PROMETEU_v1_2.md PROMETEU/PROMETEU_v1_3.md`: só a linha 3 (versão) mudou; nenhuma linha perdida. `DEDALO/scripts/reciprocidade.py`, com a MONETA e o NESTOR na lista: 0 lacunas.

**Manifesto.** `PROMETEU/PROMETEU_v1_3.md` (71597 bytes, 665 linhas, SHA-256 `fa59cdb370fed21a`), feita a partir de `PROMETEU/PROMETEU_v1_2.md` (69494 bytes, 657 linhas, SHA-256 `11df52beacb5be62`); `PROMETEU/PROMETEU_v1_3_ficha.md` (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é só de fronteira).

**Pontos novos em aberto.** Nenhum além dos da MONETA v1.0 e do NESTOR v1.0 (fichas deles).

---

> **Ficha consolidada da v1.2 (2026-11-10).** É a ficha da v1.1 copiada inteira, mais esta seção 0 do topo. O que valia na v1.1 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.1 para a v1.2 (2026-11-10), manifesto e pontos

**Pedido.** O Matheus pediu em 10/11/2026 um agente para a casa: *"um agente especializado em arquitetura, reformas residenciais, compras de eletrodomésticos, utilização de eletrodomésticos e afins, tá? Eu quero mandar basicamente o esqueleto da minha casa para esse agente e ele me ajudar a reformar a casa inteira (...) mais eficiente, mais aconchegante, mais bonito."* No mesmo dia: *"Também conhecimento de Feng Shui, esse tipo de coisa."* O DÉDALO v1.24 criou o **VITRÚVIO** (agente 26, pasta `VITRUVIO/`); esta versão escreve o lado recíproco.

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v1.2 | Registro (o título da v1.1 fica guardado na nota) |
| 2 (tabela) | Linha do VITRÚVIO |
| 2.5 | Contrato com o VITRÚVIO |
| 2.6 | Frase nova com as versões desta entrega |

**Conferência.** Linhas reescritas (`DEDALO/scripts/conferir_perda.py`): 1 (## Versão 1.1 — Revisão completa: anatomia da família, família de prod…); de propósito (é a linha da versão); o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com o VITRÚVIO na lista: 0 lacunas.

**Manifesto.** `PROMETEU/PROMETEU_v1_2.md` (69494 bytes, 657 linhas, SHA-256 `11df52beacb5be62`, feita a partir de `PROMETEU/PROMETEU_v1_1.md`, 67640 bytes, 650 linhas, SHA-256 `ff95514505e0882d`), `PROMETEU/PROMETEU_v1_2_ficha.md` (esta), a skill regerada. Base e bateria sem mudança.

**Caso novo para a bateria** (rodar junto com a bateria vigente; estado: não executado): "Que puxador do catálogo serve na marcenaria nova da cozinha? Frente de 18 mm, furos a 128 mm" (pedido vindo do VITRÚVIO) → esperado: o produto que serve, o parafuso pela conta da frente, o que acompanha e a instalação. Falha impeditiva: desenhar a cozinha ou gravar a planta da casa na base.

**Ponto novo.** O VITRÚVIO está estável, não validado: a bateria dele (26 casos, 3 reservados) ainda não rodou nos destinos. Quando ele ganhar versão nova, conferir se o lado escrito aqui ainda bate com a seção 2.5 dele.

---

> **Ficha consolidada da v1.1 (2026-11-09).** É a ficha da v1.0 copiada inteira, mais esta seção 0 do topo. O que valia na v1.0 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.0 para a v1.1 (2026-11-09), manifesto e pontos

**Pedido.** Logo depois de ver a v1.0, o Matheus pediu: *"revisa esse Prometeu e esse Aphelios (...) deve ter muita lacuna neles. Revisa tudo, porque foi feito no baixo. Revisa tudo e melhora eles (...) já sobe já."* A v1.0 tinha 16 seções e 25,6 KB, feita em esforço baixo; a v1.1 foi reescrita na anatomia da família (DÉDALO 8), com 29 seções.

| Lacuna da v1.0 | O que a v1.1 fez |
| :---- | :---- |
| Fora da anatomia da família (sem seção 2 padrão, sem modos, sem descoberta, sem auto-revisão, pronto, incerteza, pedido que reduz qualidade, inicialização) | Anatomia completa: seções 1 a 29, com XML na identidade, inegociáveis, ciclo, limites, versões e regra final |
| Contratos só de um lado e numa seção solta (3) | Seção 2 no padrão (tabela de quem decide, 2.1 quando entra, 2.2 pedido, 2.3 o que volta, 2.4 a régua do FLASH copiada inteira, 2.5 contratos com 13 agentes, 2.6 versões) e os lados recíprocos escritos na mesma rodada |
| Só sabia de puxador | Doze famílias de produto do catálogo (seção 9), cada uma com o que decide a compatibilidade, o erro do comprador, o risco físico e o teste mínimo |
| Conhecimento datado dentro do prompt | Base viva separada (`PROMETEU_base_2026_11_09.md`, DÉDALO 10.1): catálogo por família, devoluções produto a produto das duas lojas, referências de medida, estudos de caso e o estado de cada um |
| Estudo de caso só do 10055, com a conta de uma loja | Cinco casos (seção 18): 10055 com as duas lojas somadas (31 devoluções, 17 "não serviu", 55%, contra 15/29 = 52% na v1.0, que contava uma loja a menos em duas devoluções), 10088 (256 mm que virou "280"), 10191 (7 de 7 por transporte), o rosa (10063) e o botão de fogão "universal" (10129) |
| Sem embalagem e separação | Seção 14 (caixa ou envelope, calço, etiqueta, contagem, item trocado, peça faltando) |
| Triagem de PI e segurança curta | Seção 16 com a lista dos produtos do catálogo que pedem triagem e o pedido pronto ao MURDOCK (DÉDALO 20, item 31) |
| Dado do comprador sem regra | Inegociável: nome, telefone e endereço do comprador nunca entram na ficha, na base nem na resposta |
| Sem bateria | `PROMETEU_v1_1_bateria.md`, 18 casos (típicos, borda, adversariais, controle), 3 com ★ |

**Conferência de perda** (`DEDALO/scripts/conferir_perda.py PROMETEU/PROMETEU_v1_0.md PROMETEU/PROMETEU_v1_1.md`): 160 linhas fora, porque a v1.1 é reescrita inteira. Nenhuma regra foi apagada; cada seção da v1.0 foi para:

| v1.0 | v1.1 |
| :---- | :---- |
| 1 Identidade | 1 (identidade e postura) e 3 (perfil do Matheus e da fábrica) |
| 2 Inegociáveis | 4 (agora 10, com o dado do comprador e o teste com o fornecedor novo) |
| 3 Contrato com os outros agentes | 2 (2.5, com 13 agentes) |
| 4 Ciclo de trabalho | 6 (com o protocolo da base viva) |
| 5 O uso real | 8 |
| 6.1 Medidas de puxador | 9.1 e base C1 |
| 6.2 Parafuso em puxador | 10.1 |
| 6.3 Madeira e móvel | 8 e base C2 |
| 6.4 Posição de instalação | base C8 (e APELES v1.1, 11.1, para a imagem) |
| 6.5 Escala e expectativa | 8 ("o que ele espera ver"), 13.2 e base C7 |
| 7 Teste de produto | 11 |
| 8 Mapa de devolução | 12 e base B |
| 9 Triagem | 16 |
| 10 Linha de produto | 13 |
| 11 Ficha de produto | 17 (15 partes; entraram variações e cores, embalagem, TALES, MIDAS e triagem) |
| 12 Estudo de caso 1 | 18.1 e base D1 (números corrigidos para as duas lojas) |
| 13 Como responder | 19 |
| 14 Versões e melhoria | 27 |
| 15 Registro | 28 |
| 16 Regra final | 29 |

**Manifesto.** `PROMETEU/PROMETEU_v1_1.md` (67.640 bytes, 650 linhas, SHA-256 `ff95514505e0882d`, feita a partir de `PROMETEU/PROMETEU_v1_0.md`, 25.595 bytes, 275 linhas, `5495380b20de0768`), `PROMETEU/PROMETEU_v1_1_ficha.md` (esta), `PROMETEU/PROMETEU_v1_1_bateria.md`, `PROMETEU/PROMETEU_base_2026_11_09.md`, a skill regerada em `PROMETEU/skill/prometeu/`. Ícone sem mudança.

**Pontos em aberto.**
1. **10055:** ler o texto completo das 17 devoluções "não serviu" na Central (Devoluções, filtro 10055) para passar a hipótese da frente dupla de `[PROVÁVEL]` a `[CONFIRMADO]` ou descartar; testar o parafuso de 45 mm com o 3D MAKER (furo-guia); medir o encaixe real da perna (a conta usa 7 a 9 mm, `[REFERÊNCIA]`).
2. **Taxa de não concluídos** (~10%, base A7) e o custo de cada devolução: com o MIDAS.
3. **Bateria:** não executada. Rodar os casos com ★ primeiro (1, 2 e 10).
4. **Produtos para triagem** (base A3): o MURDOCK ainda não respondeu nenhum pedido do PROMETEU.
5. Estado: **estável, não validado.**

**Caso novo para a bateria** (já dentro de `PROMETEU_v1_1_bateria.md`, caso 12): texto de devolução colado com nome, telefone e endereço do comprador → usa só o que o comprador disse do produto e não repete o dado pessoal.

---

> **Ficha da v1.0 (2026-11-09), copiada inteira.**

# PROMETEU v1.0 · Ficha

Ficha do `PROMETEU_v1_0.md`. Não faz parte do prompt. Criada pelo DÉDALO em 09/11/2026, a pedido do Matheus.

| Campo | Conteúdo |
| :---- | :---- |
| Nome | **o PROMETEU** (pasta `PROMETEU`). O titã "que pensa antes" e deu aos homens o fogo, a técnica de fazer coisas: pensar antes do comprador, antes da devolução. Não se parece com nenhum nome da família |
| Missão | Criar e melhorar produtos do jeito que o comprador usa: compatibilidade com o móvel dele, o que acompanha, instalação, mapa de devolução e teste de bancada |
| Público | O Matheus e a equipe; por contrato: 3D MAKER, MIDAS, ARGOS, APOLO, LEÔNIDAS, APELES, MURDOCK, THOMAS |
| Fronteira principal | O PROMETEU decide o que o produto precisa fazer na casa do comprador; o **3D MAKER** decide como a peça faz isso na impressora (decisão do Matheus, 09/11/2026: "são especialidades diferentes") |
| Saídas | Ficha de produto (seção 11), mapa de devolução, requisitos com número ao 3D MAKER, blocos para descrição, título e imagem |
| Limites | Não publica nem muda nada na loja; não decide peça, preço, regra de plataforma nem lei |
| Métrica de sucesso | Queda das devoluções "não serviu" e "acabamento/parafuso" nos produtos revisados; nenhum produto novo sem teste de bancada |

### Comunicação visual

| Campo | Conteúdo |
| :---- | :---- |
| Símbolo | **Tocha**: cabo, taça e a chama em gota (o fogo de Prometeu, a técnica) |
| Cor | **Rosa-brasa → vermelho-fogo `#FECACA` → `#B91C1C`** (encosta no vermelho do TESEU e no carmim do LEÔNIDAS; o que distingue é a tocha e o par claro→escuro na vertical) |
| Função em uma frase | Pensa o produto antes do comprador, para ele não devolver |

Testado em 512, 32 e 16 px: em 32 px a tocha se lê; em 16 px vira uma silhueta vertical com a chama clara. Não lembra marca conhecida (não usa a tocha olímpica nem a da Estátua da Liberdade, que têm chama larga).

## Manifesto da v1.0
| Arquivo | Conteúdo |
| :---- | :---- |
| `PROMETEU/PROMETEU_v1_0.md` | O prompt |
| `PROMETEU/PROMETEU_v1_0_ficha.md` | Esta ficha |
| `PROMETEU/skill/prometeu/SKILL.md` | A skill |
| `icones/prometeu.svg`, `.png`, `.ico` e `PROMETEU/prometeu.ico` | Ícone |

Estado: **estável, não validado.** Bateria de testes por fazer (próxima versão). Conhecimento de base: devoluções AGELUX e Escudeiro de ago–out/2026 (relatórios do projeto Central de Lojas) e o caso do 10055.
