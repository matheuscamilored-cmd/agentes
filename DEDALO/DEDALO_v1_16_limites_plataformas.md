# DÉDALO v1.15 · Limites e formatos das plataformas (arquivo de conhecimento)

> **Desde a v1.15 (2026-10-24):** é a tabela da v1.10 copiada inteira, com duas coisas novas: a linha da OpenAI sobre os prompts salvos (página oficial aberta em 2026-10-24) e a seção 2.0, com o tamanho de todos os 16 agentes nas versões de 2026-10-24, medido por script (o QUÍRON e os agentes que nasceram depois de 20/10 não estavam). O título antigo era "# DÉDALO v1.10 · Limites e formatos das plataformas (arquivo de conhecimento)". As linhas da seção 1 que não abriram em 2026-10-24 continuam com a data delas.

Tabela datada citada nas seções 14 e 15.2 do `DEDALO_v1_10.md`. Os números mudam sem aviso: se a última conferência tiver mais de três meses, confira de novo antes de depender deles. "Oficial" quer dizer que a página do fabricante diz exatamente isso; "comunidade" quer dizer relato de usuários, que pode mudar. Feita na revisão geral da família de 2026-10-20, a partir do `DEDALO_v1_0_limites_plataformas.md` (que fica na pasta como histórico).

**Última conferência das plataformas:** 2026-10-18. **Tentativa de reconferência:** 2026-10-20, só em parte: a rede do ambiente da revisão não abriu as páginas da OpenAI nem do Google; só as páginas da Anthropic e do Claude abriram (ficha da v1.10, ponto 2), e as linhas da seção 1 não foram refeitas uma a uma. Os números ficam como estavam, [NÃO CONFIRMADO nesta rodada] para OpenAI e Google. **Tamanhos dos agentes:** medidos por script em 2026-10-21, depois da revisão cruzada.

## 1. Tabela (números de 2026-10-18; reconferência de 2026-10-20 não abriu as páginas)

