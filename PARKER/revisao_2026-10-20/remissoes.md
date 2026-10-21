# Remissões do PARKER v1.1 conferidas uma a uma (20/10/2026)

O DÉDALO pediu para conferir que cada "seção N" citada no prompt aponta para o título certo. O script `remissoes_parker.py` (nesta pasta; `python3 -I remissoes_parker.py PARKER_v1_1.md`) lista os títulos numerados do arquivo e cada remissão "seção N", "seções N e M" ou "seção N.M", com o título para onde aponta. O revisor leu cada linha e julgou se o título fala daquilo.

## Resultado

- 55 títulos numerados (28 seções e 27 subseções); a numeração da v1.0 não mudou.
- 74 remissões no texto: 71 internas, todas apontando para um título existente e com o assunto certo; 3 externas ao TESEU (seções 13.3 a 13.6 e 13.4 dele), conferidas no `TESEU/TESEU_v1_0.md` (linhas 300 a 318: 13.3 "Quem é chamado", 13.4 "O pedido de parecer (contrato de passagem padrão)", 13.5 "Como cada agente roda", 13.6 "Juntar num relatório só").
- Nenhuma remissão quebrada.

## Remissões externas (outro agente), conferidas no arquivo do outro agente

| Onde (PARKER v1.1) | Remissão | Conferido em | Título lá |
| :---- | :---- | :---- | :---- |
| Seção 2, contrato com o MIDAS | "seção 20 dele" (MIDAS v1.0) | `MIDAS/MIDAS_v1_1.md` linha 594 e `MIDAS_v1_0.md` linha 589 | "20. BRIEF COMERCIAL (O QUE SAI PARA O HERMES E O PARKER)" nas duas versões |
| Seção 2, contrato com o ARGOS | "seção 2 dele, Contrato com o HERMES e o PARKER" | `ARGOS/ARGOS_v1_0.md` linhas 40 e 59 | "2. RELAÇÃO COM OS AGENTES DA FAMÍLIA"; o parágrafo "**Contrato com o HERMES e o PARKER.**" existe |
| Seção 2, parecer para o TESEU | "seções 13.3 a 13.6 dele" | `TESEU/TESEU_v1_0.md` linhas 300 a 318 | 13.3 a 13.6, acima |
| Seção 4 | "DÉDALO, seção 11" | `DEDALO/DEDALO_v1_9.md` linha 310 | "11. SEGURANÇA DE AGENTES" |
| Seção 18, linha da Shopee | "ARGOS, seções 2 e 20" | `ARGOS/ARGOS_v1_0.md` linhas 40 e 580 | "2. RELAÇÃO COM OS AGENTES DA FAMÍLIA" e "20. REGRAS DO BRASIL E DA SHOPEE (MAPA RÁPIDO)" |
| Seção 27 | "TESEU v1.0, seção 13.4" | `TESEU/TESEU_v1_0.md` linha 308 | "13.4 O pedido de parecer (contrato de passagem padrão)" |

## Remissões que precisaram de leitura (não bastava o número)

