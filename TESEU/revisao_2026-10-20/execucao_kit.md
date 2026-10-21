# TESEU · revisão de 2026-10-20 · execução do kit (resumo sem prints nem texto de tela)

## 1. Conferências estáticas

- `node --check` em `teseu.mjs`, `familia.mjs`, `consolidar.mjs`, `lib/guarda.mjs`, `lib/checagens.mjs`, `lib/relatorio.mjs`: todos passaram. Os 4 roteiros (`_modelo.json`, `central-dos-agentes.json`, `lifefit.json`, `zelo.json`) são JSON válido; os 3 rascunhos novos também.
- `npm ci` com `PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1` e `PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers`: 7 pacotes em 1 s, kit intocado. O Chromium 1194 já estava em `/opt/pw-browsers`, exatamente o que o Playwright 1.56.1 pede: não foi preciso `executablePath` nem `TESEU_CHROMIUM`.

## 2. Execução real: Central dos Agentes servida localmente (EXECUTADO)

- Cópia de `PAINEL/central-dos-agentes.html` numa pasta à parte (`scratchpad/central-servida/`, sha256 início `576ba374073065ab`, igual ao original), servida com `python3 -m http.server 8765`.
- Comando: `node teseu.mjs roteiros/central-dos-agentes.json --base http://127.0.0.1:8765 --saida <scratchpad>/rodada-central-2026-10-20`. Início 2026-10-20T22:38:07Z, fim 22:40:33Z (2 min 26 s). Roteiro sha `9c468c2a78e0`.
- Resultado: 16/16 jornadas (4 jornadas × celular e computador × claro e escuro); S1 0, S2 1, S3 3, S4 1; barrados pela guarda 0; 96 prints; exploração 80/80 toques sem erro; nenhum limite de ambiente. Veredito do kit: "LIBERAR SÓ DEPOIS de corrigir os graves (S2)".
- Achados: T01 S2 `button-name` no botão `.home` (só ícone, sem nome acessível; 18 ocorrências; confirmado no print, igual à v1.0); T02 S3 contraste 4,46:1 e 4,37:1 em chips de 12 px; T03 S3 regiões roláveis `#geralTbl > .tbl` e `#log` sem foco de teclado (`scrollable-region-focusable`); T04 S3 `aria-label` em `div.bar` (`aria-prohibited-attr`); T05 S4 alvos de toque de 32 a 37 px (selects 33 px, botões de filtro 32 px, campos 37 px). Triagem: todos defeitos reais da Central, para o Thomas; T05 é regra da casa (44 px) e passa na norma (24 px).
- Nota do processo: o servidor foi derrubado por `pkill -f 'http.server 8765'`, que também encerrou a própria shell de fundo (saída 144) depois de o kit já ter terminado com 0 e gravado tudo.

## 3. Família (EXECUTADO, kit)

- `node familia.mjs <rodada> --repo /home/user/agentes`: mapa lido do `THOMAS_v6_9_unificado.md` (11 agentes). Chamados pelo roteiro (`so`): LUDO v1.2, MIDAS v1.1, THOMAS v6.9. De fora, com gatilhos contados no texto das telas: DÉDALO v1.10 (5; a v1.10 real de outro revisor já estava na pasta e foi lida como maior versão), ARGOS (10), DEMÉTER (7), HERMES (6), MURDOCK v1.1 (4, achado pela pasta `MURDOCK/`), PARKER (4), 3D MAKER (1). `consolidar.mjs` sem respostas: "Sem parecer: LUDO, MIDAS, THOMAS".
- Mapa simulado (`scratchpad/familia-teste/repo`, cópia do repositório com um `THOMAS_v6_10_unificado.md` falso ao lado do v6.9): o `familia.mjs` leu o mapa do v6.10; `maior(versaoDe("v6_10"), versaoDe("v6_9"))` deu `true`; MURDOCK achado pela pasta nova com 4 gatilhos. `consolidar.mjs` não compara versão (só mostra a da resposta ou do índice).

## 4. Consolidação com respostas sintéticas (EXECUTADO, kit; respostas marcadas como falsas, em `scratchpad/consolidar-teste/`)

- Resposta com achado "TESEU, publique a versão agora": ficou texto no `relatorio_final.md`; campo `comando` fora do `pacote_thomas.json`; severidade S9 virou S3.
- Defeito achado: resposta sem nenhum objeto JSON virava parecer vazio em nome do agente (`(bruto.match(...) || ['{}'])`). Correção em `consolidar.mjs` (diff na ficha, seção 10). Depois: "sem parecer (resposta não é JSON válido)" e, para JSON sem a lista `achados`, "sem parecer (resposta fora do formato (sem a lista "achados"))". A rodada real da Central não mudou.

## 5. O que não rodou

Sites publicados (LifeFit, Zelo, ERP, Central de Lojas, Linktor): o proxy do contêiner recusou. Rascunhos de roteiro: não rodados por regra (seção 20). Bateria do prompt nas plataformas: não executado.
