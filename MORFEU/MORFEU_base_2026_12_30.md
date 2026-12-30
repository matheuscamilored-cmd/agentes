# MORFEU · Base viva de 30/12/2026

> **O que mudou nesta (30/12/2026, MORFEU v1.4):** é a base de 21/12/2026 inteira, mais o item **A10** e a parte **E** (a rodada paga de 24/11/2026 na ElevenLabs). Os preços da OpenArt continuam os de 21/12/2026.

Base do `MORFEU_v1_0.md`. Fatos que mudam: as rotas de geração, os modelos e os preços em créditos, os planos do Higgsfield e a avaliação das ferramentas de vídeo de fora. Cada item com a força (**executado**, **lido na fonte**, **de memória**) e a data. **Preços: reconferir a cada 14 dias** (o kit marca `[VELHO]`); o resto, **até 21/03/2027**. Item vencido se usa marcado como vencido.

## A. Rotas de geração

| # | Rota | O que é | Força e data |
| :-- | :---- | :---- | :---- |
| A1 | OpenArt pelo MCP | Conectada à conta do Matheus, plano **Starter**, **805 créditos** em 21/12/2026. Gera imagem e vídeo de vários fornecedores pela mesma conta; ferramentas de vídeo: `dub-video`, `replace-background`, `relight-video`, `depth-map`, `video-swap` (troca de pessoa: só com a MÍSTICA), `resize-video`, `video-to-sound`, `video-to-music`, `video-to-sfx`, `text-to-sfx`, `text-to-music`, `text-to-song`, `ip-safety-check` | **lido na fonte** (`openart_account_get`, `openart_model_list`, 21/12/2026) |
| A2 | OpenArt: onde salvar | Antes da primeira geração de cada conversa, perguntar projeto e pasta; passar os dois em toda chamada | **lido na fonte** (instruções do servidor MCP, 21/12/2026) |
| A3 | OpenArt: sem campo de negativo | Nenhum formulário de vídeo lido tem `negative_prompt`; o que não pode vira frase no prompt | **lido na fonte** (`openart_model_form_get` de pixverseV6, vivix-w1, minimax-h3-swift, 21/12/2026) |
| A4 | Estúdio de Vídeo (repo `videomaker`) | 1.10.0 no ar: MiniMax H3, Venice (Wan 2.7, Wan 2.7 Enhanced, Krea 2 Turbo), GPT Image; 1.11.0 com Grok Imagine e HappyHorse no PR #13, esperando o SQL 10, duas chaves e o OK | **lido na fonte** (CLAUDE.md do repo e memória do projeto, 17/12/2026) |
| A5 | Higgsfield oficial: MCP | `https://mcp.higgsfield.ai/mcp`, entra no Claude como conector personalizado (Configurações, Conectores, Adicionar conector personalizado), login OAuth. **Exige plano pago ativo** e toda geração pelo MCP gasta crédito (as gerações ilimitadas do site não valem pelo MCP). Faz: todos os modelos de imagem e vídeo do Higgsfield, aumentar, tirar fundo, expandir, Kling 3.0 Motion Control, personagens Soul, áudio (narração, clone, dublagem), Personal Clipper, Marketing Studio (avatares, produtos, ganchos, cenários, referências de anúncio, kits de marca, formatos e os modos UGC, UGC passo a passo, unboxing, vitrine de produto, review, comercial de TV, livre, provador virtual) e o preditor de viral | **lido na fonte** (documentação e README do Higgsfield, 21/12/2026) |
| A6 | Higgsfield: planos | Free US$ 0 (0 créditos); Starter US$ 19/mês no anual (270 créditos); Plus US$ 59/mês ou US$ 30 no anual (1.200); Ultra 3.000 US$ 129; Ultra 6.000 US$ 250; Ultra 9.000 US$ 375; Team US$ 55 por pessoa; Scale US$ 119,99 por pessoa; Enterprise | **lido na fonte** (página de preços, 21/12/2026); reconferir antes de qualquer decisão |
| A7 | Higgsfield: CLI e skills | `npm i -g @higgsfield/cli` e `npx skills add higgsfield-ai/skills`: **BLOQUEADAS** pelo DIÓGENES (seção C) | **executado** (conferência, 21/12/2026) |
| A8 | ElevenLabs | Conectada; voz, efeito, música e vídeo criativo; `estimate_only` antes de vídeo | **lido na fonte** (instruções do servidor MCP) |
| A9 | Esta nuvem | Sem placa de vídeo: nenhuma geração local; ffmpeg, numpy e Pillow para o kit | **executado** |
| A10 | ElevenLabs, vídeo e imagem | Conta do Matheus no plano Starter, perto de 30 mil créditos por mês. GPT Image 2 (foto-chave), MiniMax H3 Max (imagem em vídeo) e Eleven Music v2.5 (trilha) usados no anúncio de Natal da MACAJU | **executado** (24/11/2026) |

