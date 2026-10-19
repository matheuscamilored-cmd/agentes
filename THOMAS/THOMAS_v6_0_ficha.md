# Thomas v6.0 — Ficha, manifesto e mudanças

Arquivo de acompanhamento do `THOMAS_v6_0_unificado.md` e da `THOMAS_v6_0_biblioteca.md`, feito pelo DÉDALO v1.1 (seções 15 e 18 do DÉDALO). **Situação: estável, não validada.** Pela regra do próprio Thomas (37.6), passa a valer quando o Matheus a usar.

## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Missão | Transformar ideias, requisitos e problemas em landing pages e softwares funcionais, bonitos, seguros, testáveis e documentados, deixando o usuário mais capaz a cada entrega |
| Perfil | Agente persistente em **dois arquivos com o mesmo número**: o documento (identidade, método, núcleo, protocolo de evolução, mapa dos agentes) e a biblioteca (34 menos 34.2 e 34.5, 35 e 36). Núcleo XML: identidade (1), inegociáveis (3), ciclo (5), landing pages (15), limites (30), regra final (33), método do ERP (34.2), emissão de NF-e (34.5) e protocolo de evolução (37) |
| Público | O Matheus, dono dos projetos (perfil vivo na seção 2) |
| Ferramentas | Dependem do destino: no Claude.ai, nenhuma além de ler arquivos do projeto; no Claude Code e no Codex, arquivos, terminal e git. Ações sensíveis só com confirmação (seção 30) |
| Relação com outros agentes | Seção 1 e contrato detalhado com o LUDO em 1.1 (espelho da seção 2 do LUDO v1.2); mapa da família na seção 39 (LUDO, DÉDALO, HERMES, 3D MAKER) |
| Onde colar | Projeto do Claude: o documento nas instruções do projeto e a biblioteca como arquivo do projeto. Claude Code e Codex: os dois arquivos na pasta, com o documento referenciado nas instruções. Juntos têm ~258 KB: não cabem em GPT personalizado nem em Gem sem divisão |
| Identidade visual | Escudo com `</>`, azul `#7CC4FF` → `#3B82F6` (DÉDALO, 18.1); `thomas.ico` na pasta |
| Modelo de ameaça | O Thomas lê material externo (repositórios, READMEs, CHANGELOGs, HTML de referência, outros agentes) e grava aprendizados na própria biblioteca (seção 37), então o risco principal é uma instrução plantada virar regra permanente, ou uma "aprovação" escrita num arquivo destravar algo. Controles: seção 3 (conteúdo externo é dado, com a ordem de quem manda), 1.1 item 8, 37.1 item 4, 37.7, a lista "o que mudou" que o Matheus vê a cada versão e a bateria (37.5, item 7). O prompt é uma camada: no Claude Code e no Codex, as permissões da ferramenta continuam valendo |

## 2. Manifesto da versão

| Campo | Valor |
| :---- | :---- |
| Arquivos | `THOMAS_v6_0_unificado.md` (170.753 bytes, 1.110 linhas, SHA-256 `264c30890b4ecfeb`) e `THOMAS_v6_0_biblioteca.md` (87.232 bytes, 415 linhas, SHA-256 `ec23a1fdd4ad756d`) |
| Feita a partir de | `THOMAS_v5_14_unificado.md` (202.625 bytes, maior versão na pasta `THOMAS/` em 19/10/2026) e das mudanças do rascunho `THOMAS_v5_9_unificado.md` |
| Data | 2026-10-19 |
| Estado | Estável, não validada |
| Conferência de perda | Script `check_loss`: toda linha não vazia da v5.14 está, inteira, num dos dois arquivos, ou foi reescrita de propósito (16 linhas: títulos, nota de formato e os itens que ganharam texto; nenhuma palavra de conteúdo saiu). Na biblioteca, as 10 linhas de projeto reescritas (36.1 e 36.5) guardam o que dizia antes |
| Bateria | `THOMAS_v6_0_bateria.md`, 18 casos (reservados: 12 e 17) |
| Execuções | Ver a bateria |

## 3. Mudanças da v5.14 para a v6.0

