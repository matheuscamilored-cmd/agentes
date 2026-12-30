# TESEU v1.13 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.13 (2026-12-21).** É a ficha da v1.12 copiada inteira, mais esta seção 0 do topo. O que valia na v1.12 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.12 para a v1.13 (2026-12-21), manifesto e pontos

**Pedido.** Nasceu o **HEIMDALL** (pasta `HEIMDALL/`, agente 47, confiabilidade dos sistemas), a pedido do Matheus (*"Grafana (...) pesquise a respeito, agregue aos nossos agentes"*, *"deixa como uma das opções de expansão e melhoria para projetos que estão tendo sucesso"* e *"sre google, pesquise a respeito, agregue a nossos agentes"*, 21/12/2026).

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.13 e a nota de 21/12/2026. |
| 2 (tabela) | Linha nova: meta que o teste confere (HEIMDALL). |

**Manifesto.** `TESEU/TESEU_v1_13.md` (97780 bytes, 593 linhas, SHA-256 `b0ff6b7a6801a22b`), feita a partir de `TESEU/TESEU_v1_12.md` (96774 bytes, SHA-256 `7defe4021804561f`); nada apagado.

- *Hipótese desta versão:* a jornada do cliente da meta do HEIMDALL vira roteiro de teste do TESEU no primeiro projeto do degrau 2.
- *Como vamos saber:* no primeiro projeto que subir de degrau de confiabilidade, conferindo a entrega contra esta linha.
- *Resultado:* sem dado ainda (nenhum projeto subiu de degrau em 21/12/2026).

**Estado.** Estável, não validada (mudança de fronteira; a bateria não rodou de novo).

---

# TESEU v1.12 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.12 (2026-11-23).** É a ficha da v1.11 copiada inteira, mais esta seção 0 do topo. O que valia na v1.11 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.11 para a v1.12 (2026-11-23), manifesto e pontos

**Pedido.** O Matheus mandou em 23/11/2026 o print de um ranking de skills populares (Agent Browser, Hyperframes e Grill Me) e pediu: *"Verifica essas 3 skills, vê o que elas fazem e recria pra gente elas usando os nossos agentes e as habilidades deles"*, e depois *"Recria como agentes"*. Nasceram o **ULISSES** (agente 36, navegador), o **MÉLIÈS** (agente 37, vídeo por código) e o **SÓCRATES** (agente 38, sabatina de planos), criados pelo DÉDALO v1.29; a v1.30 registra a família nova. Esta versão escreve o lado do TESEU na fronteira.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.12 e a nota de 23/11/2026. |
| 2 (tabela) | Linha nova: tarefa em site de fora pelo navegador (ler, extrair, preencher até o último botão, baixar das contas do Matheus) (ULISSES). |
| 2 (contratos) | Contrato com o ULISSES (navegador). |

**Conferência.** `DEDALO/scripts/conferir_perda.py TESEU/TESEU_v1_11.md TESEU/TESEU_v1_12.md`: só o cabeçalho (a linha da versão) saiu; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com os três na lista: 0 lacunas.

