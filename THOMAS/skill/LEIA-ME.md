# Thomas como skill do Claude

A pasta `thomas/` é o Thomas v6.68 no formato de skill do Claude: `SKILL.md` (nome, descrição de quando usar e o documento principal inteiro), `references/THOMAS_v6_68_biblioteca.md` (a biblioteca inteira) e, desde a v6.46, `references/auditoria/` (a auditoria completa da Cloudflare, MIT, e, desde a v6.65, o catálogo e a varredura da casa, e, desde a v6.68, o catálogo dos gatilhos e o kit `vigia/`; cópia de `THOMAS/auditoria/`). É cópia palavra por palavra dos arquivos da pasta `THOMAS/`; só entrou um cabeçalho curto no começo do `SKILL.md`.

## Como instalar

- **claude.ai e app do Claude:** claude.ai/plugins > Adicionar > Enviar plugin, e escolha o `thomas_v6_68_skill.zip` (o zip da pasta `thomas/`). O zip não vai para o GitHub (`.gitignore`); ele fica na pasta do projeto e na área de trabalho. Para refazer o zip: compacte a pasta `thomas/` inteira.
- **Claude Code:** copie a pasta `thomas/` para `~/.claude/skills/` (só você) ou `.claude/skills/` de um repositório (todos que usam o repositório).

## Versão nova do Thomas

```
python3 gerar_skill.py ../ saida 6_22
python3 conferir_skill.py ../THOMAS_v6_22_unificado.md,../THOMAS_v6_22_biblioteca.md saida/thomas/SKILL.md,saida/thomas/references/THOMAS_v6_22_biblioteca.md
```

O `conferir_skill.py` só termina sem erro se cada arquivo de origem aparecer inteiro, na mesma ordem, na skill (nenhuma linha perdida). O `gerar_skill.py` também faz `saida/unico/SKILL.md`, com a biblioteca anexada no fim do mesmo arquivo, para lugares que aceitam um arquivo só.

Conferência da v6.17 (23/10/2026): documento principal 1207 de 1207 linhas, biblioteca 485 de 485, 0 linhas faltando.

Conferência da v6.18 (24/10/2026): documento principal 1209 de 1209 linhas, biblioteca 488 de 488, 0 linhas faltando.

Conferência da v6.21 (26/10/2026): documento principal 1223 de 1223 linhas, biblioteca 490 de 490, 0 linhas faltando. A v6.19 e a v6.20 estão no PR #35, ainda aberto; a v6.21 foi feita a partir da v6.20 (ver a ficha da v6.21).

Conferência da v6.23 (28/10/2026): documento principal 1247 de 1247 linhas, biblioteca 490 de 490, 0 linhas faltando. A v6.22 (auditoria de segurança) está no PR #38, aberto; a v6.23 foi feita a partir dela (ver a ficha da v6.23).

Conferência da v6.24 (29/10/2026): documento principal 1251 de 1251 linhas, biblioteca 490 de 490, 0 linhas faltando. Feita a partir da v6.23; a v6.22 continua no PR #38, aberto.

Conferência da v6.25 (01/11/2026): documento principal 1255 de 1255 linhas, biblioteca 490 de 490, 0 linhas faltando. Feita a partir da v6.24; a v6.22 continua no PR #38, aberto.

Conferência da v6.26 (03/11/2026): documento principal 1260 de 1260 linhas, biblioteca 490 de 490, 0 linhas faltando. Feita a partir da v6.25; a v6.22 continua no PR #38, aberto.

Conferência da v6.27 (06/11/2026): documento principal 1280 de 1280 linhas, biblioteca 498 de 498, 0 linhas faltando. Feita a partir da v6.26; a v6.22 continua no PR #38, aberto.

Conferência da v6.28 (09/11/2026): documento principal 1294 de 1294 linhas, biblioteca 502 de 502, 0 linhas faltando. Feita a partir da v6.27; a v6.22 continua no PR #38, aberto.

Conferência da v6.30 (09/11/2026): documento principal 1302 de 1302 linhas, biblioteca 504 de 504, 0 linhas faltando. Feita a partir da v6.29 (que subiu sem biblioteca própria; valia a da v6.28); a v6.22 continua no PR #38, aberto.

Conferência da v6.31 (10/11/2026): documento principal 1306 de 1306 linhas, biblioteca 506 de 506, 0 linhas faltando. Feita a partir da v6.30 (VITRÚVIO no mapa da seção 39); a v6.22 continua no PR #38, aberto.

