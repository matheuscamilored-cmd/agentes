# Revisão cruzada da família de agentes (2026-10-20 e 2026-10-21)

Parte da revisão geral pedida pelo Matheus em 2026-10-20 (DÉDALO v1.10, seção 15.2 e nota de calibragem da v1.10, itens 13 e 14). Cada revisor deixou, no relatório dele, frases prontas para os outros agentes (a fronteira escrita dos dois lados, DÉDALO seção 2). O DÉDALO colou essas frases nas versões novas antes do PR, em três passadas por script:

1. **Passada 1 (2026-10-21):** pedidos dos revisores que terminaram primeiro (LUDO, HERMES, PARKER, MIDAS, MURDOCK, DEMÉTER, 3D MAKER, Thomas e o próprio DÉDALO).
2. **Passada 2 (2026-10-21):** pedidos do ARGOS v1.1 e do TESEU v1.1, que terminaram por último, a frase padrão do parecer do TESEU em cada avaliador e os pontos das fichas.
3. **Passada 3 (2026-10-21):** a lição da colisão de números combinada com a conversa "Sincronizar pasta de agentes".

Como cada trecho foi colado: a linha de destino é achada por uma âncora única (o começo da linha); o texto entra no fim da linha (acréscimo), dentro dela (trecho reescrito) ou como linha nova; se a âncora aparecer zero ou duas vezes, o script para sem gravar. Antes de cada passada, cópia de segurança dos arquivos; depois, a conferência de perda (`conferencia_perda.md`) e a busca de travessão no texto novo. Nada foi apagado: na ficha, a situação antiga de cada ponto fica escrita depois de "Antes".

## 1. Trechos colados nos prompts e nas bases (67)

"Onde" é a linha no momento da colagem; linhas inseridas depois podem ter deslocado a numeração.

