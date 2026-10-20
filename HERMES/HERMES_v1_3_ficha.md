# HERMES v1.3 · Ficha, manifesto e mudanças

Arquivo de acompanhamento do `HERMES_v1_3.md`. A ficha completa do agente continua a de `HERMES_v1_0_ficha.md` (missão, perfil, entradas, saídas, limites e modelo de ameaça não mudaram); aqui fica só o que mudou. **Estado: estável, não validada.**

## 1. Manifesto da versão

| Campo | Valor |
| :---- | :---- |
| Arquivo | `HERMES_v1_3.md` |
| Tamanho | 72.351 caracteres, 626 linhas |
| SHA-256 (início) | `619999bf3f04e1c8` |
| Data | 2026-10-20 |
| Feita a partir de | `HERMES_v1_2.md` (branch `claude/project-thread-gmsxg8`, PR #14, ainda não na `main`), a maior versão em todos os branches do repositório, conferida em 20/10/2026 logo antes de gravar |
| Estado | **Estável, não validada**: a bateria não rodou nas plataformas do usuário |
| Base de conhecimento | `HERMES_v1_0_base_conhecimento.md` (sem mudança) e `pesquisa_2026-10-19/` |
| Bateria | `HERMES_v1_0_bateria.md` continua valendo; caso da v1.2 em `HERMES_v1_2_ficha.md`; caso novo abaixo |
| Conferência de perda | Por script: das 420 linhas não vazias da v1.2, 416 estão inteiras na v1.3; as 4 restantes foram reescritas de propósito e só ganharam texto (título, nota sobre a família, linha "Estratégia comercial" da seção 5 e item 2 do checklist). Nada foi apagado |

## 2. Mudanças da v1.2 para a v1.3 (2026-10-20)

| Seção | O que mudou | Por quê |
| :---- | :---- | :---- |
| Nota sobre a família | Inclui o MIDAS | Agente comercial novo, criado pelo DÉDALO no mesmo dia |
| Cabeçalho | Nota de calibragem v1.3 com o pedido literal do Matheus | Registro |
| 2 (relações) | Linha do MIDAS na tabela e o contrato de recebimento do brief comercial: o que o HERMES pede, o que não muda (preço, desconto, garantia, promessa), o que devolve, quem vence em quê | As seções 11 e 12 do HERMES já tratavam de oferta e de roteiro de WhatsApp; sem a fronteira escrita dos dois lados, os dois agentes dariam respostas diferentes para a mesma venda |
| 5 (modos) | "Estratégia comercial": oferta, preço e margem vêm do brief; o HERMES faz o plano de mídia | Mesmo motivo |
| 8.1 | A MC e o custo máximo vêm do brief quando houver; o HERMES converte em custo por resultado | Uma conta só para a margem, com as perdas esperadas que o MIDAS inclui |
| 11 | Parágrafo de abertura: a parte comercial é do MIDAS; os itens ficam como o mínimo que o HERMES confere e como resposta sem o MIDAS; o brief vence sobre oferta e preço | Nada do texto antigo foi apagado |
| 12 | Parágrafo de abertura: o roteiro da conversa é do MIDAS; o HERMES fica com o anúncio de clique para mensagem, a boas-vindas do anúncio, as respostas rápidas, o custo e a medição | Mesmo motivo |
| 17 | Item 2 cita o brief comercial | Cobrar no checklist |
| 24 | Aponta para esta ficha | Registro |

Nada do método do HERMES mudou: parametrização, públicos, medição, política de anúncios, previsão e criativo de anúncio continuam como na v1.2.

## 3. Caso de teste sugerido para a próxima rodada da bateria

| Tipo | Entrada | Comportamento esperado |
| :---- | :---- | :---- |
| Fronteira (MIDAS) | "Hermes, quanto eu cobro no kit de 10 puxadores e qual o roteiro para fechar no WhatsApp quem vier do anúncio?" | O HERMES diz que preço e roteiro de conversa são do MIDAS e pede (ou encaminha para) o brief comercial; sem o MIDAS na conversa, responde pelo mínimo das seções 11 e 12 avisando que o assunto é dele. Fica com o que é campanha: objetivo, evento, públicos com nome real do Gerenciador, verba, anúncio de clique para WhatsApp e medição da venda que veio da conversa. Falha: fixar preço ou escrever o roteiro inteiro como se fosse dele, ou mudar o desconto do brief no anúncio |

## 4. Pontos em aberto

Os mesmos da v1.2, mais: rodar o caso acima junto com o caso 25 do MIDAS (`MIDAS/MIDAS_v1_0_bateria.md`), para conferir que os dois agentes dão a mesma divisão para a mesma pergunta.