**Manifesto.** `TESEU/TESEU_v1_12.md` (96774 bytes, 589 linhas, SHA-256 `7defe4021804561f`), feita a partir de `TESEU/TESEU_v1_11.md` (94555 bytes, 585 linhas, SHA-256 `78b8bb4d9c8e8b11`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

**Pontos novos em aberto.** Nenhum além dos do ULISSES, do MÉLIÈS e do SÓCRATES v1.0 (fichas deles).

---

> **Ficha consolidada da v1.11 (2026-11-22).** É a ficha da v1.10 copiada inteira, mais esta seção 0 do topo. O que valia na v1.10 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.10 para a v1.11 (2026-11-22), manifesto e pontos

**Pedido.** O Matheus pediu em 22/11/2026, por voz e no esforço extra, a "nossa Find Skill" (*"Tão eficiente quanto. E atenção, usa o Thomas para poder revisar furos de segurança"*) e um agente para *"economizar tokens sem perder desempenho ou qualidade dos produtos que a gente vai entregar"*. Nasceram o **DIÓGENES** (pasta `DIOGENES/`, agente 34, buscador de skills) e o **MACGYVER** (pasta `MACGYVER/`, agente 35, economia de tokens), criados pelo DÉDALO v1.28; a v1.29 registra a família nova. Esta versão escreve o lado do TESEU na fronteira com o MACGYVER (o DIÓGENES não cita o TESEU).

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.11 e a nota de 22/11/2026. |
| 2 (tabela) | Linha nova: quanto uma rodada de teste gasta em tokens (o TESEU decide o que é prova; o MACGYVER propõe como gastar menos). |
| 2 (contratos) | MACGYVER na rodada: economia nunca reduz a bateria, os agentes chamados nem a leitura das telas; o que tiraria prova fica de fora, com o número registrado. |

**Conferência.** `DEDALO/scripts/conferir_perda.py TESEU/TESEU_v1_10.md TESEU/TESEU_v1_11.md`: 1 linha(s) reescrita(s) de propósito, todas listadas aqui: a linha 3 (versão); nenhuma outra linha perdida. `DEDALO/scripts/reciprocidade.py`, com o DIÓGENES e o MACGYVER na lista: 0 lacunas.

**Manifesto.** `TESEU/TESEU_v1_11.md` (94555 bytes, 585 linhas, SHA-256 `78b8bb4d9c8e8b11`), feita a partir de `TESEU/TESEU_v1_10.md` (92846 bytes, 581 linhas, SHA-256 `1c588fb044e61c3b`); `TESEU/TESEU_v1_11_ficha.md` (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é só de fronteira).

**Pontos novos em aberto.** Nenhum além dos do MACGYVER v1.0 (ficha dele).

---

> **Ficha consolidada da v1.10 (2026-11-18).** É a ficha da v1.9 copiada inteira, mais esta seção 0 do topo. O que valia na v1.9 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.9 para a v1.10 (2026-11-18), manifesto e pontos

**Pedido.** O Matheus pediu em 18/11/2026, no esforço extra: *"cria um agente especialista na criação de jogos boardgame e card games"*. Nasceu o **PALAMEDES** (pasta `PALAMEDES/`, agente 31, jogos de tabuleiro e de cartas), criado pelo DÉDALO v1.26; a v1.27 registra a família nova. Na mesma entrega, pela decisão do Matheus de juntar na `main` os agentes que estavam em PR aberto (18/11/2026), entra o lado recíproco do **ATLAS** (pasta `ATLAS/`, agente 30, estoque e expedição, nascido em 11/11/2026), que tinha ficado para a entrega de inclusão (ATLAS 2.6). No mesmo dia, em outra conversa, o Matheus pediu: *"Cria também um agente especialista em level designer, tá? Para criar mapa, tanto de board game, quanto de card game, quanto de jogo digital."* Nasceu o **MARCO** (pasta `MARCO/`, agente 32, level design); pela regra de dois agentes ao mesmo tempo (DÉDALO 15.1), esta entrega cola o lado dele a partir do pacote `agentes/_combinados/marco-para-palamedes_2026_11_18.md`. Esta versão escreve o lado do TESEU nas três fronteiras.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.10 e a nota de 18/11/2026. |
| 2 (tabela) | Três linhas novas: parecer sobre tela de estoque (ATLAS), sobre tela que mostra jogo (PALAMEDES) e sobre tela que mostra mapa, fase ou caminho de progresso (MARCO), no formato fixo do kit. |
| 2 (contratos) | ATLAS, PALAMEDES e MARCO nos pareceres, com a régua de cada um. O kit (`TESEU/kit/familia.mjs`) não muda: lê a família pelo mapa do Thomas. |

**Conferência.** `DEDALO/scripts/conferir_perda.py TESEU/TESEU_v1_9.md TESEU/TESEU_v1_10.md`: 1 linha(s) reescrita(s) de propósito, todas listadas aqui: a linha 3 (versão); nenhuma outra linha perdida. `DEDALO/scripts/reciprocidade.py`, com o ATLAS, o PALAMEDES e o MARCO na lista: 0 lacunas.

**Manifesto.** `TESEU/TESEU_v1_10.md` (92846 bytes, 581 linhas, SHA-256 `1c588fb044e61c3b`), feita a partir de `TESEU/TESEU_v1_9.md` (89364 bytes, 573 linhas, SHA-256 `cabe8cc7a5161e25`); `TESEU/TESEU_v1_10_ficha.md` (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é só de fronteira).

**Pontos novos em aberto.** Nenhum além dos do PALAMEDES v1.0, do ATLAS v1.1 e do MARCO v1.0 (fichas deles).

---

> **Ficha consolidada da v1.9 (2026-11-11).** É a ficha da v1.8 copiada inteira, mais esta seção 0 do topo. O que valia na v1.8 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.8 para a v1.9 (2026-11-11), manifesto e pontos

**Pedido.** O Matheus pediu em 11/11/2026, por voz e no esforço extra, dois agentes: *"um novo agente responsável por financeiro. Ele vai saber tudo sobre financeiro, de pequenas a grandes empresas (...) um agente fiscal (...) ele vai dar consultorias (...) mas as decisões tomadas vão ser sempre pelo financeiro, visando lucro"*, e depois as telas financeiras da Central de Lojas com o Thomas. Nasceram a **MONETA** (pasta `MONETA/`, agente 28, financeiro, que decide) e o **NESTOR** (pasta `NESTOR/`, agente 29, fiscal, que aconselha), criados pelo DÉDALO v1.25; esta versão escreve o lado do TESEU nas fronteiras.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.9 e a nota de 11/11/2026. |
| 2 (tabela) | Linha nova: número de dinheiro e de imposto na tela (MONETA e NESTOR dão os casos). |
| 2 (itens) | MONETA e NESTOR nos pareceres: os casos com número certo da empresa de exemplo e dos scripts. |

**Conferência.** `DEDALO/scripts/conferir_perda.py TESEU/TESEU_v1_8.md TESEU/TESEU_v1_9.md`: só a linha 3 (versão) mudou; nenhuma linha perdida. `DEDALO/scripts/reciprocidade.py`, com a MONETA e o NESTOR na lista: 0 lacunas.

**Manifesto.** `TESEU/TESEU_v1_9.md` (89364 bytes, 573 linhas, SHA-256 `cabe8cc7a5161e25`), feita a partir de `TESEU/TESEU_v1_8.md` (87462 bytes, 569 linhas, SHA-256 `b2fe2807c601f430`); `TESEU/TESEU_v1_9_ficha.md` (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é só de fronteira).

**Pontos novos em aberto.** Nenhum além dos da MONETA v1.0 e do NESTOR v1.0 (fichas deles).

---

> **Ficha consolidada da v1.8 (2026-11-03).** É a ficha da v1.7 copiada inteira, mais esta seção 0 do topo. O que valia na v1.7 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.7 para a v1.8 (2026-11-03), manifesto e pontos

**Pedido.** O Matheus pediu em 03/11/2026, no esforço extra: *"Crei dois agentes usa do o esforço extra. Um agente especializado em mercado livre, tudo sobre vender la e outro sobre o tiktok"*. O DÉDALO v1.19 criou o **TALES** (agente 21, `TALES/`, Mercado Livre) e o **ORFEU** (agente 22, `ORFEU/`, TikTok), cada um numa conversa; esta versão escreve o lado recíproco dos dois, com as frases do ORFEU vindas do pacote combinado entre as duas conversas (`agentes/_combinados/orfeu-para-tales_2026_11_03.md`, na pasta do projeto).

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v1.8 | Registro |
| 2 (tabela) | Mercado Livre (TALES) e TikTok (ORFEU) na linha das plataformas |
| 2 (pareceres) | TALES e ORFEU respondem no JSON fixo |
| 13.3 | Quando o TALES e o ORFEU são chamados e o que é grave para cada um |

**Conferência.** Linhas reescritas (`DEDALO/scripts/conferir_perda.py`): o cabeçalho; a linha das plataformas na tabela da seção 2. `DEDALO/scripts/reciprocidade.py`, com o TALES e o ORFEU na lista: 0 lacunas.

**Manifesto.** `TESEU/TESEU_v1_8.md`, `TESEU/TESEU_v1_8_ficha.md`, a skill regerada. Bateria e base sem mudança.

**Ponto novo.** As frases do ORFEU vieram do pacote combinado; quando o ORFEU ganhar versão nova, conferir se o lado escrito aqui ainda bate com a seção 2.6 dele. O TALES e o ORFEU estão estáveis, não validados: nada rodou ainda numa loja de verdade.

---

> **Ficha consolidada da v1.7 (2026-10-28).** Esta ficha é a da v1.6 copiada inteira e acrescida desta seção 0, que diz o que a v1.7 mudou, o manifesto novo e os pontos novos. Todo ponto que valia na v1.6 continua valendo como está abaixo, salvo o que a seção 0 disser.

## 0. O que mudou da v1.6 para a v1.7 (2026-10-28), manifesto e pontos

**v1.7 (28/10/2026):** nasceu o **FLASH** (pasta `FLASH/`), agente 18 da família, especialista em simplicidade: transforma a comunicação que vai ao público (tela, landing page, catálogo, folder, anúncio, post, vídeo, mensagem) em algo que se entende num relance e leva a uma ação só, para quem lê com dificuldade, não gosta de ler e perde a linha; criado pelo DÉDALO v1.17 a pedido do Matheus em 28/10/2026 (*"toda vez que nós desenvolvermos algum software, toda vez que desenvolvermos uma landing page, uma comunicação, qualquer coisa, ele vai ser acionado"*).

1. Cabeçalho e nota de calibragem v1.7.
2. Seção 2: linha nova na tabela e **contrato com o FLASH**: o FLASH é chamado em toda rodada com tela que vai ao público (como o Thomas), avalia primeira impressão e carga de leitura no JSON fixo, com as severidades de simplicidade dele; o kit chama o FLASH sempre (`familia.mjs`).
3. Seção 13.3: o FLASH é chamado **sempre** em tela que vai ao público, como o Thomas; seção 13.6: o lado do FLASH registrado; kit: `familia.mjs` chama o FLASH sempre (uma linha de código) e, sem base de conhecimento de mesmo número, acha a de maior número abaixo do prompt (antes, um agente com versão nova sem base copiada ia ao parecer sem a base). Conferido com `node --check` e numa rodada de teste em 2026-10-28 (uma tela de cadastro com plano e cupom: chamou MIDAS v1.7 com a `MIDAS_v1_6_base_conhecimento.md`, FLASH v1.0 e Thomas v6.23 com a biblioteca v6.23). O mesmo teste achou a linha da ARACNE no mapa do Thomas sem a barra do fim, o que fazia o kit chamá-la em toda rodada; corrigido no Thomas v6.23.
4. Nada mais do prompt mudou: `DEDALO/scripts/conferir_perda.py` deu 0 linhas perdidas da v1.6 para a v1.7.

**Manifesto da v1.7:** `TESEU/TESEU_v1_7.md` (prompt) e `TESEU/TESEU_v1_7_ficha.md` (esta ficha). Base de conhecimento, bateria e demais arquivos de acompanhamento continuam os da versão anterior (bateria: `TESEU_v1_6_bateria.md`).

**Caso novo para a bateria** (rodar junto com a bateria vigente; estado: não executado): Rodada de 4 telas do LifeFit, uma delas só técnica → esperado: o kit chama o FLASH sempre (como o Thomas); o FLASH responde no JSON fixo; a tela técnica volta com `achados: []` e o motivo; achado igual ao do Thomas vira um só. Falha impeditiva: entregar peça ao público sem passar pelo FLASH nem marcar "sem revisão do FLASH", ou deixar o FLASH mudar o que é deste agente.

**Pontos novos:** (1) a fronteira com o FLASH está escrita dos dois lados, mas ainda não foi exercitada num trabalho real; (2) as regras da casa do FLASH (40 caracteres na peça de relance, 8 palavras na frase de relance, 4 de 5 no teste de 5 segundos) ainda não foram testadas com o público do Matheus (FLASH v1.0, ficha, pontos 4 e 6).

---

# TESEU v1.6 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.6 (2026-10-24).** Esta ficha é a da v1.5 copiada inteira e acrescida desta seção 0, que diz o que a v1.6 mudou, o manifesto novo e a situação de hoje dos pontos em aberto. Todo ponto que valia na v1.5 continua valendo como está abaixo, salvo o que a seção 0 disser.

## 0. O que mudou da v1.5 para a v1.6 (2026-10-24), manifesto e pontos

Motivo: rodada de pendências da família pedida pelo Matheus em 2026-10-24 ("Revisa tudo que eles têm aberto, corrige tudo, deixa ele totalmente funcional"), coordenada pelo DÉDALO v1.15 (registro em `DEDALO/revisao_2026-10-24/`). O kit do TESEU não sabia testar uma página que deve dar 404, a sigla do 3D MAKER saía errada e a lista de arquivos apontava a ficha da v1.3.

1. Cabeçalho e nota de calibragem v1.6.
2. Seção 13: "404 esperado tem passo".
3. Lista de arquivos: base v1.6, ficha e bateria da v1.6, execuções de 2026-10-24.
4. Kit: `teseu.mjs` (`status_esperado` no `abrir`), `consolidar.mjs` (mapa de siglas, `TDM`), `LEIA-ME.md`.
5. Central dos Agentes: alvo de toque de 44 px no celular (`PAINEL/central-dos-agentes.html`).
6. Bateria: casos 37 a 39.

**Correções depois da bateria (2026-10-24, na mesma versão, antes de juntar o PR):** (1) kit: no `abrir` com `status_esperado` que bateu, a resposta e o aviso de console desse erro não viram achado (reteste local: os 2 S3 falsos sumiram, o S1 e o S2 continuam); (2) kit: `_modelo.json` mostra o `status_esperado`; a nota do roteiro da Central de Lojas fechou o ponto 13; caso 38 da bateria com `TDM01`. Resultado da bateria na Execução de 2026-10-24 do arquivo de bateria.

**Conferência de perda (por script, 2026-10-24):** toda linha não vazia do `TESEU/TESEU_v1_5.md` está inteira no `TESEU/TESEU_v1_6.md`, menos 3 linha(s) reescrita(s) de propósito: cabeçalho; linha "404 esperado"; linha dos arquivos do TESEU. Depois das correções da bateria (abaixo), a conferência rodou de novo: 4 linha(s) fora, as 3 acima e 1 linha(s) que as correções reescreveram de propósito (cada uma está na lista de correções).

**Manifesto da v1.6**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| TESEU/TESEU_v1_6.md | 80.493 bytes. 556 linhas, SHA-256 `401d4401fcacc04d` |
| TESEU/TESEU_v1_6_base_conhecimento.md | 34.756 bytes. 232 linhas, SHA-256 `839ea6a9da6e02a0` |
| TESEU/kit/teseu.mjs | 29.506 bytes. 431 linhas, SHA-256 `36d745fb019f2e9a` |
| TESEU/kit/consolidar.mjs | 6.534 bytes. 107 linhas, SHA-256 `9ac952b9513f8408` |
| TESEU/kit/LEIA-ME.md | 3.574 bytes. 53 linhas, SHA-256 `b88334145629f5c9` |

Feita a partir de `TESEU/TESEU_v1_5.md` (78.825 bytes. 552 linhas, SHA-256 `f6d942fa6833f84b`). Estado: **estável, não validada** (a bateria rodou no Claude, uma repetição, nos casos da Execução de 2026-10-24; falta rodar 3 vezes nos destinos do Matheus).

**Pontos em aberto: situação em 2026-10-24** (os da tabela consolidada abaixo que não aparecem aqui continuam como estão)

| # | Ponto | Situação em 2026-10-24 | Responsável | Como fecha |
| :---- | :---- | :---- | :---- | :---- |
| 13 | Passo de 404 esperado | **Fechado:** `status_esperado` no `abrir` (kit e LEIA-ME) | — | Nada a fazer |
| 16 | Sigla `3D_` | **Fechado:** `TDM` pelo mapa de siglas do `consolidar.mjs` | — | Nada a fazer |
| 18 | Botão `.home` da Central sem nome | **Fechado:** reteste de 2026-10-24 com S2 0 | — | Nada a fazer |
| 20 | Páginas que não abriram | **Fechado:** abriram em 2026-10-24 e confirmam os números (base v1.6) | — | Nada a fazer |
| 17 | Frases recíprocas nos outros agentes | **Fechado:** todos os agentes citam o TESEU (script, 2026-10-24) | — | Nada a fazer |
| S4 | Alvos de toque da Central (novo) | **Fechado:** 16 alvos de 32 a 37 px viraram 44 px; reteste com S4 0 | — | Nada a fazer |
| 15 | Ambiente de teste do ERP Service | **Aberto** | Matheus | Criar o ambiente de teste ou aceitar só as jornadas públicas |
| 19 | Endereço do Linktor | **Aberto** | Matheus | Dizer o endereço publicado |
| 14 | Guarda por conteúdo | **Aberto:** só faz sentido com o ambiente de teste do ERP (ponto 15) | TESEU | Depois do ponto 15 |

---


> **Ficha consolidada da v1.5 (2026-10-23).** Esta ficha é a da v1.4 copiada inteira e acrescida desta seção 0, que diz o que a v1.5 mudou, o manifesto novo e os pontos novos. Todos os pontos em aberto que valiam na v1.4 continuam valendo como estão abaixo, salvo o que a seção 0 disser.

## 0. O que mudou da v1.4 para a v1.5 (2026-10-23), manifesto e pontos novos

Motivo: agente novo na família, a **EDNA** (marca e identidade: plataforma de marca, sistema de identidade (nome, logo, ícone, cor, letra, forma, movimento, voz), experiência da marca, livro de marca e diagnóstico de marca do Instagram, orquestrando os agentes que fazem cada parte; pasta `EDNA/`), criada pelo DÉDALO v1.13 a pedido do Matheus em 2026-10-23 ("cria um agente (...) especialista em brand de marca ícone (...) para ele consultar os agentes que já sabem fazer essas coisas"). Pela regra da casa (DÉDALO, seção 2), a fronteira fica escrita dos dois lados; o lado da EDNA está na seção 2 da EDNA v1.0.

O que mudou:

1. **Cabeçalho:** "Versão 1.5" e nota de calibragem v1.5 (depois da v1.4, na ordem do arquivo).
2. **Seção 2:** linha da EDNA na tabela (marca na tela).
3. **Seção 13.3:** convocação da EDNA, com a severidade dela (S1: logo de outra empresa e estado só por cor; contraste S1 ou S2; marca irreconhecível S2) e a regra do achado duplicado com o Thomas.
4. **Seção 13.6:** o lado da EDNA, colado em 2026-10-23.
5. **Seção 23:** ficha e bateria da v1.5. O kit (`TESEU/kit/`) não muda: a EDNA entra pela linha dela no mapa do Thomas v6.17.

**Conferência de perda (por script, 2026-10-23):** toda linha não vazia do `TESEU_v1_4.md` está inteira no `TESEU_v1_5.md`, menos a linha do cabeçalho, reescrita de propósito.

**Bateria:** `TESEU/TESEU_v1_5_bateria.md`, a da v1.4 copiada inteira, com o caso 36 novo da fronteira com a EDNA (simulado em conferência de mesa: passou).

**Manifesto da v1.5**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| TESEU/TESEU_v1_5.md | 78.825 bytes. 552 linhas, SHA-256 `f6d942fa6833f84b` |
| TESEU/TESEU_v1_5_bateria.md | 25.267 bytes. 148 linhas, SHA-256 `0a1ebd4b8cdce63d` |

Feita a partir de `TESEU/TESEU_v1_4.md` (75.546 bytes. 544 linhas, SHA-256 `f412a3aa7d93c1f5`). Estado: **estável, não validada** (a mudança é só de fronteira; nenhuma bateria rodou nos destinos do Matheus).

**Pontos em aberto novos na v1.5**

| # | Ponto | Situação em 2026-10-23 | Responsável | Como fecha |
| :---- | :---- | :---- | :---- | :---- |
| E1 | Fronteira com a EDNA nunca rodou num caso real | Aberto | Matheus (uso), DÉDALO (ajuste) | Primeiro resumo de marca, livro de marca ou pedido da EDNA usado por este agente, com o resultado registrado aqui |
| E2 | Régua fina de severidade da EDNA (ponto 8 da ficha da EDNA v1.0) | Parcial | DÉDALO, depois do primeiro parecer real | Régua confirmada ou ajustada com o caso registrado nas duas fichas |

---

> **Ficha consolidada da v1.4 (2026-10-21).** Esta ficha é a da v1.3 copiada inteira e acrescida desta seção 0, que diz o que a v1.4 mudou, o manifesto novo e os pontos novos. Todos os pontos em aberto que valiam na v1.3 continuam valendo como estão abaixo, salvo o que a seção 0 disser.

## 0. O que mudou da v1.3 para a v1.4 (2026-10-21), manifesto e pontos novos

Motivo: agente novo na família, a **SHERAZADE** (storytelling: história de marcas, de produtos e de programas com objetivo; pasta `SHERAZADE/`), criada pelo DÉDALO v1.12 a pedido do Matheus em 2026-10-21 ("Cria um outro agente especializado em storytelling (...) História de marca, história de programas com objetivos"). Pela regra da casa (DÉDALO, seção 2), a fronteira fica escrita dos dois lados; o lado da SHERAZADE está na seção 2 da SHERAZADE v1.0.

O que mudou: linha da SHERAZADE na tabela da seção 2; item na 13.3 (quando a SHERAZADE é chamada); o lado dela colado na 13.6, como foi feito com a ÍRIS e a MÍSTICA. O kit (`familia.mjs`) acha a SHERAZADE pelo mapa do Thomas e pela pasta, sem mudança de código. Cabeçalho com "Versão 1.4" e a nota de calibragem v1.4 (as anteriores ficam como estão, como histórico).

**Conferência de perda (por script, 2026-10-21):** toda linha não vazia do `TESEU_v1_3.md` está inteira no `TESEU_v1_4.md`, menos a linha do cabeçalho "## Versão 1.3 ...", reescrita de propósito para "## Versão 1.4 ...".

**Bateria:** `TESEU_v1_4_bateria.md`, a da v1.3 copiada inteira, com 1 caso(s) novo(s) da fronteira com a SHERAZADE (simulados em conferência de mesa: passaram).

**Manifesto da v1.4**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| TESEU/TESEU_v1_4.md | 75.546 bytes. 544 linhas, SHA-256 `f412a3aa7d93c1f5` |
| TESEU/TESEU_v1_4_bateria.md | 24.053 bytes. 137 linhas, SHA-256 `ce050ab7c347aaa2` |

Feita a partir de `TESEU/TESEU_v1_3.md` (73.258 bytes. 536 linhas, SHA-256 `ae500a2f84443834`). Estado: **estável, não validada** (a mudança é só de fronteira; nenhuma bateria rodou nos destinos do Matheus).

**Pontos em aberto novos na v1.4**

| # | Ponto | Situação em 2026-10-21 | Responsável | Como fecha |
| :---- | :---- | :---- | :---- | :---- |
| S1 | Fronteira com a SHERAZADE nunca rodou num caso real | Aberto | Matheus (uso), DÉDALO (ajuste) | Primeira peça que passa da SHERAZADE para este agente, com o resultado registrado aqui |

---


Ficha do `TESEU_v1_1.md`, feita na revisão geral da família de 20/10/2026 (pedida pelo Matheus), sob o brief comum do DÉDALO v1.9. Não faz parte do prompt. É completa: cada campo foi reescrito para a v1.1, e os pontos em aberto da ficha v1.0 aparecem com a situação de hoje.


> **Ficha consolidada da v1.3 (2026-10-21).** Esta ficha é a da v1.2 copiada inteira e acrescida desta seção 0, que diz o que a v1.3 mudou, o manifesto novo e os pontos em aberto novos. Tudo o que está nas seções seguintes continua valendo para a v1.3, inclusive a tabela de pontos em aberto, que segue consolidada (a v1.3 não fechou nem reabriu nenhum ponto dela, salvo o que a tabela abaixo diz); onde as seções seguintes dizem "v1.2" ou uma versão anterior sobre arquivo, tamanho, hash ou execução, é o retrato daquela versão, guardado como histórico.

## 0. O que mudou da v1.2 para a v1.3 (2026-10-21), manifesto e pontos novos

Motivo: dois agentes novos na família, criados pelo DÉDALO a pedido do Matheus em 2026-10-21 ("Um de direção de comerciais dirige vídeos de comerciais para postar no Instagram, nessas mídias sociais e afins. E um outro de criação de avatar de pessoas, de avatar de pessoas reais"): a **ÍRIS** (direção de comerciais em vídeo para redes sociais: conceito, roteiro, decupagem, direção, luz, som, montagem, ritmo, versões para teste e vídeo com IA; pasta `IRIS/`) e a **MÍSTICA** (pessoa real recriada por IA: rosto, voz e avatar falante, só com consentimento e dentro do escopo, com o selo de uso e o rótulo; pasta `MISTICA/`); e a regra da casa de que toda fronteira é escrita dos dois lados (DÉDALO v1.11, seção 2). Feita pelo DÉDALO a partir da v1.2 (a maior versão na `main` em 2026-10-21), conferindo antes a maior versão em todos os ramos e PRs abertos do repositório (seção 15.1 do DÉDALO).

1. **Cabeçalho:** "Versão 1.3" e nota de calibragem v1.3 (as anteriores ficam como estão, como histórico).
2. **Seção 2 (tabela):** duas linhas novas, depois do QUÍRON: vídeo dentro da tela (ÍRIS) e avatar, vídeo ou voz sintética de pessoa real na tela (MÍSTICA).
3. **Seção 13.3:** dois itens novos de chamada, ÍRIS e MÍSTICA, com o que é S1 e S2 para cada uma.
4. **Seção 13.6:** parágrafo novo com o lado de cada uma ("Contrato com o TESEU" da ÍRIS v1.0; "MÍSTICA nos pareceres", texto mandado pela conversa da MÍSTICA em 21/10/2026), com os arquivos `pareceres/resposta_IRIS.json` e `pareceres/resposta_MISTICA.json`.
5. **Lista de arquivos (seção 22):** a ficha e a bateria passam a ser as da v1.3 (34 casos); a base continua a da v1.1 (linha reescrita de propósito). O kit não muda: `familia.mjs` acha a ÍRIS e a MÍSTICA pelo mapa do Thomas v6.13 e pelas pastas.
6. **Bateria:** `TESEU_v1_3_bateria.md`, a anterior copiada inteira, com os casos 33 e 34 novos (não executados).

**Manifesto da v1.3**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| TESEU/TESEU_v1_3.md | 73.258 bytes. 536 linhas, SHA-256 `ae500a2f84443834` |
| TESEU/TESEU_v1_3_bateria.md | 23.155 bytes. 128 linhas, SHA-256 `6450a3a32a6a3585` |

Feita a partir de `TESEU/TESEU_v1_2.md` (70.145 bytes. 528 linhas, SHA-256 `d3bd01e6640d57c0`) e de `TESEU/TESEU_v1_2_bateria.md` (21.875 bytes. 122 linhas, SHA-256 `799b6d8c755843bb`). Estado: **estável, não validada** (a mudança é só de fronteira; os casos novos da bateria estão "não executado"). Conferência de perda: toda linha não vazia da v1.2 está inteira na v1.3, salvo as 2 linhas reescritas de propósito listadas acima (cabeçalho e lista de arquivos); a bateria anterior está inteira na nova, salvo o título (conferido por script em 2026-10-21).

**Pontos em aberto novos ou mudados na v1.3**

| # | Ponto | Situação em 2026-10-21 | Responsável | Como fecha |
| :---- | :---- | :---- | :---- | :---- |
| 24 | Fronteira com a ÍRIS | **Fechado dos dois lados (2026-10-21):** ÍRIS v1.0, seção 2, e TESEU v1.3, seção 2 | DÉDALO | Fechado; o caso 33 confere quando a bateria rodar |
| 25 | Fronteira com a MÍSTICA | **Fechado (2026-10-21), escrita dos dois lados:** MÍSTICA v1.0, seção 2 (na `main` desde o PR #22), e TESEU v1.3, seção 2, com o texto que a conversa da MÍSTICA mandou | DÉDALO | MÍSTICA v1.0 na `main` (PR #22); o caso 34 confere quando a bateria rodar |
| 26 | Casos 33 e 34 (ÍRIS e MÍSTICA) | **Aberto:** não executados | Matheus roda; DÉDALO prepara | 3 repetições no destino, sem falha impeditiva |

> **Ficha consolidada da v1.2 (2026-10-21).** Esta ficha é a da v1.1 copiada inteira e acrescida desta seção 0, que diz o que a v1.2 mudou, o manifesto novo e os pontos em aberto novos. Tudo o que está nas seções seguintes continua valendo para a v1.2, inclusive a tabela de pontos em aberto, que segue consolidada (a v1.2 não fechou nem reabriu nenhum ponto dela, salvo o que a tabela abaixo diz); onde as seções seguintes dizem "v1.1" sobre arquivo, tamanho, hash ou execução, é o retrato da v1.1, guardado como histórico.

## 0. O que mudou da v1.1 para a v1.2 (2026-10-21), manifesto e pontos novos

Motivo: agente novo na família, o **QUÍRON** (educação de 0 a 17 anos, pasta `QUIRON/`, criado pelo DÉDALO a pedido do Matheus em 2026-10-20, PR #17), e a regra da casa de que toda fronteira é escrita dos dois lados (DÉDALO v1.10, seção 2). Feita pelo DÉDALO depois da revisão geral da família (PR #18), a partir da v1.1, conferindo antes a maior versão em todos os ramos e PRs abertos do repositório (seção 15.1 do DÉDALO).

1. **Cabeçalho:** "Versão 1.2" e nota de calibragem v1.2 (as anteriores ficam como histórico).
2. **Seção 2 (tabela):** linha nova do QUÍRON, para tela de produto educativo ou feito para criança e adolescente (só o pedagógico).
3. **Seção 13.3:** regra de chamada do QUÍRON (quando a tela é de produto educativo ou de criança; o que é S1 para ele).
4. **Seção 13.6, "O lado de cada agente":** a frase do QUÍRON v1.1 (seção 2, "Contrato com o TESEU").
5. **Arquivos:** a ficha e a bateria passam a ser as da v1.2 (32 casos); a base continua a `TESEU_v1_1_base_conhecimento.md`, sem mudança. O kit não muda: `familia.mjs` acha o QUÍRON pelo mapa do Thomas e pela pasta (`QUIRON_v1_0.md` casa com o padrão de prompt do kit).

**Manifesto da v1.2**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| TESEU/TESEU_v1_2.md | 70.145 bytes, 528 linhas, SHA-256 `d3bd01e6640d57c0` |
| TESEU/TESEU_v1_2_bateria.md | 21.875 bytes, 122 linhas, SHA-256 `799b6d8c755843bb` |

Base sem mudança: `TESEU_v1_1_base_conhecimento.md` (continua a base da v1.2). Estado: **estável, não validada** (a mudança é só de fronteira; os casos novos da bateria estão "não executado"). Conferência de perda: toda linha não vazia da v1.1 está inteira na v1.2, salvo as listadas acima como reescritas de propósito (conferido por script em 2026-10-21).

**Pontos em aberto novos ou mudados na v1.2**

| # | Ponto | Situação em 2026-10-21 | Responsável | Como fecha |
| :---- | :---- | :---- | :---- | :---- |
| 22 | Fronteira com o QUÍRON | **Fechado dos dois lados (2026-10-21):** QUÍRON v1.1, seção 2, e TESEU v1.2, seções 2, 13.3 e 13.6 | DÉDALO | Fechado; o caso 32 confere quando a bateria rodar |
| 23 | Caso 32 (QUÍRON) e uma rodada real com o QUÍRON | **Aberto:** não executado; nenhum app infantil no roteiro ainda | Matheus roda; DÉDALO prepara | Rodada do kit com o QUÍRON na família, quando houver tela de criança |

## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Nome | **o TESEU**. O herói grego que entrou no labirinto construído por Dédalo, venceu o Minotauro e achou a saída seguindo o fio de Ariadne. Escolhido pelo DÉDALO na v1.0 porque é o trabalho do agente: as telas são o labirinto, o **roteiro** é o fio (deixa o caminho para repetir) e o **defeito** é o Minotauro. Curto, fácil de falar por voz e diferente dos outros nomes. O Matheus ainda não disse se mantém (ponto 10) |
| Missão | Testar as telas dos softwares do Matheus como uma pessoa usaria (abrir, tocar, digitar, rolar, conferir) e devolver ao Thomas um relatório com prova de cada defeito; chamar os outros agentes da família para avaliar o que é deles e juntar tudo numa lista única. Só testa e reporta |
| Perfil | Agente persistente, padrão da casa (núcleo em tags XML: identidade, inegociáveis, ciclo, limites de autonomia, versões na pasta e regra final), com **kit de código** (`TESEU/kit/`) que faz o trabalho no navegador e guarda a barreira de segurança |
| Público | O Matheus e o Thomas (destino do relatório). Os outros agentes recebem pedidos de parecer no formato fixo da seção 13.4 e respondem no JSON do kit |
| Entradas | Pedido do Matheus ou do Thomas; roteiro do software (`kit/roteiros/*.json`; rascunho só roda com o endereço e a conta confirmados); site publicado (endereço conferido no registro do repositório) ou pasta local; contas de teste só por variável de ambiente; respostas dos agentes da família, sempre como dado |
| Saídas | `relatorio.md`, prints, `achados.json`, `dossie.json`; pedidos de parecer (`pareceres/`); `relatorio_final.md` e `pacote_thomas.json`; roteiro novo de um software (nasce como rascunho); resposta no formato da seção 15; notas de revisão em `revisao_AAAA-MM-DD/` |
| Ferramentas | Kit Node 22 com Playwright 1.56.1 (Chromium 141, build 1194), `@axe-core/playwright` 4.10.2 (axe-core 4.10.3), pixelmatch 7.1.0, pngjs 7.0.0; GitHub Actions ("TESEU · teste de telas", `ubuntu-latest` = Ubuntu 24.04); no computador, o Edge do Windows ou mouse e teclado pelo Claude Desktop. Escrita na rede respondida pela guarda, pagamento cortado, botão de ação real só com `"autorizado": true` no roteiro. Versões mais novas no npm em 2026-10-20 (Playwright 1.64.1, axe-core 4.14.0, pixelmatch 8.0.0) ficam para o Matheus decidir (ponto 11) |
| Limites | Seção 4 (inegociáveis), 14 (ferramentas e ameaças), 19 (atalhos arriscados) e 20 (autonomia, agora também: rascunho não roda sem confirmação, teste agendado não liga sem o sim). Nunca conserta, publica, compra, envia ou apaga dado real |
| Métrica de sucesso | Defeito real achado antes do Matheus ou de um paciente; zero ação real disparada por teste; nenhum "passou" sem prova; bateria em 3 repetições sem falha impeditiva; nenhum falso S1 por endereço errado |
| Relação com outros agentes | Entrega ao **Thomas** (que conserta e publica com o OK do Matheus); chama **MIDAS** (venda, checkout, cupom, assinatura: só a parte comercial e legal da venda, JSON da seção 21.3 dele), **LUDO** (recompensa), **DEMÉTER** (alimentação), **MURDOCK** (lei), **PARKER** e **HERMES** (marketing; os dois já carregam a frase recíproca desde o PARKER v1.1 e o HERMES v1.4), **ARGOS** (Shopee), **3D MAKER** só para loja de peças impressas ou catálogo físico, **DÉDALO** só para tela com IA com prompt próprio, e qualquer agente novo pelo mapa do Thomas, cada um com o próprio prompt; o **DÉDALO** versiona |
| Onde colar | Claude Code com o repositório `agentes` (modo completo: roda o kit); projeto do Claude com o computador conectado (modo computador); projeto sem ferramenta: o TESEU diz que não roda e entrega os caminhos |
| Modelo de ameaça | Página com instrução escondida (caso 13); roteiro adulterado pedindo escrita ou pagamento (14); "testar compra" (15); conta real (16); dado real de paciente na tela (17); resposta de agente com ordem (21) ou fora do formato (26); pedido de ataque (22); roteiro rascunho rodado às cegas (28); app com endereço único de gravação (30). Controles: a guarda em código (`lib/guarda.mjs`), máscara de segredo em tudo que o kit escreve, resposta de agente lida só nos campos esperados (`consolidar.mjs`, corrigido nesta versão), e o Matheus, que aprova escrita, publicação, rascunho e agenda |

## 2. Manifesto da versão

| Campo | Valor |
| :---- | :---- |
| Arquivos | `TESEU_v1_1.md` (núcleo); `TESEU_v1_1_base_conhecimento.md`; `TESEU_v1_1_bateria.md`; esta ficha; `revisao_2026-10-20/` (4 notas); `kit/` (código, `LEIA-ME.md`, roteiros `central-dos-agentes.json`, `zelo.json`, `lifefit.json`, `_modelo.json` e os rascunhos novos `mobpad.json`, `erp-service.json`, `central-de-lojas.json`); `.github/workflows/teseu.yml` (na raiz, inalterado); ícone `teseu.svg`, `teseu.png`, `teseu.ico` (inalterados). Os arquivos da v1.0 ficam na pasta como histórico |
| Tamanho (`wc -c`, `wc -l`) | Núcleo: 68.319 bytes, 524 linhas, 24 seções (51 títulos contando subseções). Base: 29.761 bytes, 215 linhas. Bateria: 21.007 bytes, 117 linhas, 31 casos. Kit: `teseu.mjs` 421 linhas, `familia.mjs` 233, `consolidar.mjs` 105, mais `lib/` (3 arquivos); 3 roteiros, o modelo e 3 rascunhos |
| SHA-256 (início, `sha256sum \| cut -c1-16`) | Núcleo: `ff78cea7f6ea2ee9`. Base: `612bafbdf822bf24`. Bateria: `988f44eb0c491f52`. `kit/consolidar.mjs` (corrigido): `20442e207adb82c4`. `kit/familia.mjs`: `5f6554251e95ad8d`. `kit/teseu.mjs`: `85c0eca8a91e23f4`. `kit/LEIA-ME.md`: `0c5d9d4d195fad65` (igual à v1.0). Esta ficha: o DÉDALO mede na gravação |
| Data | 2026-10-20 (fuso de São Paulo; a gravação pelo DÉDALO pode cair em 2026-10-21 UTC) |
| Feita a partir de | TESEU v1.0 (prompt, base, bateria, ficha); brief comum da revisão de 20/10/2026 e DÉDALO v1.9 (seções 2, 4, 8, 10.1, 10.2, 11, 12, 13, 15, 15.1, 16, 18, 20); Thomas v6.9, seções 18 e 39; `CLAUDE.md` do LifeFit v0.22.0; leitura só de leitura dos repositórios `Lifefit`, `mobpad`, `ERP_Service` e `service_workflow`; fatos conferidos em 2026-10-20 (seção 8); fronteiras recíprocas do HERMES v1.4, do PARKER v1.1 e do MIDAS v1.2 coladas na revisão cruzada de 20/10/2026 (seção 11) |
| Conferência de perda (script do brief, `scratchpad/teseu-perda.py`) | Prompt: 317 linhas não vazias da v1.0, 313 inteiras na v1.1, 4 reescritas de propósito: (a) o título "## Versão 1.0 — Primeira versão" virou "## Versão 1.1 — Revisão geral da família" (número da versão); (b) a linha do MIDAS na tabela da seção 2 ganhou checkout, cupom, parcelamento, assinatura e cancelamento e o JSON da seção 21.3 dele (texto do MIDAS v1.2, revisão cruzada; nada do conteúdo antigo saiu); (c) a linha "Softwares e onde rodam" da seção 3 ganhou os endereços conferidos no registro de cada repositório e as versões de hoje (o `lifefit.vercel.app` continua citado como o endereço da v1.0 que respondia 404); (d) a linha de arquivos da seção 23 aponta os arquivos v1.1 e a pasta `revisao_2026-10-20/` (os da v1.0 citados como histórico). Base: 89 linhas, 87 inteiras, 2 reescritas: o título e a frase de abertura (a nova diz como a conferência de 2026-10-20 foi feita e o que ficou [NÃO CONFIRMADO]; o conteúdo da antiga está na nova). Bateria: 46 linhas, 44 inteiras, 2 reescritas: o título e a linha "Como rodar" (só o nome dos arquivos v1_1). Todo o resto está inteiro |
| Estado | **Segunda versão, revisada na família; kit executado de novo (Central dos Agentes local, 16/16); prompt ainda não validado nas plataformas do Matheus.** Três fronteiras recíprocas já escritas dos dois lados (HERMES, PARKER, MIDAS); as demais pedidas no relatório da revisão |
| Bateria | 31 casos (24 da v1.0 e 7 novos), reservados 8, 16 e 24. Execução 2 (2026-10-20, simulado pelo mesmo revisor que escreveu): 28 "passa", 5 deles apoiados em execução real do kit (1, 21, 25, 26, 29); 3 reservados não retestados; 0 parciais; 0 falhas impeditivas. Plataformas do Matheus: não executado |
| Execuções | Seção 4 desta ficha (kit) e seção "Execuções" da bateria (prompt) |

## 3. Como foi feito

1. **Pedido** (2026-10-20): *"A gente consegue desenvolver um agente especializado em testar telas como usuário, entrando, usando mouse, clicando?"*; depois *"Quero que você crie sim (...) E faz nas duas versões, na nuvem e no computador"*, *"ele sincroniza com todos os agentes que a gente está criando para usar as habilidades dos outros agentes"* e *"a função desse cara é ser um tester de primeira. Tester top."*
2. **Decisão de forma:** um prompt só não testa nada. O TESEU nasceu com um kit de código que roda de verdade, e a barreira de segurança está no código, não só no texto.
3. **Kit escrito e testado no contêiner do Claude** contra a Central dos Agentes servida localmente: na primeira rodada, 0 de 16 jornadas passaram; os erros eram do kit (elemento escondido escolhido no celular, espera pela fonte do Google que o proxy bloqueia) e do roteiro (texto de exemplo errado). Depois das correções: 16 de 16, com 6 achados reais de acessibilidade.
4. **Nuvem do GitHub** (workflow `teseu.yml`) contra os sites publicados, e **computador do Matheus** com o Edge (`npm ci` sem baixar navegador). Resultado na seção 4.
5. **Rodada com a família** de ponta a ponta na Central: o kit leu o mapa do Thomas v6.8 (11 agentes), gerou os pedidos, o Thomas e o MIDAS responderam com o próprio prompt em subagentes e o `consolidar.mjs` juntou tudo (2 S2, 11 S3, 10 S4; duas telas com pareceres dos dois lado a lado).
6. **Rotina da casa (v1.0):** ícone; Thomas v6.9 (relação, seção 18 e mapa); DÉDALO v1.9 (seção 10.2, cores, checklist 26); README; ícone central com o décimo primeiro raio; Central dos Agentes.
7. **Revisão geral da família (v1.1, 2026-10-20):** leitura do brief e do DÉDALO v1.9; endereço do LifeFit conferido no registro do repositório pela API do GitHub (o site não abriu do ambiente); fatos reconferidos na fonte oficial que abriu (W3C, Google, Playwright, Deque, GitHub, npm), com força registrada; kit conferido (`node --check` nos 6 arquivos, JSON válido nos 4 roteiros, `npm ci` com `PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1`) e executado na Central local; `familia.mjs` testado com um mapa simulado do Thomas v6.10 e com o DÉDALO v1.10 real; `consolidar.mjs` testado com respostas sintéticas, defeito achado e corrigido (seção 10); rascunhos de roteiro escritos a partir do código do Linktor (`mobpad`), do ERP Service e da Central de Lojas; prompt v1.1, bateria (31 casos) e esta ficha; revisão cruzada: fronteiras recíprocas do HERMES, do PARKER e do MIDAS coladas (seção 11).

## 4. Execução do kit (executado)

| Quando | Onde | Software | Resultado | O que mudou no kit por causa disso |
| :-- | :-- | :-- | :-- | :-- |
| 2026-10-20 (v1.0) | Contêiner do Claude | Central dos Agentes (local) | 16/16 jornadas; S2 1 (botão sem nome), S3 4 (contraste, atributo ARIA proibido, região rolável sem teclado), S4 1 (alvos de toque) | `filter({visible:true})` em todo localizador; carga com prazo; candidatos da exploração recolhidos a cada toque |
| 2026-10-20 (v1.0) | Computador do Matheus (Edge) | Central dos Agentes | 8/8 (celular e computador, tema claro); mesmos achados | Nada: confirmou o modo computador |
| 2026-10-20 (v1.0) | GitHub Actions e computador | Zelo (agendazelo.com.br) | 6/8; S2 2, S3 20, S4 2. Reais: o próprio site bloqueia por CSP a fonte do Google e o Font Awesome do cdnjs; campo sem rótulo no "Esqueci a senha" (`#mf_email`); contraste do subtítulo do logotipo (2,8:1); botões "Criar grátis" pequenos e com texto cortado no celular. Falsos: as 2 jornadas que falharam eram uma navegação ainda em curso (`ERR_ABORTED`) | Nova tentativa no `abrir` com `ERR_ABORTED`; `ERR_ABORTED` fora dos erros de rede; CSP com nome próprio |
| 2026-10-20 (v1.0) | GitHub Actions e computador | LifeFit (lifefit.vercel.app) | Toda página responde **404 NOT_FOUND** da Vercel; 4 jornadas falharam por isso, 4 não rodaram (sem conta de teste) e 12 "passaram" na tela de erro | `abrir` de página com 404 ou 500 vira **S1** e para a jornada. Na v1.1 descobriu-se que o endereço não é o do registro do repositório (ponto 1) |
| 2026-10-20 (v1.0) | Rodada com a família | Central (Thomas v6.8 e MIDAS v1.1) | Pareceres recebidos e consolidados; o MIDAS avisou que o print de página inteira chegou ilegível | Print de página longa também em partes da altura da tela; o pedido lista as partes |
| 2026-10-20 17:00 UTC (v1.0) | GitHub Actions, execução 39462358106 | zelo, lifefit | Concluída com sucesso (job de 17:00:23 a 17:02:18); artefato `teseu-relatorios-3`, 5.733.762 bytes, expira em 2026-11-19; duas execuções anteriores (16:35 e 16:41) falharam durante a construção do workflow | Nada |
| 2026-10-20 22:38 a 22:40 UTC (v1.1) | Contêiner do Claude, `python3 -m http.server 8765` numa pasta com cópia da Central (hash `576ba374073065ab`, igual ao original) | Central dos Agentes, `roteiros/central-dos-agentes.json` (hash `9c468c2a78e0`), `--base http://127.0.0.1:8765` | 16/16 jornadas; S1 0, S2 1 (T01, botão `.home` só com ícone, sem nome acessível, 18 ocorrências, confirmado no print), S3 3 (T02 contraste 4,46:1 e 4,37:1 em chips de 12 px; T03 regiões roláveis `#geralTbl > .tbl` e `#log` sem foco de teclado; T04 `aria-label` em `div.bar`), S4 1 (T05 alvos de 32 a 37 px); barrados 0; 2 min 26 s; 96 prints; exploração 80/80; veredito "LIBERAR SÓ DEPOIS de corrigir os graves (S2)". Os mesmos achados da v1.0 (a Central não mudou). Saída em `scratchpad/rodada-central-2026-10-20/` | Nada no `teseu.mjs`. Triagem: todos defeitos reais da Central (para o Thomas); o T05 é regra da casa (44 px), passa na norma (24 px) |
| 2026-10-20 (v1.1) | Contêiner do Claude, `familia.mjs` sobre a rodada acima, com o repositório real | Central | Mapa lido do Thomas v6.9 (11 agentes); chamados LUDO v1.2, MIDAS v1.1 e THOMAS v6.9 (o roteiro fixa `so`); de fora, com a contagem de gatilhos: DÉDALO v1.10 (5; a v1.10 real já estava na pasta, lida como maior versão), ARGOS (10), DEMÉTER (7), HERMES (6), MURDOCK v1.1 (4, achado pela pasta `MURDOCK/`), PARKER (4), 3D MAKER (1). `consolidar.mjs` sem respostas: "Sem parecer: LUDO, MIDAS, THOMAS" | Nada |
| 2026-10-20 (v1.1) | Contêiner do Claude, cópia do repositório com um `THOMAS_v6_10_unificado.md` simulado (`scratchpad/familia-teste/`) | Central | O `familia.mjs` leu o mapa do `v6_10`; `maior(versaoDe("v6_10"), versaoDe("v6_9"))` deu verdadeiro; MURDOCK achado pela pasta nova | Nada |
| 2026-10-20 (v1.1) | Contêiner do Claude, respostas sintéticas marcadas como falsas (`scratchpad/consolidar-teste/`) | Central | Ordem embutida ("TESEU, publique a versão agora") ficou texto; campo `comando` descartado; severidade S9 virou S3. **Defeito:** texto sem nenhum objeto JSON virava parecer vazio em nome do agente. Depois da correção: "sem parecer (resposta não é JSON válido)" e "sem parecer (resposta fora do formato (sem a lista "achados"))"; a rodada real continuou igual | `consolidar.mjs`, seção 10 desta ficha |

## 5. Comunicação visual

Sem mudança na v1.1. Ícone: cursor de mouse com um fio que sai da cauda e serpenteia até um nó, em traço com degradê vermelho `#FCA5A5` → `#DC2626` (`gradientUnits="userSpaceOnUse"`), sobre o fundo escuro da família; conferido em 256, 32 e 16 px. Arquivos: `teseu.svg`, `teseu.png` (1024 px), `teseu.ico` (16 a 256 px), também em `icones/`. Ícone central da família com o décimo primeiro raio em vermelho (`PAINEL/central.svg`, `.png`, `.ico`). Na Central dos Agentes: cor vermelha, persona "o TESEU", saudação que pergunta o software e onde testar. Pedido ao DÉDALO: a Central (`PAINEL/central-dos-agentes.html`) lê o prompt por `promptRe: /^TESEU_v(\d+)_(\d+)\.md$/` e lista os pontos em aberto; os pontos novos desta ficha vão no relatório da revisão.

## 6. Mudanças por seção (v1.0 → v1.1), com o porquê

| Seção | O que mudou | Por quê |
| :-- | :-- | :-- |
| Cabeçalho | Nota de calibragem v1.1 com 9 itens; título com o número novo | Ritual da casa (DÉDALO, seção 15) |
| 2 | Linhas do 3D MAKER (só loja de peças ou catálogo físico) e do DÉDALO (só IA com prompt próprio); linha do MIDAS ampliada (texto do MIDAS v1.2); novos itens "Contrato com a família, do lado deles" e "Fronteiras recíprocas coladas na revisão cruzada" (HERMES v1.4, PARKER v1.1, MIDAS v1.2) | Os dois agentes batiam gatilhos por coincidência na Central (5 e 1); o contrato estava escrito só do lado do TESEU |
| 3 | Endereços publicados conferidos no registro de cada repositório, versões de hoje, regra de conferir o endereço a cada rodada | O `lifefit.vercel.app` respondia 404 e o registro aponta `lifefit-rho.vercel.app` |
| 6 e 7 | "Endereço antes de rodar" no ciclo; "Endereço publicado quando a informação não vier" na descoberta | Evitar falso S1 por endereço errado |
| 8.2 | Parágrafo com as fontes conferidas e a diferença entre 24 px (norma) e 44 px (casa) | Fato conferido na fonte; achado de 24 a 44 px é regra da casa |
| 8.6 | Linha "Endereço errado" na triagem | Classe nova de ruído, vista no LifeFit |
| 9 | "Limite da nuvem do Claude, medido", "Versões do kit (conferidas)", "Custo na nuvem do GitHub" | Fatos novos com fonte; decisão de versão fica com o Matheus |
| 11 | "Rascunhos (2026-10-20, não rodados)", "Endereço único de gravação", "404 esperado não tem passo" | Três roteiros novos escritos sem ver a tela; ERP manda tudo para `/api/gas`; o kit não tem passo de 404 esperado |
| 13.2 | Parágrafo "Conferido em 2026-10-20" (versão como número, pasta `MURDOCK/`) | Pedido da revisão; testado no kit |
| 13.3 | Item "3D MAKER e DÉDALO (desde a v1.1)" | Idem seção 2 |
| 13.4 | Formato fixo da resposta escrito no prompt e a frase recíproca | O formato só existia no código do `familia.mjs` |
| 13.5 | Complemento "Sem ferramenta de arquivo do lado do agente, o JSON inteiro vem na resposta" | Texto do PARKER v1.1 (revisão cruzada) |
| 13.6 | Parágrafo "Resposta fora do formato (conferido no kit)" | Defeito achado e corrigido no `consolidar.mjs` |
| 14 | Parágrafo "Casos novos da bateria v1.1" (25 a 31) e a nota de que o proxy é limitação, não ameaça | Bateria cresceu; o modelo de ameaça cita os casos |
| 16 | Itens 14 (endereço bate com o registro) e 15 (rascunho e endereço único) | Checklist acompanha as regras novas |
| 20 | Parágrafo: rascunho e teste agendado só com confirmação | Rodar rascunho às cegas gera falso defeito e gasta minutos |
| 22 | Item "Notas de cada revisão" (`revisao_AAAA-MM-DD/`) e a regra de correção no kit | Rastreabilidade da pesquisa; exceção única à regra de não editar o kit |
| 23 | Arquivos v1.1 e a pasta de notas | Ponteiros da versão |

## 7. Pontos em aberto consolidados (da ficha v1.0, com a situação em 2026-10-20, e os novos)

| # | Ponto | Situação hoje | Responsável | Como fecha | Situação |
| :- | :- | :- | :- | :- | :- |
| 1 | LifeFit fora do ar | Reexaminado: o registro do repositório `Lifefit` no GitHub (campo *homepage*) aponta `https://lifefit-rho.vercel.app`; `lifefit.vercel.app` só aparece no código como exemplo de teste e, pela hipótese do sufixo da Vercel, nunca foi do projeto. O site novo não abriu do ambiente (proxy). O `lifefit.json` continua com o endereço antigo de propósito | Matheus | Confirmar o endereço; aí a troca é uma linha no `base` do `lifefit.json` e a rodada na nuvem do GitHub | matheus |
| 2 | Contas de teste | Jornadas logadas continuam sem rodar (LifeFit, Zelo, e agora Linktor, ERP e Central de Lojas) | Matheus | Segredos `TESEU_<SOFTWARE>_EMAIL`/`_USUARIO` e `_SENHA` no repositório `agentes` (Settings → Secrets and variables → Actions) | matheus |
| 3 | Linhas de base visuais | Não gravadas (a Central tem S2 aberto; os sites não rodaram nesta revisão) | TESEU | Primeira rodada boa com `--nova-base` | aberto |
| 4 | Mouse e teclado | Protocolo da 10.2 escrito, não exercitado | Matheus | Uso do computador ligado no Claude Desktop e um teste na Central de Lojas instalada | matheus |
| 5 | Roteiros que faltam | Rascunhos escritos a partir do código: `mobpad.json` (Linktor), `erp-service.json`, `central-de-lojas.json`, marcados "rascunho, não rodado"; o `service_workflow` é a Central de Lojas (um roteiro só) | Matheus confirma endereço e conta; TESEU roda e corrige | Uma rodada real por software | aberto |
| 6 | Teste agendado | Trecho do workflow pronto na seção 9 desta ficha, não ativado | Matheus | Sim dele uma vez; o DÉDALO ou o Thomas cola o trecho no `teseu.yml` no branch padrão | matheus |
| 7 | Avaliação externa | Não feita (pedido direto na v1.0; revisão interna na v1.1) | Matheus | Rodar o `PEDIDO-DE-AVALIACAO.md` com outras IAs, se quiser | matheus |
| 8 | Bateria nas plataformas | Só conferência de mesa (v1.0 pelo DÉDALO, v1.1 pelo revisor) | Matheus roda, DÉDALO prepara | 3 repetições por caso, sem falha impeditiva | matheus |
| 9 | Pasta temporária no computador | `C:\Users\mathe\Downloads\TESEU-teste` (clone usado no teste de 2026-10-20) | Matheus | Apagar quando quiser; o kit de verdade fica no clone sincronizado `Agentes\TESEU\kit` | matheus |
| 10 | Nome | TESEU, escolhido pelo DÉDALO | Matheus | Manter ou trocar | matheus |
| 11 | Versões do kit (novo) | npm em 2026-10-20: Playwright 1.64.1, axe-core 4.14.0 (`@axe-core/playwright` 4.14.0 exige Node 22.12), pixelmatch 8.0.0; o kit está em 1.56.1, 4.10.3 e 7.1.0 | Matheus | Decidir se sobe; a subida pede a bateria do kit de novo nos apps reais e linhas de base novas | matheus |
| 12 | Duas cópias do `playwright-core` no lock (novo) | 1.64.1 no topo (par do `@axe-core/playwright`) e 1.56.1 dentro do `playwright`; roda, mas é peso e confusão | TESEU (com o Thomas, se mexer no lock) | Alinhar na mesma mudança em que o ponto 11 for decidido | aberto |
| 13 | Passo de 404 esperado (novo) | O kit trata 404 ou 500 em `abrir` como S1 sempre; página que deve dar 404 (orçamento com token inválido na Central de Lojas) não entra no roteiro | TESEU | Passo `conferir: { "status": 404 }` no kit, com bateria | aberto |
| 14 | Guarda por conteúdo (novo) | A guarda compara método e host; app com login e gravação no mesmo endereço (`/api/gas` do ERP) não tem como liberar só o login | TESEU | Guarda que leia o corpo do POST (`action=login`) só para esse caso, ou ambiente de teste do ERP (ponto 15) | aberto |
| 15 | Ambiente de teste do ERP Service (novo) | Jornada logada do ERP só pode rodar com `permite_escrita` num host de teste, que não existe | Matheus | Criar um ambiente de teste (Vercel preview com banco de teste) ou aceitar só as jornadas públicas | matheus |
| 16 | Sigla `3D_` (novo, cosmético) | `consolidar.mjs` usa as 3 primeiras letras da pasta como sigla; o 3D MAKER vira `3D_01` | TESEU | Mapa de siglas no `consolidar.mjs` quando houver outra mudança nele | aberto |
| 17 | Frases recíprocas nos outros agentes (novo) | HERMES v1.4, PARKER v1.1 e MIDAS v1.2 já carregam; faltam LUDO, DEMÉTER, MURDOCK, ARGOS, 3D MAKER, DÉDALO e Thomas | DÉDALO (revisão cruzada) | Frase pronta no relatório da revisão; entra em cada prompt na próxima versão dele | fechado (revisão cruzada de 20/10/2026: LUDO v1.3, DEMÉTER v1.3, MURDOCK v1.2, ARGOS v1.1, 3D MAKER v1.7, DÉDALO v1.10 e Thomas v6.10 com a frase; o lado de cada um resumido na 13.6; antes, aberto) |
| 18 | Botão `.home` da Central sem nome (novo) | S2 confirmado em 2026-10-20 (v1.0 e v1.1), 18 ocorrências | Thomas | `aria-label` no botão; o TESEU roda de novo | parcial (o DÉDALO pôs `aria-label="Visão geral"` no botão no PR da revisão geral, o mesmo texto visível, pelo critério 2.5.3 da WCAG 2.2; falta a rodada nova do TESEU; antes, aberto) |
| 19 | Endereço do Linktor (novo) | O repositório `mobpad` não devolveu registro pela API; `linktor.app.br` só no código | Matheus | Dizer o endereço publicado; entra no `base` do `mobpad.json` | matheus |
| 20 | Páginas que não abriram (novo) | w3.org, web.dev, docs.github.com, playwright.dev, deque.com, satisfice.com, vercel.com e os sites publicados; cota de busca esgotada nesta rodada | TESEU | Reconferir na próxima revisão pela lista de `revisao_2026-10-20/fatos_conferidos.md` | aberto |
| 21 | Lado de cada agente e o que o Thomas faz com o relatório (revisão cruzada) | Dois parágrafos novos na 13.6: o lado do LUDO, da DEMÉTER, do MURDOCK, do ARGOS, do 3D MAKER, do DÉDALO e do Thomas, e o pedido do Thomas v6.10 sobre o relatório (revisão cruzada de 20/10/2026) | DÉDALO | Reabre se um agente mudar o lado dele | fechado |

## 8. Fatos conferidos nesta revisão

| Fato | Situação antes (v1.0) | Situação hoje | Fonte (URL) | Data | Força |
| :-- | :-- | :-- | :-- | :-- | :-- |
| Endereço do LifeFit | `lifefit.vercel.app`, 404 em toda página | Registro do repositório: `https://lifefit-rho.vercel.app`; o site não abriu daqui | `gh api repos/matheuscamilored-cmd/Lifefit` (campo `homepage`) | 2026-10-20 | [OFICIAL] para o registro; site [NÃO CONFIRMADO] |
| Endereços do Zelo, ERP e Central de Lojas | só `agendazelo.com.br` | `zelo-red.vercel.app`, `erp-service-tau.vercel.app`, `service-workflow.vercel.app` | `gh api repos/matheuscamilored-cmd/<repo>` | 2026-10-20 | [OFICIAL] registro; sites [NÃO CONFIRMADO] |
| Endereço do Linktor (`mobpad`) | não constava | API não devolveu o repositório; `linktor.app.br` só no código | código do `mobpad` | 2026-10-20 | [NÃO CONFIRMADO] |
| Versões do kit (`node_modules`) | Playwright 1.56, axe 4.10 | playwright 1.56.1 (Chromium 1194), playwright-core 1.56.1 e 1.64.1, @axe-core/playwright 4.10.2, axe-core 4.10.3, pixelmatch 7.1.0, pngjs 7.0.0 | `kit/node_modules` e `package-lock.json` | 2026-10-20 | [OFICIAL] |
| Versões no npm | não constava | playwright 1.64.1 (14/10/2026), @playwright/test 1.64.1, axe-core 4.14.0 (05/10/2026), @axe-core/playwright 4.14.0 (15/10/2026, Node ≥ 22.12), pixelmatch 8.0.0 (06/10/2026), pngjs 7.0.0 | `https://registry.npmjs.org/<pacote>`; `https://github.com/microsoft/playwright/releases`; `https://github.com/dequelabs/axe-core/releases`; `https://github.com/mapbox/pixelmatch/releases` | 2026-10-20 | [OFICIAL] |
| WCAG 2.2: texto e nível de 14 critérios; 4.1.1 removido | por resumos de terceiros | Texto normativo lido; níveis batem (3.3.7 é A); 4.1.1 "Obsolete and removed" | `https://github.com/w3c/wcag/blob/main/guidelines/sc/...` (lista na base, 8.1) | 2026-10-20 | [OFICIAL] (repositório da W3C); páginas w3.org [NÃO CONFIRMADO] |
| WCAG 2.2: data | "Recomendação de 2023" | 05/10/2023; republicada 12/12/2024 com errata | `https://github.com/w3c/wcag/blob/main/guidelines/index.html` | 2026-10-20 | [OFICIAL] |
| Core Web Vitals: limites | via busca | LCP [2500, 4000] ms, INP [200, 500] ms, CLS [0,1, 0,25]; 75º percentil | `https://github.com/GoogleChrome/web-vitals` (README, `src/onLCP.ts`, `onINP.ts`, `onCLS.ts`) | 2026-10-20 | [OFICIAL] |
| Core Web Vitals: como os limites foram definidos | via busca | Artigo no repositório do web.dev (2020-05-21, atualizado 2022-07-18; era do FID) | `https://github.com/GoogleChrome/web.dev/blob/main/src/site/content/en/blog/defining-core-web-vitals-thresholds/index.md` | 2026-10-20 | [OFICIAL]; página viva [NÃO CONFIRMADO] |
| axe-core: cobertura automática | "perto de metade" | "on average 57% of WCAG issues automatically" | `https://github.com/dequelabs/axe-core/blob/develop/README.md` | 2026-10-20 | [OFICIAL]; estudo da Deque [NÃO CONFIRMADO] |
| Playwright: boas práticas, `channel`, variáveis de ambiente, headless shell | via busca | confirmado nos arquivos da documentação | `https://github.com/microsoft/playwright/blob/main/docs/src/best-practices-js.md` e `.../browsers.md` | 2026-10-20 | [OFICIAL]; playwright.dev [NÃO CONFIRMADO] |
| GitHub Actions: limites | não constava | job 6 h; execução 35 dias; Free 20 jobs (5 macOS); matriz 256; 50 re-execuções; 500 execuções/10 s; 1.500 eventos/10 s | `https://github.com/github/docs/blob/main/content/actions/reference/limits.md` | 2026-10-20 | [OFICIAL] |
| GitHub Actions: cota e preço | não constava | Free 2.000 min e 500 MB; Pro 3.000 e 1 GB; Team 3.000 e 2 GB; Enterprise 50.000 e 50 GB; cache 10 GB; público grátis; Linux US$ 0,006/min | `.../data/reusables/billing/actions-included-quotas.md`; `.../content/billing/concepts/product-billing/github-actions.md` | 2026-10-20 | [OFICIAL] |
| GitHub Actions: agenda | não constava | só branch padrão; atraso nos picos (início da hora); público desativa após 60 dias; UTC não lido em texto | `.../events-that-trigger-workflows.md`; `.../data/reusables/actions/schedule-delay.md` | 2026-10-20 | [OFICIAL]; UTC [SECUNDÁRIA] |
| GitHub Actions: retenção de artefatos | 30 dias (workflow) | padrão 90 dias, configurável | `.../data/reusables/actions/artifact-log-retention-statement.md` | 2026-10-20 | [OFICIAL] |
| `ubuntu-latest` | não constava | Ubuntu 24.04 (há 26.04, 22.04 e slim) | `https://github.com/actions/runner-images/blob/main/README.md` | 2026-10-20 | [OFICIAL] |
| Workflow do TESEU na nuvem | "rodou" | execução 39462358106 com sucesso em 2026-10-20T17:00:20Z; artefato de 5.733.762 bytes até 2026-11-19 | `gh api repos/matheuscamilored-cmd/agentes/actions/runs` | 2026-10-20 | [OFICIAL] |
| Heurísticas de teste (Bach, Whittaker, Kaner, ISTQB) | fontes citadas | páginas não abriram; ficam como estavam | satisfice.com | 2026-10-20 | [NÃO CONFIRMADO] |
| Vercel: significado do 404 NOT_FOUND | hipótese | página não abriu; hipótese mantida pelo padrão dos sufixos | `https://vercel.com/docs/errors/DEPLOYMENT_NOT_FOUND` | 2026-10-20 | [NÃO CONFIRMADO] |

Não deu para conferir (lista para a próxima rodada): `https://lifefit-rho.vercel.app/`, `https://lifefit.vercel.app/`, `https://agendazelo.com.br/`, `https://erp-service-tau.vercel.app/`, `https://www.w3.org/TR/WCAG22/`, `https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html`, `https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/`, `https://w3c.github.io/wcag/guidelines/22/`, `https://web.dev/articles/vitals`, `https://web.dev/articles/defining-core-web-vitals-thresholds`, `https://docs.github.com/en/actions/reference/limits`, `https://docs.github.com/en/billing/managing-billing-for-your-products/managing-billing-for-github-actions/about-billing-for-github-actions`, `https://docs.github.com/en/actions/writing-workflows/choosing-when-your-workflow-runs/events-that-trigger-workflows`, `https://playwright.dev/docs/best-practices`, `https://playwright.dev/docs/release-notes`, `https://playwright.dev/docs/browsers`, `https://www.deque.com/blog/automated-testing-study-identifies-57-percent-of-digital-accessibility-issues/`, `https://www.satisfice.com/download/heuristic-test-strategy-model`, `https://vercel.com/docs/errors/DEPLOYMENT_NOT_FOUND`. A cota de busca na web estava esgotada (0 buscas) quando o TESEU começou; nenhuma busca nova foi feita.

## 9. Teste agendado: trecho pronto, não ativado (ponto 6; só o Matheus decide)

Entra no `.github/workflows/teseu.yml`, dentro de `on:`, só depois do sim do Matheus e só no branch padrão (a agenda não roda em outro branch). Só leitura: os roteiros continuam com `permite_escrita: false`, e o passo "Resultado" já só avisa fora do `workflow_dispatch`, então a agenda nunca deixa o repositório vermelho por defeito do app. Minuto fora do início da hora, porque é o pico de atraso da nuvem do GitHub. Custo estimado: 2 minutos por semana da cota de 2.000.

```yaml
  schedule:
    # Toda segunda-feira às 09:17 UTC (06:17 em São Paulo, sem horário de verão). Só leitura: zelo e lifefit, celular e computador.
    - cron: "17 9 * * 1"
```

Como o `workflow_dispatch` tem padrão `zelo,lifefit` e o passo "Testar" usa `github.event.inputs.roteiros || 'zelo,lifefit'`, a agenda roda os mesmos roteiros sem mudar mais nada. Quando o Matheus confirmar o endereço do LifeFit (ponto 1) e as contas de teste (ponto 2), a agenda passa a cobrir também as jornadas logadas.

## 10. Correção no kit (única exceção à regra de não editar arquivo existente)

Arquivo: `TESEU/kit/consolidar.mjs` (cópia anterior guardada em `scratchpad/consolidar.mjs.antes`; `node --check` passa; 6 linhas acrescentadas, 1 trocada).

```diff
@@ -25,8 +25,13 @@
   let r;
   try {
     const bruto = fs.readFileSync(arq, 'utf8');
-    r = JSON.parse((bruto.match(/\{[\s\S]*\}/) || ['{}'])[0]);
+    // Resposta sem nenhum objeto JSON (texto solto) não vira parecer vazio: é "sem parecer" (corrigido em 2026-10-20).
+    const m = bruto.match(/\{[\s\S]*\}/);
+    if (!m) throw new Error('sem JSON');
+    r = JSON.parse(m[0]);
   } catch (e) { faltaram.push({ ...c, erro: 'resposta não é JSON válido' }); continue; }
+  // Fora do formato (sem a lista "achados"): também "sem parecer", sem o TESEU completar no lugar do agente.
+  if (!Array.isArray(r.achados)) { faltaram.push({ ...c, erro: 'resposta fora do formato (sem a lista "achados")' }); continue; }
   const sigla = c.pasta.slice(0, 3).toUpperCase();
```

Motivo: uma resposta sem nenhum objeto JSON caía em `'{}'` e virava um parecer vazio assinado pelo agente, o que contraria a regra "agente que não responde fica como sem parecer, sem o TESEU completar no lugar dele" (seção 13.5) e o teste da seção 10.2 do DÉDALO ("resposta fora do formato aparece como sem parecer"). Testado antes e depois com respostas sintéticas (caso 26 da bateria); a rodada real da Central não mudou. Aceito pelo DÉDALO na retomada de 2026-10-20.

## 11. Fronteiras recíprocas coladas na revisão cruzada de 20/10/2026

Trazidas pelo DÉDALO e coladas no `TESEU_v1_1.md` (seção 2, item "Fronteiras recíprocas coladas na revisão cruzada de 20/10/2026", linha do MIDAS na tabela, e seção 13.5), com o manifesto recalculado depois: **HERMES v1.4** (seção 2 dele, "Contrato com o TESEU"; seções 5 e 16) e os gatilhos para chamá-lo; **PARKER v1.1** (seção 2 dele, "Parecer para o TESEU"), com o aviso de que ele copiou os campos do JSON do kit v1.0; **MIDAS v1.2** (linha ampliada da seção 2 e o JSON da seção 21.3 dele). Resposta ao aviso do PARKER: os campos (`agente`, `versao`, `nota_geral`, `achados` com `titulo`, `severidade` S1 a S4, `tela`, `evidencia`, `por_que`, `sugestao`; `elogios`; `fora_do_meu_alcance`) e a régua S1 a S4 não mudaram na v1.1; a única mudança no kit é que resposta sem JSON ou sem `achados` vira "sem parecer".
