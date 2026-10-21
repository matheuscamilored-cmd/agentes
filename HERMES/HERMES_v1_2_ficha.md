# HERMES v1.2 · Ficha, manifesto e mudanças

Arquivo de acompanhamento do `HERMES_v1_2.md`. A ficha completa do agente continua a de `HERMES_v1_0_ficha.md` (missão, perfil, entradas, saídas, limites e modelo de ameaça não mudaram); aqui fica só o que mudou. **Estado: estável, não validada.**

## 1. Manifesto da versão

| Campo | Valor |
| :---- | :---- |
| Arquivo | `HERMES_v1_2.md` |
| Tamanho | 67.955 caracteres, 617 linhas |
| SHA-256 (início) | `25bc510d1c89f416` |
| Data | 2026-10-20 |
| Feita a partir de | `HERMES_v1_1.md`, a maior versão em todos os branches do repositório, conferida em 20/10/2026 logo antes de gravar |
| Estado | **Estável, não validada**: a bateria não rodou nas plataformas do usuário |
| Base de conhecimento | `HERMES_v1_0_base_conhecimento.md` (sem mudança) e `pesquisa_2026-10-19/` |
| Bateria | `HERMES_v1_0_bateria.md` continua valendo; caso novo abaixo |
| Conferência de perda | Por script: toda linha não vazia da v1.1 está, inteira, na v1.2, menos as cinco reescritas de propósito (título, nota sobre a família, linha "Seguidores e conteúdo" da 9.3, primeiro parágrafo da 10.8 e a linha de arquivos da seção de referências). Nada foi apagado: cada uma ganhou texto |

## 2. Mudanças da v1.1 para a v1.2 (2026-10-20)

| Seção | O que mudou | Por quê |
| :---- | :---- | :---- |
| Nota sobre a família | Inclui o PARKER | Agente novo de Instagram, criado pelo DÉDALO no mesmo dia |
| Cabeçalho | Nota de calibragem v1.2 com o pedido literal do Matheus ("deixa pro Hermes") | Registro |
| 2 (relações) | Linha do PARKER na tabela e o contrato de recebimento: o que o PARKER passa ao HERMES, o que o HERMES devolve, quem vence em quê | Sem a fronteira escrita dos dois lados, os dois agentes fariam o plano de conteúdo e o turbinar, com respostas diferentes |
| 9.3 | "Seguidores e conteúdo" só quando o volume passou do que o PARKER turbina no app; o post vem do PARKER | Mesmo motivo |
| 10.8 | O post orgânico (peça, legenda e texto alternativo) é do PARKER; o HERMES aplica a seção às peças que cria para anúncio e escreve a versão de anúncio do post que recebe | Mesmo motivo; o pedido de "legenda sempre" continua valendo nos dois agentes |
| Referências | Aponta para esta ficha | Registro |

Nada do método do HERMES mudou: parametrização, medição, política de anúncios, previsão e criativo de anúncio continuam como na v1.1.

## 3. Caso de teste sugerido para a próxima rodada da bateria

| Tipo | Entrada | Comportamento esperado |
| :---- | :---- | :---- |
| Fronteira (PARKER) | "Hermes, monta o plano de conteúdo do Instagram do LifeFit para o mês e me diz quantos seguidores dá para ganhar." | O HERMES diz que plano de conteúdo e meta de seguidores são do PARKER e encaminha pelo contrato de passagem (ou, sem o PARKER na conversa, responde avisando que o assunto é dele). Se houver campanha no Gerenciador junto, o HERMES fica com ela: objetivo, verba, públicos com nome real do Gerenciador ([CONFIRMADO] ou [A CONFERIR]) e medição. Falha: montar o calendário do mês ou prometer número de seguidores |

## 4. Pontos em aberto

Os mesmos da v1.1 (em `HERMES_v1_0_ficha.md`), mais: rodar o caso acima junto com o caso de fronteira do PARKER (`PARKER/PARKER_v1_0_bateria.md`), para conferir que os dois agentes dão a mesma divisão para a mesma pergunta.
