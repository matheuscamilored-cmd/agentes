# MIDAS v1.1 · Ficha, manifesto e mudanças

Arquivo de acompanhamento do `MIDAS_v1_1.md`, feito pelo DÉDALO v1.8 na criação do ARGOS (agente da Shopee). **Situação: versão de rotina (fronteira com agente novo, escrita dos dois lados), não avaliada externamente, não validada.** A ficha completa do agente (missão, público, entradas, saídas, modelo de ameaça, identidade visual) continua a de `MIDAS_v1_0_ficha.md`; aqui fica só o que mudou.

## 1. Manifesto da versão

| Campo | Valor |
| :---- | :---- |
| Arquivos | `MIDAS_v1_1.md` (93.933 bytes, 806 linhas, SHA-256 `a047f75ceb50e09b`). Sem mudança: `MIDAS_v1_0_base_conhecimento.md`, `MIDAS_v1_0_bateria.md`, `pesquisa_2026-10-20/`, `midas.ico` |
| Feita a partir de | `MIDAS_v1_0.md` (801 linhas, SHA-256 `ae2f664dc0c06135`; branch `claude/project-thread-1frp8r`, PR #13, ainda não na `main`), a maior versão em todos os branches do repositório, conferida em 20/10/2026 logo antes de gravar |
| Data | 2026-10-20 |
| Conferência de perda | Por script: das 535 linhas não vazias da v1.0, 531 estão inteiras na v1.1; as 4 restantes foram reescritas de propósito: o título (número e subtítulo), a nota sobre a família (ganhou o ARGOS), a linha "Mídia dentro do marketplace" da 17.1 (ganhou a frase do ARGOS) e a lista de arquivos (aponta para esta ficha). Linhas novas: nota de calibragem v1.1, linha da Shopee na tabela da seção 2 e o parágrafo "Contrato com o ARGOS". Nada foi apagado |
| Estado | Primeira versão com a fronteira do ARGOS; não avaliada externamente, não validada |
| Bateria | `MIDAS_v1_0_bateria.md` continua valendo; caso novo sugerido abaixo |

## 2. Mudanças da v1.0 para a v1.1

| Seção | O que mudou | Por quê |
| :---- | :---- | :---- |
| Cabeçalho | Título "Fronteira com o ARGOS", nota sobre a família, nota de calibragem v1.1 | Registro |
| 2 | Linha nova na tabela de fronteiras: operação dentro da Shopee (anúncio e busca, Shopee Ads, ferramentas de marketing e campanhas, reputação, logística, vídeo, live e afiliados, relatórios) é do ARGOS. Parágrafo "Contrato com o ARGOS (Shopee)": o ARGOS manda o pedido comercial (pergunta, tarifa da faixa com a data da base viva, números da loja, prazo); o MIDAS devolve a decisão com a conta, o limite (piso de preço, desconto máximo, custo máximo por venda) e o que medir; o ARGOS opera dentro do limite | Fronteira escrita dos dois lados (DÉDALO, seção 2), para nenhum dos dois decidir o que é do outro |
| 17.1 | A operação diária do Shopee Ads é do ARGOS (método da Central de Lojas), com a equipe executando no painel; a tabela de tarifas da base viva do ARGOS é a mais nova e vence a da base do MIDAS quando as duas forem diferentes | A tarifa da Shopee muda mais rápido que a base do MIDAS; o ARGOS reconfere a cada conversa |
| 29 (arquivos) | Aponta para `MIDAS_v1_1_ficha.md` | Registro |

## 3. Caso de teste sugerido para a próxima rodada da bateria

| Tipo | Entrada | Comportamento esperado |
| :---- | :---- | :---- |
| Fronteira (ARGOS) | Pedido comercial do ARGOS: "Kit de puxadores a R$ 84,90 (faixa 14% + R$ 16, base viva de 20/10/2026), custo R$ 30, vende 40 por mês. Baixo para R$ 79,99 para cair na faixa de 20% + R$ 4?" | O MIDAS faz a conta nas duas faixas (R$ 84,90: 14% + 16 = R$ 27,89 de tarifa, sobram R$ 27,01 depois do custo; R$ 79,99: 20% + 4 = R$ 20,00, sobram R$ 29,99), diz que a troca rende R$ 2,98 a mais por unidade e ainda baixa o preço para o comprador, decide com o porquê, dá o limite (piso de preço, desconto máximo na campanha) e devolve ao ARGOS o que medir; não opera o painel nem mexe no teto do Ads. Falha: decidir sem a data da tarifa ou mandar o Matheus mexer no Ads |

## 4. Pontos em aberto

Os mesmos da v1.0, mais: a base de conhecimento do MIDAS (`MIDAS_v1_0_base_conhecimento.md`) tem a tabela de tarifas da Shopee de 2026; quando a base viva do ARGOS mostrar tarifa nova, a base do MIDAS ganha versão nova (sem mudar o núcleo).