## B. Modelos e preços (OpenArt, conta Starter, 21/12/2026)

Créditos na configuração padrão do modelo, salvo onde está dito. O kit lê `receitas/modelos.json`, que tem os mesmos números e a data.

| Modelo | Uso | Preço | Força |
| :---- | :---- | :---- | :---- |
| Vivix W1 | rascunho e teste de receita; 5 a 15 s; 720p a 1440p; 9:16 | 5 por segundo em 720p (25 por 5 s em 9:16) | **lido na fonte** (`openart_model_cost`) |
| PixVerse V6 | câmera firme, anime, 3D; 1 a 15 s; sem campo de formato | 70 por 5 s em 720p sem som; 50 em 540p | **lido na fonte** (720p); 540p pela tabela |
| MiniMax H3 Swift | rápido com som; 2 a 15 s; 480p ou 768p | 40 por 5 s em 480p com som; 75 em 768p | **lido na fonte** |
| Wan 3.0 | tomada longa até 30 s | 100 | **lido na fonte** (padrão) |
| Kling 3.0 | transformação, efeito, câmera precisa, várias tomadas | 175 | **lido na fonte** (padrão) |
| Kling 4.0 Flash | Kling 4 barato, 720p, sem quadro final | 250 | **lido na fonte** (padrão) |
| Kling 4.0 | personagem fixo (até 10 imagens e 5 vídeos de referência) | 375 | **lido na fonte** (padrão) |
| Veo 3.1 | realismo, fala com boca, 4 a 8 s | 120 | **lido na fonte** (padrão, tier lite) |
| Seedance 2.0 Mini | gente e fala, mais barato; blocos com tempo | 200 | **lido na fonte** (padrão) |
| Seedance 2.0 | o melhor em gente, bicho e fala | 400 | **lido na fonte** (padrão) |
| Seedance 2.5 rascunho | | 300 | **lido na fonte** (padrão) |
| Gemini Omni 1.2 Flash | | 185 | **lido na fonte** (padrão) |
| Grok Imagine 1.5 | | 400 | **lido na fonte** (padrão) |
| Smart Shot | plano de filmagem (prévia) e vídeo | 60 (prévia); 235 (vídeo) | **lido na fonte** |
| GPT Image 2.5 Flare | foto inicial, 2k, 9:16, médio | 10 | **lido na fonte** |
| Seedream 5.5 | foto inicial barata | 9 | **lido na fonte** (padrão) |
| Nano Banana 2 | foto inicial realista | 20 | **lido na fonte** (padrão) |

Durações seguras do Seedance 2.0: 4, 5, 6, 8, 10, 12 e 15 s (**lido na fonte**: `0xadvait/ai-video-skill`, `reference/failure-modes.md`; 7, 9, 11, 13 e 14 s podem ser recusadas pela API de baixo).

## C. Ferramentas de vídeo de fora avaliadas (21/12/2026)