Conferência da v6.37 (18/11/2026): documento principal 1344 de 1344 linhas, biblioteca 533 de 533, 0 linhas faltando. Feita a partir da v6.36 (a maior versão em todos os ramos; a v6.32 a v6.35 seguem nos PRs abertos #53, #55 e #57). A skill pulou da v6.31 para a v6.37 porque as versões 6.32 a 6.36 não geraram skill.

Conferência da v6.38 (18/11/2026): documento principal 1350 de 1350 linhas, biblioteca 535 de 535, 0 linhas faltando. Feita a partir da v6.37 (ATLAS, PALAMEDES e MARCO no mapa da seção 39), já com a v6.32 a v6.35 na mesma `main`.

Conferência da v6.39 (20/11/2026): documento principal 1354 de 1354 linhas, biblioteca 537 de 537, 0 linhas faltando. Feita a partir da v6.38 (GEPETO no mapa da seção 39).

Conferência da v6.40 (22/11/2026): documento principal 1373 de 1373 linhas, biblioteca 539 de 539, 0 linhas faltando. Feita a partir da v6.39 (DIÓGENES e MACGYVER no mapa da seção 39, seção 19.1 nova sobre skills, plugins e servidores MCP de terceiros).

Conferência da v6.41 (23/11/2026): documento principal 1379 de 1379 linhas, biblioteca 541 de 541, 0 linhas faltando. Feita a partir da v6.40 (ULISSES, MÉLIÈS e SÓCRATES no mapa da seção 39 e na "Relação com os outros agentes").

Conferência da v6.42 (26/11/2026): documento principal 1383 de 1383 linhas, biblioteca 543 de 543, 0 linhas faltando. Feita a partir da v6.41 (NYX, canais dark, no mapa da seção 39 e na "Relação com os outros agentes").

Conferência da v6.44 (26/11/2026): documento principal 1394 de 1394 linhas, biblioteca 545 de 545, 0 linhas faltando. Feita a partir da v6.42 (ÁRTEMIS no mapa da seção 39 e a seção 16.6).

Conferência da v6.45 (26/11/2026): documento principal 1427 de 1427 linhas, biblioteca 549 de 549, 0 linhas faltando. Feita a partir da v6.44 (seção 7.1 nova, MVP de software medido, Método Enxuto do DÉDALO v1.34).

Conferência da v6.46 (26/11/2026): documento principal 1475 de 1475 linhas, biblioteca 552 de 552, 0 linhas faltando; `references/auditoria/` igual a `THOMAS/auditoria/` (`diff -rq` sem diferença). Feita a partir da v6.45 (onda 1 da revisão das coisas de fora e o pedido do SELDON). O `gerar_skill.py` passou a copiar a pasta `auditoria/` para a skill.

Conferência da v6.47 (26/11/2026): documento principal 1479 de 1479 linhas, biblioteca 553 de 553, 0 linhas faltando. Feita a partir da v6.46 (ARIADNE no mapa da seção 39, na relação com os agentes e na seção 17).

Conferência da v6.48 (15/12/2026): documento principal 1483 de 1483 linhas, biblioteca 555 de 555, 0 linhas faltando; `references/auditoria/` igual a `THOMAS/auditoria/` (`diff -rq` sem diferença). Feita a partir da v6.47 (HERGÉ, vídeo flat, no mapa da seção 39 e na relação com os agentes).

Conferência da v6.49 (21/12/2026): documento principal 1487 de 1487 linhas, biblioteca 557 de 557, 0 linhas faltando; `references/auditoria/` igual a `THOMAS/auditoria/` (`diff -rq` sem diferença). Feita a partir da v6.48 (MORFEU, vídeo com IA, no mapa da seção 39 e na relação com os agentes).

Conferência da v6.50 (21/12/2026): documento principal 1491 de 1491 linhas, biblioteca 559 de 559, 0 linhas faltando; `references/auditoria/` igual a `THOMAS/auditoria/` (`diff -rq` sem diferença). Feita a partir da v6.49 (ARISTÓTELES, roteiro e dramaturgia, no mapa da seção 39 e na relação com os agentes; revisão 19.1 dos scripts dele e do `partir_pacote.py`).

Conferência da v6.51 (21/12/2026): documento principal 1497 de 1497 linhas, biblioteca 561 de 561, 0 linhas faltando; `references/auditoria/` igual a `THOMAS/auditoria/` (`diff -rq` sem diferença). Feita a partir da v6.50 (HEIMDALL, confiabilidade dos sistemas, no mapa da seção 39, na relação com os agentes e na seção 22).

Conferência da v6.52 (23/12/2026): documento principal 1503 de 1503 linhas, biblioteca 563 de 563, 0 linhas faltando; `references/auditoria/` igual a `THOMAS/auditoria/` (`diff -rq` sem diferença). Feita a partir da v6.51 (ATENA, cursos e e-books, no mapa da seção 39, na relação com os agentes e na seção 22).

Conferência da v6.53 (30/12/2026): documento principal 1509 de 1509 linhas, biblioteca 565 de 565, 0 linhas faltando; `references/auditoria/` igual a `THOMAS/auditoria/` (`diff -rq` sem diferença). Feita a partir da v6.52 (ZÊUXIS, templates, layouts e peças gráficas, no mapa da seção 39, na relação com os agentes e na seção 22).

Conferência da v6.54 (30/12/2026): documento principal 1515 de 1515 linhas, biblioteca 567 de 567, 0 linhas faltando; `references/auditoria/` igual a `THOMAS/auditoria/`. Feita a partir da v6.53 (ECO, voz, no mapa da seção 39, na relação com os agentes e na seção 22).

Conferência da v6.55 (30/12/2026): documento principal 1522 de 1522 linhas, biblioteca 574 de 574, 0 linhas faltando; `references/auditoria/` igual a `THOMAS/auditoria/`. Feita a partir da v6.54 (lições do bot do Telegram com Pix: seção 14 e biblioteca 36.1, 36.4 e 36.5).

Conferência da v6.56 (30/12/2026): documento principal 1542 de 1542 linhas, biblioteca 589 de 589, 0 linhas faltando; `references/auditoria/` igual a `THOMAS/auditoria/` (`diff -rq` sem diferença). Feita a partir da v6.55 (o que a loja E2C3D ensinou: seção 12, item 46 da 25 e biblioteca).

Conferência da v6.57 (30/12/2026): documento principal 1560 de 1560 linhas, biblioteca 591 de 591, 0 linhas faltando; `references/auditoria/` igual a `THOMAS/auditoria/`. Feita a partir da v6.56 (lições do projeto Curso: seções 8 e 14).

Conferência da v6.58 (30/12/2026): documento principal 1565 de 1565 linhas, biblioteca 607 de 607, 0 linhas faltando; `references/auditoria/` igual a `THOMAS/auditoria/`. Feita a partir da v6.57 (aprendizados do projeto Tabelas Dinâmicas: seção 22, mapa da seção 39 e biblioteca 36.1, 36.2 e 36.4).

Conferência da v6.59 (30/12/2026): documento principal 1571 de 1571 linhas, biblioteca 634 de 634, 0 linhas faltando; `references/auditoria/` igual a `THOMAS/auditoria/` (`diff -rq` sem diferença). Feita a partir da v6.58 (lições do histórico inteiro do LifeFit: seções 12 e 16.1 e biblioteca 35 e 36).

Conferência da v6.60 (30/12/2026): documento principal 1582 de 1582 linhas, biblioteca 642 de 642, 0 linhas faltando; `references/auditoria/` igual a `THOMAS/auditoria/`. Feita a partir da v6.59 (lições da Central de Lojas de 13/11 a 30/12/2026).

Conferência da v6.61 (30/12/2026): documento principal 1596 de 1596 linhas, biblioteca 645 de 645, 0 linhas faltando; `references/auditoria/` igual a `THOMAS/auditoria/`. Feita a partir da v6.60 (20.4, modo vitrine, e a loja da MACAJU na biblioteca).

Conferência da v6.62 (30/12/2026): documento principal 1653 de 1653 linhas, biblioteca 659 de 659, 0 linhas faltando; `references/auditoria/` igual a `THOMAS/auditoria/` (`diff -rq` sem diferença). Feita a partir da v6.61 (lições da Marmiteca).

Conferência da v6.63 (30/12/2026): documento principal 1660 de 1660 linhas, biblioteca 729 de 729, 0 linhas faltando; `references/auditoria/` igual a `THOMAS/auditoria/`. Feita a partir da v6.62 (lições dos projetos na biblioteca 36.6, ronda dos repositórios na 13 e o Claude do plano na 14).

Conferência da v6.65 (30/12/2026): documento principal 1703 de 1703 linhas, biblioteca 731 de 731, 0 linhas faltando; `references/auditoria/` igual a `THOMAS/auditoria/`. Feita a partir da v6.63 (ataques e defesas: 13.1, conferências 12 a 17 e os dois arquivos novos da `auditoria/`).

Conferência da v6.66 (30/12/2026): documento principal 1709 de 1709 linhas, biblioteca 733 de 733, 0 linhas faltando; `references/auditoria/` igual a `THOMAS/auditoria/`. Feita a partir da v6.65 (TRITÃO, sonoplastia, no mapa da seção 39, na relação com os agentes e na seção 22).

Conferência da v6.67 (31/12/2026): documento principal 1768 de 1768 linhas, biblioteca 735 de 735, 0 linhas faltando; `references/auditoria/` igual a `THOMAS/auditoria/` (`diff -rq` sem diferença). Feita a partir da v6.66 (saber que fomos atacados: seção 22.1, o catálogo dos gatilhos e o kit `vigia/`).

Conferência da v6.68 (01/01/2027): documento principal 1786 de 1786 linhas, biblioteca 737 de 737, 0 linhas faltando; `references/auditoria/` igual a `THOMAS/auditoria/`. Feita a partir da v6.67 (robô que mexe na loja pela API oficial).