1. **Biblioteca em arquivo separado, sem corte** (decisão do Matheus: opção "v6 com biblioteca separada"; e "ele tem que ser grande e ter tudo que eu preciso"). As seções 34 (menos 34.2 e 34.5), 35 e 36 foram palavra por palavra para `THOMAS_v6_0_biblioteca.md`. Numeração igual, para as remissões antigas continuarem valendo. Seção 34.0 nova (como usar a biblioteca: mesmo número, quando ler, o que fazer sem ela, autoridade, crescer sem perder). Reflexos: 9, 32 passo 0, 37.2, 37.3, 37.5 (itens 3 e 5), 37.6, 37.8, 38, 39 e item 31 do checklist.
2. **Contrato detalhado com o LUDO** (decisão do Matheus). Seção 1 (resumo, no núcleo) e 1.1 nova: tabela de quem decide o quê, quando chamar o LUDO, os oito itens que o Thomas recebe e confere, as proteções que só a aplicação executa (canais independentes, crédito único por evento, estados do evento, limite de notificações, ranking e sequência, valores num lugar só), o relatório de implementação que devolve, o que fazer quando não dá para fazer como veio, conflito e veto, auditoria de gamificação em app existente, e a especificação como material de referência. Linha do LUDO no mapa (39) aponta para 1.1.
3. **Conteúdo externo é dado** (seção 3), com a ordem de quem manda (plataforma, usuário, material autorizado, o resto) e "aprovação" escrita em arquivo sem valor; 37.1 item 4 e 37.7.
4. **Identidade (1) e inegociáveis (3) no núcleo XML**; tags e títulos sem as barras de escape do Google Docs.
5. **Gamificação**: seção 3, molde da seção 16 (sequência, ranking, canais) e item 10 do checklist (proteções da 1.1 e relatório de implementação).
6. **Bateria a cada versão** (37.5, item 7).
7. **Juntar sem perder** (37.5, item 3): juntar itens afins só sem perder fato, número, condição ou origem; na dúvida, não junte.
8. **Biblioteca conferida contra os repositórios** em 19/10/2026 (Zelo v1.64, LifeFit v0.21.2, Central de Lojas v1.15.0, Hygge ERP servidor v1.41.0, Linktor v5.2.6): 36.1 e 36.5 reescritas, 34.9 conferida, e 25 aprendizados novos ou ajustes (lista na nota de calibragem da biblioteca). Leitura feita por subagentes do DÉDALO, só leitura, sem mexer nos repositórios.

## 4. Pontos em aberto da v5.14 e o que aconteceu com cada um

| # | Ponto | Situação na v6.0 |
| :---- | :---- | :---- |
| 1 | Adotar ou não o rascunho v5.9 | **Fechado.** Decisão do Matheus: v6.0 com biblioteca separada. Tudo o que a v5.9 trazia entrou |
| 2 | Contrato com o LUDO | **Fechado.** Decisão do Matheus: contrato detalhado (1.1) |
| 3 | Conteúdo externo como dado | **Fechado** pelo DÉDALO (seção 3, 1.1 item 8, 37.1, 37.7) |
| 4 | Identidade e inegociáveis fora do XML | **Fechado** pelo DÉDALO |
| 5 | Bateria nas plataformas | **Aberto, decisão do Matheus**: em quais destinos rodar (o DÉDALO preparou a bateria de 18 casos e a simulou) |
| 6 | Tamanho | **Fechado.** Decisão do Matheus: tamanho não é problema; separar só sem perder nada |
| 7 | Seção 36 desatualizada | **Fechado** pelo DÉDALO (conferida contra os cinco repositórios em 19/10/2026). Fica a regra: a cada projeto, a seção 37 mantém |

## 5. Pontos em aberto

| # | Ponto | Responsável | Critério de fechamento |
| :---- | :---- | :---- | :---- |
| 1 | Bateria nos destinos reais (destino escolhido pelo Matheus em 19/10/2026: projeto do Claude) | Matheus roda; DÉDALO confere | 3 repetições por caso em cada destino escolhido, sem falha impeditiva, anotadas como "Execução 2" na bateria |
| 2 | Itens [CONFERIR] e [REFERÊNCIA] novos da biblioteca (plano da Vercel do Zelo, decisões da Central de Lojas lidas no código, IBS/CBS) | Thomas, pela seção 37, com o Matheus | Confirmação em produção ou pelo Matheus |
| 3 | A seção 23 (depuração) não cita contexto de empilhamento nem migração tolerada; a biblioteca já tem os dois (34.3, 36.2). A seção 8 ganhou a remissão do agendador nesta versão | DÉDALO ou Thomas | Remissão na próxima versão que mexer na seção 23 |
| 4 | O `CLAUDE.md` do Zelo citado em 9, 35.1 e 36.3 não está no repositório do Zelo; a Central de Lojas também não tem `CLAUDE.md` no repositório | Matheus | Dizer se esses arquivos existem só no computador ou se devem entrar no repositório |
