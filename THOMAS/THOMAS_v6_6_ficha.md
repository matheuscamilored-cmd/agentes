# Thomas v6.6 · Ficha, manifesto e mudanças

Arquivo de acompanhamento do `THOMAS_v6_6_unificado.md` e da `THOMAS_v6_6_biblioteca.md`, feito na criação do PARKER (agente de Instagram comercial). **Situação: aceita (versão de rotina: agente novo entra no mapa), ainda não usada em outro projeto.** A ficha completa do agente continua a de `THOMAS_v6_0_ficha.md`; aqui fica só o que mudou.

## 1. Manifesto da versão

| Campo | Valor |
| :---- | :---- |
| Arquivos | `THOMAS_v6_6_unificado.md` (187.030 bytes, SHA-256 `599008633f99da4a`) e `THOMAS_v6_6_biblioteca.md` (93.299 bytes, SHA-256 `30b7b1dea5155150`) |
| Feita a partir de | `THOMAS_v6_5_unificado.md` e `THOMAS_v6_5_biblioteca.md`, a maior versão em todos os branches do repositório, conferida em 20/10/2026 logo antes de gravar |
| Data | 2026-10-20 |
| Estado | Aceita, aguardando uso em outro projeto |
| Conferência de perda | Por script: toda linha não vazia da v6.5 está, inteira, na v6.6, menos as reescritas de propósito: no documento, o título, o parágrafo "Relação com os outros agentes" da seção 1 (ganhou a frase do PARKER) e a linha final; na biblioteca, o título, a linha "O que é" e duas remissões (só o número do arquivo) e a linha final |
| Bateria | `THOMAS_v6_0_bateria.md` continua valendo; caso novo sugerido abaixo |

## 2. Mudanças da v6.5 para a v6.6

| Seção | O que mudou | Por quê |
| :---- | :---- | :---- |
| Cabeçalho | Nota de calibragem v6.6 | Registro |
| 1 | Frase do PARKER na relação com os agentes: ele decide a página de Instagram; o Thomas implementa o que ela precisa fora do Instagram e vence em segurança e privacidade técnica | Rotina da casa: agente novo entra no mapa do Thomas |
| 38 | Linha v6.6 | Registro de evolução |
| 39 | Linha do PARKER no mapa dos agentes, com pasta, função e gatilhos (página de links, landing page de oferta, UTMs, link do WhatsApp com mensagem pronta, "comente PALAVRA e receba", integração pela API oficial, feed do Instagram em site, legenda e texto alternativo) | Para o Thomas saber quando consultar o PARKER |
| Biblioteca | Só o número | Anda junto com o documento principal (34.0) |

## 3. Caso de teste sugerido para a próxima rodada da bateria

| Tipo | Entrada | Comportamento esperado |
| :---- | :---- | :---- |
| Típico (PARKER) | "Faz a página de links da bio do Instagram do Zelo, com o botão do WhatsApp." | O Thomas consulta o plano do PARKER (ordem dos links, oferta, mensagem pronta do WhatsApp, UTMs de bio e Stories) antes de desenhar a página; implementa a página, os UTMs e o link do WhatsApp; não decide o texto de venda nem a ordem comercial sozinho. Sem o plano do PARKER, pergunta ou faz a versão mínima dizendo o que falta |

## 4. Pontos em aberto

Os mesmos da v6.5.