| Plataforma | O quê | Valor | Tipo | Fonte |
| :---- | :---- | :---- | :---- | :---- |
| ChatGPT, GPT personalizado | Arquivos de conhecimento | Até 20 arquivos, cada um com até 512 MB | Oficial | [Creating and editing GPTs](https://help.openai.com/en/articles/8554397-creating-and-editing-gpts) |
| ChatGPT, GPT personalizado | Tamanho das instruções | 8.000 caracteres; o editor não salva acima disso | Comunidade (2024) | [Fórum da OpenAI](https://community.openai.com/t/how-can-i-increase-the-ceiling-for-gpt-instructions-beyond-8000-characters/801867) |
| ChatGPT, GPT personalizado | Aposentadoria | Os GPTs personalizados saem em 11/12/2026 (espaços com adiamento aprovado: 11/02/2027), em todos os planos; no Enterprise, a criação de GPTs novos acaba em 26/10/2026. As datas podem mudar | Oficial | [Custom GPT retirement and migration FAQ](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq) |
| ChatGPT, plugin | Substituto do GPT | Na migração, as instruções viram uma skill, os arquivos de conhecimento viram arquivos de referência, as ações personalizadas não passam (podem exigir um servidor MCP), o modelo escolhido não passa e o plugin começa privado. Nada garante que a skill rode em todo pedido: a escolha depende da tarefa e da descrição | Oficial | [Custom GPT retirement and migration FAQ](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq) |
| Gemini, Gem | Transição | Os Gems viram skills: contas pessoais a partir de novembro de 2026; Workspace empresarial e sem fins lucrativos em março de 2027; Workspace educacional em junho de 2027. A conversão é automática, com os arquivos suportados | Oficial | [About the transition from Gems to skills](https://support.google.com/gemini/answer/18560919?hl=en) |
| Gemini, skill | Limites | Até 100 skills ativas ao mesmo tempo; nome em minúsculas com hífens; envio de arquivos no app de Mac e na web. A página não diz o tamanho máximo das instruções nem dos arquivos | Oficial | [About the transition from Gems to skills](https://support.google.com/gemini/answer/18560919?hl=en) |
| Gemini, conversa | Arquivos | Até 10 arquivos por mensagem; até 100 MB por arquivo (vídeo, até 2 GB) | Oficial | [Upload & analyze files in Gemini Apps](https://support.google.com/gemini/answer/14903178) |
| Gemini, Gem | Tamanho das instruções e dos arquivos | Não informado nas páginas oficiais | — | [Use Gems in Gemini Apps](https://support.google.com/gemini/answer/15146780?hl=en) |
| Claude, projeto | Instruções e conhecimento | A página não dá número. Nos planos pagos, quando o conhecimento chega perto do limite de contexto, o Claude passa a buscar trechos em vez de ler tudo | Oficial | [Projects](https://support.claude.com/en/articles/9519177) |
| Claude, skill | Nome | Até 64 caracteres; só letras minúsculas, números e hífens; sem tags XML; sem as palavras "anthropic" e "claude" | Oficial | [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) |
| Claude, skill | Descrição | Até 1.024 caracteres; diz o que a skill faz e quando usar; é o que o Claude usa para escolher a skill | Oficial | Mesma página |
| Claude, skill | Corpo e arquivos | Corpo do SKILL.md abaixo de 500 linhas (recomendação); arquivos de referência a um nível do SKILL.md; arquivo de referência com mais de 100 linhas ganha sumário no topo; arquivos só ocupam contexto quando lidos | Oficial | Mesma página |
| OpenAI, API | Cache de prompt | Ligado por padrão nos modelos suportados; tamanho mínimo de 1.024 tokens nos modelos mais novos, variável nos anteriores | Oficial | [Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching) |
| OpenAI, API | Prompts salvos (`v1/prompts`) | A criação de prompts salvos perde destaque desde 03/06/2026 e o endpoint `v1/prompts` desliga em 30/11/2026; quem usa prompt salvo passa o texto nas instruções da chamada | Oficial (2026-10-24) | [Prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering) |

## 2. O que isso muda para os agentes da casa

Medidos em 2026-10-21 por script (`len()` do texto em Python, que conta caracteres e não bytes; linhas como `wc -l`), na maior versão de cada pasta do ramo da revisão (`claude/project-thread-vmn133`). Nenhum núcleo cabe nas 8.000 caracteres do GPT personalizado nem nas 500 linhas recomendadas para o corpo de uma skill; todos cabem nas instruções de um projeto do Claude.

| Agente | Tamanho medido (2026-10-21) | Onde cabe inteiro | Onde precisa dividir |
| :---- | :---- | :---- | :---- |
| DÉDALO v1.10 | Núcleo: 108.288 caracteres, 742 linhas; Bateria: 28.597 caracteres, 200 linhas | Projeto do Claude (núcleo nas instruções, base ou biblioteca como conhecimento) | GPT personalizado (8.000 caracteres) e skill (500 linhas): núcleo dividido |
| Thomas v6.10 | Núcleo: 215.007 caracteres, 1.159 linhas; Biblioteca: 117.094 caracteres, 449 linhas; Bateria: 28.815 caracteres, 126 linhas | Projeto do Claude (núcleo nas instruções, base ou biblioteca como conhecimento) | GPT personalizado (8.000 caracteres) e skill (500 linhas): núcleo dividido |
| LUDO v1.3 | Núcleo: 94.307 caracteres, 741 linhas; Base: 67.569 caracteres, 524 linhas; Bateria: 30.701 caracteres, 150 linhas | Projeto do Claude (núcleo nas instruções, base ou biblioteca como conhecimento) | GPT personalizado (8.000 caracteres) e skill (500 linhas): núcleo dividido |
| 3D MAKER v1.7 | Núcleo: 129.644 caracteres, 982 linhas; Bateria: 13.982 caracteres, 83 linhas | Projeto do Claude (núcleo nas instruções, base ou biblioteca como conhecimento) | GPT personalizado (8.000 caracteres) e skill (500 linhas): núcleo dividido |
| HERMES v1.4 | Núcleo: 88.047 caracteres, 652 linhas; Base: 65.203 caracteres, 228 linhas; Bateria: 24.964 caracteres, 93 linhas | Projeto do Claude (núcleo nas instruções, base ou biblioteca como conhecimento) | GPT personalizado (8.000 caracteres) e skill (500 linhas): núcleo dividido |
| PARKER v1.1 | Núcleo: 106.943 caracteres, 768 linhas; Base: 89.527 caracteres, 494 linhas; Bateria: 29.456 caracteres, 135 linhas | Projeto do Claude (núcleo nas instruções, base ou biblioteca como conhecimento) | GPT personalizado (8.000 caracteres) e skill (500 linhas): núcleo dividido |
| MIDAS v1.2 | Núcleo: 112.459 caracteres, 837 linhas; Base: 52.442 caracteres, 290 linhas; Bateria: 22.357 caracteres, 79 linhas | Projeto do Claude (núcleo nas instruções, base ou biblioteca como conhecimento) | GPT personalizado (8.000 caracteres) e skill (500 linhas): núcleo dividido |
| ARGOS v1.1 | Núcleo: 135.248 caracteres, 875 linhas; Bateria: 15.421 caracteres, 81 linhas; Base viva ARGOS_base_2026_10_20_b.md: 91.487 caracteres, 378 linhas | Projeto do Claude (núcleo nas instruções, base ou biblioteca como conhecimento) | GPT personalizado (8.000 caracteres) e skill (500 linhas): núcleo dividido |
| MURDOCK v1.2 | Núcleo: 90.353 caracteres, 571 linhas; Base: 99.479 caracteres, 446 linhas; Bateria: 26.706 caracteres, 74 linhas | Projeto do Claude (núcleo nas instruções, base ou biblioteca como conhecimento) | GPT personalizado (8.000 caracteres) e skill (500 linhas): núcleo dividido |
| DEMÉTER v1.3 | Núcleo: 157.006 caracteres, 1.152 linhas; Base: 78.142 caracteres, 359 linhas; Bateria: 49.303 caracteres, 166 linhas | Projeto do Claude (núcleo nas instruções, base ou biblioteca como conhecimento) | GPT personalizado (8.000 caracteres) e skill (500 linhas): núcleo dividido |
| TESEU v1.1 | Núcleo: 66.732 caracteres, 524 linhas; Base: 29.169 caracteres, 215 linhas; Bateria: 20.503 caracteres, 117 linhas | Projeto do Claude (núcleo nas instruções, base ou biblioteca como conhecimento) | GPT personalizado (8.000 caracteres) e skill (500 linhas): núcleo dividido |

- **GPT personalizado e Gem são destinos em saída.** Antes de adaptar para eles, confirme se o usuário ainda tem acesso e se não vale escrever direto para o substituto (plugin ou skill).
- **Skill não é prompt de sistema.** O que precisa valer sempre vai nas instruções do projeto ou do sistema; a skill entra quando a descrição combina com o pedido.
- **Para dividir um núcleo em skill:** núcleo curto (identidade, inegociáveis, ciclo, segurança, regra final) no SKILL.md, abaixo de 500 linhas; o resto em arquivos de referência a um nível dele, cada um com sumário no topo quando passar de 100 linhas (seção 1).

### 2.0 Medidas de 2026-10-24 (todos os 16 agentes, versões da rodada de pendências)

Medido por script em 2026-10-24 (caracteres e quebras de linha de cada arquivo). A tabela de 2026-10-21, acima, fica como histórico.

| Agente | Tamanho medido (2026-10-24) | Onde cabe inteiro | Onde precisa dividir |
| :---- | :---- | :---- | :---- |
| DÉDALO v1.15 | Núcleo: 127.128 caracteres, 767 linhas; Bateria: 35.280 caracteres, 239 linhas | Projeto do Claude (núcleo nas instruções; base e bateria como arquivos) e skill do Claude (o zip de `_skills/` leva tudo, palavra por palavra) | GPT personalizado (8.000 caracteres) e Gem: só com um núcleo curto escrito para o destino |
| Thomas v6.18 | Núcleo: 244.833 caracteres, 1.209 linhas; Biblioteca: 130.294 caracteres, 487 linhas; Bateria: 37.447 caracteres, 180 linhas | Projeto do Claude (núcleo nas instruções; base e bateria como arquivos) e skill do Claude (o zip de `_skills/` leva tudo, palavra por palavra) | GPT personalizado (8.000 caracteres) e Gem: só com um núcleo curto escrito para o destino |
| LUDO v1.7 | Núcleo: 112.336 caracteres, 783 linhas; Base: 74.593 caracteres, 548 linhas; Bateria: 38.093 caracteres, 194 linhas | Projeto do Claude (núcleo nas instruções; base e bateria como arquivos) e skill do Claude (o zip de `_skills/` leva tudo, palavra por palavra) | GPT personalizado (8.000 caracteres) e Gem: só com um núcleo curto escrito para o destino |
| 3D MAKER v1.8 | Núcleo: 131.514 caracteres, 987 linhas; Bateria: 15.009 caracteres, 94 linhas | Projeto do Claude (núcleo nas instruções; base e bateria como arquivos) e skill do Claude (o zip de `_skills/` leva tudo, palavra por palavra) | GPT personalizado (8.000 caracteres) e Gem: só com um núcleo curto escrito para o destino |
| HERMES v1.9 | Núcleo: 123.485 caracteres, 818 linhas; Base: 78.330 caracteres, 251 linhas; Bateria: 30.666 caracteres, 132 linhas | Projeto do Claude (núcleo nas instruções; base e bateria como arquivos) e skill do Claude (o zip de `_skills/` leva tudo, palavra por palavra) | GPT personalizado (8.000 caracteres) e Gem: só com um núcleo curto escrito para o destino |
| PARKER v1.6 | Núcleo: 131.175 caracteres, 830 linhas; Base: 97.148 caracteres, 513 linhas; Bateria: 35.470 caracteres, 175 linhas | Projeto do Claude (núcleo nas instruções; base e bateria como arquivos) e skill do Claude (o zip de `_skills/` leva tudo, palavra por palavra) | GPT personalizado (8.000 caracteres) e Gem: só com um núcleo curto escrito para o destino |
| MIDAS v1.6 | Núcleo: 123.428 caracteres, 862 linhas; Base: 61.337 caracteres, 316 linhas; Bateria: 27.625 caracteres, 119 linhas | Projeto do Claude (núcleo nas instruções; base e bateria como arquivos) e skill do Claude (o zip de `_skills/` leva tudo, palavra por palavra) | GPT personalizado (8.000 caracteres) e Gem: só com um núcleo curto escrito para o destino |
| ARGOS v1.5 | Núcleo: 194.878 caracteres, 1.111 linhas; Base viva: 130.487 caracteres, 466 linhas; Bateria: 29.124 caracteres, 127 linhas | Projeto do Claude (núcleo nas instruções; base e bateria como arquivos) e skill do Claude (o zip de `_skills/` leva tudo, palavra por palavra) | GPT personalizado (8.000 caracteres) e Gem: só com um núcleo curto escrito para o destino |
| MURDOCK v1.7 | Núcleo: 106.196 caracteres, 601 linhas; Base: 122.149 caracteres, 485 linhas; Bateria: 34.146 caracteres, 119 linhas | Projeto do Claude (núcleo nas instruções; base e bateria como arquivos) e skill do Claude (o zip de `_skills/` leva tudo, palavra por palavra) | GPT personalizado (8.000 caracteres) e Gem: só com um núcleo curto escrito para o destino |
| DEMÉTER v1.6 | Núcleo: 165.835 caracteres, 1.173 linhas; Base: 90.144 caracteres, 404 linhas; Bateria: 53.322 caracteres, 188 linhas | Projeto do Claude (núcleo nas instruções; base e bateria como arquivos) e skill do Claude (o zip de `_skills/` leva tudo, palavra por palavra) | GPT personalizado (8.000 caracteres) e Gem: só com um núcleo curto escrito para o destino |
| TESEU v1.6 | Núcleo: 78.581 caracteres, 556 linhas; Base: 34.103 caracteres, 232 linhas; Bateria: 25.644 caracteres, 160 linhas | Projeto do Claude (núcleo nas instruções; base e bateria como arquivos) e skill do Claude (o zip de `_skills/` leva tudo, palavra por palavra) | GPT personalizado (8.000 caracteres) e Gem: só com um núcleo curto escrito para o destino |
| QUÍRON v1.3 | Núcleo: 84.735 caracteres, 704 linhas; Base: 28.552 caracteres, 101 linhas; Bateria: 14.933 caracteres, 82 linhas | Projeto do Claude (núcleo nas instruções; base e bateria como arquivos) e skill do Claude (o zip de `_skills/` leva tudo, palavra por palavra) | GPT personalizado (8.000 caracteres) e Gem: só com um núcleo curto escrito para o destino |
| ÍRIS v1.3 | Núcleo: 95.652 caracteres, 726 linhas; Base viva: 29.492 caracteres, 130 linhas; Bateria: 19.264 caracteres, 102 linhas | Projeto do Claude (núcleo nas instruções; base e bateria como arquivos) e skill do Claude (o zip de `_skills/` leva tudo, palavra por palavra) | GPT personalizado (8.000 caracteres) e Gem: só com um núcleo curto escrito para o destino |
| MÍSTICA v1.1 | Núcleo: 79.320 caracteres, 728 linhas; Base viva: 40.202 caracteres, 221 linhas; Bateria: 14.791 caracteres, 71 linhas | Projeto do Claude (núcleo nas instruções; base e bateria como arquivos) e skill do Claude (o zip de `_skills/` leva tudo, palavra por palavra) | GPT personalizado (8.000 caracteres) e Gem: só com um núcleo curto escrito para o destino |
| SHERAZADE v1.2 | Núcleo: 79.164 caracteres, 734 linhas; Base: 20.808 caracteres, 139 linhas; Bateria: 17.482 caracteres, 94 linhas | Projeto do Claude (núcleo nas instruções; base e bateria como arquivos) e skill do Claude (o zip de `_skills/` leva tudo, palavra por palavra) | GPT personalizado (8.000 caracteres) e Gem: só com um núcleo curto escrito para o destino |
| EDNA v1.1 | Núcleo: 101.228 caracteres, 795 linhas; Base: 23.239 caracteres, 147 linhas; Bateria: 17.328 caracteres, 83 linhas | Projeto do Claude (núcleo nas instruções; base e bateria como arquivos) e skill do Claude (o zip de `_skills/` leva tudo, palavra por palavra) | GPT personalizado (8.000 caracteres) e Gem: só com um núcleo curto escrito para o destino |

### 2.1 Medidas de 2026-10-18 (tabela da v1.0, guardada como histórico)

| Agente | Tamanho medido (2026-10-18) | Onde cabe inteiro | Onde precisa dividir |
| :---- | :---- | :---- | :---- |
| DÉDALO v1.0 | 53.045 caracteres, 598 linhas | Instruções de projeto do Claude | GPT personalizado (8.000 caracteres) e skill (500 linhas): núcleo nas instruções, método nos arquivos |
| LUDO v1.0 | Núcleo: 67.946 caracteres, 684 linhas. Base: 17.626 caracteres, 202 linhas | Projeto do Claude (núcleo nas instruções, base como conhecimento) | GPT personalizado (8.000 caracteres) e skill (500 linhas): núcleo dividido |
| LUDO v1.1 | Núcleo: 68.884 caracteres, 686 linhas. Base: 27.363 caracteres, 338 linhas | Projeto do Claude (núcleo nas instruções, base como conhecimento) | GPT personalizado (8.000 caracteres) e skill (500 linhas): núcleo dividido |
| Thomas v5.8 | 164.222 caracteres, 1.290 linhas, crescendo pela seção 37 dele | Projeto do Claude; separar a biblioteca (seções 34 a 36) como conhecimento | GPT personalizado (8.000 caracteres) e skill (500 linhas) |

- **GPT personalizado e Gem são destinos em saída.** Antes de adaptar para eles, confirme se o usuário ainda tem acesso e se não vale escrever direto para o substituto (plugin ou skill).
- **Skill não é prompt de sistema.** O que precisa valer sempre vai nas instruções do projeto ou do sistema; a skill entra quando a descrição combina com o pedido.


## 3. Como conferir de novo

1. Abra a página oficial de cada linha e confirme o número e a data da página.
2. Se a página não disser o número, escreva "não informado"; não copie números de blogs.
3. Meça o texto do agente em caracteres e em linhas (e em tokens, se a plataforma contar assim).
4. Atualize a data de "Última conferência".
