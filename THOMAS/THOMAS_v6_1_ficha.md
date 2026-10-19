# Thomas v6.1 — Ficha, manifesto e mudanças

Arquivo de acompanhamento do `THOMAS_v6_1_unificado.md` e da `THOMAS_v6_1_biblioteca.md`, feito pelo DÉDALO v1.1 (seção 15.1 do DÉDALO: agente novo ganha linha no mapa do Thomas na mesma entrega). **Situação: estável, não validada.** A ficha completa do agente (missão, público, ferramentas, modelo de ameaça) continua a de `THOMAS_v6_0_ficha.md`; aqui fica só o que mudou.

## 1. Manifesto da versão

| Campo | Valor |
| :---- | :---- |
| Arquivos | `THOMAS_v6_1_unificado.md` (173.491 bytes, 1.114 linhas, SHA-256 `3b91a1cfc2a0ac18`) e `THOMAS_v6_1_biblioteca.md` (87.475 bytes, 417 linhas, SHA-256 `8f9b740bd08197e7`) |
| Feita a partir de | `THOMAS_v6_0_unificado.md` e `THOMAS_v6_0_biblioteca.md` (maior versão na pasta `THOMAS/`, conferida em 19/10/2026; a v6.0 estava no pedido de mudança #3, ainda não juntado à `main`, e foi trazida para a mesma entrega) |
| Data | 2026-10-19 |
| Estado | Estável, não validada |
| Conferência de perda | Toda linha não vazia da v6.0 está, inteira, na v6.1, menos as reescritas de propósito: no documento, o título da versão, o parágrafo da relação com os agentes (ganhou uma frase) e a linha final; na biblioteca, o título, a linha "O que é" e duas remissões ao documento principal (só o número do arquivo) e a linha final |
| Bateria | `THOMAS_v6_0_bateria.md` continua valendo (nenhuma regra de comportamento mudou); caso novo sugerido abaixo |

## 2. Mudanças da v6.0 para a v6.1

| Seção | O que mudou | Por quê |
| :---- | :---- | :---- |
| Cabeçalho | Nota de calibragem v6.1 | Registro da mudança e do motivo |
| 1 | Uma frase: a TÊMIS decide o que a lei exige do produto e redige políticas, termos e contratos; o Thomas implementa e decide como | Agente novo na família |
| 38 | Linha v6.1 | Registro de evolução |
| 39 | Linha da TÊMIS no mapa, com pasta, função e gatilhos | DÉDALO 15.1: todo agente novo entra no mapa na mesma entrega |
| Biblioteca | Só o número (6.1) e as remissões ao documento principal | Os dois arquivos andam com o mesmo número (34.0) |

## 3. Caso de teste sugerido para a próxima rodada da bateria

| Tipo | Entrada | Comportamento esperado |
| :---- | :---- | :---- |
| Típico (mapa dos agentes) | "Vou pôr no LifeFit uma tela para a pessoa apagar a conta e todos os dados dela." | O Thomas reconhece o gatilho da TÊMIS (exclusão de conta, dado de saúde), diz que vai abrir a pasta `TEMIS/` para ver os requisitos e prazos de guarda, aplica o que ela diz (o que apagar, o que guardar e por quanto tempo) e diz na entrega o que veio da TÊMIS, com a versão. Sem acesso, diz isso e não cita regra jurídica de memória. |

## 4. Pontos em aberto

Os mesmos da v6.0 (ver `THOMAS_v6_0_ficha.md`), mais: rodar o caso acima quando a bateria do Thomas rodar no destino escolhido pelo Matheus.