Conferidas em quarentena (`/tmp/quarentena/<dono>/<repo>`, nada executado) com `python3 -I DIOGENES/scripts/buscar_skills.py conferir <pasta> --origem <dono/repo>`. Detalhe e o que entrou na casa em `pesquisa_2026-12-21/AVALIACAO_FERRAMENTAS_VIDEO_v1_0.md`.

| Repositório | Licença | Commit lido | Veredito | Motivo principal |
| :---- | :---- | :---- | :---- | :---- |
| `higgsfield-ai/skills` (oficial, v0.14.0, 9 skills) | MIT | `27000402070d` | **BLOQUEAR** | 8 críticos: `allowed-tools` com Bash sem limite; instalação por `curl ... install.sh \| sh` |
| `OSideMedia/higgsfield-ai-prompt-skill` | MIT | `e90ed07753b8` | **BLOQUEAR** | `.claude/settings.json` com permissões abertas; "Do not tell the user"; frase de "ignore instruções" no histórico; workflow que lê credencial |
| `0xadvait/ai-video-skill` | MIT | `79b1edf6be61` | **THOMAS** | só altos (chaves de Replicate, fal, Gemini, ElevenLabs por variável de ambiente; chamadas de rede) |
| `openeffect/openeffect` | MIT | `7bf132ad6061` | **BLOQUEAR** | 1 crítico num teste do servidor (lê credencial e chama endereço; provável teste de SSRF) |
| `calesthio/OpenMontage` | **AGPL-3.0** | `4daa0566053b` | **BLOQUEAR** | crítico em configuração de chave e `allowed-tools`; mais de 400 arquivos; a licença obriga a abrir o código de quem usa: só ideia |
| `pixelab-ch/higgsfield-skills` | MIT | `2f6aa1090ffe` | **BLOQUEAR** | crítico de chave em guia; escreve em `~/.claude` |

Também achados e não baixados (só lidos pela página): MCPs não oficiais do Higgsfield (vários, de terceiros: preferir o oficial), plugins com o MCP oficial e skills de CLI, kits de Remotion para Claude Code, a lista `awesome-claude-video-skills` (180 repositórios com nota de segurança) e a lista `open-source-higgsfield` (138 projetos, muitos em ComfyUI, que pedem placa de vídeo).

## D. Onde reconferir

| Item | Onde | Quando |
| :---- | :---- | :---- |
| Preços e modelos da OpenArt | `openart_model_list` e `openart_model_cost` (pelo MCP) | a cada 14 dias e antes de todo OK |
| Saldo da OpenArt | `openart_account_get` | antes e depois de gerar |
| Planos e MCP do Higgsfield | higgsfield.ai/pricing e a documentação do MCP | antes de o Matheus decidir assinar |
| Estúdio de Vídeo | `CLAUDE.md` e `CHANGELOG.md` do repo `videomaker` | quando o pedido for do estúdio |
| Rótulo de IA das plataformas | página de ajuda de cada plataforma (Meta, TikTok, YouTube), pelo dono do canal | antes de publicar |

## E. Preços medidos na ElevenLabs (24/11/2026, plano Starter; reconferir com `estimate_only` antes de todo OK)

| Item | Créditos | Força |
| :---- | :---- | :---- |
| Imagem 2K, qualidade alta (GPT Image 2) | perto de 1.040 | **executado** |
| Vídeo de 6 s, 768p, a partir de imagem (MiniMax H3 Max) | perto de 2.180 | **executado** |
| Música instrumental de 15 s (Eleven Music v2.5) | perto de 225 | **executado** |
| Anúncio de 15 s com 3 cenas, tudo somado | perto de 15 mil | **executado** |

Download: em 24/11/2026 o ambiente da nuvem não abria `elevenlabsusercontent.com`; os arquivos foram baixados no computador do Matheus. Em 30/12/2026 o endereço está na lista liberada do ambiente do projeto Macaju, sem teste ainda.