| # | Passada | Pedido de | Arquivo | Onde | Tipo |
| :-- | :-- | :-- | :-- | :-- | :-- |
| 1 | 1 | HERMES v1.4, pedido 4 | `MURDOCK/MURDOCK_v1_2.md` | linha 66 (**Contrato com o HERMES:**...) | acréscimo no fim da linha |
| 2 | 1 | LUDO v1.3, pedido 2 | `MURDOCK/MURDOCK_v1_2.md` | linha 70 (**Contrato com o LUDO, complemento (ECA Digital):**...) | acréscimo no fim da linha |
| 3 | 1 | MIDAS v1.2, pedido ao MURDOCK | `MURDOCK/MURDOCK_v1_2.md` | linha 72 (**Contrato com o MIDAS**...) | acréscimo no fim da linha |
| 4 | 1 | DEMÉTER v1.3, pedidos ao MURDOCK | `MURDOCK/MURDOCK_v1_2.md` | linha 78 (**Contrato com o DEMÉTER**...) | acréscimo no fim da linha |
| 5 | 1 | 3D MAKER v1.7, pedido ao MURDOCK | `MURDOCK/MURDOCK_v1_2.md` | linha 82 (**Contrato com o 3D MAKER**...) | acréscimo no fim da linha |
| 6 | 1 | PARKER v1.1, pedido 3 | `MURDOCK/MURDOCK_v1_2.md` | depois da linha 368 (Fronteiras nos setores (seção 2):...) | 1 linha(s) nova(s) |
| 7 | 1 | DÉDALO v1.10, seção 18.1 (artigo do nome) | `MURDOCK/MURDOCK_v1_2.md` | linhas novas da v1.2 que diziam "o DEMÉTER" | artigo trocado para "a DEMÉTER" (a ficha da DEMÉTER e a Central usam o feminino); nenhuma dessas linhas existe na v1.1 |
| 8 | 1 | revisão cruzada (HERMES, DEMÉTER, PARKER, MIDAS, 3D MAKER, LUDO) | `MURDOCK/MURDOCK_v1_2_base_conhecimento.md` | antes da linha 434 (*Fim da base de conhecimento do MURDOCK v1.2...) | 9 linha(s) nova(s) |
| 9 | 1 | LUDO v1.3 (reciprocidade) e DEMÉTER v1.3, pedido ao LUDO | `DEMETER/DEMETER_v1_3.md` | linha 85 (6. O LUDO decide como a recompensa é sentida;...) | acréscimo no fim da linha |
| 10 | 1 | MURDOCK v1.2, pedido à DEMÉTER | `DEMETER/DEMETER_v1_3.md` | linha 89 (**Contrato com o MURDOCK** (direito):...) | acréscimo no fim da linha |
| 11 | 1 | LUDO v1.3, pedido 3 | `DEMETER/DEMETER_v1_3.md` | linha 591 (- **Efeito visual e sonoro:**...) | acréscimo no fim da linha |
| 12 | 1 | HERMES v1.4, pedido 3 | `DEMETER/DEMETER_v1_3.md` | linha 467 (O veredito sai por item (...) | acréscimo no fim da linha |
| 13 | 1 | LUDO v1.3, pedido 5 | `HERMES/HERMES_v1_4.md` | linha 73 (**Contrato com o LUDO:**...) | acréscimo no fim da linha |
| 14 | 1 | PARKER v1.1, pedido 4 | `HERMES/HERMES_v1_4.md` | linha 69 (**Contrato com o PARKER (recebimento):**...) | acréscimo no fim da linha |
| 15 | 1 | DEMÉTER v1.3, pedido ao HERMES | `HERMES/HERMES_v1_4.md` | linha 79 (**Contrato com a DEMÉTER (anúncio de alimentação, LifeFit e ...) | acréscimo no fim da linha |
| 16 | 1 | MURDOCK v1.2 (reciprocidade) | `HERMES/HERMES_v1_4.md` | linha 75 (**Contrato com o MURDOCK (consulta jurídica do anúncio):**...) | acréscimo no fim da linha |
| 17 | 1 | LUDO v1.3, pedido 6; DEMÉTER v1.3, pedido ao PARKER | `PARKER/PARKER_v1_1.md` | linha 76 (**Contrato com o LUDO e a DEMÉTER:**...) | acréscimo no fim da linha |
| 18 | 1 | PARKER v1.1, pedido 3 (lado do MURDOCK) | `PARKER/PARKER_v1_1.md` | linha 568 (**Quando a lei e a política divergem,**...) | acréscimo no fim da linha |
| 19 | 1 | LUDO v1.3, pedido 4 | `MIDAS/MIDAS_v1_2.md` | linha 72 (**Contrato com o LUDO:**...) | acréscimo no fim da linha |
| 20 | 1 | MURDOCK v1.2 (reciprocidade) | `MIDAS/MIDAS_v1_2.md` | linha 66 (**Contrato com o MURDOCK.**...) | acréscimo no fim da linha |
| 21 | 1 | HERMES v1.4, pedido 6 (opcional) | `MIDAS/MIDAS_v1_2.md` | linha 64 (**Brief comercial (contrato com o HERMES e o PARKER).**...) | acréscimo no fim da linha |
| 22 | 1 | 3D MAKER v1.7 e Thomas v6.10, pedidos ao MIDAS | `MIDAS/MIDAS_v1_2.md` | linha 74 (**Contrato com o 3D MAKER (custo de produção por peça).**...) | acréscimo no fim da linha |
| 23 | 1 | MURDOCK v1.2, pedidos ao LUDO (já atendidos na v1.3) e LUDO v1.3, pedido 2 | `LUDO/LUDO_v1_3.md` | linha 108 (**MURDOCK (direito digital; MURDOCK v1.1, seção 2; chamado T...) | acréscimo no fim da linha |
| 24 | 1 | DEMÉTER v1.3, pedido ao LUDO | `LUDO/LUDO_v1_3.md` | linha 110 (**DEMÉTER (alimentação; DEMÉTER v1.2, seção 2, contrato de 6...) | acréscimo no fim da linha |
| 25 | 1 | MURDOCK v1.2, pedido ao 3D MAKER | `3D_MAKER/3D_MAKER_v1_7.md` | linha 105 (**Contrato com o MURDOCK (o que a lei exige).**...) | acréscimo no fim da linha |
| 26 | 1 | Thomas v6.10, pedido ao 3D MAKER | `3D_MAKER/3D_MAKER_v1_7.md` | linha 107 (**Contrato com o Thomas (máquina com eletrônica).**...) | acréscimo no fim da linha |
| 27 | 1 | LUDO v1.3, pedido 1 | `THOMAS/THOMAS_v6_10_unificado.md` | linha 110 (- **Limite de notificações:**...) | acréscimo no fim da linha |
| 28 | 1 | LUDO v1.3, linha do mapa | `THOMAS/THOMAS_v6_10_unificado.md` | linha 1133 (\| **LUDO** \| `LUDO/` \|...) | trecho reescrito dentro da linha |
| 29 | 1 | LUDO v1.3, linha do mapa | `THOMAS/THOMAS_v6_10_unificado.md` | linha 1133 (\| **LUDO** \| `LUDO/` \|...) | trecho reescrito dentro da linha |
| 30 | 1 | MURDOCK v1.2, linha do mapa | `THOMAS/THOMAS_v6_10_unificado.md` | linha 1136 (\| **MURDOCK** \| `MURDOCK/` \|...) | trecho reescrito dentro da linha |
| 31 | 1 | MURDOCK v1.2, linha do mapa | `THOMAS/THOMAS_v6_10_unificado.md` | linha 1136 (\| **MURDOCK** \| `MURDOCK/` \|...) | trecho reescrito dentro da linha |
| 32 | 1 | HERMES v1.4, linha do mapa | `THOMAS/THOMAS_v6_10_unificado.md` | linha 1135 (\| **HERMES** \| `HERMES/` \|...) | trecho reescrito dentro da linha |
| 33 | 1 | HERMES v1.4, linha do mapa | `THOMAS/THOMAS_v6_10_unificado.md` | linha 1135 (\| **HERMES** \| `HERMES/` \|...) | trecho reescrito dentro da linha |
| 34 | 1 | PARKER v1.1, linha do mapa | `THOMAS/THOMAS_v6_10_unificado.md` | linha 1138 (\| **PARKER** \| `PARKER/` \|...) | trecho reescrito dentro da linha |
| 35 | 1 | PARKER v1.1, linha do mapa | `THOMAS/THOMAS_v6_10_unificado.md` | linha 1138 (\| **PARKER** \| `PARKER/` \|...) | trecho reescrito dentro da linha |
| 36 | 1 | MIDAS v1.2, linha do mapa | `THOMAS/THOMAS_v6_10_unificado.md` | linha 1139 (\| **MIDAS** \| `MIDAS/` \|...) | trecho reescrito dentro da linha |
| 37 | 1 | DEMÉTER v1.3, linha do mapa | `THOMAS/THOMAS_v6_10_unificado.md` | linha 1137 (\| **DEMÉTER** \| `DEMETER/` \|...) | trecho reescrito dentro da linha |
| 38 | 1 | DEMÉTER v1.3, linha do mapa | `THOMAS/THOMAS_v6_10_unificado.md` | linha 1137 (\| **DEMÉTER** \| `DEMETER/` \|...) | trecho reescrito dentro da linha |
| 39 | 1 | 3D MAKER v1.7, linha do mapa | `THOMAS/THOMAS_v6_10_unificado.md` | linha 1142 (\| **3D MAKER** \| `3D_MAKER/` \|...) | trecho reescrito dentro da linha |
| 40 | 1 | 3D MAKER v1.7, linha do mapa | `THOMAS/THOMAS_v6_10_unificado.md` | linha 1142 (\| **3D MAKER** \| `3D_MAKER/` \|...) | trecho reescrito dentro da linha |
| 41 | 1 | 3D MAKER v1.7, pedido ao Thomas (seção 1) | `THOMAS/THOMAS_v6_10_unificado.md` | linha 82 (**Relação com os outros agentes do usuário.**...) | trecho reescrito dentro da linha |
| 42 | 1 | PARKER v1.1, pedido 5 | `DEDALO/DEDALO_v1_10.md` | linha 446 (- **Pesquisa com fonte e data.**...) | acréscimo no fim da linha |
| 43 | 1 | PARKER v1.1, pedido 5 | `DEDALO/DEDALO_v1_10.md` | linha 292 (- **Cada item com data.**...) | acréscimo no fim da linha |
| 44 | 1 | Thomas v6.10, pedido ao DÉDALO (15.1) | `DEDALO/DEDALO_v1_10.md` | linha 424 (Pedidos do Matheus (2026-10-19): toda mudança ou melhoria ne...) | acréscimo no fim da linha |
| 45 | 1 | Thomas v6.10, pedido ao DÉDALO (15.2) | `DEDALO/DEDALO_v1_10.md` | depois da linha 447 (- **Entrega de cada agente:**...) | 1 linha(s) nova(s) |
| 46 | 1 | DÉDALO (nota de calibragem da v1.10) | `DEDALO/DEDALO_v1_10.md` | linha 37 (> **Nota de calibragem (v1.10, 2026-10-20):**...) | trecho reescrito dentro da linha |
| 47 | 2 | Thomas v6.10, pedido ao ARGOS; 3D MAKER v1.7 | `ARGOS/ARGOS_v1_1.md` | linha 76 (**2.2 Contrato com o 3D MAKER (custo e ficha técnica da peça...) | acréscimo no fim da linha |
| 48 | 2 | TESEU v1.1, frase padrão do parecer | `ARGOS/ARGOS_v1_1.md` | linha 74 (**2.1 Contrato com o TESEU (parecer sobre telas da Central d...) | acréscimo no fim da linha |
| 49 | 2 | LUDO v1.3, DEMÉTER v1.3, ARGOS v1.1 e Thomas v6.10, pedidos ao TESEU | `TESEU/TESEU_v1_1.md` | depois da linha 348 (**Resposta fora do formato (conferido no kit em 2026-10-20):...) | 2 linha(s) nova(s) |
| 50 | 2 | TESEU v1.1, frase padrão do parecer | `LUDO/LUDO_v1_3.md` | linha 118 (**TESEU (testes de interface; TESEU v1.0, seções 13.1 a 13.6...) | acréscimo no fim da linha |
| 51 | 2 | TESEU v1.1, frase padrão do parecer | `DEMETER/DEMETER_v1_3.md` | linha 98 (- **Formato, o do TESEU:**...) | acréscimo no fim da linha |
| 52 | 2 | TESEU v1.1, frase padrão do parecer | `MURDOCK/MURDOCK_v1_2.md` | linha 409 (**Parecer para o TESEU**...) | acréscimo no fim da linha |
| 53 | 2 | ARGOS v1.1, pedido ao MURDOCK | `MURDOCK/MURDOCK_v1_2.md` | linha 76 (**Contrato com o ARGOS**...) | acréscimo no fim da linha |
| 54 | 2 | TESEU v1.1, frase padrão do parecer | `3D_MAKER/3D_MAKER_v1_7.md` | depois da linha 107 (**Contrato com o Thomas (máquina com eletrônica).**...) | 1 linha(s) nova(s) |
| 55 | 2 | ARGOS v1.1, pedido ao 3D MAKER | `3D_MAKER/3D_MAKER_v1_7.md` | depois da linha 790 (17. **Fronteira recíproca com o MIDAS**...) | 1 linha(s) nova(s) |
| 56 | 2 | TESEU v1.1, frase padrão do parecer | `DEDALO/DEDALO_v1_10.md` | depois da linha 77 (- **Fronteira escrita dos dois lados.**...) | 1 linha(s) nova(s) |
| 57 | 2 | ARGOS v1.1, pedido ao DÉDALO (10.1) | `DEDALO/DEDALO_v1_10.md` | linha 293 (- **Cada item com data.**...) | acréscimo no fim da linha |
| 58 | 2 | DÉDALO, nota da v1.10 | `DEDALO/DEDALO_v1_10.md` | linha 37 (> **Nota de calibragem (v1.10, 2026-10-20):**...) | trecho reescrito dentro da linha |
| 59 | 2 | TESEU v1.1, roteiros rascunho | `THOMAS/THOMAS_v6_10_unificado.md` | linha 639 (**Teste como usuário pelo TESEU (desde a v6.9; arquivos do k...) | trecho reescrito dentro da linha |
| 60 | 2 | TESEU v1.1, pedido ao Thomas | `THOMAS/THOMAS_v6_10_unificado.md` | linha 639 (**Teste como usuário pelo TESEU (desde a v6.9; arquivos do k...) | acréscimo no fim da linha |
| 61 | 2 | ARGOS v1.1, linha do mapa | `THOMAS/THOMAS_v6_10_unificado.md` | linha 1140 (\| **ARGOS** \|...) | trecho reescrito dentro da linha |
| 62 | 2 | ARGOS v1.1, linha do mapa | `THOMAS/THOMAS_v6_10_unificado.md` | linha 1140 (\| **ARGOS** \|...) | trecho reescrito dentro da linha |
| 63 | 2 | TESEU v1.1, linha do mapa | `THOMAS/THOMAS_v6_10_unificado.md` | linha 1141 (\| **TESEU** \|...) | trecho reescrito dentro da linha |
| 64 | 2 | TESEU v1.1, linha do mapa | `THOMAS/THOMAS_v6_10_unificado.md` | linha 1141 (\| **TESEU** \|...) | trecho reescrito dentro da linha |
| 65 | 2 | Regra do mapa sem número de versão | `THOMAS/THOMAS_v6_10_unificado.md` | linha 1136 (\| **MURDOCK** \|...) | trecho reescrito dentro da linha |
| 66 | 2 | ARGOS v1.1, pedido opcional ao MIDAS | `MIDAS/MIDAS_v1_2_base_conhecimento.md` | linha 78 (- **[ATUALIZADO 2026-10-20] Shopee, desde 01/10/2026:**...) | acréscimo no fim da linha |
| 67 | 3 | Conversa "Sincronizar pasta de agentes", 2026-10-21 | `DEDALO/DEDALO_v1_10.md` | linha 430 (- **Ramos e PRs abertos contam.**...) | acréscimo no fim da linha |

## 2. Pontos das fichas atualizados (39 mudanças)

| # | Ficha | Onde | Tipo |
| :-- | :-- | :-- | :-- |
| 1 | `MURDOCK/MURDOCK_v1_2_ficha.md` | linha 91 (\| 10 \| Linhas recíprocas nos outros agentes \|...) | trecho reescrito dentro da linha |
| 2 | `MURDOCK/MURDOCK_v1_2_ficha.md` | linha 92 (\| 11 \| Linha do MURDOCK no mapa do Thomas...) | trecho reescrito dentro da linha |
| 3 | `MURDOCK/MURDOCK_v1_2_ficha.md` | linha 99 (\| 18 \| DÉDALO v1.9 ainda cita...) | trecho reescrito dentro da linha |
| 4 | `MURDOCK/MURDOCK_v1_2_ficha.md` | depois da linha 99 (\| 18 \| DÉDALO v1.9 ainda cita...) | 3 linha(s) nova(s) |
| 5 | `HERMES/HERMES_v1_4_ficha.md` | linha 101 (\| 13 \| v1.4 \| Reciprocidade:...) | trecho reescrito dentro da linha |
| 6 | `PARKER/PARKER_v1_1_ficha.md` | linha 119 (\| 12 \| Páginas oficiais não abertas...) | trecho reescrito dentro da linha |
| 7 | `PARKER/PARKER_v1_1_ficha.md` | linha 120 (\| 13 \| Reciprocidade com o ARGOS...) | trecho reescrito dentro da linha |
| 8 | `PARKER/PARKER_v1_1_ficha.md` | linha 121 (\| 14 \| Formato do parecer para o TESEU...) | trecho reescrito dentro da linha |
| 9 | `PARKER/PARKER_v1_1_ficha.md` | linha 122 (\| 15 \| Linha do mapa do Thomas...) | trecho reescrito dentro da linha |
| 10 | `MIDAS/MIDAS_v1_2_ficha.md` | linha 82 (\| 7 \| Contrato com o MURDOCK...) | trecho reescrito dentro da linha |
| 11 | `MIDAS/MIDAS_v1_2_ficha.md` | linha 89 (\| 14 \| Reciprocidade com o LUDO...) | trecho reescrito dentro da linha |
| 12 | `MIDAS/MIDAS_v1_2_ficha.md` | linha 90 (\| 15 \| Preço anterior...) | trecho reescrito dentro da linha |
| 13 | `MIDAS/MIDAS_v1_2_ficha.md` | linha 91 (\| 16 \| Lei 14.181/2021...) | trecho reescrito dentro da linha |
| 14 | `MIDAS/MIDAS_v1_2_ficha.md` | linha 92 (\| 17 \| Anatel...) | trecho reescrito dentro da linha |
| 15 | `MIDAS/MIDAS_v1_2_ficha.md` | depois da linha 96 (\| 21 \| Caso 35...) | 1 linha(s) nova(s) |
| 16 | `LUDO/LUDO_v1_3_ficha.md` | linha 141 (\| 16 \| Som do diário da DEMÉTER...) | trecho reescrito dentro da linha |
| 17 | `LUDO/LUDO_v1_3_ficha.md` | linha 143 (\| 18 \| Texto literal do art. 18...) | trecho reescrito dentro da linha |
| 18 | `LUDO/LUDO_v1_3_ficha.md` | linha 146 (\| 21 \| Reciprocidade com os outros agentes...) | trecho reescrito dentro da linha |
| 19 | `DEMETER/DEMETER_v1_3_ficha.md` | linha 112 (\| 10 \| Som da recompensa do diário...) | trecho reescrito dentro da linha |
| 20 | `DEMETER/DEMETER_v1_3_ficha.md` | linha 114 (\| 12 \| Central dos Agentes desatualizada...) | trecho reescrito dentro da linha |
| 21 | `DEMETER/DEMETER_v1_3_ficha.md` | linha 125 (\| 16 \| Correções à base do MURDOCK...) | trecho reescrito dentro da linha |
| 22 | `DEMETER/DEMETER_v1_3_ficha.md` | linha 127 (\| 18 \| `README.md`...) | trecho reescrito dentro da linha |
| 23 | `DEMETER/DEMETER_v1_3_ficha.md` | linha 128 (\| 19 \| Reciprocidade: LUDO v1.2...) | trecho reescrito dentro da linha |
| 24 | `DEMETER/DEMETER_v1_3_ficha.md` | linha 132 (\| 23 \| Data de vigência da Res. CFN 702...) | trecho reescrito dentro da linha |
| 25 | `DEMETER/DEMETER_v1_3_ficha.md` | linha 134 (\| 25 \| Manual de telenutrição...) | trecho reescrito dentro da linha |
| 26 | `DEMETER/DEMETER_v1_3_ficha.md` | depois da linha 135 (\| 26 \| Colisão de nomes...) | 2 linha(s) nova(s) |
| 27 | `THOMAS/THOMAS_v6_10_ficha.md` | linha 74 (\| 11 \| Reciprocidade das fronteiras...) | trecho reescrito dentro da linha |
| 28 | `THOMAS/THOMAS_v6_10_ficha.md` | linha 75 (\| 12 \| `README.md` do repositório...) | trecho reescrito dentro da linha |
| 29 | `THOMAS/THOMAS_v6_10_ficha.md` | depois da linha 76 (\| 13 \| Rodar em produção...) | 5 linha(s) nova(s) |
| 30 | `THOMAS/THOMAS_v6_10_ficha.md` | linha 26 (\| Conferência de perda \|...) | trecho reescrito dentro da linha |
| 31 | `THOMAS/THOMAS_v6_10_ficha.md` | depois da linha 147 (15. Linha final "Fim do THOMAS v6.9"...) | 6 linha(s) nova(s) |
| 32 | `3D_MAKER/3D_MAKER_v1_7_ficha.md` | linha 103 (\| 14 \| Linhas recíprocas nos outros agentes...) | trecho reescrito dentro da linha |
| 33 | `3D_MAKER/3D_MAKER_v1_7_ficha.md` | linha 104 (\| 15 \| README...) | trecho reescrito dentro da linha |
| 34 | `3D_MAKER/3D_MAKER_v1_7_ficha.md` | depois da linha 108 (\| 19 \| Ícone da pasta no computador...) | 2 linha(s) nova(s) |
| 35 | `ARGOS/ARGOS_v1_1_ficha.md` | linha 81 (\| 19 \| Frases recíprocas que faltam...) | trecho reescrito dentro da linha |
| 36 | `ARGOS/ARGOS_v1_1_ficha.md` | depois da linha 81 (\| 19 \| Frases recíprocas que faltam...) | 2 linha(s) nova(s) |
| 37 | `TESEU/TESEU_v1_1_ficha.md` | linha 108 (\| 17 \| Frases recíprocas nos outros agentes...) | trecho reescrito dentro da linha |
| 38 | `TESEU/TESEU_v1_1_ficha.md` | linha 109 (\| 18 \| Botão `.home`...) | trecho reescrito dentro da linha |
| 39 | `TESEU/TESEU_v1_1_ficha.md` | depois da linha 111 (\| 20 \| Páginas que não abriram...) | 1 linha(s) nova(s) |

## 3. Pedidos que já estavam atendidos (nada a colar)

| Pedido | De | Para | Onde já estava |
| :-- | :-- | :-- | :-- |
| Nomear o MURDOCK nas seções 2 e 9.2 | MURDOCK v1.2 | LUDO | LUDO v1.3, seção 2 (linha do MURDOCK), 2.2 e 9.2 |
| Nomear o MURDOCK na seção 15 | MURDOCK v1.2 | HERMES | HERMES v1.4, seção 15 (último parágrafo) e "Contrato com o MURDOCK" |
| Tirar "TÊMIS" do texto atual | MURDOCK v1.2 | DÉDALO | DÉDALO v1.10 (tabela de ícones e checklist); TÊMIS só como histórico |
| Frase opcional sobre o HERMES | HERMES v1.4 | PARKER | PARKER v1.1, seção 2 |
| Nota do CONAR | MIDAS v1.2 | PARKER | Base do PARKER v1.1 |
| Ficha técnica vinda do 3D MAKER | Thomas v6.10 | ARGOS | ARGOS v1.1, 2.2 (só a confirmação foi colada) |
| Frases do HERMES e do PARKER | ARGOS v1.1 | HERMES, PARKER | HERMES v1.4, seção 2 ("Contrato com o ARGOS"); PARKER v1.1, seção 2 |
| Frase padrão do parecer | TESEU v1.1 | HERMES, PARKER, MIDAS | Os três já carregavam; o TESEU v1.1 colou o lado deles na seção 2 e na 13.5 |
| Pedido novo ao Thomas | LUDO, HERMES, PARKER, MURDOCK | Thomas | Nenhum: os contratos existentes continuam escritos dos dois lados |

## 4. Pedidos adaptados ou recusados, com o motivo

| Pedido | De | Para | O que entrou | Por quê |
| :-- | :-- | :-- | :-- | :-- |
| Trocar uma linha da tabela da seção 2 | 3D MAKER v1.7 | MIDAS | A linha antiga ficou; o complemento entrou no "Contrato com o 3D MAKER" | A linha vem da v1.1 e a revisão não apaga texto antigo |
| Três linhas novas na tabela da seção 2 (propriedade intelectual em peça, Inmetro, CDC na loja) | ARGOS v1.1 | MURDOCK | Complemento do "Contrato com o ARGOS" | A tabela já tem "Operação na Shopee" e "O que pode ser vendido em peça impressa em 3D"; linha repetida confunde a leitura |
| Linha do mapa com "Versão atual: v1.1" e o nome da base | ARGOS v1.1 | Thomas | Parecer para o TESEU e mudança de tarifa como gatilho, sem versão nem nome de arquivo | Regra nova do mapa (Thomas v6.10, seção 39): o mapa não carrega número de versão |
| Linha do mapa com "Desde a v1.1" | TESEU v1.1 | Thomas | O conteúdo, sem o número | Mesma regra |
| Linha do mapa com "Desde a v1.2" | MIDAS v1.2 | Thomas | O conteúdo, sem o número | Mesma regra |
| Linha do mapa com a versão e o arquivo de conferência | DEMÉTER v1.3 | Thomas | Gatilhos novos; o bloco do motor citado pelo título | Mesma regra; o título fixo virou ponto 27 da ficha da DEMÉTER |
| `aria-label="Início"` no botão da Central | TESEU v1.1 | Thomas | O DÉDALO pôs `aria-label="Visão geral"` | O nome acessível repete o texto visível do botão (critério 2.5.3 da WCAG 2.2) |
| Nota de corroboração da tarifa | ARGOS v1.1 | MIDAS | Colada na base do MIDAS, sem a última frase | A base do MIDAS já dizia que a base viva do ARGOS vence quando é mais nova |

## 5. O que fica para a próxima rodada

- **Fatos entregues ao MURDOCK** (base J15): normas que HERMES, DEMÉTER, PARKER, MIDAS, 3D MAKER e LUDO viram só por busca; ler cada uma no texto oficial com a rede liberada.
- **ARGOS:** o artigo 18967 (relatório de tráfego externo e UTM) e a página 363/1855 da Shopee; quando abrirem, o HERMES confere se o relatório devolve o que ele promete.
- **Pedidos de software ao Thomas**, que esperam o Matheus (ficha do Thomas v6.10, pontos 13 a 18): LifeFit (LUDO e DEMÉTER), Central de Lojas (`taxas.ts` com 4 faixas e R$ 4,50) e preço do LifeFit num lugar só.
- **QUÍRON** (PR #17, fora deste ramo): entra na próxima revisão cruzada; as fronteiras dele com o LUDO, o MURDOCK, a DEMÉTER e o Thomas ainda não estão escritas do lado dos outros.
- **Arquivos com o mesmo número fora deste ramo** (ficha do DÉDALO v1.10, ponto 22): a conversa "Sincronizar pasta de agentes" consolida HERMES v1.5, PARKER v1.2 e Thomas v6.11 em cima desta revisão.
