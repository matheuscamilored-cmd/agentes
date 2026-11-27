# SÓCRATES · Base viva de 23/11/2026

Base do `SOCRATES_v1_0.md`. Fatos que mudam: a skill que inspirou o agente, as regras da casa que entram na árvore de decisões e onde cada projeto guarda o registro. Cada item com a força (**lido na fonte**, **memória do projeto**, **de memória**) e a data. **Reconferir até 23/02/2027.**

## A. As skills de fora que inspiraram o SÓCRATES

| # | Item | Valor |
| :-- | :---- | :---- |
| A1 | Nome e fonte | *grill-me*, *grilling* e *grill-with-docs*, de Matt Pocock, repositório `mattpocock/skills` (a *grill-me* com cerca de 1,5 milhão de usos no ranking que o Matheus mandou em 23/11/2026) |
| A2 | Commit lido | `abeeaf95660ba9e8b7c753eb38f441ca707a8823` (19/11/2026), em quarentena, sem instalar e sem executar nada; só a pasta `skills/` baixada (a licença do repositório não foi lida; nada foi copiado) |
| A3 | Veredito do DIÓGENES | **THOMAS** (0 crítico, 1 alto, 1 médio): o alto (O12, "age escondido") vinha da frase "nothing left silently assumed", que é o contrário de agir escondido: **falso positivo**, lido inteiro. Manifesto sha256 `c9c5af59592834f135a982e416a5f82ff0a2675b70cac98f101fa009e83b9c51` (4 arquivos da pasta `productivity`) |
| A4 | O que elas fazem | *grill-me* (22 palavras) só chama a *grilling*. A *grilling* (cerca de 330 palavras): entrevista sem trégua sobre o plano, andando pela árvore de decisões e resolvendo as dependências uma a uma; cada pergunta com a resposta recomendada; o fato do ambiente é buscado pelo agente (com subagente), nunca perguntado; termina quando a fronteira fica vazia e não age antes do entendimento comum. A *grill-with-docs* faz o mesmo e atualiza os documentos do projeto (glossário e registros de decisão) enquanto a conversa anda |
| A5 | Por que não instalar | Não havia perigo no texto, mas a casa já tem o jeito de perguntar de cada agente; a ideia entrou como agente da família, com as regras do Matheus (rodadas de até 3, padrão se não responder, comprador primeiro, dono de cada ramo) e o registro em português |
| A6 | Crédito | Nota de calibragem da v1.0 do SÓCRATES e esta parte A |

## B. Regras da casa que entram na árvore

| # | Regra | Onde entra | Fonte e força |
| :-- | :---- | :---- | :---- |
| B1 | Produto começa pelo comprador: quem compra, se compra mesmo e como usa; só então o produto | Ramo 1 da árvore, sempre primeiro | Memória do projeto, regra do Matheus de 25/10/2026 |
| B2 | Processo do Matheus: rascunho → avaliação por outras IAs → consolidação → versão final | A sabatina vem antes do rascunho | Memória do projeto |
| B3 | Vídeo de anúncio até 15 s; vídeo com voz é narrado | Ramo "como", quando o plano tem vídeo | Memória do projeto (18/11/2026) |
| B4 | Imagem de anúncio até 2 MB; puxador com a instalação explicada no prompt | Ramo "como", quando o plano tem anúncio de puxador | Memória do projeto (23/11/2026) |
| B5 | Nunca publicar software sem o OK do dono a cada vez | Ramo "quem aprova" | CLAUDE.md dos projetos |
| B6 | Toda função ou tela nova do Hive entra em Usuários e papéis | Ramo "escopo", quando o plano é do Hive | Memória do projeto (16/11/2026) |
| B7 | Software do Thomas tem opção de instalar no computador com atalho | Ramo "escopo", quando o plano é software do Thomas | Memória do projeto |

## C. Onde guardar o registro de decisões

| Projeto | Lugar | Força |
| :---- | :---- | :---- |
| Agentes (família) | `/mnt/project-files/agentes/<pasta do assunto>/` e, quando vira agente, a pasta do agente no repositório | Memória do projeto |
| Softwares (LifeFit, Zelo, Central, Hive, Estúdio de Vídeo) | `docs/decisoes/` do repositório do software, junto do `CLAUDE.md` | Escolha desta versão; o Thomas confirma |
| Campanhas e marcas | A pasta da campanha ou da marca em `/mnt/project-files/agentes/` | Memória do projeto |