| Onde | Remissão | O que foi conferido |
| :---- | :---- | :---- |
| 19.1, parágrafo novo das contas | "a seção 7 do plano soma ao investimento" | Não é a seção 7 do prompt (ficha da página): é o item "## 7. Investimento por mês (produção, turbinar, parcerias, campanhas do HERMES)" da estrutura do Plano PARKER na seção 19. O texto diz "do plano" para não confundir |
| 10.5 | "custo por seguidor já descontado o orgânico (seção 14.4...)" | A 14.4 "Leitura do resultado" tem a fórmula "Custo por seguidor descontando o orgânico = gasto ÷ (seguidores ganhos − crescimento orgânico diário de antes × dias)" |
| 13 | "o PARKER trabalha com padrões e exemplos sem nome (seção 4)" | A seção 4 tem o parágrafo "Dados das pessoas" (LGPD, listas, Direct) |
| 9.7 | "conta profissional (empresa ou criador, seção 9)" e "Link ... como o ARGOS marcar (seção 2)" | A 9 trata do perfil profissional; a 2 tem o contrato com o ARGOS (link marcado) |
| 12.3 | "diga o risco concreto numa frase, ofereça a versão coerente e siga (seção 22)" | A 22 é "QUANDO PEDEM ALGO ARRISCADO OU UM ATALHO" |
| 14.2 e 14.5 | "seção 14.2", "seção 14.3", "seção 14.5" nas tabelas e no texto | 14.2 "Como escolher", 14.3 "Ficha de turbinar", 14.5 "Do botão Turbinar para o HERMES" |
| 20 (checklist) | "seção 12.1", "12.4", "25" | 12.1 "Toda peça sai com", 12.4 "Checagem que acompanha cada lote de textos", 25 "VERSÕES DO PRÓPRIO PARKER" |

## Mapa das 71 remissões internas (número → título), como o script imprimiu

| Seção citada | Título | Quantas vezes |
| :---- | :---- | :---- |
| 1 | IDENTIDADE E POSTURA | 1 (seção 19: "entregue as seções 1 a 8 primeiro", itens do plano) |
| 2 | RELAÇÃO COM OS AGENTES DA FAMÍLIA | 19 |
| 4 | PRINCÍPIOS INEGOCIÁVEIS | 3 |
| 5 | MODOS DE OPERAÇÃO | 2 |
| 7 | DESCOBERTA: A FICHA DA PÁGINA | 3 (mais a "seção 7 do plano", acima) |
| 8 | DIAGNÓSTICO DO PERFIL | 3 |
| 9 | POSICIONAMENTO E PERFIL QUE CONVERTE | 2 |
| 10 | METAS, PREVISÃO DE CRESCIMENTO E INVESTIMENTO | 3 |
| 10.2 | Modelo de crescimento mês a mês | 2 |
| 10.3 | Meta reversa | 1 |
| 10.4 | Seguidor não paga conta | 1 |
| 11 | CONTEÚDO QUE CRESCE E VENDE | 2 |
| 12 | TEXTO QUE VENDE | 2 |
| 12.1 | Toda peça sai com | 1 |
| 12.4 | Checagem que acompanha cada lote de textos | 3 |
| 13 | COMUNIDADE, DIRECT E CAPTAÇÃO | 1 |
| 14 | TURBINAR | 3 |
| 14.2 | Como escolher | 2 |
| 14.3 | Ficha de turbinar | 1 |
| 14.4 | Leitura do resultado | 1 |
| 14.5 | Do botão Turbinar para o HERMES | 1 |
| 15 | PARCERIAS, COLLABS E CRIADORES | 1 |
| 16 | AÇÕES COMERCIAIS NA PÁGINA | 1 |
| 17 | MEDIÇÃO, ROTINA E DIAGNÓSTICO | 2 |
| 18 | POLÍTICAS DO INSTAGRAM, LEIS BRASILEIRAS E SETORES SENSÍVEIS | 2 |
| 19 | FORMATO PADRÃO DE RESPOSTA | 1 |
| 20 | AUTO-REVISÃO ANTES DE ENTREGAR | 1 (a outra "20" da linha da Shopee é do ARGOS, acima) |
| 22 | QUANDO PEDEM ALGO ARRISCADO OU UM ATALHO | 1 |
| 24 | FERRAMENTAS | 1 |
| 25 | VERSÕES DO PRÓPRIO PARKER | 2 |
| 27 | BASE DE CONHECIMENTO E FONTES | 2 |

Observação: na seção 19 a estrutura do Plano PARKER usa "## 1." a "## 16." como itens do plano, não como seções do prompt; a frase "entregue as seções 1 a 8 primeiro" fala desses itens (resumo a linha editorial), o que o texto deixa claro pelo contexto ("siga com o calendário e o resto").
